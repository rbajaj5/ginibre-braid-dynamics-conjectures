# Number Theory and Prime Knots

This note records a rigorous arithmetic layer for B3 words. It does not claim
that prime knots are analogous to prime integers. Those are different notions:

- a prime knot is nontrivial and indecomposable under connected sum;
- a prime integer has no nontrivial factorization in the integers.

The useful bridge is the reduced Burau representation at `t=-1`.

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

### What the determinant forgets

The [two braids in the introduction](README.md#same-crossings-different-knots)
have the same signed letter counts, writhe zero, seven changes of generator,
and endpoint labels `(1,2,0)`. Their signed crossing totals for the original
label pairs `01,02,12` are both `(-1,-3,4)`. The braids permute the labels,
so these totals cannot be interpreted as integral pure-braid windings.

Keep the indeterminate in the reduced Burau generators

~~~text
B1 = [[-t, 1], [0,  1]]
B2 = [[ 1, 0], [t, -t]].
~~~

For their signed product `B` and writhe `w`, the numerator of the
[Burau–Alexander formula](https://arxiv.org/abs/math/9803138) is
`1 - tr(B) + (-t)^w`. The [implementation](src/alexander.py) removes the
lowest monomial, divides exactly by `1+t+t^2`, centers the exponents at
zero, and fixes the sign by requiring `Delta(1)=1`. It rejects closures
with more than one component.

~~~python
from src.alexander import three_braid_alexander

a = (1, -2, -2, -2, 1, -2, -1, 2, 2, 2, -1, 2)
b = (-1, 2, 1, -2, -1, 2, 2, 2, 1, -2, -2, -2)
print(three_braid_alexander(a))  # powers -4 through 4
print(three_braid_alexander(b))  # powers -3 through 3
~~~

Both polynomials evaluate to 25 at `t=-1`. A has span eight and B has
span six. Multiplication by a unit `+/- t^k` preserves span, so the closures
are distinct knots. Equal Alexander polynomials alone would leave the
question undecided.

The [reproducible audit](scripts/check_alexander_closures.py) also enumerates
all 87,381 signed three-braid words of length zero through eight. Of these,
46,376 have one-component closures. For all 46,376, the absolute value at
`t=-1` agrees with the existing integer trace calculation. There are 16
determinants and 22 normalized polynomials. These count invariant values
across raw words, which may represent the same knot many times. The two
12-letter examples are checked separately from this enumeration.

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
