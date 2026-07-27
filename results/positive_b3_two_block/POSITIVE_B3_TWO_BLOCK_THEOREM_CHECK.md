# Positive B3 Two-Block Theorem Check

## Theorem

For all nonnegative integers `a,b`, let

```text
w(a,b) = sigma_1^(2a+1) sigma_2^(2b+1).
```

Its closure is a knot. If `V_n(y)` is the positive Fibonacci
polynomial

```text
V_n(y) = sum_k C(n-k,k)y^(n-2k),
```

then for `b>=1` the Conjecture 7.10 polynomial is

```text
h_(a,b)(y) = V_a V_(b+1) + V_(a-1) V_(b-2),
```

where negative-index terms are zero. For `b=0`,
`h_(a,0)=V_(a+1)`. Every allowed coefficient is strictly positive.

The proof is in `POSITIVE_B3_TWO_BLOCK_THEOREM.md`. The generated
table is a regression check of the closed formula against direct
exact polynomial Burau arithmetic, not the proof itself.

## Regression Scope

- Parameter range: `0 <= a,b <= 12`
- Parameter pairs checked: `169`
- Maximum word length checked: `50`
- Formula matches direct Burau in every row: `true`
- Every checked coefficient positive: `true`
- Minimum checked coefficient: `1`
- Theorem status: `proved_exact`
- Novelty status:
  `apparently_unrecorded_specialization_pending_specialist_confirmation`
- Novelty audit: `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`
