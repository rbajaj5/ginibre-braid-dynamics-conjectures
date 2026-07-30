# Twin Primes Through the T(2,n) Torus-Knot Family

## The useful dictionary

For odd `n>=3`, the closure of the two-braid `sigma_1^n` is the torus knot
`T(2,n)`. Standard formulas give

```text
Delta_T(2,n)(t) = (t^n+1)/(t+1)
                 = t^(n-1)-t^(n-2)+...-t+1,
det(T(2,n)) = |Delta_T(2,n)(-1)| = n,
cr(T(2,n)) = n.
```

Every nontrivial torus knot is topologically prime. In particular,
`T(2,9)` and `T(2,15)` are prime knots even though 9 and 15 are composite
integers. The words "prime knot" and "prime number" therefore remain
different notions.

## T83. Exact twin-prime torus-knot equivalence

The twin-prime conjecture is equivalent to the statement:

> There are infinitely many pairs of torus knots
> `T(2,p), T(2,p+2)` whose determinants are both arithmetic primes.

The same statement can use crossing number in place of determinant because
both equal the parameter in this family.

**Proof.** If `p,p+2` are twin primes, the standard formulas give the stated
knot pair. Conversely, every pair in the stated family returns the
arithmetic twin pair by reading either determinant or crossing number.

**Status:** `proved_exact_from_standard_results`.

This is an exact reformulation, not a reduction to an easier problem.
Nothing about topological primality filters the allowed parameters.

## T84. Unconditional bounded determinant gaps

Let `p_j` be the increasing arithmetic primes. The Polymath8b theorem

```text
liminf_j (p_(j+1)-p_j) <= 246
```

implies that infinitely many pairs

```text
T(2,p_j), T(2,p_(j+1))
```

are topologically prime knots with prime determinant values separated by at
most 246.

**Status:** `proved_exact_from_published_result`.

This is a direct corollary of the published bounded-prime-gap theorem. Knot
theory does not improve the constant.

## C61. Twin prime-determinant torus pairs

Are there infinitely many pairs `T(2,p), T(2,p+2)` with both determinant
values prime?

**Status:** `equivalent_to_twin_prime_conjecture`.

The Hardy-Littlewood prime-pair conjecture predicts that the number with
`p<=X` is asymptotic to

```text
2 C_2 X/(log X)^2,
```

where `C_2` is the twin-prime constant. This prediction is inherited
verbatim from arithmetic.

## Research verdict

This family is a clean translation and a useful software fixture, but not a
promising proof mechanism. To produce genuinely new leverage, a knot
construction would need to impose a nontrivial constraint on the allowed
determinants rather than simply encoding `n` as `det(T(2,n))`.

Claims that an arbitrary bijection between prime knots and prime numbers
proves twin primes are invalid: a bijection does not preserve addition,
distance two, divisibility, or the analytic distribution of primes.

## References

- D. H. J. Polymath, "Variants of the Selberg sieve, and bounded intervals
  containing many primes," *Research in the Mathematical Sciences* 1
  (2014).
  https://arxiv.org/abs/1407.4897
- Standard torus-knot Alexander polynomial, crossing-number, and primeness
  formulas; see the references catalogued in `references/README.md`.
