# Brownian Winding and the Skellam Boundary

## Why This Note Matters

Jordan Cotler's *A Note on Brownian Windings* starts from the Brownian-braid
question: condition planar Brownian particles to return to their initial
configuration and ask for the induced distribution on `B_n`.  For `n=2`,
relative motion reduces the problem to winding around the origin and
`B_2` is isomorphic to `Z`.

This gives an exact abelian problem, but the Skellam identification in the
note requires a correction.  The normalized integer-order Bessel
coefficients form a Skellam law over angular Fourier modes.  They are not the
homotopy winding sectors of a Brownian loop.

## T36. The Integer-Bessel Skellam Law Is an Angular-Mode Law

The free planar heat kernel in polar coordinates has the Fourier expansion

```text
K(T;r0,theta0;r1,theta1)
  = C sum_(m in Z) I_|m|(a) exp(i m (theta1-theta0)),
    a=r0*r1/T.
```

At equal endpoint angle, normalizing its nonnegative coefficients gives

```text
p_mode(m)=exp(-a) I_|m|(a).
```

This is symmetric Skellam with equal Poisson parameters `a/2`.  But `m` is
the angular Fourier or angular-momentum index.  A winding sector is Fourier
dual to an Aharonov-Bohm flux parameter.  Schematically, if

```text
K_alpha
  = C sum_(m in Z) I_|m-alpha|(a)
      exp(i m (theta1-theta0)),
```

then the winding-sector kernel is obtained by inverse Fourier transform in
`alpha`, not by selecting the term `m=k`:

```text
Q_k = integral_0^1 exp(-2*pi*i*alpha*k) K_alpha d alpha
```

up to the chosen flux sign convention.

Yor's exact Brownian-lace law makes the distinction decisive.  For a loop
starting and ending at `z0 != 0`, with `r=|z0|^2/T`, the winding number has a
Cauchy-mixture representation and inverse-square point probabilities.  Its
variance is infinite.  A Skellam variable has exponential tails and all
moments finite, so the two laws cannot agree.

**Status:** `correction_from_standard_results`.  The polar heat-kernel
expansion, Aharonov-Bohm flux decomposition, and Yor law are classical.  The
repository previously repeated the mode/sector conflation and now corrects
it.

## T37. Circle-Confined Bridge Winding Is Discrete Gaussian

The phrase "Brownian winding" hides a model boundary.  Let the lifted angular
coordinate satisfy

```text
dTheta = v dt + sqrt(2D) dW
```

on `R`, and condition only on return to the starting point modulo `2*pi`.
Winding sector `m` is the endpoint event

```text
Theta_T-Theta_0 = 2*pi*m.
```

The lifted Gaussian heat kernel gives

```text
P(N=m | return mod 2*pi)
  = exp(-(2*pi*m-vT)^2/(4DT))
    / sum_k exp(-(2*pi*k-vT)^2/(4DT)).
```

For zero drift,

```text
log(P(N=m)/P(N=0)) = -pi^2*m^2/(D*T).
```

This is a normalized discrete Gaussian, not Cotler's Bessel/Skellam
angular-mode proxy and not Yor's point-puncture winding law.

**Status:** `standard_theorem`, with the complete method-of-images derivation
displayed above.

## T38. Nonlinear Periodic Wells Belong to a Twisted Heat-Kernel Problem

Let a lifted periodic diffusion have generator

```text
L = D partial_theta^2 + b(theta) partial_theta,
```

where `b(theta+ell)=b(theta)`.  Its heat kernel decomposes by deck sectors:

```text
K_0(T;theta,theta)
  = sum_m p_lift(T;theta,theta+m*ell).
```

Weighting sector `m` by `exp(s*m)` gives a twisted diagonal kernel `K_s`.
Therefore the return-bridge winding MGF is

```text
E[exp(sN) | return mod ell]
  = K_s(T;theta,theta) / K_0(T;theta,theta).
```

Writing `q=s/ell`, the winding character converts quasi-periodic boundary
conditions to periodic ones by the gauge conjugation

```text
L_s = exp(-q*theta) L exp(q*theta)
    = D partial_theta^2
      +(b+2Dq) partial_theta
      +(Dq^2+bq).
```

This is the precise infinitesimal-generator formulation for nonlinear moving
wells on a circle.  For a general `b`, the law is determined by the twisted
semigroup and is not automatically Skellam.

**Status:** `standard_theorem` for the covering-space/twisted-kernel identity;
the displayed conjugation is an exact calculation.

## T39. The Skellam Proxy Does Not Identify a Poisson-Slip Mechanism

A homogeneous difference of independent Poisson slip counts with symmetric
rate `lambda` has

```text
log E exp(sN_T) = 2*lambda*T*(cosh(s)-1).
```

Matching Cotler's angular-mode proxy at one horizon requires

```text
lambda(T) = r0*r1/(2*T^2).
```

For fixed nonzero endpoint radii this is not constant in `T`.  Hence no single
time-homogeneous constant-rate Poisson-slip process reproduces the entire
proxy family over all horizons.

**Status:** `proved_exact`.

This is an algebraic statement about the proxy.  It makes no assertion about
the true Brownian-loop winding mechanism.

## Consequences for the Nonlinear Moving-Well Branch

The three useful regimes are:

| Geometry/dynamics | Exact or proposed winding law | Status |
| --- | --- | --- |
| Cotler integer-Bessel angular-mode weights | symmetric Skellam | exact algebraic proxy |
| Planar Brownian loop around a point puncture | Yor Cauchy mixture; inverse-square tail | exact/classical |
| Free lifted Brownian bridge on a circle | discrete Gaussian | exact/classical |
| Deep periodic nonlinear well with rare clockwise/counterclockwise slips | asymptotic Skellam after metastable rescaling | C37, open |

This turns C37 into a real proof problem.  One must establish metastable
time-scale separation, asymptotic independence of signed slips, and control
of relative splay modes.  The matching rates should come from the nonlinear
generator or an Eyring-Kramers calculation, not be imported from the planar
puncture formula.

For `B_3`, pairwise scalar winding laws remain incomplete.  Equal pair
windings can hide packet order, as T11 already proves.  The nonabelian
extension belongs in a matrix-valued twisted heat kernel, finite quotient, or
KZ/Chen holonomy, not in three independent Skellam fits.

## Novelty Boundary

No literature-new theorem is claimed here.  T36 is a correction based on
classical heat-kernel and Brownian-winding results.  T37-T38 are classical
covering-space facts organized around the repository's model boundary.  T39
is an elementary exact observation about the proxy.  Their value is to
prevent two invalid transfers:

```text
integer Bessel order = angular Fourier mode
    does not imply
integer Bessel order = winding sector

Skellam angular-mode proxy
    does not imply
nonlinear circle-confined braid drivers have Poisson phase slips.
```

The research-level target remains the nonlinear or matrix-driven `B_3`
twisted generator and its noncommuting deck law.
