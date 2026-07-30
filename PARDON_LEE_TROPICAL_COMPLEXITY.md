# Pardon-Lee-Tropical Complexity Profiles

## Purpose

This note places the proved positive-`B3` families on three distinct axes:

1. Alexander support and its one-dimensional Newton polytope;
2. Rasmussen--Lee concordance data; and
3. Pardon's geometric distortion lower bounds.

It also specifies where tropical geometry and Boyd-style convex optimization
can help without pretending that knot type or minimal distortion is a convex
problem.

The exact conclusions below combine standard results. They are useful
translations and research controls, not claims of new knot-theory theorems.

## T60. Positive-B3 Lee-Alexander Profile

Consider the two proved families

```text
A_(a,b) = closure(sigma_1^(2a+1) sigma_2^(2b+1)),
B_n     = closure((sigma_1 sigma_2)^n) = T(3,n),
```

where `a,b>=0`, `n>=2`, and `gcd(3,n)=1`. If `ell` denotes the displayed
positive braid-word length, then

```text
span Delta = s = ell-2.
```

More explicitly,

```text
A_(a,b):
  ell        = 2(a+b+1),
  span Delta = 2(a+b),
  s          = 2(a+b);

B_n:
  ell        = 2n,
  span Delta = 2(n-1),
  s          = 2(n-1).
```

Pardon's Lee-homology link invariant restricts, for a knot `K`, to two
one-dimensional groups in filtration levels

```text
s(K)-1 and s(K)+1.
```

Consequently these levels are also explicit for both families.

### Proof

The closure of the first word is

```text
T(2,2a+1) # T(2,2b+1).
```

Alexander polynomials multiply under connected sum, so their spans add:

```text
span Delta(A_(a,b)) = 2a+2b.
```

The Rasmussen invariant is additive under connected sum, and the positive
torus-knot formula gives

```text
s(T(p,q)) = (p-1)(q-1).
```

Thus `s(A_(a,b))=2a+2b`. The displayed word has length
`2(a+b+1)`.

For the second family, the standard torus-knot formulas give

```text
span Delta(T(3,n)) = (3-1)(n-1) = 2(n-1),
s(T(3,n))          = (3-1)(n-1) = 2(n-1),
```

and the displayed braid word has length `2n`. Pardon's description of the
Lee filtration for knots supplies the final support statement.

## What Pardon's Distortion Bound Sees

Pardon's torus-knot theorem gives

```text
delta(T(p,q)) >= min(p,q)/160.
```

For `B_n=T(3,n)`, its parameter-dependent contribution is therefore

```text
delta(B_n) >= min(3,n)/160.
```

It is constant at `3/160` for `n>=3`, while

```text
span Delta(B_n) = s(B_n) = 2(n-1)
```

diverges. Equivalently, the ratio of this particular Pardon lower bound to
the Alexander span is

```text
3 / (320(n-1)) -> 0.
```

This is a statement about the resolving power of the published lower bound,
not about the actual distortion. It does **not** prove that
`delta(T(3,n))` is bounded. Other universal lower bounds may also be
numerically stronger without acquiring `n` dependence.

The same warning is visible for `T(2,q)`. Pardon explicitly raised the
unbounded-growth question, while Studer later constructed embeddings with
distortion at most `7q/log(q)`. That upper bound disproves linear lower growth
but does not settle whether the minimum distortion tends to infinity.

## T61. Canonical Cable Newton Profile

Fix the following cabling convention. Let `K_(p,q)` be the canonical cable of
a nontrivial knot `K`, where `p>=1` is the longitudinal coefficient and
winding number, `q>=1`, and `gcd(p,q)=1`. Then, up to multiplication by a
Laurent unit,

```text
Delta_(K_(p,q))(t) = Delta_(T(p,q))(t) Delta_K(t^p).
```

For a nonzero one-variable Laurent polynomial, let `Newt` be the interval
spanned by its nonzero exponents. Then

```text
Newt(Delta_(K_(p,q)))
  = Newt(Delta_(T(p,q))) + p Newt(Delta_K),
```

where `+` is Minkowski addition. Consequently,

```text
span Delta_(K_(p,q))
  = (p-1)(q-1) + p span Delta_K.
```

Pardon's geometric theorem independently supplies

```text
delta(K_(p,q)) >= p/160.
```

Thus a canonical cable has an exact two-axis profile: Newton width records
the algebraic scaling, while `p/160` is a geometric lower bound. Neither
coordinate determines the other.

### Proof

The satellite Alexander formula is standard. Substitution `t -> t^p`
scales every exponent, and hence the Newton interval, by `p`. For nonzero
Laurent polynomials `f` and `g`, the extreme coefficients of `fg` are
products of nonzero extreme coefficients, so

```text
Newt(fg) = Newt(f) + Newt(g).
```

Finally,

```text
span Delta_(T(p,q)) = (p-1)(q-1).
```

Combining these identities proves the Newton and span formulas. Pardon's
cable theorem supplies the distortion bound.

## What Tropical Geometry Contributes

The Newton interval is the honest tropical object available without adding
extra structure. It supports three safe uses:

1. **Fast inequivalence screen.** Different Alexander Newton intervals imply
   different Alexander polynomials and therefore different knot types.
2. **Exact composition law.** Connected sums and canonical cables become
   Minkowski addition and integer dilation.
3. **Asymptotic bookkeeping.** Degree growth under repeated patterns can be
   studied with max-plus arithmetic once cancellation of extreme terms is
   excluded.

It cannot identify a knot. Equal Newton intervals do not imply equal
Alexander polynomials, and equal Alexander polynomials do not imply isotopic
knots. Tropicalizing an entire Burau computation can also lose cancellations
inside the polynomial; positivity of the transformed `h` polynomial does not
automatically remove those cancellations in every coordinate system.

## Boyd-Style Optimization Formulation

Let a polygonal knot representative have cyclic vertices

```text
x_0,...,x_(m-1) in R^3.
```

For a vertex pair `(i,j)`, fix locally which of the two polygonal arcs is
shorter and let `L_ij(x)` be its length. A discrete distortion objective is

```text
D_m(x) = max_(i,j) L_ij(x) / ||x_i-x_j||.
```

The epigraph inequality at a proposed level `tau` is

```text
L_ij(x) <= tau ||x_i-x_j||.
```

This is not globally convex. The chord lower bound, nonintersection
constraints, the choice of shorter arc, and the topological embedding class
are all nonconvex.

At a collision-free iterate `x^k`, define

```text
u_ij^k = (x_i^k-x_j^k) / ||x_i^k-x_j^k||.
```

The supporting-hyperplane inequality

```text
u_ij^k . (x_i-x_j) <= ||x_i-x_j||
```

gives the conservative local constraint

```text
L_ij(x) <= tau u_ij^k . (x_i-x_j).
```

For fixed `tau`, fixed arc choices, affine normalization, and affine
clearance/crossing guards, this is a second-order-cone feasibility problem.
One can therefore:

1. bisect on `tau`;
2. solve the conservative cone problem;
3. impose a trust region;
4. update chord directions and topology guards; and
5. accept only iterates whose diagram certificate remains unchanged.

KKT conditions characterize an optimum of each convex subproblem under the
usual constraint qualifications. They do not certify a global optimum of the
original knot-distortion problem. A converged sequential-convexification
iterate is, at best, a topology-cell local stationary candidate and an
explicit upper-bound construction.

Global lower certificates would require additional machinery such as
interval branch-and-bound or sum-of-squares relaxations over bounded
semialgebraic diagram cells. Even then, covering every isotopic embedding is
the difficult topological part.

## Open Questions

### C48. Pardon's Fixed-Index Torus-Distortion Question

Does

```text
delta(T(2,q)) -> infinity
```

through odd `q`? This is Pardon's published question, not a repository
conjecture. Studer's `O(q/log q)` construction does not resolve it.

### C49. Polygonal Approximation of Distortion

Is

```text
delta_PL(K) = delta(K)
```

for every tame knot `K`? Pardon records this as open. It is the mathematical
gate between increasingly fine polygonal optimization and the original
rectifiable-curve invariant.

### C50. Positive-B3 Fixed-Index Analogue

Does

```text
delta(T(3,n)) -> infinity
```

through `gcd(3,n)=1`? T62 now proves a `pi n/4` lower bound uniformly
over every aspect ratio in the standard two-radius torus-of-revolution
family. This is genuine restricted progress, but it does not control the
infimum over arbitrary embeddings. The targeted search did not find a
resolution of that global question. Hill (2019) explicitly describes
fixed-`p` divergence as likely and proves an `O(n/log n)` upper construction,
so C50 is a literature specialization rather than an original repository
conjecture. See `STANDARD_TORUS_B3_DISTORTION_BOUND.md`.

T63 rewrites the linear part of T62 as an axis-action estimate and extends
the restricted statement to every standard `T(p,q)` torus-of-revolution
curve. This suggests an integral-geometric route: seek an optimized action
or sweepout observable stable under arbitrary embeddings. It does not close
the all-embeddings quantifier. See
`ARNOLD_GEOMETRIC_READING_OF_PARDON.md`.

## Reproducible Checks

Run:

```bash
python scripts/check_pardon_tropical_profiles.py
python scripts/check_standard_torus_b3_distortion.py
python scripts/check_arnold_action_distortion.py
python -m unittest tests.test_pardon_tropical_profiles -v
python -m unittest tests.test_standard_torus_distortion -v
python -m unittest tests.test_arnold_action_distortion -v
```

The generated tables verify T60 over bounded parameter boxes and verify T61
by exact polynomial division, substitution, multiplication, and Newton
interval arithmetic. These finite checks are regression fixtures; the proofs
above are symbolic.

## Status

- T60: `proved_exact_from_standard_results`
- T61: `standard_theorem_repackaged_as_newton_profile`
- T62: `proved_exact_restricted_embedding_family`
- T63: `proved_exact_restricted_embedding_family`
- C48: `published_open_question`
- C49: `published_open_question`
- C50: `open_after_restricted_standard_embedding_progress`
- T62 linear order: known for standard embeddings; explicit uniform constant
  is a repository derivation
