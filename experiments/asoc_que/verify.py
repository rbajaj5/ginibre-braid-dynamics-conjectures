"""Recompute figure metrics, including an exact finite counterexample verified numerically."""
import csv, json
import numpy as np
from scipy.optimize import minimize_scalar
from pathlib import Path

base=Path(__file__).resolve().parent
def rows(name):
    with (base/'data'/name).open() as f:
        return list(csv.DictReader(f))

def series(name, label='series', time='Jt', value='value'):
    out={}
    for r in rows(name):
        k=(r[label],float(r[time]))
        assert k not in out
        out[k]=float(r[value])
    return out

def rms(q):
    return float(np.sqrt(np.mean(np.square(q))))

def maxspread(s,labels,end=1e6,relative=False):
    times=sorted(set.intersection(*[{t for g,t in s if g==i and t<=end} for i in labels]))
    def spread(t):
        vals=[s[i,t] for i in labels]
        return (max(vals)-min(vals))/(abs(vals[0]) if relative else 1.)
    worst=max(times,key=spread)
    return dict(n=len(times),max_spread=spread(worst),when=worst,start=times[0],end=times[-1])

def fit(y):
    # y indexed by log2(chi/256); fit a + b r^k, 0 <= r < 1.
    z=np.array(list(y.keys()),float)
    v=np.array(list(y.values()))
    def loss(r):
        q=z if r==1 else (1.-r**z)/(1.-r)
        a,b=np.linalg.lstsq(np.c_[np.ones_like(z),q],v,rcond=None)[0]
        return np.sum((a+b*q-v)**2),a+b/(1-r) if r!=1 else np.inf
    r=minimize_scalar(lambda r:loss(r)[0],bounds=(0.,1.),method="bounded",options={'xatol':1.e-12}).x
    return float(min(loss(r),loss(0.),loss(1.))[1])

def benchmarks():
    s=series("asoc_11x11.csv")
    r=dict(Ising_512_1024=maxspread(s,('512','1024'),5),Ising_1024_2048=maxspread(s,('1024','2048'),5))
    s=series("tfim6x6.csv")
    r['Ising_6x6_relative']=maxspread(s,('tf6_exact','tf6_1024'),relative=True)
    s=series('asoc.csv','chi','Jt','G_final_cut')
    q=r['XY']=maxspread(s,('2048','2896','4096'))
    q['peak_2048']=max(y for (c,t),y in s.items() if c=='2048')
    q['relative_to_peak']=q['max_spread']/q['peak_2048']
    for k in ['omega_over_J','Gamma_over_J']:
        v=[float(a[k]) for a in rows('omega_gamma.csv') if a['chi'] in ['2048','2896'] and 14<=float(a['Jt_max'])<=18.10]
        q[k]=[min(v),max(v)]
    s=series('asoc_final_cut.csv','chi','Jt','value_final_cut')
    for t in (5.,6.):
        y={i:s[str(256*2**i),t] for i in range(5)}
        loo=np.array([fit({i-jmin:v for i,v in y.items() if i!=j}) for j in y for jmin in [int(j==0)]])
        assert np.isfinite(loo).all()
        r['torus_'+str(t)]=dict(raw=list(y.values()),limit=fit(y),loo=loo.tolist(),jackknife=np.linalg.norm(loo-loo.mean())*np.sqrt(.8))
    f=rows('fig6a_L30_magnetization.csv')
    exact={round(float(a['T']),6):float(a['X_c']) for a in f if a['series']=='exact'}
    for chi in [16,32,64,128]:
        r['chain30_'+str(chi)]={}
        for label in ['ASOC','sum']:
            v=[float(a['X_c'])-exact[float(a['T'])] for a in f if a['series']==label and int(a['chi'])==chi]
            assert len(v)==80
            r['chain30_'+str(chi)][label]=rms(v)
    return r

def figures():
    info=json.loads((base/'spectrum.json').read_text())
    w=series('fig6b_diagonal_weight.csv','series','s','diag_weight')
    mid=next(q for q in rows('figS2a_midpoint_errors.csv') if q['T']=='40.0' and q['chi']=='16')
    out={}
    for name,tip,col in [('state_weight',0,'rho'),('operator_weight',40,'O')]:
        p=info[name]
        assert abs(p-w[name,tip])<1e-10
        q=w[name,20]
        bound=abs(np.sqrt(q*(1-p))-np.sqrt(p*(1-q)))
        actual=float(mid['ASOC_'+col])
        assert actual>=bound
        out[name]=dict(endpoint=p,asoc=q,independent=w[name+'_onesided',20],frobenius_floor=bound,frobenius_actual=actual)
    t,exact=np.loadtxt(base/'exact_chain.csv',delimiter=',',skiprows=1,usecols=(0,1),unpack=True)
    combined=[t,exact,np.array(info['pockets']['1']['values']),np.array(info['pockets']['3']['values'])]
    labels=['time','uncompressed','diagonal_only','diagonal_plus_three']
    for name in ['figS2b_error_split_chi8.csv','fig6c_error_split_chi16.csv']:
        f=rows(name)
        for method in ['ASOC','sum']:
            a=[r for r in f if r['method']==method]
            label=method+'_'+a[0]['chi']
            assert np.array_equal(t,[float(r['T']) for r in a])
            d,o=np.array([[float(r['eps_diag']),float(r['eps_off'])] for r in a]).T
            out[label]=dict(rms_diag=rms(d),rms_off=rms(o),rms_total=rms(d+o))
            combined.append(exact+d+o)
            labels.append(label+'_from_errors')
    with (base/'comparison.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(labels)
        writer.writerows(zip(*combined))
    return out

def witness():
    # Ordinary real rotations acting in parity blocks of two qubits.
    U=np.zeros((4,4))
    for idx,t in [([0,3],np.pi/6),([1,2],np.pi/4)]:
        c,s=np.cos(t),np.sin(t)
        U[np.ix_(idx,idx)]=[[c,-s],[s,c]]
    P=np.diag([1.,0.,0.,0.])
    O=np.diag([1.,1.,-1.,-1.])
    e,V=np.linalg.eig(U)
    assert min(abs(e[i]-e[j]) for i in range(4) for j in range(i))>.2
    for v in V.T:
        v=v.reshape(2,2)
        assert np.allclose(v@v.conj().T,np.eye(2)/2)
    A=U@P@U.T
    B=U.T@O@U
    def rtm(M,G,right=True):
        # Reshape each operator so row/column index each describes one spin.
        def pair(x): return x.reshape(2,2,2,2).transpose(0,2,1,3).reshape(4,4)
        g=pair(G)
        if not right: g=g.T
        L,s,_=np.linalg.svd(g)
        assert s[0]>1e-8 and s[1]<1e-12
        x=pair(M) if right else pair(M).T
        b=L[:,0]@x
        assert b@b>1e-12
        y=x@np.outer(b,b)/(b@b)
        return pair(y if right else y.T)
    rho1,obs1=.75*P,.5*P
    for direction in [True,False]:
        assert np.allclose(rtm(A,obs1,direction),rho1)
        assert np.allclose(rtm(B,rho1,direction),obs1)
        rho2=rtm(U@rho1@U.T,O,direction)
        obs0=rtm(U.T@obs1@U,P,direction)
        cuts=[np.vdot(obs0,P),np.vdot(obs1,rho1),np.vdot(O,rho2)]
        assert np.allclose(cuts,3/8)
    truth=np.vdot(O,U@A@U.T)
    cross=np.vdot(B-obs1,A-rho1)
    assert abs(truth+.5)<1e-12 and abs(cross+7/8)<1e-12
    return dict(exact=truth,cuts=cuts,mixed=cross)

if __name__=='__main__':
    result=dict(figures=figures(),other_checks=benchmarks(),two_qubit=witness())
    s=json.dumps(result,indent=2)
    (base/'checks.json').write_text(s+'\n')
    print(s)
