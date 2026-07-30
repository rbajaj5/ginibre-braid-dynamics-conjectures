# Literature-Backed Conjecture Queue V2

## Purpose

This queue separates three kinds of statements:

1. `published_open_conjecture`: stated explicitly by the cited authors;
2. `published_open_question`: asked explicitly, but not formulated as a
   theorem-shaped conjecture; and
3. `derived_research_target`: a repository proposal motivated by a published
   result, with no claim that the source authors stated it.

The distinction matters. A finite computation can test a published conjecture,
but it cannot establish that the conjecture is new, nor can it promote
no-counterexample evidence to a proof.

The machine-readable source index is
`references/conjecture_source_index_v2.csv`.

## Ranking Update After Source-Scope Audits

T60-T61 are exact calibration results, not open targets. They establish the
positive-`B3` Lee/Alexander profile and the canonical cable Newton/Minkowski
law. LQ1 remains rank 1, now with two infinite-family proofs in addition to
the bounded exhaustive evidence.

LQ1 remains rank 1. LQ3 moves to rank 2 because its symbolic permutation
moment target is well specified. Its protocol now starts at order four:
the published 2014 work already computes moments for `c2` and `v3`, so
repeating those calculations would be calibration rather than progress. See
`PETALUMA_FINITE_TYPE_SCOPE_AUDIT.md`. C50 is rank 3: T62 supplies a uniform linear
lower bound for the standard two-radius torus family, but C50 still lacks a
global lower-bound mechanism over arbitrary embeddings.

LQ2 moves to rank 4. The paragraph before Owad--Tsvietkova Question 4.8 asks
for meander-presentation crossing count in terms of minimal crossing number,
but the printed question asks for the reverse direction, where `c(L)<=m(L)`
is immediate. `MEANDER_CROSSING_DIRECTION_AUDIT.md` records the two readings.
No enumeration should start until the intended converse and its quantifiers
are frozen.

## Tier 1: Exact Or Symbolic Work Now

### LQ1. Positive-B3 coefficient positivity

- **Provenance:** `published_open_conjecture`.
- **Source:** Dunfield--Tiozzo, Conjecture 7.10.
- **Statement:** for a positive 3-braid word of even length whose closure is a
  knot, every coefficient in the transformed polynomial
  `h(y) = Re(i^-m f(iy))` is positive.
- **Why it fits:** the reduced Burau representation gives exact integer
  polynomial arithmetic; no diagram recognition or random simulation is
  needed.
- **Current evidence:** exhaustive enumeration through word length 20 tested
  932,060 one-component words and 5,343,830 coefficients. No counterexample
  was found; the minimum observed coefficient was 1. T58 proves the
  conjecture for every positive two-block word
  `sigma_1^(2a+1)sigma_2^(2b+1)`. T59 proves it for every knot in the
  `(sigma_1 sigma_2)^n` torus family. T101 observes that T58 covers every
  positive knot word with at most three linear syllables. C68 sharpens the
  first genuinely new four-odd-syllable case to a coefficientwise product
  domination statement and has no exact counterexample on
  `0<=a,b,c,d<=10`.
- **Proof-strategy obstruction:** general Conway positivity and its standard
  positive-braid coefficient bounds are insufficient. The exact family
  `(1+z^2)^q` yields a nonpositive transformed coefficient for `q>=3`.
- **Next mathematical step:** prove or refute C68's explicit four-block gap
  inequality; use its transfer recurrence to identify a B3-specific invariant
  cone rather than searching for an unspecified one.

### LQ3. Petaluma finite-type moment structure

- **Provenance:** `published_open_conjecture`.
- **Source:** Even-Zohar, Section 5.4 and the Petaluma discussion.
- **Target:** normalized order-`m` finite-type invariants have scale `n^m` and
  admit limiting laws.
- **Known boundary:** exact expectation and higher-moment formulas for `c2`
  and `v3` already appear in Even-Zohar--Hass--Linial--Nowik (2014).
- **First protocol:** freeze a primitive order-four basis and its Gauss-diagram
  normalization, then derive leading permutation moments symbolically before
  any Monte Carlo. See `PETALUMA_FINITE_TYPE_SCOPE_AUDIT.md`.

### C50. Fixed-index `T(3,n)` distortion growth

- **Provenance:** `explicit_literature_expectation_specialized_to_p=3`.
- **Source:** Hill (2019) says fixed-`p` divergence appears likely and proves
  the complementary `O(q/log q)` upper construction.
- **Lower-bound boundary:** Pardon's torus-distortion theorem gives
  `min(3,n)/160`, which does not grow in this family.
- **Target:** determine whether `delta(T(3,n))` tends to infinity through
  `gcd(3,n)=1`.
- **Exact baseline:** T60 gives
  `span Delta = Rasmussen s = 2(n-1)`.
- **Restricted progress:** T62 proves that every displayed
  torus-of-revolution embedding, for every aspect ratio, has distortion at
  least `pi n/4`.
- **Remaining protocol:** seek a lower-bound mechanism stable under arbitrary
  ambient isotopy. Sequential convexification may construct upper bounds but
  cannot establish divergence.

### LQ2. Meander crossing-number direction gate

- **Provenance:** `published_open_question_with_direction_ambiguity`.
- **Source:** Owad--Tsvietkova, Question 4.8 and its preceding paragraph.
- **Literal statement:** the printed direction has the immediate bound
  `c(L)<=m(L)`.
- **Contextual target:** define a minimal meander-presentation complexity
  `mu_r(L)` and bound it above in terms of ordinary minimal crossing number
  and declared link parameters.
- **First protocol:** freeze the direction, quantifiers, and role of `r`.
  Only then enumerate Catalan pairings and independently simplify diagrams.

## Tier 2: Controlled Computational Tests

### LQ4. Limiting Alexander-root measure for random positive B3

- **Provenance:** `published_open_conjecture`.
- **Source:** Dunfield--Tiozzo, Conjecture 1.6.
- **Target:** the empirical Alexander-root measure converges to the
  bifurcation measure, with unit-circle mass `(5-sqrt(5))/4`.
- **Protocol:** sample positive words by length, compute exact Alexander
  polynomials first, then use controlled high-precision root finding. Report
  unit-circle tolerance sensitivity separately from weak convergence.

### LQ5. Zero-measure Lyapunov exceptional set

- **Provenance:** `published_open_conjecture`.
- **Source:** Dunfield--Tiozzo, Conjecture 8.24.
- **Target:** the zero set of the relevant Burau Lyapunov exponent in the unit
  disk has planar Lebesgue measure zero.
- **Protocol:** symbolic subharmonicity and transfer-matrix arguments take
  priority. A numerical grid is useful only to locate possible exceptional
  arcs and cannot prove measure zero.

### LQ6. Prime, hyperbolic, and nonalternating nonlocal random knots

- **Provenance:** `published_open_conjecture`.
- **Source:** Even-Zohar, Section 5.4.
- **Target:** Random Jump, Petaluma, and Grid models are asymptotically prime,
  hyperbolic, and nonalternating with high probability.
- **Protocol:** maintain each model separately; use rigorous component and
  hyperbolicity backends on bounded samples, with failure and timeout rates
  included in denominators.

### LQ7. Knot-entropy and Poisson prime-summand law

- **Provenance:** `published_open_conjecture` with recent large-scale
  supporting evidence.
- **Source:** Cantarella et al. (2026).
- **Target:** localized prime summands have asymptotically Poisson counts and
  obey universal amplitude-ratio relations.
- **Protocol:** reproduce only at smaller sizes with a declared random polygon
  model and invariant-classification ceiling. This is a natural GPU geometry
  target, while final knot classification remains CPU topology work.

### LQ8. Three-colour percolation Alexander scaling

- **Provenance:** `published_open_conjecture`.
- **Source:** de Crouy-Chanel--Simon, Conjectures 1 and 2.
- **Target:** the normalized interface length and normalized logarithms of
  Alexander evaluations converge to the proposed laws.
- **Protocol:** generate the three-dimensional percolation geometry in
  parallel, retain explicit polygonal curves, and evaluate invariants only on
  successfully closed, non-self-intersecting components. This is a direct 3D
  target for GPU generation, not a reason to bypass topology validation.

### LQ9. Meander hyperbolicity and obstruction fragments

- **Provenance:** `published_open_question`.
- **Source:** Owad--Tsvietkova, Questions 5.7--5.9.
- **Target:** estimate and eventually characterize hyperbolicity probability,
  nonhyperbolicity-forcing fragments, and expected volume.
- **Protocol:** exact Catalan sampling plus fragment counts first; SnapPy or
  Regina is a secondary classifier with explicit unresolved rows.

## Tier 3: Broader Statistical Laws

### LQ10. Universal knot-probability scaling in random polygons

- **Provenance:** `empirical_published_ansatz`.
- **Source:** Xiong--Taylor--Dennis--Whittington.
- **Target:** knot probabilities share a knot-independent exponential scale,
  while the power-law exponent depends on prime-factor count.
- **Protocol:** compare model-specific fits and out-of-sample prediction;
  never treat a good fit as a universality proof.

### LQ11. Zipf-like rank-frequency law for random diagrams

- **Provenance:** `published_empirical_observation`.
- **Source:** Cantarella--Chapman--Mastin.
- **Target:** determine whether rank-frequency behavior persists beyond the
  enumerated crossing range and whether tree-like unknot mass explains the
  observed exponent.
- **Protocol:** exact diagram counts where possible, followed by
  pre-registered fits that compare power-law and non-power-law alternatives.

### LQ12. Slipknots in random space curves

- **Provenance:** `published_open_conjecture_in_another_model`.
- **Source:** Chapman proves the random-diagram analogue and identifies the
  space-curve version as open.
- **Target:** almost-sure or high-probability slipknotting in a specified
  random polygon/space-curve model.
- **Protocol:** first fix the subarc-closure convention and random-curve model.
  Without those, the statement is not falsifiable.

## Tier 4: Foundational Distortion Questions

### C48. Fixed-index `T(2,q)` distortion growth

- **Provenance:** `published_open_question`.
- **Source:** Pardon (2011).
- **Target:** determine whether `delta(T(2,q))` tends to infinity through odd
  `q`.
- **Boundary:** Studer's `O(q/log q)` embedding rules out linear lower growth
  but does not settle divergence.

### C49. Polygonal approximation of distortion

- **Provenance:** `published_open_question`.
- **Source:** Pardon (2011).
- **Target:** determine whether `delta_PL(K)=delta(K)` for every tame knot.
- **Restricted progress:** T73 proves that inscribed polygonal distortion
  converges for regular embedded loops and supplies same-type approximants in
  the `C^(1,1)` regime.
- **Boundary:** polygonal KKT or SOCP calculations concern `delta_PL` and
  cannot assume this equality. The remaining issue is the low-regularity
  rectifiable infimum, not convergence of ordinary smooth discretizations.

## Relation To Ginibre And Braid Dynamics

Only LQ1, LQ4, and LQ5 are immediately native to the existing B3/Burau
machinery. LQ6--LQ12 provide comparison models for claims such as
"nontrivial topology becomes typical" or "prime structure is Poisson-like."
They should not be silently transferred to Ginibre eigenvalue braids.

A useful derived target is to compare the positive-B3 Alexander-root measure
with root measures from endpoint-conditioned spectral braids after matching
word length and positivity. That is a repository-generated comparison, not a
published conjecture.

C52 adds a second repository-generated target: a clearance-gated ordered
Dehn-twist cocycle in fixed `SL(2,Z/mZ)` quotients. It is native to the
configuration-space/Ginibre program, but it is not inserted into the ranked
literature queue because no source located in this branch states that
conjecture. T65 supplies the exact observable, not the proposed stochastic
limit.

## Unranked Exact Infrastructure

T85-T89 are implementation theorems rather than published knot conjectures.
They give linear-size ZDDs for fixed finite-shadow languages, exact uniform
unranking, a FIFO/LIFO retention calculation, held-out variable-order
selection, and a soft-Bellman partition identity. They support LQ1-LQ3 but
do not change the literature ranking.

T90 is a standard HJB/Burgers shock fixture. C64 and C65 mark two later
boundaries: a continuous braid-sensitive HJB limit and non-isospectral
KdV-type branch-point modulation. Neither is promoted into the ranked queue
until a concrete operator/process and observable are specified.

## Current Decision

Continue LQ1 symbolically. Implement LQ2 or LQ3 next because both admit exact
finite combinatorics. C50's first literature gate and restricted standard
family proof are complete; do not launch a broad optimization sweep until a
lower-bound mechanism stable under arbitrary isotopy is defined. Use GPU work
only for LQ7 or LQ8 after their geometric models and classification policies
are frozen.
