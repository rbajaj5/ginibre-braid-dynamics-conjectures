# Research Priority Update: Pardon, Lee, and Tropical Profiles

## Decision

The top three research targets do not change:

1. LQ1: Dunfield--Tiozzo positive-`B3` coefficient positivity;
2. LQ2: meander crossing-number upper bound; and
3. LQ3: Petaluma finite-type moment structure.

C50, the fixed-index `T(3,n)` distortion question, enters at rank
4. Existing LQ4-LQ12 shift down by one. Pardon's published fixed-index
`T(2,q)` and polygonal-approximation questions enter at ranks 14 and 15.

This is a material addition, not a drastic reprioritization. No top-three
target moved and no prior target was invalidated. T62 later added a restricted
standard-embedding theorem, but the arbitrary-embedding quantifier remains
open, so the ranking still does not change. No external ranking notification
was made.

## New Exact Results

T60 and T61 are resolved calibration results rather than open targets:

- **T60:** for both proved positive-`B3` families,
  `span Delta = Rasmussen s = word_length-2`.
- **T61:** canonical cable Alexander Newton intervals obey dilation plus
  Minkowski addition.

Both are exact deductions from standard results. They improve the research
interface but do not outrank open conjectures and do not carry a novelty
claim.

T62 is a new restricted result in the repository:

- every displayed torus-of-revolution embedding of `T(3,n)`, uniformly over
  its two radii, has distortion at least `pi n/4`;
- the proof uses total length, an arclength-antipodal pair, and a containing
  ball, with two shortest-arc witnesses retained as secondary bounds; and
- it does not prove the all-embeddings statement C50.

Pardon's expository slides already record linear order for standard
embeddings. The explicit radii-uniform constant is a repository derivation,
not an established literature-novelty claim.

T63 now repackages the length term as the period of the unit-comass angular
one-form `rho dtheta` and extends it to every standard `T(p,q)` curve:

```text
distortion(gamma_(p,q))
  >= pi |q| R/(2(R+r))
  >  pi |q|/4.
```

This changes the preferred method, not the ranking. The next lower-bound
question is whether an optimized axis action or a Pardon-style sweepout
observable can survive arbitrary ambient isotopy. That is an Arnold-style
integral-geometric and variational problem; complement decomposition is not
the current bottleneck.

A bounded topology-preserving CUDA study now draws from 1,296 candidates
through `q=49`. Learned ambient shears lower dense sampled distortion
relative to aspect-ratio-scanned standard controls at every tested `q`, but
the advantage peaks at `q=25` and narrows at larger `q`. Every adaptively
selected candidate distortion still increases, and `q=49` remains
resolution-sensitive. The study therefore changes neither C50's open status
nor its rank. Its useful output is a family of upper-construction candidates,
a resolution requirement for future searches, and direct evidence that
fixed-axis action is not rigid under ambient isotopy.

## Why C50 Enters At Rank 4

C50 asks whether

```text
delta(T(3,n)) -> infinity
```

through `gcd(3,n)=1`.

The target is not novel to the repository. Hill (2019) explicitly says
fixed-`p` divergence appears likely and proves a sublinear
`O(q/log q)` upper construction for every fixed `p`. C50 is the `p=3`
specialization.

It scores well on:

- direct connection to the repository's proved `B3` torus family;
- a clear mathematical observable;
- exact algebraic and Lee-complexity baselines from T60; and
- a proved standard-family lower bound from T62; and
- a possible polygonal optimization program beyond that family.

It is held below the top three because:

- the exact status of the broad fixed-`p` expectation still benefits from
  specialist confirmation;
- Pardon's bound is constant in this fixed-index regime;
- T62 does not survive arbitrary ambient isotopy by construction;
- convex optimization naturally supplies candidate embeddings and upper
  bounds, whereas divergence requires lower bounds; and
- KKT conditions certify local convex subproblems, not the global isotopy
  class or minimal distortion.

The next action is to identify a geometric bottleneck that cannot be removed
by leaving the standard torus. Small certified semialgebraic or interval
lower-bound experiments may test proposed bottlenecks. A large numerical
optimization sweep would not answer the conjecture.

## Why C48-C49 Rank Low

C48 and C49 are important published questions, but they are foundational and
currently lack a short symbolic route:

- Studer's `O(q/log q)` construction for `T(2,q)` is an upper bound and does
  not prove or disprove divergence.
- Polygonal optimization approximates `delta_PL`, while C49 asks whether
  `delta_PL=delta`; this is precisely the compactness/approximation gap that
  an optimizer cannot assume away.

T73 now removes the regular-discretization subproblem: inscribed polygons
recover distortion for regular embedded curves, with same-knot approximants
available in the `C^(1,1)` regime. C49 remains rank 15 because Pardon's
noncoercive low-regularity gap is untouched. This is useful clarification,
not a drastic ranking change, so no external ranking alert is warranted.

They remain valuable long-term controls for any Boyd-style implementation.

## Ranking Delta

| New rank | Target | Previous rank | Change |
| ---: | --- | ---: | --- |
| 1 | LQ1 | 1 | unchanged; status upgraded with T58-T59 |
| 2 | LQ2 | 2 | unchanged |
| 3 | LQ3 | 3 | unchanged |
| 4 | C50 | unranked | new native geometric target |
| 5-13 | LQ4-LQ12 | 4-12 | shifted by one |
| 14 | C48 | unranked | published hard question |
| 15 | C49 | unranked | published foundational question |

The machine-readable ranking is
`references/conjecture_source_index_v2.csv`.
