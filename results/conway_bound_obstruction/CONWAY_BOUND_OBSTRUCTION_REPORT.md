# Conway-Bound Obstruction For C47

## Exact Statement

The Conway polynomial of a connected sum of `q` positive trefoils is

```text
Conway(z) = (1 + z^2)^q.
```

Its coefficients attain the lower edge of the general positive-braid
coefficient bounds quoted by Dunfield--Tiozzo. Under the transform used
in Conjecture 7.10,

```text
f(x) = (x + 1)(x - 1)^q,
b_k = (-1)^k [C(q,2k) - C(q,2k-1)].
```

In particular,

```text
b_1 = -q(q-3)/2.
```

Thus `b_1=0` for `q=3` and `b_1<0` for every `q>=4`.

This does not refute Conjecture 7.10: these connected sums are general
positive-braid knots. Braid-index additivity under connected sum gives
braid index `q+1`, so the nonpositive cases beginning at `q=3` are not
three-braid knot closures. The calculation proves that Conway
positivity and the quoted general coefficient bounds alone cannot prove
the three-strand conjecture. A proof must use B3-specific constraints.

- First nonpositive case in the checked table: `3`
- Maximum trefoil-summand count checked: `12`
- Arithmetic status: `exact_integer_identity`

## Checked Values

| q | h coefficients | minimum | all positive |
| ---: | --- | ---: | --- |
| 1 | `[1, 1]` | 1 | true |
| 2 | `[1, 1]` | 1 | true |
| 3 | `[1, 0, -1]` | -1 | false |
| 4 | `[1, -2, -3]` | -3 | false |
| 5 | `[1, -5, -5, 1]` | -5 | false |
| 6 | `[1, -9, -5, 5]` | -9 | false |
| 7 | `[1, -14, 0, 14, -1]` | -14 | false |
| 8 | `[1, -20, 14, 28, -7]` | -20 | false |
| 9 | `[1, -27, 42, 42, -27, 1]` | -27 | false |
| 10 | `[1, -35, 90, 42, -75, 9]` | -75 | false |
| 11 | `[1, -44, 165, 0, -165, 44, -1]` | -165 | false |
| 12 | `[1, -54, 275, -132, -297, 154, -11]` | -297 | false |

## Research Consequence

The next proof search should characterize the strict subset of Conway
coefficient sequences realizable by positive B3 knot closures. The
existing positive-Burau definiteness theorem is a more promising
source of such constraints than positivity of the Conway polynomial
alone.

## Novelty Boundary

- Novelty status:
  `apparently_unrecorded_proof_strategy_observation`
- Interpretation: exact no-go result for one proof strategy, not a
  claim of a new topological theorem.
- Novelty audit: `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`
