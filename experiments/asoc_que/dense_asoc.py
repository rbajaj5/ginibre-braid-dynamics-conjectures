"""Dense small-chain check of the guided projection in Chi et al., Fig. S1.

NumPy only. Site 0 is the most significant bit. Inner products use the
unnormalized matrix trace, or equivalently Euclidean Pauli coefficients.
"""
from pathlib import Path
import csv
from functools import reduce
import numpy as np

I, X, Y, Z = np.eye(2), np.eye(2)[::-1], np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])
pauli = np.array([I, X, Y, Z]).reshape(4, 4) / np.sqrt(2)
dt = .05
tol = 1e-12

def kron(sites):
    return reduce(np.kron, sites)

def setup(L, direction):
    h = 1.05*X - .5*Z
    a = np.hypot(1.05, .5)*dt/2
    field = kron([np.cos(a)*I - 1j*np.sin(a)*h/np.hypot(1.05, .5)]*L)
    z = 1 - 2*((np.arange(2**L)[:, None] >> np.arange(L)) & 1)
    phases = np.exp(1j*dt*np.sum(z[:, :-1]*z[:, 1:], axis=1))
    U = field @ (phases[:, None] * field)
    rho = kron([.5*(I + {'x': X, 'y': Y}[direction])]*L)
    obs = kron([X if i == L//2 else I for i in range(L)])
    return U, rho, obs

def local_transform(basis, data):
    result = data
    for _ in range(data.ndim):
        result = (basis @ result.reshape(4, -1)).T.copy()
    return result.reshape(data.shape)

def fold(A, L):
    # Pair the bra and ket indices of each site, then expand in Paulis.
    order = np.arange(2*L).reshape(2, L).T.ravel()
    paired = A.reshape((2,)*(2*L)).transpose(order).reshape((4,)*L)
    coeff = local_transform(pauli.conj(), paired)
    assert np.max(abs(coeff.imag)) < 1e-10
    return coeff.real

def unfold(x):
    L = x.ndim
    paired = local_transform(pauli.T, x)
    order = np.arange(2*L).reshape(L, 2).T.ravel()
    return paired.reshape((2,)*(2*L)).transpose(order).reshape((2**L, 2**L))

def compress(A, guide, chi, reverse):
    """Right-to-left truncation, optionally reversing the spatial order.

    The uncompressed left index spans the full left operator space. At each
    cut, the left singular vectors of the *original* guide span its exposed
    left block. The target has already absorbed all retained right bases.
    """
    L = int(A.shape[0]).bit_length()-1
    F = fold(A, L)
    G = None if guide is None else fold(guide, L)
    if reverse:
        F = F.T
        if G is not None:
            G = G.T
    right = np.ones((1, 1))
    for cut in range(L-1, 0, -1):
        M = F.reshape(4**cut, -1)
        width = min(chi, *M.shape)
        V = np.empty((0, M.shape[1]))
        if G is not None:
            E, d, _ = np.linalg.svd(G.reshape(4**cut, -1), full_matrices=False)
            rank = np.count_nonzero(d > tol*d[0])
            assert rank <= chi
            EM = E[:, :rank].T @ M
            _, d, V = np.linalg.svd(EM, full_matrices=False)
            V = V[d > tol*np.linalg.norm(M)]
        if len(V) < width:
            residual = M - (M @ V.T) @ V
            _, d, extra = np.linalg.svd(residual, full_matrices=False)
            extra = extra[d > tol*np.linalg.norm(M)][:width-len(V)]
            V = np.vstack((V, extra))
        if not len(V):
            return np.zeros_like(A)
        V = np.linalg.qr(V.T, mode='reduced')[0].T
        F = M @ V.T
        right = (V.reshape(-1, len(right)) @ right).reshape(len(V), -1)
    result = (F @ right).reshape((4,)*L)
    return unfold(result.T if reverse else result)

def sweep(U, start, K, chi, guides=None):
    out = [start]
    for i in range(1, K+1):
        target = U @ out[-1] @ U.conj().T
        out.append(compress(target, None if guides is None else guides[i], chi, i%2 == 0))
    return out

def evaluate(U, states, guides, exact):
    """Check the full two-residual identity in O(K) propagations."""
    deviation = np.zeros_like(states[0], dtype=complex)
    first = mixed = 0j
    worst = 0.
    for k in range(1, len(states)):
        r = U @ states[k-1] @ U.conj().T - states[k]
        s = U.conj().T @ guides[k] @ U - guides[k-1]
        linear = np.vdot(guides[k], r)
        worst = max(worst, abs(linear))
        first += linear
        mixed += np.vdot(s, deviation)
        deviation = U @ deviation @ U.conj().T + r
    estimate = np.vdot(guides[-1], states[-1])
    defect = abs(exact-estimate-first-mixed)
    assert defect < 1e-10 and abs(estimate.imag) < 1e-10
    return dict(estimate=estimate.real, signed_error=estimate.real-exact,
                first=first.real, mixed=mixed.real, max_linear=worst, defect=defect)

def run(L, direction, chi, T):
    K = round(T/dt)
    U, rho, obs = setup(L, direction)
    UK = np.linalg.matrix_power(U, K)
    exact = np.vdot(obs, UK @ rho @ UK.conj().T).real
    states = sweep(U, rho, K, chi)
    independent = sweep(U.conj().T, obs, K, chi)[::-1]
    plain = evaluate(U, states, independent, exact)
    result = dict(L=L, state=direction, chi=chi, T=T, exact=exact,
                  unguided=plain['estimate'], corrected=plain['estimate']+plain['first'])
    prev = None
    # Cold start from one unassisted forward sweep. Up to five complete
    # backward-forward cycles, i.e. at most 11 half-sweeps including seed.
    for cycle in range(1, 6):
        guides = sweep(U.conj().T, obs, K, chi, states[::-1])[::-1]
        states = sweep(U, rho, K, chi, guides)
        cuts = np.array([np.vdot(g, x).real for g, x in zip(guides, states)])
        stats = evaluate(U, states, guides, exact)
        assert stats['max_linear'] < 1e-10
        mean = float(cuts.mean())
        change = abs(mean-prev) if prev is not None else np.inf
        if change < .001:
            break
        prev = mean
    result.update(half_sweeps=1+2*cycle, stopped_by_mean=int(change < .001),
                  mean_change=change, spread=np.ptp(cuts), **stats)
    return result

def fixed_point(L, direction):
    """Selected T=1, chi=1 cases. Also check convergence of the operators themselves."""
    U, rho, obs = setup(L, direction)
    K = 20
    UK = np.linalg.matrix_power(U, K)
    exact = np.vdot(obs, UK @ rho @ UK.conj().T).real
    states = sweep(U, rho, K, 1)
    guides = sweep(U.conj().T, obs, K, 1)[::-1]
    for cycle in range(1,101):
        old_states, old_guides = states, guides
        guides = sweep(U.conj().T, obs, K, 1, states[::-1])[::-1]
        states = sweep(U, rho, K, 1, guides)
        change = max(np.linalg.norm(a-b) for a,b in
                     zip(states+guides, old_states+old_guides))
        if change < 1e-11:
            break
    spread = np.ptp([np.vdot(g, x).real for g, x in zip(guides, states)])
    stats = evaluate(U, states, guides, exact)
    assert change < 1e-11 and spread < 1e-11 and stats['max_linear'] < 1e-10
    return dict(L=L, state=direction, chi=1, T=1., exact=exact, cycles=cycle,
                max_Frobenius_change=change, spread=spread, **stats)

def write_rows(name, items):
    with Path(__file__).with_name(name).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(items[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(items)

def main():
    for axis in ('x','y'):
        # A bond cap of 16 can express any four-site operator.
        assert abs(run(4, axis, 16, 1.)['signed_error']) < 1e-10
    items = [run(L, axis, chi, t) for L in (4, 6) for axis in ('x', 'y')
             for chi in (1, 2, 4) for t in (.5, 1., 2., 4.)]
    write_rows('dense_asoc.csv', items)
    write_rows('fixed_points.csv', [fixed_point(L, axis)
                                    for L in (4, 6) for axis in ('x', 'y')])
    print('Maximum linear term:', max(r['max_linear'] for r in items))
    print('Maximum identity defect:', max(r['defect'] for r in items))
    print('Met successive-mean criterion:', sum(r['stopped_by_mean'] for r in items), '/',len(items))
    print('Largest error among runs meeting the criterion:')
    print(max((r for r in items if r['stopped_by_mean']), key=lambda r:abs(r['signed_error'])))

if __name__ == '__main__':
    main()
