# Sequential Depletion Ordering: Braid Experiment Audit

## Scope

This audit tests the manuscript *Sequential Depletion Ordering with
Residual-Fraction Costs* against existing braid-experiment timing artifacts.
It did not regenerate trajectories, run GPU eigensolvers, invoke topology
backends, or alter any knot label or confirmed count.

Source PDF SHA-256: `b03b04bc5c4a24a4bf2aeb3002d3520b1658bf38bbfc9092ca541bffd62c5f63`

The residual-fraction objective is a counterfactual scheduling surrogate:

`load removed / load plus reserve still present before removal`.

The audit does **not** establish that this surrogate equals wall-clock cost,
scientific value, validation yield, or hardware wear. Serial elapsed time is
additive and ordinarily independent of group order. The ordering theorem is
actionable only where relative depletion shock is itself a justified cost.

## Independent mathematical checks

| Check | Trials | Failures | Status |
| --- | --- | --- | --- |
| exact_adjacent_interchange_identity | 5000 | 0 | pass |
| exhaustive_extremal_orders | 120 | 0 | pass |
| log_depletion_majorization | 120 | 0 | pass |
| nonlinear_curvature_classification | 360 | 0 | pass |
| precedence_greedy_counterexample | 1 | 0 | pass |
| network_context_reversal_counterexample | 1 | 0 | pass |

All tested manuscript claims passed: **True**. Exact adjacent-swap
checks used rational arithmetic. Exhaustive tests enumerated every permutation
of each sampled load vector. These computations are transcription and
counterexample searches, not substitutes for the manuscript's proofs.

## Completed timing groups

The audit aggregated stages into independent experimental groups and used each
group's measured elapsed seconds as its positive load. It evaluated the
recorded CSV order, the nondecreasing-time order, and the nonincreasing-time
order at reserves `0`, `0.1 * total load`, and `1.0 * total load`.

At zero reserve:

| Dataset | Groups | Recorded cost | Minimum | Maximum | Recorded percentile |
| --- | --- | --- | --- | --- | --- |
| goe_gue_local_b3_gpu_comparison | 6 | 2.101314 | 2.032204 | 2.986928 | 22.0% |
| focused_gue_moderate_t256 | 5 | 2.887271 | 1.136302 | 3.027499 | 81.5% |
| brownian_bridge_gpu_smoke | 2 | 1.702793 | 1.297207 | 1.702793 | 100.0% |

The small-first order attained the enumerated minimum and the large-first
order attained the enumerated maximum for every dataset and reserve. This is
an instantiation of the proved identity, not an independent empirical law.

## Majorization

At reserve `0.1 * total load`, every timing-group permutation lay between the
large-first and small-first log-depletion vectors in majorization order:

| Dataset | Permutations | Violations | Status |
| --- | --- | --- | --- |
| goe_gue_local_b3_gpu_comparison | 720 | 0 | pass |
| focused_gue_moderate_t256 | 120 | 0 | pass |
| brownian_bridge_gpu_smoke | 2 | 0 | pass |

Thus large-first smoothed the multiplicative log shocks while small-first
minimized the raw residual-fraction sum, exactly as the manuscript predicts.
Those are different objectives and should not be described as one universal
notion of a "best" order.

## Timing caveat

- `focused_gue_moderate_t256` / `driver_type=closed_skew_bridge_plus_rotation|alpha=1.0|dwell_cycles=3.0`: 1908.716s (24.91x its dataset median).

This outlier is preserved rather than silently winsorized. It makes the
focused-pass ordering contrast large, but may represent warm-up, contention,
thermal behavior, or interruption rather than intrinsic configuration load.
Repeated randomized-order timings would be required to estimate an actual
order effect.

## Multi-resource test

Stages were separated into accelerator-side work and host/transfer work, then
normalized by each dataset's median resource load. 16 empirical group pairs exhibited a preference reversal somewhere on the declared normalized tail-state grid.

The witness rows are in `empirical_context_reversals.csv`. They show why a
single context-free priority can fail when one configuration is accelerator
heavier but host lighter than another. They do not show that changing the
execution order changes either measured resource load.

Sensitivity to the host-resource importance weight, with accelerator weight
fixed at `1`:

| Dataset | Host weight | Incomparable pairs | Reversal pairs |
| --- | --- | --- | --- |
| goe_gue_local_b3_gpu_comparison | 0.01 | 14 | 8 |
| goe_gue_local_b3_gpu_comparison | 0.1 | 14 | 14 |
| goe_gue_local_b3_gpu_comparison | 1.0 | 14 | 14 |
| goe_gue_local_b3_gpu_comparison | 10.0 | 14 | 14 |
| goe_gue_local_b3_gpu_comparison | 100.0 | 14 | 14 |
| focused_gue_moderate_t256 | 0.01 | 5 | 1 |
| focused_gue_moderate_t256 | 0.1 | 5 | 2 |
| focused_gue_moderate_t256 | 1.0 | 5 | 2 |
| focused_gue_moderate_t256 | 10.0 | 5 | 5 |
| focused_gue_moderate_t256 | 100.0 | 5 | 5 |
| brownian_bridge_gpu_smoke | 0.01 | 0 | 0 |
| brownian_bridge_gpu_smoke | 0.1 | 0 | 0 |
| brownian_bridge_gpu_smoke | 1.0 | 0 | 0 |
| brownian_bridge_gpu_smoke | 10.0 | 0 | 0 |
| brownian_bridge_gpu_smoke | 100.0 | 0 | 0 |

Normalization does not turn seconds into a calibrated utility. The weight
sweep tests whether the algebraic reversal is tied to one equal-weight choice;
choosing operational weights still requires a resource-governance decision.

## Interpretation for the braid experiments

1. **Validation queues.** If candidate processing genuinely incurs a cost
   proportional to its share of the remaining validation budget, small jobs
   first is exact. Ordinary elapsed-time minimization does not have that
   denominator and receives no speedup from this theorem.
2. **Risk smoothing.** Large jobs first minimizes convex concentration
   measures of log depletion. This may be useful when abrupt late-stage
   exhaustion is the concern.
3. **Pipeline stages.** GPU generation, eigensolving, tracking, transfer, and
   braid extraction have precedence constraints. Their observed order cannot
   be freely sorted; the manuscript's order-ideal dynamic program is the
   relevant formulation.
4. **Scientific selection.** Ordering candidates by cheapness can change which
   rows finish under a deadline and thereby introduce survivorship bias. The
   existing selection-funnel reporting remains necessary.
5. **Experimental mathematics.** Numerical identity searches, like the
   polynomial-identity searches discussed in the supplied MathOverflow
   material, are useful for finding counterexamples and conjectures. Here the
   swap identity already supplies a symbolic proof, so numerical agreement
   must not be promoted as additional theorem-level evidence.
6. **Stochastic ordering.** The manuscript's monotone-likelihood-ratio theorem
   was not tested here. The timing files contain too few repeated samples to
   establish likelihood-ratio order, and ordering configurations by their
   sample means would be insufficient.

## Decision

Use sequential depletion as a clearly labeled scheduling/risk objective when
its residual-fraction semantics are defensible. Do not use it as a generic
claim that sorting experimental jobs reduces total runtime, and do not use it
to reorder scientific validation without retaining complete selection
denominators.
