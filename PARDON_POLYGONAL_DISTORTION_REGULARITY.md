# Polygonal Distortion Approximation in the Regular Regime

## Pardon's open boundary

For a tame knot type `K`, Pardon distinguishes

```text
delta(K)    = infimum over all rectifiable representatives,
delta_PL(K) = infimum over polygonal representatives.
```

He records as open whether these quantities agree for every tame knot. The
difficulty is not ordinary smooth approximation: distortion is noncoercive,
and a finite-distortion rectifiable curve can carry structure at arbitrarily
small scales.

## T73: regular polygonal convergence

Let `gamma : R/LZ -> R^3` be a unit-speed `C^1` embedded closed curve. Let
`eta_h` be its inscribed piecewise-linear interpolation over partitions whose
maximum parameter mesh is `h`. Then

```text
delta(eta_h) -> delta(gamma)
```

as `h -> 0`.

If `gamma` is `C^(1,1)`, one may choose the partitions sufficiently fine so
that the inscribed polygons are ambient isotopic to `gamma`. Thus every
`C^(1,1)` representative is a distortion limit of polygonal representatives
of the same knot type.

This is restricted progress around Pardon's question, not a solution of it.

## Proof

Let

```text
omega(h) = sup{|gamma'(s)-gamma'(t)| : |s-t| <= h}.
```

Uniform continuity of `gamma'` gives `omega(h) -> 0`. On each partition
interval, the derivative of `eta_h` is the average of `gamma'` on that
interval. Consequently,

```text
||eta_h-gamma||_infinity <= h omega(h),
1-omega(h) <= |eta_h'| <= 1
```

away from polygon vertices. If `d_T` is the shorter parameter distance on
`R/LZ` and `d_h` is intrinsic distance along `eta_h`, then uniformly in
`s,t`,

```text
(1-omega(h)) d_T(s,t) <= d_h(s,t) <= d_T(s,t).
```

Fix a small scale `rho>0`. For pairs with `d_T(s,t) >= rho`, compactness and
embeddedness give

```text
c_rho = min |gamma(s)-gamma(t)| > 0.
```

The numerator and denominator of the distortion quotient then converge
uniformly. An explicit elementary bound used by the fixtures is

```text
|d_h/c_h-d/c|
 <= a/(c_0-b) + D b/(c_0(c_0-b)),
```

when `d<=D`, `|d_h-d|<=a`, `c>=c_0`, and `|c_h-c|<=b<c_0`.

For pairs with `d_T(s,t)<rho`, all tangent averages lie in a uniformly small
ball around one unit tangent. Their chord is at least

```text
(1-omega_near) d_T(s,t),
```

so their quotient is at most `1/(1-omega_near)`. First choose `rho` so this
bound is close to one, then choose `h` small. Since every simple closed curve
has distortion at least `pi/2`, these near-diagonal pairs cannot create a
new limiting maximum. Combining the near- and far-pair estimates proves
convergence of the suprema.

For a `C^(1,1)` knot, finite total curvature and the standard isotopy theorem
for sufficiently close inscribed polygons provide the same-knot-type
statement.

## What remains open

The proof does not show that an arbitrary finite-distortion rectifiable
representative can be replaced by a regular representative without raising
distortion. Therefore it does not prove

```text
delta_PL(K) = delta(K).
```

It identifies the unresolved step more precisely: a counterexample or proof
must address the low-regularity minimizing regime, not merely the numerical
resolution of a smooth knot.

## Literature status

The argument is a standard compactness and uniform-convergence deduction,
combined with published isotopy results for finite-total-curvature knots.
No claim of literature novelty is made.
