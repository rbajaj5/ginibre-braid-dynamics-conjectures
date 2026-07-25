# Nonlinear Brownian-Bridge Winding Perturbations

## Research Motivation

The 2015 *New Random Topology* post "Trouble" proposed replacing a Brownian
bridge by a nonlinear measure with an interaction term on the circle.  This
note turns that proposal into a symbolic research program.  It does not rely
on Monte Carlo and it does not assume that point-puncture Brownian winding is
Skellam.

The baseline distinction is:

1. Cotler's normalized integer-order Bessel coefficients are a Skellam law
   over angular Fourier modes.
2. Yor's actual Brownian-lace winding law is a Cauchy mixture with
   inverse-square mass and infinite variance.
3. A circle-confined bridge has discrete-Gaussian winding sectors.
4. A nonlinear bridge is a change-of-measure or twisted-generator problem.

This distinction matters because a perturbation of an exponential-tailed
Skellam proxy and a perturbation of the heavy-tailed Yor law have different
analytic behavior.

## T46. Yor's Brownian-Lace Winding Is Not Skellam

Let `Z` be a complex Brownian bridge of duration `T`, starting and ending at
`z0 != 0`, and let

```text
W = winding(Z around 0),  r=|z0|^2/T.
```

Yor's representation, as stated in Mansuy and Yor, is

```text
W = epsilon floor(C_S/(2*pi)+1/2),
```

where:

```text
P(epsilon=1)=exp(-2r),
P(epsilon=0)=1-exp(-2r),
```

`C` is a symmetric Cauchy process, and the independent random time `S` has
density

```text
f_r(u)=r exp(r-r*cosh(u)) sinh(u),  u>0.
```

For `k != 0`,

```text
P(W=k)
  = exp(-2r) E[
      P((2k-1)pi <= C_S <= (2k+1)pi | S)
    ].
```

For fixed `u>0`, the Cauchy cell has

```text
P((2k-1)pi <= C_u <= (2k+1)pi)
  = (1/pi)[
      arctan((2k+1)pi/u)-arctan((2k-1)pi/u)
    ].
```

Consequently,

```text
P(W=k) ~ exp(-r) K_0(r)/(2*pi^2*k^2)
```

as `|k|` tends to infinity.  Here `K_0` is the modified Bessel function of
the second kind and

```text
E[S]=exp(r) K_0(r).
```

Thus every absolute moment of order at least one diverges.  In particular,
the variance is infinite and every nonzero real exponential moment diverges.
This is incompatible with a Skellam law.

**Status:** Yor's representation is `standard_theorem`.  The displayed tail
constant is an `elementary_corollary` obtained from the Cauchy cell
asymptotic and `E[S]=exp(r)K_0(r)`.  No novelty claim is made.

## T47. Exact Nonlinear Sector Reweighting

Let `P_0` be any bridge path measure with integer winding `N`, and let `A` be
a measurable path energy.  Define a nonlinear Gibbs perturbation by

```text
dP_epsilon/dP_0
  = exp(-epsilon A)/E_0[exp(-epsilon A)].
```

Whenever the normalizer is finite and `p_0(k)>0`,

```text
p_epsilon(k)/p_0(k)
  = E_0[exp(-epsilon A) | N=k]
    / E_0[exp(-epsilon A)].
```

This identity is exact.  It says that the first nonlinear object to compute
is not another named integer distribution, but the sector-conditioned
partition function.

It also yields the exact characteristic function

```text
phi_epsilon(xi)
  = E_0[exp(i*xi*N-epsilon*A)]
    / E_0[exp(-epsilon*A)].
```

For the true Yor law, characteristic functions are the safe transform.
Real moment-generating functions do not exist away from zero.

**Status:** `proved_exact` by conditioning on `N`.

## T48. Uniform Envelopes for Bounded Nonlinear Energies

Assume `A` is bounded and write

```text
R=osc(A)=sup(A)-inf(A),  delta=|epsilon|R.
```

Then every winding sector and every event `E` obey

```text
exp(-delta) <= p_epsilon(k)/p_0(k) <= exp(delta),

exp(-delta) P_0(E)
  <= P_epsilon(E)
  <= exp(delta) P_0(E).
```

The path-space relative entropy and winding-law total variation satisfy

```text
D(P_epsilon || P_0) <= epsilon^2 R^2/8,

TV(Law_epsilon(N),Law_0(N))
  <= min(1,|epsilon|R/4).
```

The KL bound follows from

```text
psi(epsilon)=log E_0[exp(-epsilon A)],
psi''(epsilon)=Var_epsilon(A) <= R^2/4.
```

Data processing and Pinsker give the winding TV bound.

### Shape consequence

Bounded nonlinear reweighting cannot change the coarse tail class:

```text
p_0(k) asymptotic to c |k|^-alpha
```

implies two-sided constant-multiple bounds of the same power for
`p_epsilon(k)`.  In particular, a bounded path energy cannot turn Yor's
inverse-square winding tail into a Skellam exponential tail.  Every
nonnegative winding moment that diverges under `P_0` still diverges under
`P_epsilon`.

If one deliberately uses the Cotler Skellam angular-mode proxy, the same
inequality gives explicit upper and lower Skellam envelopes.  Those are
proxy bounds, not Brownian-loop winding bounds.

**Status:** `proved_exact` from bounded likelihood ratios, Hoeffding's lemma,
data processing, and Pinsker's inequality.

## T49. Uniform First-Order Log-PMF Formula

Let

```text
m_k=E_0[A | N=k],  m=E_0[A].
```

For bounded `A`,

```text
log(p_epsilon(k)/p_0(k))
  = -epsilon(m_k-m) + R_k(epsilon),

|R_k(epsilon)| <= epsilon^2 R^2/4.
```

Thus the sector score

```text
m_k-m
```

is the first-order shape descriptor.  A nonlinear potential favors winding
sector `k` exactly when its paths have lower conditional energy than the
unconditional bridge average.

If the reference bridge is invariant under orientation reversal and
`A` is also reversal-invariant, then `m_k=m_-k` and the perturbed winding law
remains symmetric.  Chirality requires an orientation-breaking term.

**Status:** `proved_exact` using two second-order log-Laplace bounds.

## T50. Quartic OU Bridge Girsanov Score

Use the two-dimensional OU reference

```text
dX_t = -lambda X_t dt + dB_t
```

and add the nonlinear drift

```text
-epsilon grad U(X_t) dt,
U(x)=kappa |x|^4/4.
```

For equal fixed endpoints, the endpoint term in Ito's formula cancels.
Girsanov gives the path log weight, up to its bridge normalizer,

```text
epsilon*kappa integral_0^T
  (2|X_t|^2-lambda|X_t|^4) dt

- epsilon^2*kappa^2/2 integral_0^T |X_t|^6 dt.
```

Therefore the first winding-sector correction is governed by

```text
g_k = kappa E_0[
        integral_0^T (2|X_t|^2-lambda|X_t|^4) dt
        | N=k
      ],

log(p_epsilon(k)/p_0(k))
  = epsilon(g_k-E_0[g_N]) + O(epsilon^2).
```

This is a concrete nonlinear perturbation problem.  It reduces the first
order law to sector-conditioned radial occupation statistics.

Because the quartic score is unbounded on the full plane, T48-T49 do not
apply automatically.  One must either:

1. prove the needed exponential integrability for small `epsilon`;
2. work in a compact annulus or with a truncated potential; or
3. derive Lyapunov/Feynman-Kac bounds for the unbounded energy.

**Status:** `proved_exact_under_Girsanov_integrability`.  The stochastic
calculus is standard; the sector-conditioned occupation law remains open.

## Research Questions

### C42. Radial-Confinement Tail Stability

For a smooth radial potential that is regular at the puncture and sufficiently
confining at infinity, does the fixed-endpoint winding law retain Yor's
inverse-square tail, with a potential-dependent prefactor?

The heuristic is that very large winding is generated by excursions close to
the puncture, where a regular radial potential is approximately constant.

**Falsifier:** a regular-at-zero confining potential changes the winding tail
exponent or creates finite variance.

**Status:** `open`; this needs a local heat-kernel or excursion proof.

### C43. Quartic Sector Score

Characterize the sequence

```text
g_k=E_0[
  integral_0^T (2|X_t|^2-lambda|X_t|^4) dt | N=k
].
```

Its large-`|k|` behavior determines the first perturbative change in the tail
prefactor.  Exact monotonicity is not assumed.

**Falsifier:** no stable large-winding asymptotic exists under the stated
bridge and integrability conditions.

**Status:** `open`.

## What Counts as Progress

The next symbolic targets are:

1. prove C42 on an annulus and then study the inner-radius limit;
2. express `g_k` as derivatives of a flux-twisted Feynman-Kac heat kernel;
3. derive upper and lower kernel bounds from comparison potentials;
4. test whether an orientation-breaking circulation term gives a controlled
   asymmetric winding tilt in a finite-core model.

Simulation may suggest the sign of `g_k`, but it will not establish the tail
class, analyticity radius, or uniform error bounds.

## Provenance and Literature Boundary

- Ravi Andrew Bajaj, "Trouble," *New Random Topology*, June 9, 2015:
  https://rabajaj.wordpress.com/2015/06/09/trouble/
- Marc Yor, "Loi de l'indice du lacet brownien, et distribution de
  Hartman-Watson," 1980:
  https://doi.org/10.1007/BF00531612
- Roger Mansuy and Marc Yor, *Aspects of Brownian Motion*, Theorem 5.4,
  Springer, 2008.
- J. H. Hannay, "Winding number correlation for a Brownian loop in a plane,"
  2019:
  https://arxiv.org/abs/1809.08122
- Christopher C. Gerry and Vijay A. Singh, "Feynman path-integral approach
  to the Aharonov-Bohm effect," 1979:
  https://doi.org/10.1103/PhysRevD.20.2550

T46 is classical plus an elementary tail calculation.  T47-T50 are standard
change-of-measure consequences specialized to this question.  They are useful
new repository results, not claimed as literature-new theorems.  C42-C43 are
research questions pending a dedicated novelty review.
