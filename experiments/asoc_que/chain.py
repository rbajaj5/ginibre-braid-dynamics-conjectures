"""Independent exact-circuit reference for Chi et al. Fig. 6(b,c). No MPS code needed."""
import numpy as np
from scipy.linalg import eigh
import csv, json
from pathlib import Path

def solve(L=12, steps=800):
    J, hx, hz, dt = -1., 1.05, -.5, .05
    D=2**L
    I=np.eye(2)
    X=I[::-1]
    Z=np.diag([1.,-1.])
    h=np.hypot(hx,hz)
    B=np.cos(dt*h/2)*I-1j*(np.sin(dt*h/2)/h)*(hx*X+hz*Z)
    m=np.arange(D)
    flip=m^(1<<(L-1-L//2))
    z=1-2*((m[:,None]>>np.arange(L))&1)
    zz=np.sum(z[:,1:]*z[:,:-1],axis=1)
    phase=np.exp(-1j*dt*J*zz)
    F=np.array([[1.]])
    for j in range(L):
        F=np.kron(F,B)
    U=F@(phase[:,None]*F)
    del F
    # Symmetric U. The arc from identity has length <= dt*(L*h+|J|*(L-1)).
    assert dt*(L*h+abs(J)*(L-1)) < np.pi/2
    S=-U.imag.copy()
    sx=np.mean(S[flip,m])
    sfloor=sx**2/(np.linalg.norm(S,'fro')**2/D)
    ev,V=eigh(S,driver='evd',check_finite=False)
    del S
    theta=np.arcsin(ev)
    lam=np.exp(-1j*theta)
    residual=0.
    for i in range(0,D,256):
        v=V[:,i:i+256]
        residual=max(residual,np.linalg.norm(U@v-v*lam[i:i+256],axis=0).max())
    assert residual < 1e-10 and np.diff(theta).min() > 1e-10
    del U
    v0=np.ones(D)/np.sqrt(D)
    a=V.T@v0
    p=a*a
    x=(V*V[flip,:]).sum(axis=0)
    w_rho=p@p
    w_X=x@x/D
    plateau=p@x
    assert w_X+1e-12>=sfloor
    largest=np.argsort(p)[::-1][:10]
    target=np.arange(40,steps+1,40)
    sample=V@(a[:,None]*np.exp(-1j*theta[:,None]*target))
    vals=(sample.conj()*sample[flip,:]).sum(axis=0).real
    # Direct time propagation with single-site gates
    def fields(v):
        for site in range(L):
            v=(B@v.reshape(2,-1)).T.copy().ravel()
        return v
    psi=v0.copy()
    direct=[]
    full=[]
    for n in range(1,steps+1):
        psi=fields(phase*fields(psi))
        full.append(np.vdot(psi,psi[flip]).real)
        if n%40==0:
            direct.append(full[-1])
    deviation=max(abs(vals-direct))
    assert deviation<1.e-9
    # Choose by population alone before evaluating the observable.
    # Keep the exact diagonal of every level and coherences only inside the pocket.
    sel=largest
    y=V[:,sel].T@V[flip,:][:,sel]
    np.fill_diagonal(y,0.)
    all_n=np.arange(1,steps+1)
    other=(all_n%40!=0)
    amp=a[sel,None]*np.exp(-1j*theta[sel,None]*all_n)
    all_curves=[all_n*dt,full]
    pockets={}
    for rank in [1,2,3,4,5,10]:
        xpart=plateau+np.sum(amp[:rank].conj()*(y[:rank,:rank]@amp[:rank]),axis=0).real
        all_curves.append(xpart)
        pockets[str(rank)]=dict(population=sum(p[sel[:rank]]),
                        rms_error=np.mean((vals-xpart[~other])**2)**.5,
                        other_times_rms=np.mean((np.array(full)[other]-xpart[other])**2)**.5,
                        values=xpart[~other].tolist())
    # A new initial-state control. The unitary and X_c are unchanged.
    y0=(1j)**np.count_nonzero(z<0,axis=1)/np.sqrt(D)
    ay=V.T@y0
    py=abs(ay)**2
    sel_y=np.argsort(py)[::-1][:3]
    mu=py@x
    B_y=V[:,sel_y].T@V[flip,:][:,sel_y]
    np.fill_diagonal(B_y,0.)
    ampl=ay[sel_y,None]*np.exp(-1j*theta[sel_y,None]*all_n)
    pred=mu+np.sum(ampl.conj()*(B_y@ampl),axis=0).real
    psi=y0.copy()
    obs=[]
    for n in all_n:
        psi=fields(phase*fields(psi))
        obs.append(np.vdot(psi,psi[flip]).real)
    sample_y=V@(ay[:,None]*np.exp(-1j*theta[:,None]*target))
    vals_y=(sample_y.conj()*sample_y[flip,:]).sum(axis=0).real
    assert np.max(np.abs(np.array(obs)[~other]-vals_y))<1.e-9
    control=dict(effective_dimension=1/(py@py),population3=py[sel_y].sum(),
                 diagonal_prediction=mu,largest_probability=py.max())
    for label,mask in [('matched',~other),('additional',other)]:
        control[label]=dict(diag=np.mean((np.array(obs)[mask]-mu)**2)**.5,
                            keep3=np.mean((np.array(obs)[mask]-pred[mask])**2)**.5)
    all_curves.extend([obs,np.full(len(obs),mu),pred])
    stats=dict(plus_y=control,pockets=pockets,L=L,dimension=D,max_eigenpair_residual=float(residual),
               minimum_phase_spacing=float(np.diff(theta).min()),state_weight=w_rho,
               operator_weight=w_X,effective_dimension=1/w_rho,diagonal_prediction=plateau,
               rms_dephased=np.mean((vals-plateau)**2)**.5,exact_mean=vals.mean(),
               max_direct_discrepancy=deviation,sine_floor=sfloor,explained_fraction=sfloor/w_X,
               sine_prediction=(p@ev)*sx/np.mean(ev**2),
               principal_populations=[dict(probability=p[j],effective_energy=theta[j]/dt,
                    X=x[j],contribution=x[j]*p[j]) for j in largest])
    return stats,zip(target*dt,vals,direct,vals-plateau),np.array(all_curves).T

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    info,rows,all_times=solve()
    np.savetxt(root/'all_times.csv',all_times,delimiter=',',comments='',
               header='time,direct,diagonal_only,keep_2,keep_3,keep_4,keep_5,keep_10,y_direct,y_diagonal,y_keep_3')
    print({k:(v["population"],v["rms_error"]) for k,v in info["pockets"].items()})
    (root/'spectrum.json').write_text(json.dumps(info,indent=2)+'\n')
    with (root/'exact_chain.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['T','X_spectral','X_direct','X_minus_diagonal'])
        w.writerows(rows)
