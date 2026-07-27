# C50 Standard-Torus Novelty Audit

## Verdict

Two different novelty questions must be separated.

| Item | Classification |
| --- | --- |
| Fixed-`p` torus-knot distortion should diverge | `explicit_literature_expectation` |
| C50, the `p=3` specialization | `not_novel_as_a_question` |
| Standard-embedding linear distortion order | `known` |
| T62's radii-uniform constant `pi/4` | `elementary_repository_derivation` |
| T62's auxiliary two-witness inequality | `apparently_unrecorded_in_targeted_search` |
| T63's axis-action formulation and standard `T(p,q)` extension | `repository_derivation_novelty_unreviewed` |
| T62 as a theorem about the knot invariant `delta(T(3,n))` | `false_scope_expansion_not_claimed` |

The explicit radii-uniform T62 formulas are new results in this repository.
Their literature novelty is not established, and the linear order of growth
for standard embeddings was already stated by Pardon.

## Sources Checked

### Pardon (2011)

Pardon proves

```text
delta(T(p,q)) >= min(p,q)/160
```

over all embeddings and discusses standard torus-of-revolution upper
constructions. This does not yield a growing lower bound when `p=3`.

Source: <https://arxiv.org/abs/1010.1972>.

### Studer (2017)

Studer constructs embeddings of `T(2,q)` with distortion
`O(q/log q)`. This is an upper bound and does not settle fixed-index
divergence.

Source: <https://arxiv.org/abs/1502.01919>.

### Hill (2019)

Hill states that divergence for fixed `p` appears likely and proves that for
each fixed `p` and sufficiently large coprime `q`,

```text
delta(T(p,q)) < 7q/log(q).
```

Therefore C50 is not an original repository conjecture. Hill's construction
uses logarithmic spirals rather than the two-radius torus-of-revolution
family in T62.

Source:
<https://math.mit.edu/research/highschool/primes/materials/2019/Hill.pdf>.

### Vasudevan (2025)

Vasudevan proves new distortion bounds for `T(p,p+1)#K`, reviews the
difficulty of lower bounds, and still records the `T(2,q)` fixed-index
divergence problem as open.

Source: <https://arxiv.org/abs/2510.01095>.

## Searches Performed

The targeted search included combinations of:

```text
"T(3,q)" distortion
"T_{3,n}" distortion
standard embedding torus knot distortion
torus of revolution distortion torus knot
fixed braid index knot distortion
```

The search located standard parameterizations, Pardon's general bounds and
standard-embedding order statement, Studer's construction, Hill's fixed-`p`
extension, and Vasudevan's later survey and theorem. It did not locate T62's
explicit `pi/4` constant uniform over all `R>r` or its auxiliary
two-witness formula.

This was not an exhaustive MathSciNet or zbMATH review. A specialist could
recognize T62 as implicit in an existing standard-embedding estimate.

## Mathematical Boundary

T62 proves

```text
distortion(gamma_(R,r,n)) >= Omega(sqrt(n))
```

is superseded by the stronger repository bound

```text
distortion(gamma_(R,r,n)) >= pi n/4
```

for every `R>r>0` in one explicit embedding family. C50 asks for

```text
inf over every embedding of T(3,n).
```

No interchange of these quantifiers is valid. T62 says that changing only
the torus aspect ratio cannot keep distortion bounded. It does not obstruct
Hill-style embeddings that leave this family.

## Recommendation

Keep C50 at rank 4 because T62 supplies an exact native foothold, but retain
the status

```text
open_after_restricted_standard_embedding_progress.
```

Before presenting T62 externally as novel, obtain a specialist literature
check focused on standard torus embeddings and geometric-knot distortion.
The same requirement applies to T63's axis-action packaging. It clarifies
the geometry and generalizes the displayed formula, but Pardon's text
already records the linear order of standard `T(p,q)` embeddings.
