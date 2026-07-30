# Positive-B3 Subclass Novelty Audit

## Bottom Line

The repository contains two exact special-case proofs of Dunfield--Tiozzo
Conjecture 7.10 and one exact obstruction to a tempting proof strategy. Their
mathematical correctness and their literature novelty are separate questions.

| Result | Mathematical status | Literature classification |
| --- | --- | --- |
| T58: `sigma_1^(2a+1) sigma_2^(2b+1)` | `proved_exact` | `apparently_unrecorded_specialization_pending_specialist_confirmation` |
| T59: `(sigma_1 sigma_2)^n`, `3` not dividing `n` | `proved_exact` | `standard_torus_formula_in_new_conjecture_coordinates` |
| Conway-bound obstruction for C47 | `proved_exact` | `apparently_unrecorded_proof_strategy_observation` |

These labels are deliberately asymmetric. T58 appears to be an unrecorded
explicit verification of the recent conjecture for a classical composite
family. T59 is best understood as a short reformulation of standard torus-knot
and Chebyshev formulas, not as a substantively new knot-theory theorem. The
obstruction is useful research bookkeeping, but it is not an independent
topological theorem.

No claim of publication-level novelty is made. "Apparently unrecorded" means
that the targeted search described below did not find the exact statement; it
does not prove that no equivalent statement exists in a book, thesis,
unindexed note, or differently normalized formula.

## Target Being Specialized

Dunfield and Tiozzo introduce the polynomial

```text
h(y) = Re(i^-m f(iy))
```

for a positive three-braid word of length `2m`, and Conjecture 7.10 says all
its parity-compatible coefficients are strictly positive. The paper describes
the conjecture as supported by substantial computational evidence, not as a
theorem. It does not state the two families proved here.

Primary source:

- Nathan M. Dunfield and Giulio Tiozzo,
  [Roots of Alexander polynomials of random positive 3-braids](https://doi.org/10.1016/j.aim.2025.110254),
  *Advances in Mathematics* 471 (2025), 110254;
  [arXiv:2402.06771](https://arxiv.org/abs/2402.06771).

## T58: Two-Block Family

### What is classical

The closure decomposition is old. A braid of the form
`sigma_1^p sigma_2^q` is a split braid in Morton's terminology, and its
closure is the connected sum of the corresponding two-strand closures. Thus,
for odd positive `p=2a+1` and `q=2b+1`, the closure is

```text
T(2,2a+1) # T(2,2b+1).
```

This sits inside the classical classification of composite closed
three-braids.

Relevant sources:

- H. R. Morton,
  [Closed braids which are not prime knots](https://doi.org/10.1017/S0305004100056267),
  *Math. Proc. Cambridge Philos. Soc.* 86 (1979), 421-426. The published
  extract explicitly states that the closure of a split braid is the
  connected sum of its lower-index closed-braid factors.
- K. Murasugi,
  [On Closed 3-Braids](https://bookstore.ams.org/memo-1-151/),
  *Memoirs of the AMS* 151 (1974). The monograph includes the Alexander
  polynomial, product-link, and braid-index classifications for closed
  three-braids.
- A. M. Gavrilik and A. M. Pavlyuk,
  [On Chebyshev polynomials and torus knots](https://arxiv.org/abs/0912.4674),
  for the standard Chebyshev description of the Alexander polynomials of
  `T(2,2a+1)`.

### What appears unrecorded

The exact formula in the notation of Conjecture 7.10,

```text
h_(a,b)(y)
  = V_a(y)V_(b+1)(y) + V_(a-1)(y)V_(b-2)(y)
```

for `b>=1`, together with `h_(a,0)=V_(a+1)`, was not found in the source
paper, its indexed citing papers, Morton's closed-three-braid papers,
Murasugi's table of contents and classification metadata, or targeted
formula searches.

The safest claim is therefore:

> T58 is an apparently unrecorded elementary specialization of
> Dunfield--Tiozzo Conjecture 7.10 to the classical two-block composite
> family, pending confirmation by a three-braid specialist.

It should not be described simply as a "new theorem." Its topological input,
Alexander-polynomial factorization, and Fibonacci/Chebyshev identities are
all standard.

## T59: Positive Torus Family

The closure of `(sigma_1 sigma_2)^n` is `T(3,n)`, and the standard torus-knot
Alexander formula gives

```text
det(B_t((sigma_1 sigma_2)^n)-I) = 1+t^n+t^(2n).
```

Chebyshev formulas for Alexander polynomials of `T(n,3)` were already
published explicitly. See:

- A. M. Gavrilik and A. M. Pavlyuk,
  [Alexander Polynomial Invariants of Torus Knots T(n,3) and Chebyshev Polynomials](https://doi.org/10.15407/ujpe56.7.680),
  *Ukrainian Journal of Physics* 56 (2011), 680-687;
  [arXiv:1107.5516](https://arxiv.org/abs/1107.5516).

The repository's Lucas-polynomial expression for `h_n` is a clean translation
of those standard identities through the transform introduced in 2025. The
targeted search did not find that exact translated sentence, but the
derivation is immediate enough that absence of the notation is not meaningful
mathematical novelty.

The safest claim is:

> T59 records a standard torus-knot calculation in the coordinates of
> Conjecture 7.10 and supplies a convenient exact base case.

## Conway-Bound Obstruction

For the connected sum of `q` positive trefoils, the calculation

```text
b_1 = -q(q-3)/2
```

shows that positivity of the Conway polynomial, even at the lower edge of the
general positive-braid coefficient bounds used by Dunfield--Tiozzo, cannot by
itself imply C47. Braid-index additivity excludes these nonpositive examples
from the three-braid hypothesis.

Because C47 itself is recent, the search found no prior statement of this
particular no-go calculation. Its ingredients are elementary and classical,
so it is best labeled an apparently unrecorded proof-strategy observation,
not a new knot-theory theorem.

## John Pardon Cross-Check

Pardon's publication list was screened separately because his work combines
quantitative geometry, knot invariants, and probability. Three strands were
plausibly relevant:

- [On the distortion of knots on embedded surfaces](https://arxiv.org/abs/1010.1972)
  proves geometric lower bounds
  `delta(T(p,q)) >= min(p,q)/160` and
  `delta(K(p,q)) >= p/160` for cables of a nontrivial knot. This is relevant
  to quantitative geometric complexity, but it does not concern Alexander
  coefficients, positive three-braids, or the Conjecture 7.10 transform.
- [The link concordance invariant from Lee homology](https://www.math.stonybrook.edu/~jpardon/manuscripts/07_leeconcordance.pdf)
  constructs a link concordance invariant from the Lee deformation of
  Khovanov homology. Its filtration and cobordism bounds are structurally
  different from the transformed Alexander-polynomial positivity studied
  here.
- Pardon's random-polygon central limit theorems study the area and vertex
  count of planar convex hulls generated by Poisson or uniform points:
  [Poisson model](https://www.math.stonybrook.edu/~jpardon/manuscripts/03_chull2d.pdf)
  and
  [uniform model](https://www.math.stonybrook.edu/~jpardon/manuscripts/04_chull2duniform.pdf).
  In this terminology, "random polygons" are convex hulls in `R^2`, not
  random polygonal knots or braid closures.

No theorem or formula in these papers was found to imply, state, or preempt
T58 or T59. Pardon's distortion method may motivate a separate geometric
question about the embedding cost of sampled braid closures, and his
probabilistic work offers techniques for uniform estimates, but neither
changes the novelty classifications in this audit.

## Citation-Graph Check

The source paper is recent and its citation graph is sparse. On 2026-07-27:

- OpenAlex work `W4409284455` reported `cited_by_count=0`.
- Crossref reported `is-referenced-by-count=0`.
- Semantic Scholar reported two citing records:
  [A central limit theorem for the signatures of 2-bridge knots](https://arxiv.org/abs/2604.21107)
  and
  [Bounding deformation spaces of Kleinian groups with two generators](https://arxiv.org/abs/2405.15970).

Inspection of those two papers found use of the signature central limit
theorem and a comparison of root plots, respectively. Neither discusses
Conjecture 7.10, the `h`-coefficient transform, the two-block family, or the
positive torus-family verification. Citation-index counts are database
metadata and can lag; they are evidence about the current search surface, not
evidence of novelty by themselves.

## Search Procedure

The audit used:

1. the published Dunfield--Tiozzo paper and its bibliography;
2. OpenAlex, Crossref, and Semantic Scholar citation metadata;
3. full-text inspection of the two Semantic Scholar citing papers;
4. exact-phrase and formula searches for Conjecture 7.10, the `h` transform,
   `sigma_1^p sigma_2^q`, the displayed `V_a V_(b+1)` formula, and Lucas or
   Chebyshev formulas for `T(3,n)`;
5. backward searches through Murasugi, Morton, Stoimenow, Lee--Vafaee, and
   torus-knot Chebyshev literature; and
6. a separate screen of John Pardon's publication list, followed by direct
   inspection of his knot-distortion, Lee-homology, and random-polygon papers.

No exact prior statement of T58 or of the proof-strategy obstruction was
found. The search did find enough classical prior art to rule out a strong
novelty claim for T59 and to narrow T58's possible novelty to the final
transformed formula.

### Search limitations

- MathSciNet and zbMATH subscription-level full-text/citation searches were
  not available.
- Murasugi's monograph metadata and contents were accessible, but the complete
  searchable text was not.
- Equivalent formulas may use Conway, continuant, Lucas, Chebyshev, or
  differently normalized Alexander coordinates and evade exact searches.
- Unpublished notes and work in progress cannot be excluded.

An author or specialist check remains necessary before external novelty
language is strengthened.

## Independent Mathematical Audit

The formulas were re-derived with a separate SymPy implementation using the
two reduced Burau generator matrices, symbolic determinants, and an
independently solved trace-coordinate polynomial. It did not call the
repository's polynomial routines.

Checks passed:

- T58: `81/81` pairs with `0<=a,b<=8`;
- T59: `20/20` knot cases with `1<=n<=30`;
- Conway obstruction: `20/20` values with `1<=q<=20`.

These checks are regression evidence, not the proof. The proofs remain the
symbolic derivations in the theorem notes.

## Wording For Review

The recommended sentence for Ben or another external reviewer is:

> We proved two exact special cases of a 2025 conjecture. The torus case is
> standard mathematics rewritten in the conjecture's coordinates. The
> two-block `h` formula appears not to be explicitly recorded in the targeted
> literature search, but it is an elementary corollary of classical
> connected-sum and torus-knot formulas, so novelty remains pending specialist
> confirmation.

The reviewer should check formula equivalence under alternate Alexander and
Conway normalizations, especially in Murasugi's and Morton's treatments of
closed three-braids.
