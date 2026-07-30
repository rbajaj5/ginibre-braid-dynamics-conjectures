# Fourier Winding Certificate

## Origin

The May 26, 2015
[*Technical insights*](https://rabajaj.wordpress.com/2015/05/26/technical-insights/comment-page-1/)
post on *New Random Topology* proposes computing pairwise eigenvalue winding
from Fourier approximations to their relative paths. This branch turns the
finite-Fourier version of that idea into a deterministic gate and a bounded
CUDA stress test.

The blog is treated as an idea archive, not as mathematical evidence.

## Proposition

Let `z,p : S^1 -> C \ {0}` be continuous closed loops. If

```text
sup_t |z(t)-p(t)| < inf_t |z(t)|,
```

then `z` and `p` have the same winding number around zero.

Indeed, the straight-line homotopy

```text
H(s,t) = z(t) + s(p(t)-z(t))
```

obeys

```text
|H(s,t)| >= |z(t)| - |p(t)-z(t)| > 0.
```

For a finite Fourier loop

```text
z(t) = sum_k c_k exp(2*pi*i*k*t)
```

and its cutoff-`m` truncation `p`, the discarded tail satisfies

```text
||z-p||_infinity <= sum_{|k|>m} |c_k|.
```

On a uniform grid of `N` samples,

```text
inf_t |z(t)|
  >= min_j |z(j/N)| - pi/N * sum_k |k c_k|.
```

These two computable bounds provide the gate.

## Important Correction

The informal blog paragraph refers to a maximal distance from the origin.
Winding stability requires the **minimum** distance to the origin. A loop may
have a large maximum radius while passing arbitrarily close to zero. The GPU
experiment records cases where the maximum-radius shortcut accepts a
truncation even though the winding changes.

## Scope

This branch proves and tests a preprocessing certificate for finite Fourier
loops. It does not establish convergence for rough Brownian paths, simulate
Ginibre eigenvalues, prove a winding phase transition, or define a new knot
invariant.

Run:

```powershell
py -3.12 -m unittest tests.test_fourier_winding_certificate
py -3.12 scripts/run_fourier_winding_certificate_gpu.py
```
