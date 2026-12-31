"""Validate algebra, finite search and saved outputs without rerunning dense diagonalization."""
import csv
from itertools import combinations, product
from pathlib import Path
import hashlib
import numpy as np
from scipy.optimize import brentq
from pockets import triangle_score, best_triangle, inputs, SIZES
from verify import witness

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT/name).open() as f:
        return list(csv.DictReader(f))


def trace_loss(p, t):
    p = np.asarray(p)
    q = np.r_[p[list(t)].sum(), np.delete(p, list(t))]
    q = q[q > 0]
    if len(q) == 1:
        return 0.
    return 2*brentq(lambda x: (q/(q+x)).sum()-1, 0., 1.)


def test_algebra():
    rng = np.random.default_rng(217)
    count = 0
    for n in range(3, 13):
        for trial in range(10):
            w = rng.random((n,n)) if trial < 5 else rng.integers(0, 4, (n,n)).astype(float)
            w = w+w.T
            np.fill_diagonal(w, 0.)
            if trial == 9:
                w.fill(0)
            t, _ = best_triangle(w, (0,1,2))
            gold = max(triangle_score(w,u) for u in combinations(range(n),3))
            assert abs(triangle_score(w,t)-gold) < 1e-12
            count += 1
        p = rng.dirichlet(np.ones(n))
        opt = trace_loss(p,np.argsort(-p)[:3])
        for t in combinations(range(n),3):
            loss = trace_loss(p,t)
            v = np.sqrt(p)*np.exp(1j*rng.uniform(0,2*np.pi,n))
            r = np.outer(v, v.conj())
            np.fill_diagonal(r,0.)
            r[np.ix_(t,t)] = 0.
            assert abs(np.abs(np.linalg.eigvalsh(r)).sum()-loss)<1e-10
            assert opt <= loss+1e-10
    assert trace_loss([0, 1, 0, 0], [1, 2, 3]) == 0
    print('Validated triangle search against',count,'exhaustive graphs and checked the trace norm.')

    # Third roots of unity integrate every phase exponent in [-2,2] exactly.
    n = 5
    p = rng.dirichlet(np.ones(n))
    x = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    x = (x+x.conj().T)/2
    np.fill_diagonal(x,0.)
    x[:3,:3] = 0.
    amp = np.sqrt(p)*np.exp(2j*np.pi*np.array(list(product(range(3),repeat=n)))/3)
    y = np.sum(amp.conj()*(amp@x.T), axis=1).real
    assert abs(np.mean(y*y)-p@(abs(x)**2)@p)<1e-12
    for M in [2, 5, 20, 100, 1000]:
        eta = .1/M
        theta = np.array([0.,1.,3.,4+eta])
        gaps = sorted((a-b)%(2*np.pi) for a,b in product(theta,repeat=2) if a != b)
        assert np.min(np.diff(gaps)) > 1e-7
        t = np.arange(1, M+1)
        omitted = np.cos((1+eta)*t)
        baseline = np.cos(t)-omitted
        assert np.mean(omitted**2) > .20 and np.mean(baseline**2) <= .01
    witness()
    print('Verified phase average, near-resonance examples and rank-one witness.')


def test_results():
    for line in (ROOT/'inputs.sha256').read_text().splitlines():
        ref,path = line.split()
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == ref
    data = rows('pockets.csv')
    assert len(data)==90
    assert {(int(r['L']),r['state']) for r in data} == {
        (L,name) for L in SIZES for name,_ in inputs(L)}
    for r in data:
        assert 0<=float(r['pop_share'])<=float(r['weighted_share'])+1e-12<=1+2e-12
    for window in ('early','late'):
        for method,ref in [('weighted','pop'), ('weighted','diag'), ('pop','diag')]:
            dif = np.array([float(r[window+'_'+method])-float(r[window+'_'+ref]) for r in data])
            wins, losses = (dif < -1e-12).sum(), (dif > 1e-12).sum()
            print(window,method,'vs',ref,'wins / losses / ties', wins, losses,len(data)-wins-losses)
            if method=='weighted' and ref=='pop':
                assert (wins,losses)==dict(early=(46,28),late=(47,27))[window]
    for f,n in [('fixed_points.csv',4),('dense_asoc.csv',48)]:
        a = rows(f)
        assert len(a)==n
        for r in a:
            assert abs(float(r['first'])+float(r['mixed'])+float(r['signed_error']))<1e-10
            if n==4:
                assert float(r['spread'])<1e-11 and float(r['max_Frobenius_change'])<1e-11
                assert abs(float(r['signed_error']))>.15
    print('Input checksums, spectral summaries and residual identities passed.')


if __name__=='__main__':
    test_algebra()
    test_results()
