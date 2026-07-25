# Braid Control Energy and Large Deviations

## Purpose

This note asks how much quadratic first-order control energy the explicit
semicircle braid compiler uses, and why the same action functional controls
small-noise Brownian-bridge escape from a sufficient braid-preservation tube.

The results are exact for the declared compiler and tube. They are not global
optimal-control theorems for drones, and tube exit is not the same event as
changing braid class.

## Model

For labelled planar agents with first-order dynamics,

```text
dot z_i(t) = u_i(t),
```

use the quadratic energy

```text
E(u) = sum_i integral_0^T |u_i(t)|^2 dt.
```

The canonical compiler realizes each Artin generator by moving the active pair
through opposite constant-speed semicircles while holding all other points
fixed.

## T25. Canonical Compiler Energy and Optimal Timing

Suppose primitive `j` exchanges a pair initially separated by distance `d_j`
in time `tau_j`. Each point traverses a semicircle of radius `d_j/2`, so its
constant speed is

```text
pi d_j / (2 tau_j).
```

The two active points therefore contribute

```text
E_j = 2 tau_j (pi d_j / (2 tau_j))^2
    = pi^2 d_j^2 / (2 tau_j).
```

For `L` sequential primitives,

```text
E = (pi^2/2) sum_(j=1)^L d_j^2/tau_j.
```

Under the fixed-horizon constraint `sum_j tau_j=T`, Cauchy-Schwarz gives

```text
(sum_j d_j)^2
    <= (sum_j d_j^2/tau_j)(sum_j tau_j)
    = T sum_j d_j^2/tau_j.
```

Hence

```text
E >= pi^2 (sum_j d_j)^2/(2T),
```

with equality exactly when

```text
tau_j = T d_j/(sum_k d_k).
```

For the equal-spacing compiler, every `d_j=1`, and a length-`L` word has

```text
E_canonical = pi^2 L^2/(2T).
```

This baseline is blind to sign, generator index, packet order, and braid
relations except through the chosen word length.

## T26. Shortest Quotient Words Minimize Canonical Compiler Energy

Fix a modular Burau target, equal generator spacing, and total duration `T`.
T21 returns a shortest signed word reaching that target. T25 shows that
canonical energy is the strictly increasing function

```text
L -> pi^2 L^2/(2T).
```

Therefore every shortest Cayley-graph word minimizes energy among all words
fed through this canonical compiler and reaching the same quotient state.

The qualification is load-bearing: another geometric compiler, nontrivial
plant, obstacle set, or robustness constraint can change the ranking.

## T27. Minimum Pinned-Bridge Tube-Exit Action

Let `h:[0,T]->R^d` be absolutely continuous with `h(0)=h(T)=0`, and define

```text
I(h) = (1/2) integral_0^T |dot h(t)|^2 dt.
```

If `|h(tau)|>=r`, Cauchy-Schwarz on the two time intervals gives

```text
integral_0^tau |dot h|^2 dt >= r^2/tau,
integral_tau^T |dot h|^2 dt >= r^2/(T-tau).
```

Thus

```text
I(h) >= (r^2/2)(1/tau + 1/(T-tau)) >= 2r^2/T.
```

Equality is attained by a piecewise-linear path that moves from zero to a
point of norm `r` at time `T/2` and returns linearly to zero. Consequently,

```text
inf {I(h): sup_t |h(t)|>=r} = 2r^2/T.
```

For any finite number of independent planar agents, the infimum is unchanged:
one agent can realize the minimizing escape while the others remain zero.

The sufficient tube in T22 has per-agent radius `r=Delta/2`. Its exit action is

```text
I_exit = Delta^2/(2T).
```

## T28. Small-Noise Tube-Exit Exponent

Schilder's theorem gives a sample-path large-deviation principle for scaled
Brownian motion. Applying the contraction principle to

```text
W(t) -> W(t) - (t/T)W(T)
```

gives the pinned Brownian-bridge rate function `I` used in T27. The matching
open- and closed-set variational bounds for the sup-norm exit event yield

```text
lim_(sigma->0) sigma^2 log
    P(max_i sup_t |sigma B_i^bridge(t)| >= r)
  = -2r^2/T.
```

For the T22 half-clearance tube,

```text
lim_(sigma->0) sigma^2 log P(exit safe tube)
  = -Delta^2/(2T).
```

This improves the exponential constant visible in the elementary coordinate
union bound of T24, but it is asymptotic rather than a finite-noise bound.

## What This Resolves About C32

The equal-spacing canonical compiler is an exact negative baseline for
order-sensitive energy:

```text
same word length + same horizon -> same canonical energy.
```

Therefore any observed packet-order effect must be attributed to additional
structure such as:

- unequal exchange distances;
- obstacles or workspace boundaries;
- acceleration, curvature, or actuator constraints;
- robustness margins and runtime interventions; or
- nonnormal spectral sensitivity in the matrix-control model.

C32 remains open only for those enriched physical or geometric models.

## What This Resolves About C33

T27-T28 settle the large-deviation problem for leaving the sufficient
half-clearance tube. C33 asks a sharper topological question: the least action
needed to leave the entire connected component of path space representing the
target braid.

A path can leave the half-clearance tube and still realize the target braid,
so

```text
tube-exit action <= actual braid-change action.
```

Identifying the latter requires the geometry of the collision boundary and is
still open.

## Control/Probability Duality

The deterministic minimum-energy problem and the stochastic rare-event problem
use the same quadratic functional:

```text
minimum L2 control energy
    <-> Cameron-Martin / Schilder action.
```

That is the mathematically useful bridge between swarm control and Brownian
braid statistics. It does not require a quantum interpretation.

## Scope and Novelty

The semicircle energy calculation and Cauchy-Schwarz timing argument are
elementary. Schilder's theorem and the Brownian-bridge contraction are
standard. The contribution here is their explicit organization around the
braid compiler and the separation among:

1. canonical compiler cost;
2. loss of a sufficient assurance certificate; and
3. actual change of braid class.

No literature-new theorem, physical-drone optimum, Ginibre asymptotic, or
topological quantum computation result is claimed.
