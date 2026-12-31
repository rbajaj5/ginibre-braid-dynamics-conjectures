"""Coherent triples chosen without target-time data. See THEORY.md."""
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

ROOT = Path(__file__).resolve().parent
SIZES = (4, 6, 8, 10, 12)
STEPS = np.arange(40, 1601, 40)  # T = 2,4,...,80
SEED = 261246167

def circuit(L):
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
    X = V.T @ V[flip]
    assert np.allclose(X, X.T, atol=1e-12)
    return theta, V, X, flip


def product(local):
    ans = np.ones(1)
    for u in local:
        ans = np.kron(ans, u)
    return ans


def inputs(L):
    for label, phi in [('x', 0), ('-x', np.pi), ('y', np.pi/2),
                       ('xy30', np.pi/6), ('xy45', np.pi/4), ('xy60', np.pi/3)]:
        yield label, product([np.array([1, np.exp(1j*phi)])/np.sqrt(2)]*L)
    yield 'z', product([[1, 0]]*L)
    yield '-z', product([[0, 1]]*L)
    yield 'Neel', product([[1, 0], [0, 1]]*(L//2))
    yield 'xyz', product([[np.sqrt((1+1/np.sqrt(3))/2),
                           np.exp(1j*np.pi/4)*np.sqrt((1-1/np.sqrt(3))/2)]]*L)
    rng = np.random.default_rng(SEED + L)
    for r in range(8):
        z = rng.uniform(-1, 1, L)
        phi = rng.uniform(0, 2*np.pi, L)
        yield f'random{r}', product(np.c_[np.sqrt((1+z)/2), np.exp(1j*phi)*np.sqrt((1-z)/2)])


def triangle_score(w, t):
    i, j, k = t
    return w[i, j]+w[i, k]+w[j, k]


def best_triangle(w, initial):
    """For nonnegative symmetric w with zero diagonal. No cubic-size arrays."""
    chosen = tuple(sorted(initial))
    best = triangle_score(w, chosen)
    i, j = np.unravel_index(w.argmax(), w.shape)
    if w[i, j] == 0:
        return chosen, 0

    def complete(i, j):
        pair = w[i]+w[j]
        pair[i] = pair[j] = -np.inf
        return tuple(sorted((i, j, int(pair.argmax()))))

    candidate = complete(i, j)
    if triangle_score(w, candidate) > best:
        best = triangle_score(w, candidate)
        chosen = candidate
    # Any strictly better triangle has an edge heavier than best/3.
    n = 0
    for i in range(len(w)-1):
        for j in np.flatnonzero(w[i, i+1:] >= best/3) + i+1:
            n += 1
            candidate = complete(i, j)
            value = triangle_score(w, candidate)
            if value > best:
                best, chosen = value, candidate
    return chosen, n


def rms(a):
    return np.sqrt(np.mean(abs(a)**2))


def measure(theta, V, X, flip, state, name, L, X2):
    c = V.T@state
    p = abs(c)**2
    pop = tuple(sorted(np.argsort(-p, kind='stable')[:3]))
    w = (2*p[:, None]*X2)*p[None, :]
    np.fill_diagonal(w, 0.)
    aware, examined = best_triangle(w, pop)
    total = w.sum()/2
    row = dict(L=L, state=name, effective_dim=1/(p@p), phase_power=total,
               tested_edges=examined, same=int(pop == aware))
    amp = c[:, None]*np.exp(-1j*theta[:, None]*STEPS)
    psi = V @ amp
    actual = (psi.conj()*psi[flip]).sum(axis=0).real
    if L == 12 and name in ('x','y'):
        direct = np.loadtxt(ROOT/'all_times.csv', delimiter=',', skiprows=1,
                            usecols=1 if name=='x' else 8)
        assert np.max(abs(actual[:20]-direct[39::40])) < 1e-9
    diagonal = p@np.diag(X)
    for method, triple in [('pop', pop), ('weighted', aware)]:
        row[method+'_ids'] = '-'.join(map(str, triple))
        row[method+'_mass'] = sum(p[list(triple)])
        row[method+'_share'] = triangle_score(w, triple)/total
        sub = X[np.ix_(triple, triple)]
        np.fill_diagonal(sub, 0.)
        b = amp[list(triple)]
        approx = diagonal + (b.conj()*(sub@b)).sum(axis=0).real
        for window, sl in [('early',slice(0,20)), ('late',slice(20,None))]:
            row[window+'_diag'] = rms(actual[sl]-diagonal)
            row[window+'_'+method] = rms(actual[sl]-approx[sl])
    assert row['weighted_share'] >= row['pop_share'] - 1e-12
    assert row['weighted_share'] <= 1+1e-12
    return row


def main():
    data = []
    for L in SIZES:
        theta, V, X, flip = circuit(L)
        X2 = X**2
        for name, state in inputs(L):
            data.append(measure(theta, V, X, flip, state, name, L, X2))
        print('L', L, 'complete', flush=True)
        del V, X, X2
    with (ROOT/'pockets.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=data[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


if __name__ == '__main__':
    main()
