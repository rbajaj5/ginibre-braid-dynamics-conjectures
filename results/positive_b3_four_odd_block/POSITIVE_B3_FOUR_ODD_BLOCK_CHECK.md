# Positive B3 Four-Odd-Block Exact Check

## Candidate Inequality

For nonnegative `a,b,c,d`, let

```text
w = sigma1^(2a+1) sigma2^(2b+1)
    sigma1^(2c+1) sigma2^(2d+1).
```

Let `H4(a,b,c,d)` be its Dunfield--Tiozzo `h` polynomial and let
`H2(a,b)` be the proved two-block polynomial. The checked strengthening is

```text
H4(a,b,c,d) - H2(a,b) H2(c,d)
```

having nonnegative coefficients. If true for all parameters, strict positivity
of the two-block factors would prove Conjecture 7.10 for this four-syllable
family.

## Exact Scope

- Parameter box: `0 <= a,b,c,d <= 10`
- Parameter tuples checked: `14641`
- Maximum braid-word length: `84`
- Every four-block `h` coefficient positive: `true`
- No coefficientwise-domination counterexample: `true`
- Minimum checked gap coefficient: `0`

All rows use exact integer polynomial Burau arithmetic. This is exhaustive only
inside the displayed parameter box. It is not a proof of the unbounded
inequality or of Dunfield--Tiozzo Conjecture 7.10.

## Decision

The four-odd-block inequality is a sharper symbolic target than an unspecified
"invariant cone": prove the displayed gap formula coefficientwise, or find its
first exact counterexample. Status: `open_with_bounded_exact_no_counterexample`.
