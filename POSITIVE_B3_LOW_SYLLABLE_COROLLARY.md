# Positive B3 Low-Syllable Corollary

## Statement

Every positive three-braid word whose closure is a knot and which has at most
three linear syllables satisfies Dunfield--Tiozzo Conjecture 7.10.

Here a syllable is a maximal constant-generator block. For example,

```text
sigma1^p sigma2^q sigma1^r
```

has three linear syllables.

## Proof

A one-syllable three-braid leaves one strand fixed, so its closure is not a
knot. A positive word with two syllables is, after possibly exchanging the
generator names,

```text
sigma1^p sigma2^q.
```

A positive word with three syllables is, after possibly exchanging generator
names,

```text
sigma1^p sigma2^q sigma1^r.
```

The closure of a braid is invariant under cyclic conjugation. Cyclically moving
the last block to the front gives a closure-equivalent two-block word

```text
sigma1^(p+r) sigma2^q.
```

Thus every case has exactly two cyclic syllables. The induced permutation is a
3-cycle exactly when both exponents are odd. Write them as `2a+1` and `2b+1`.
The result is then the family proved in
`POSITIVE_B3_TWO_BLOCK_THEOREM.md`, whose transformed polynomial has strictly
positive coefficients.

## Scope

This is an elementary closure-conjugacy corollary of T58. It does not add a new
four-syllable family and is not presented as a substantively new theorem.
The first genuinely new alternating cyclic-syllable case has four blocks; C68
records a sharper coefficientwise target for that family.

**Status:** `proved_exact_from_T58_and_standard_closure_conjugacy`.

