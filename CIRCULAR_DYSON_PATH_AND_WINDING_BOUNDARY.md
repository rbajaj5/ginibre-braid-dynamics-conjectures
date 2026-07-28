# Circular Dyson Path and Winding Boundary

## Why these three papers belong together

Three nearby results address different observables:

1. Buijsman gives an efficient beta-2 circular Dyson evolution when the
   endpoint is wanted and the intermediate dynamics are not.
2. Abuzaid, Olsiewski Healey, and Peltola prove a path-space
   large-deviation principle for circular Dyson-type diffusions and identify
   the Dyson-Dirichlet rate function.
3. Hannay computes a finite two-point winding correlation for a planar
   Brownian loop, despite the infinite marginal winding variance.

The distinction between endpoint, path, and winding observables is essential.

## T80. Endpoint ranks erase pure-braid history

The standard braid-group projection

```text
pi:B_n -> S_n
```

records the endpoint permutation of strands and has kernel the pure braid
group `P_n`. Therefore every rank-only endpoint statistic factors through
`S_n` and is constant on each coset of `P_n`.

For an explicit B3 witness, compare

```text
e = ()
Delta^2 = (sigma_1 sigma_2)^3.
```

Both induce the identity permutation, but their exponent sums are 0 and 6.
Their labelled-pair winding vectors are respectively `(0,0,0)` and
`(1,1,1)`. Thus endpoint ranks cannot distinguish even the identity path
from a central full twist.

This does not say that every endpoint matrix observable is rank-only.
It says that an algorithm that saves only final eigenphase ranks has
discarded pure-braid history. Buijsman's endpoint-efficient construction is
valuable as a null baseline, but it cannot replace path sampling for braid
questions.

**Status:** `proved_exact_from_standard_results`.

## T81. Raw Brownian-loop winding fails the T78 hypothesis

Hannay recalls the classical point-puncture winding law for a planar Brownian
loop and states that

```text
E[N_a^2] = infinity.
```

He then proves that for two distinct marked points `a != b`, the mixed
correlation

```text
E[N_a N_b]
```

is finite and gives it as a convergent one-parameter integral.

T78 assumes square-integrable exchangeable observables. It therefore does
not apply directly to the raw point-puncture variables `N_a`, even though
distinct-point correlations can be finite. Any T78-based Brownian-winding
application must first declare a bounded, truncated, mollified, finite-core,
or otherwise square-integrable observable.

**Status:** `proved_exact_from_published_result`.

## C59. Clearance-gated Dyson-Dirichlet braid-class LDP

Start from a specified weakly nonnormal or transverse lift of circular Dyson
dynamics into a collision-free annular configuration space. Require:

- a finite-time path-space LDP with a good rate function extending the
  Dyson-Dirichlet energy;
- fixed endpoint tubes;
- a positive path-clearance gate `delta`; and
- an explicit convention mapping transverse angular-order changes to Artin
  generators.

For every braid class `beta` represented within the gated endpoint set,
conjecture that

```text
lim kappa log P(Braid(Z^kappa)=beta and clearance>=delta)
  = -inf{I(gamma): gamma has class beta and clearance>=delta},
```

with the usual matching upper and lower bounds when the constrained event is
an `I`-continuity set.

**Status:** `open`.

Abuzaid, Olsiewski Healey, and Peltola prove the ordered circular path LDP,
not this braid-valued contraction. Their chamber excludes collisions and
preserves cyclic order. The proposed transverse lift, its singular-drift
control, and the topological continuity-set argument are all missing.

## Last-passage-percolation boundary

None of these papers establishes an LPP correspondence. LPP becomes relevant
only after defining a max-plus optimization over competing task chains or an
RSK-compatible line ensemble. Dyson-like rank repulsion alone is not an LPP
model, and no such identification is used here.

## Voronoi/Delaunay companion boundary

The kinetic Voronoi diagram is a natural local patching device, but its
Delaunay flip sequence is not a braid invariant. A stationary triangle and a
rigidly rotating triangle have identical Delaunay combinatorics and no flips,
while the latter traces the central B3 full twist. See
`KINETIC_VORONOI_BRAID_BOUNDARY.md` for T82 and the sparse local-winding
conjecture C60.

## References

- Wouter Buijsman, "Efficient circular Dyson Brownian motion algorithm,"
  *Physical Review Research* 6, 023264 (2024).
  https://arxiv.org/abs/2309.07457
- Osama Abuzaid, Vivian Olsiewski Healey, and Eveliina Peltola,
  "Large deviations of Dyson Brownian motion on the circle and multiradial
  SLE(0+)" (2025).
  https://arxiv.org/abs/2407.13762
- J. H. Hannay, "Winding number correlation for a Brownian loop in a plane,"
  *Journal of Physics A* 52, 065001 (2019).
  https://arxiv.org/abs/1809.08122
