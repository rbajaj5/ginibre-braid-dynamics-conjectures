# Knot-Idea Registry Audit

## Result

- Registry claims: **172**
- Theorem/result rows: **103**
- Conjecture/question rows: **69**
- Ranked literature targets: **15**
- Cross-artifact ID and status consistency: **True**

The audit compares `conjectures.csv`, `CONJECTURES.md`, `PROOF_STATUS.md`, and
the ranked primary-source index. It rejects overflow columns, blank schema
fields, duplicate IDs, missing ledger entries, status drift, and broken rank
sequences.

## Status Boundary

| Class | Count |
| --- | ---: |
| `bounded_or_empirical` | 3 |
| `correction` | 1 |
| `open_or_research` | 67 |
| `proved_or_derived` | 83 |
| `standard` | 18 |

These classes are bookkeeping categories, not novelty claims. In particular,
`proved_or_derived` includes elementary deductions and specializations of
published results. It does not mean the literature has been exhaustively
searched for prior occurrence.

## Highest-Ranked Literature Targets

| Rank | ID | Target | Current state |
| ---: | --- | --- | --- |
| 1 | `LQ1` | positive_B3_coefficient_positivity | `partial_exact_T58_T59_T101_plus_C68_bounded_search` |
| 2 | `LQ3` | petaluma_finite_type_limit | `general_limit_open_low_order_c2_v3_moments_known` |
| 3 | `C50` | positive_B3_fixed_index_distortion | `restricted_standard_family_linear_bound_proved_global_question_open` |
| 4 | `LQ2` | meander_crossing_upper_bound | `printed_direction_is_trivial_intended_converse_requires_frozen_statement` |
| 5 | `LQ4` | positive_B3_root_measure | `not_started` |

The queue remains ordered toward exact or symbolic work. `LQ1` has bounded
exhaustive evidence, two proved infinite families, the low-syllable corollary
T101, and the explicit four-odd-block target C68. `LQ3` is the highest-ranked
unimplemented symbolic target, but its first new layer begins at order four:
the `c2` and `v3` moment calculations are already published. `C50` has a
restricted embedding-family bound but lacks an ambient-isotopy-stable
lower-bound mechanism. `LQ2` is held behind a formulation gate because its
printed direction is immediate while the surrounding paragraph asks for the
converse.

## Repairs In This Pass

- Quoted comma-bearing `T83`, `T84`, and `C61` fields so their CSV columns no
  longer shift.
- Added `T91` through `T100` and `C66` through `C67`, which were present in
  both Markdown ledgers but absent from the CSV registry.
- Synchronized `C49`'s still-open status with its declared regular-regime
  progress; this does not close Pardon's polygonal-approximation question.
- Added T101's exact cyclic-syllable reduction and C68's falsifiable
  four-odd-block product-domination target.
- Added T102's standard four-color weighted-selection corollary and C69's
  explicit planarity gate for route-conflict applications.
- Corrected LQ3's protocol so known `c2` and `v3` moments are calibration,
  while new symbolic work starts with a frozen order-four basis.
- Added this regression gate so future ledger additions cannot silently omit
  the machine-readable registry.

## Mathematical Decision

No published conjecture was promoted to proved. T101 records an elementary
corollary of T58, T102 records a standard Four Color Theorem corollary, and
C68-C69 remain open.
The ranking did change: `LQ3` now precedes `LQ2`. The meander source must be
disambiguated before enumeration. Its literal printed direction has
`c(L)<=m(L)` by definition, while the preceding paragraph motivates the
converse. See `MEANDER_CROSSING_DIRECTION_AUDIT.md`. The strongest next
unimplemented Petaluma target is an order-four basis calculation, not a repeat
of the published `c2` and `v3` moments. See
`PETALUMA_FINITE_TYPE_SCOPE_AUDIT.md`.

## Claim Boundary

- New knot theorem from this audit: `false`
- New Four Color proof: `false`
- Registry integrity gate: `passed`
