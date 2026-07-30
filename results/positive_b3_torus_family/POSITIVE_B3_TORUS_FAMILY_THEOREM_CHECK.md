# Positive B3 Torus-Family Theorem Check

## Theorem

For every positive integer `n` not divisible by three, the closure
of `(sigma_1 sigma_2)^n` is the torus knot `T(3,n)` and satisfies
Dunfield--Tiozzo Conjecture 7.10.

The determinant and transformed polynomial are

```text
det(B_t((sigma_1 sigma_2)^n)-I) = 1+t^n+t^(2n),
h_n(y) = L_n(y) + 1_(n even)(-1)^(n/2),
```

where `L_n` is the positive Lucas polynomial. Its nonconstant
coefficients are positive, and its constant coefficient is `1` or
`3` when present.

The proof is in `POSITIVE_B3_TORUS_FAMILY_THEOREM.md`. This table
checks the formula against direct exact Burau arithmetic.

## Regression Scope

- Powers considered: `1 <= n <= 60`, `3` not dividing `n`
- Knot-family rows checked: `40`
- Maximum word length checked: `118`
- Determinant identity passed: `true`
- Lucas formula passed: `true`
- Every checked coefficient positive: `true`
- Minimum checked coefficient: `1`
- Theorem status: `proved_exact`
- Novelty status: `standard_torus_formula_in_new_conjecture_coordinates`
- Novelty audit: `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`
