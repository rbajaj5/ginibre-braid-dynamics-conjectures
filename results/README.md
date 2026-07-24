# Finite Check Results

Generated: `2026-07-24T22:34:58.050285+00:00`

All requested bounded checks passed.

| Claim | Status | Bound | Instances |
| --- | --- | ---: | ---: |
| L1-L4 | `proved_bounded` | 8 | 87381 |
| L5 | `proved_bounded` | 12 | 8190 |
| L6 | `proved_bounded` | 8 | 87381 |
| T1-regression | `verified_bounded_numeric` | 6 | 5461 |
| T3-regression | `verified_bounded_numeric` | 4 | 2 |
| T4-T7 | `proved_bounded` | 8 | 87381 |
| T10-T11 | `proved_bounded` | 8 | 87381 |

## Modular-Arithmetic Regression

- One-component closures checked for odd determinant shadow: `46376`.
- Exact trace-recurrence comparisons: `611667`.
- Known determinant fixtures: `unknot=1`, `trefoil_T_3_2=3`, `figure_eight=5`, `torus_8_19_T_3_4=3`.

## Pure Pair-Winding Regression

- Pure words checked for parity and symmetry: `23529`.
- Exact additivity comparisons: `11025`.
- Order-blindness fixture: `1122` and `2211` share pair winding `(1,0,1)` but have unequal Burau matrices.

## Interpretation

These exhaustive checks establish the listed statements only over the
reported finite domains. General elementary proofs are recorded in
`proofs/README.md`. No asymptotic Ginibre-braid conjecture was proved.

A failure would terminate the script with a nonzero exit status.
