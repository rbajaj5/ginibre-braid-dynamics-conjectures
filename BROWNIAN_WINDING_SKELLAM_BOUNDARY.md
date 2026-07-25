# Brownian Winding and the Skellam Boundary

## Why This Note Matters

Jordan Cotler's *A Note on Brownian Windings* starts from the Brownian-braid
question: condition planar Brownian particles to return to their initial
configuration and ask for the induced distribution on `B_n`.  For `n=2`,
relative motion reduces the problem to winding around the origin and
`B_2` is isomorphic to `Z`.

This gives an exact abelian baseline.  It does not by itself determine a
nonabelian `B_3` law, and it does not imply that every nonlinear phase model
has Skellam winding.

## T36. Planar Puncture Winding Is Symmetric Skellam

Let a planar Brownian bridge have initial and final radii `r0,r1>0`, equal
endpoint angle modulo `2*pi`, and duration `T`.  The fixed-winding heat-kernel
sector is

```text
Q_k = (1/(2*pi*T))
      exp(-(r0^2+r1^2)/(2T))
      I_|k|(r0*r1/T).
```

After division by the unrestricted return kernel,

```text
P(N=k) = exp(-a) I_|k|(a),  a=r0*r1/T.
```

The symmetric Skellam law with Poisson parameters `mu1=mu2=mu` has

```text
P(X-Y=k)=exp(-2mu) I_|k|(2mu).
```

Thus `mu=r0*r1/(2T)`, and

```text
E exp(sN) = exp(a(cosh(s)-1)).
```

**Status:** `standard_theorem`.  The winding-sector heat kernel predates this
repository; Cotler's note makes the Skellam identification explicit.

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

This is a normalized discrete Gaussian, not the Bessel/Skellam law of planar
motion around a puncture.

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

## T39. A Skellam Marginal Does Not Identify a Poisson-Slip Mechanism

A homogeneous difference of independent Poisson slip counts with symmetric
rate `lambda` has

```text
log E exp(sN_T) = 2*lambda*T*(cosh(s)-1).
```

Matching Cotler's fixed-endpoint law at one horizon requires

```text
lambda(T) = r0*r1/(2*T^2).
```

For fixed nonzero endpoint radii this is not constant in `T`.  Hence no single
time-homogeneous constant-rate Poisson-slip process reproduces the entire
Cotler family over all horizons.

**Status:** `proved_exact`.

This does not deny the Skellam identity at a fixed horizon.  It blocks a
stronger mechanistic inference from one-time distributional form.

## Consequences for the Nonlinear Moving-Well Branch

The three useful regimes are:

| Geometry/dynamics | Exact or proposed winding law | Status |
| --- | --- | --- |
| Planar Brownian bridge around a puncture | symmetric Skellam | exact/classical |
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

No literature-new theorem is claimed here.  T36-T38 are classical
heat-kernel and covering-space facts organized around the repository's model
boundary.  T39 is an elementary exact observation.  Their value is to prevent
an invalid transfer:

```text
planar Brownian bridge has a Skellam winding marginal
    does not imply
nonlinear circle-confined braid drivers have Poisson phase slips.
```

The research-level target remains the nonlinear or matrix-driven `B_3`
twisted generator and its noncommuting deck law.
