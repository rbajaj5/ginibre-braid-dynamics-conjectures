# Positive B3 Four-Odd-Block Product-Domination Conjecture

## Statement

For nonnegative integers `a,b,c,d`, let

```text
w(a,b,c,d)
  = sigma1^(2a+1) sigma2^(2b+1)
    sigma1^(2c+1) sigma2^(2d+1).
```

Let `H4(a,b,c,d)` denote the Dunfield--Tiozzo transformed polynomial of this
positive three-braid knot, and let `H2(a,b)` denote the polynomial in the
proved two-block theorem. The repository conjectures that

```text
H4(a,b,c,d) - H2(a,b) H2(c,d)
```

has nonnegative coefficients.

Because each two-block factor has strictly positive coefficients, this
inequality would imply Conjecture 7.10 for the four-odd-block family.

## Exact Evidence

`scripts/check_positive_b3_four_odd_block.py` exhaustively checked all

```text
0 <= a,b,c,d <= 10
```

using exact integer polynomial Burau arithmetic. Across 14,641 parameter
tuples, with braid-word lengths through 84, every direct `H4` coefficient was
positive and no product-domination counterexample occurred.

The generated row-level evidence is in
`results/positive_b3_four_odd_block/`.

## Claim Boundary

- The bounded calculation is exhaustive in the displayed box.
- It is not an induction and does not prove the unbounded inequality.
- The inequality is a repository-derived target, not a claim attributed to
  Dunfield and Tiozzo.
- No literature-novelty claim is made for the inequality without specialist
  review.

**Status:** `open_with_bounded_exact_no_counterexample`.

