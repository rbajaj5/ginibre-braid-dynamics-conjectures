# Number Theory and Prime Knots

This note records a rigorous arithmetic layer for B3 words. Prime knots and
prime integers are different objects, but their terminology has a precise
factorization analogy:

- knots form a commutative monoid under connected sum, with the unknot as
  identity, and prime knots are its nontrivial irreducibles;
- positive integers form a commutative monoid under multiplication, with one
  as identity, and ordinary primes are its nontrivial irreducibles; and
- Gaussian primes are irreducibles in the larger ring `Z[i]`, modulo its four
  units.

Schubert's prime-decomposition theorem is the knot counterpart of unique
factorization at this structural level. It does not identify knots with
numbers. The Collatz map is different again: it is an iteration problem
organized by parity and the rules `n/2` and `3n+1`, not a theory of
irreducible factorization.

The additional arithmetic bridge used below is the reduced Burau
representation at `t=-1`.

## 1. From B3 to Integral Modular Matrices

Set

```text
A = [[1, 1], [0, 1]]
B = [[1, 0], [-1, 1]].
```

Direct multiplication gives

```text
ABA = BAB
det(A) = det(B) = 1
(AB)^3 = -I.
```

Hence `sigma_1 -> A` and `sigma_2 -> B` define a homomorphism

```text
rho_-1 : B3 -> SL(2,Z).
```

This is the reduced Burau representation specialized at `t=-1`. After
quotienting signs, it realizes the classical modular quotient
`B3 / Z(B3) = PSL(2,Z)`.

This matrix is not a complete braid invariant: the square of the full twist
lies in its kernel. It is nevertheless a strong, exact arithmetic observable.

## 2. Determinant as a Trace

For an `n`-braid `beta`, the reduced Burau-Alexander formula is

```text
Delta_cl(beta)(t)
  = det(rho_bar(beta)-I) / (1+t+...+t^(n-1))
```

up to the usual Alexander unit. At `n=3` and `t=-1`, the denominator is one.
Therefore, if the closure of `beta` is a knot `K`,

```text
det(K) = |Delta_K(-1)|
       = |det(I-rho_-1(beta))|.
```

For a two-by-two determinant-one matrix `M`,

```text
det(I-M) = 1-tr(M)+det(M) = 2-tr(M).
```

Thus

```text
det(K) = |2-tr(rho_-1(beta))|.
```

This identity turns every validated B3 knot closure into an exact integer
matrix statistic. It does not name the knot and does not prove primality.

## 3. Parity Is a Structural Check

The closure of a three-braid is one-component exactly when its induced
permutation is a three-cycle. Reducing `rho_-1` modulo two identifies its two
generators with the adjacent transpositions in

```text
SL(2,F_2) is isomorphic to S3.
```

The order-three elements have trace one modulo two. Hence a one-component
closure satisfies

```text
2-tr(rho_-1(beta)) = 1 mod 2.
```

The determinant shadow is therefore odd. This gives a cheap consistency test
between component counting and modular arithmetic.

## 4. Repeated Packets and Quadratic Arithmetic

Let `M=rho_-1(beta)` and `r=tr(M)`. Cayley-Hamilton gives

```text
M^2-rM+I=0.
```

Taking traces after multiplication by powers of `M` yields

```text
u_0=2, u_1=r, u_(n+1)=r*u_n-u_(n-1),
```

where `u_n=tr(M^n)`. For every exponent whose closure is a knot,

```text
det(cl(beta^n)) = |2-u_n|.
```

When `|r|>2`, the eigenvalues

```text
(r +/- sqrt(r^2-4))/2
```

are reciprocal quadratic units. This is a precise number-theoretic connection:
repeated braid packets generate Lucas/Chebyshev-type integer recurrences and
quadratic growth. It is not a new theorem.

## 5. Prime Knots Versus Prime Determinants

Alexander polynomials multiply under connected sum, so knot determinants do
too:

```text
det(K # J) = det(K) det(J).
```

The converse inference fails. Nontrivial knots with Alexander polynomial one
exist, including the Kinoshita-Terasaka knot. Its connected sum with a trefoil
is composite but has determinant three. Therefore:

```text
prime determinant does not imply prime knot.
```

Prime-knot labels in this repository must continue to come from reliable
topological identification or decomposition, never from determinant alone.

## 6. A Clean Arithmetic Family: Two-Bridge Knots

The double branched cover of the two-bridge knot `K(p,q)` is `L(p,q)`. Since
the knot determinant is the order of the first homology of its double branched
cover,

```text
det(K(p,q)) = |H_1(L(p,q);Z)| = p.
```

Here `p` is odd for a knot; even `p` gives a two-component two-bridge link.
Schubert also proved that every nontrivial two-bridge knot is prime.

This gives a disciplined future statistic:

1. independently identify a closure as two-bridge;
2. recover or verify its Schubert numerator `p`;
3. compare `p` with `|2-tr(rho_-1(beta))|`;
4. only then study the distribution of this arithmetic coordinate by driver.

The determinant alone cannot establish step 1.

## Twin primes do not follow from prime knots

The family `T(2,n)` makes the distinction exact. For every odd `n>=3`,
`T(2,n)` is a prime knot, including composite indices such as 9 and 15.
Meanwhile

```text
det(T(2,n)) = cr(T(2,n)) = n.
```

Twin primes can therefore be restated as determinant-gap-two pairs inside
this family, but the restatement imports the integer parameter unchanged.
It supplies no arithmetic filtering mechanism. Polymath8b's unconditional
bounded-gap theorem transfers to determinant gap at most 246, while gap two
remains precisely the original open problem. See
`TWIN_PRIME_TORUS_KNOT_BOUNDARY.md`.

## 7. Ginibre Research Use

For each reliable local B3 word, save:

```text
modular_matrix
modular_trace
determinant_shadow
trace_mod_2
trace_mod_3
trace_mod_5
projective_order_when_finite
closure_component_count
```

The first statistical question is whether the modular-trace law differs among
Ginibre, GOE/GUE-pocket, and direct-random sources after matching word length,
exponent sum, and component count. A second question, restricted to
independently validated prime knots, is whether odd determinant and modular
congruence distributions retain source dependence.

Neither question is answered by the exact algebra in this note.

## 8. Evidence Boundary

| Statement | Status |
| --- | --- |
| The displayed matrices satisfy the B3 relation | proved directly |
| The full twist maps to `-I` | proved directly |
| The Burau-Alexander formula | classical theorem |
| The B3 knot determinant equals `|2-tr(M)|` | classical formula plus exact algebra |
| The determinant shadow is odd for knot closures | proved directly |
| The trace-power recurrence | Cayley-Hamilton |
| Nontrivial two-bridge knots are prime | Schubert theorem |
| Ginibre sources have a distinctive modular-trace law | open conjecture |

No literature-new theorem is claimed here.
