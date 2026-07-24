# Finite Check Results

Generated: `2026-07-24T21:35:24.891037+00:00`

All requested bounded checks passed.

| Claim | Status | Bound | Instances |
| --- | --- | ---: | ---: |
| L1-L4 | `proved_bounded` | 8 | 87381 |
| L5 | `proved_bounded` | 12 | 8190 |
| L6 | `proved_bounded` | 8 | 87381 |
| T1-regression | `verified_bounded_numeric` | 6 | 5461 |
| T3-regression | `verified_bounded_numeric` | 4 | 2 |
| T4-T7 | `proved_bounded` | 8 | 87381 |

## Modular-Arithmetic Regression

- One-component closures checked for odd determinant shadow: `46376`.
- Exact trace-recurrence comparisons: `611667`.
- Known determinant fixtures: `unknot=1`, `trefoil_T_3_2=3`, `figure_eight=5`, `torus_8_19_T_3_4=3`.

## Interpretation

These exhaustive checks establish the listed statements only over the
reported finite domains. General elementary proofs are recorded in
`proofs/README.md`. No asymptotic Ginibre-braid conjecture was proved.

A failure would terminate the script with a nonzero exit status.
