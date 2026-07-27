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
  was found; the minimum observed coefficient was 1.
- **Proof-strategy obstruction:** general Conway positivity and its standard
  positive-braid coefficient bounds are insufficient. The exact family
  `(1+z^2)^q` yields a nonpositive transformed coefficient for `q>=3`.
- **Next mathematical step:** exploit B3-specific Garside/Burau structure and
  search for an invariant cone that is preserved after the
  `t + t^-1` transform.

### LQ2. Meander crossing-number upper bound

- **Provenance:** `published_open_question`.
- **Source:** Owad--Tsvietkova, Question 4.8.
- **Target:** find a sharp upper bound on minimal crossing number in terms of
  the parameters of a meander diagram.
- **First protocol:** enumerate Catalan pairings at small size, construct the
  corresponding diagrams, simplify with independent topology software, and
  search for an exact extremal recurrence. This is a finite combinatorics
  problem before it is a large simulation problem.

### LQ3. Petaluma finite-type moment structure

- **Provenance:** `published_open_conjecture`.
- **Source:** Even-Zohar, Section 5.4 and the Petaluma discussion.
- **Target:** normalized order-`m` finite-type invariants have scale `n^m` and
  admit limiting laws.
- **First protocol:** derive exact expectations of low-order arrow-diagram
  statistics under a uniform random petal permutation. Use symbolic
  permutation sums before Monte Carlo.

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

## Relation To Ginibre And Braid Dynamics

Only LQ1, LQ4, and LQ5 are immediately native to the existing B3/Burau
machinery. LQ6--LQ12 provide comparison models for claims such as
"nontrivial topology becomes typical" or "prime structure is Poisson-like."
They should not be silently transferred to Ginibre eigenvalue braids.

A useful derived target is to compare the positive-B3 Alexander-root measure
with root measures from endpoint-conditioned spectral braids after matching
word length and positivity. That is a repository-generated comparison, not a
published conjecture.

## Current Decision

Continue LQ1 symbolically. Implement LQ2 or LQ3 next because both admit exact
finite combinatorics. Use GPU work only for LQ7 or LQ8 after their geometric
models and classification policies are frozen.
