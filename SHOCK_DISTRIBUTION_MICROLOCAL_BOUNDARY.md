# Shock, Distribution, Microlocal, and Semiclassical Boundary

## T90. Classical HJB can fail while viscosity and distributional forms persist

For

```text
V_t + (V_x)^2/2 = 0,
V(0,x) = -|x|,
```

the Hopf-Lax viscosity solution is

```text
V(t,x) = -|x| - t/2.
```

It solves the equation classically away from `x=0` but is not differentiable
there. Its gradient has left and right states `1` and `-1`. These give a
stationary entropy shock for Burgers' equation because the
Rankine-Hugoniot speed is zero and

```text
1 > 0 > -1.
```

The flux `u^2/2` is constant across the jump, so the conservation law holds
distributionally even though the classical gradient fails.

**Status:** `standard_theorem_with_exact_fixture`.

## Distribution and microlocal layer

Friedlander and Joshi's distribution framework permits weak derivatives,
singular support, Fourier analysis, and wavefront sets. For the one-dimensional
shock above, the singular support is `{0}` and the wavefront set contains the
nonzero cotangent directions over that point. This records where and in which
frequency directions smoothness fails.

That language can diagnose a singular value function or transition kernel.
It does not by itself restore the Markov property or prove a braid-sensitive
control theorem.

## KdV branch

Small-dispersion KdV replaces a Hopf/Burgers gradient catastrophe by a rapidly
oscillatory dispersive-shock region described asymptotically by Whitham
modulation. This is distinct from a viscous entropy shock.

Pure KdV Lax evolution is isospectral. Consequently fixed Lax eigenvalues do
not themselves produce a spectral braid. A braid question would need
non-isospectral forcing, moving finite-gap branch points, or another declared
configuration-space observable.

## Hitrik boundary

Hitrik and collaborators study non-selfadjoint semiclassical differential and
pseudodifferential operators, including small non-selfadjoint perturbations,
double characteristics, resolvent estimates, and Kramers-Fokker-Planck
operators. This is relevant only after the project specifies:

1. an operator family `P_h`,
2. its principal symbol and Hamilton flow,
3. the small parameter and perturbation scale,
4. the spectral or resolvent observable, and
5. the relation of that observable to braid history.

A finite random matrix or ZDD has no automatic semiclassical wavefront set.

## References

- F. G. Friedlander and M. Joshi, *Introduction to the Theory of
  Distributions*, second edition, Cambridge University Press, 1998.
- Michael Hitrik and Johannes Sjostrand, "Non-selfadjoint perturbations of
  selfadjoint operators in 2 dimensions II. Vanishing averages."
  https://arxiv.org/abs/math/0312222
- Michael Hitrik and Karel Pravda-Starov, "Eigenvalues and subelliptic
  estimates for non-selfadjoint semiclassical operators with double
  characteristics."
  https://arxiv.org/abs/1105.4801
- Tamara Grava and Christian Klein, "Numerical solution of the small
  dispersion limit of Korteweg-de Vries and Whitham equations."
  https://arxiv.org/abs/math-ph/0511011
