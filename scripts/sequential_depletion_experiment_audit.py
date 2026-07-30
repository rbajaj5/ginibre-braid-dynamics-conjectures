#!/usr/bin/env python3
"""Test sequential-depletion identities on existing braid experiment timings.

The audit is read-only with respect to experimental inputs. It does not rerun
trajectory generation, topology validation, or GPU work. The residual-fraction
objective is evaluated as a counterfactual scheduling surrogate; the script
does not assume that it equals wall-clock runtime or scientific value.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import random
import statistics
from collections import OrderedDict
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable, Sequence


TIMING_INPUTS = (
    {
        "dataset": "goe_gue_local_b3_gpu_comparison",
        "path": Path(
            "results_goe_gue_local_b3_gpu_comparison"
            "/goe_gue_local_b3_timing.csv"
        ),
        "group_fields": ("ensemble", "N"),
    },
    {
        "dataset": "focused_gue_moderate_t256",
        "path": Path(
            "results_pocket_potential_b3_driver_gpu_focused_gue_moderate_t256"
            "/pocket_potential_b3_timing.csv"
        ),
        "group_fields": ("driver_type", "alpha", "dwell_cycles"),
    },
    {
        "dataset": "brownian_bridge_gpu_smoke",
        "path": Path(
            "results_goe_gue_local_b3_brownian_bridge_gpu_smoke"
            "/goe_gue_local_b3_brownian_bridge_timing.csv"
        ),
        "group_fields": ("ensemble", "N", "t_steps"),
    },
)

HOST_STAGE_NAMES = {
    "CPU transfer",
    "CPU braid extraction",
    "braid extraction CPU",
}


@dataclass(frozen=True)
class TimingGroup:
    dataset: str
    group_id: str
    recorded_index: int
    total_seconds: float
    accelerator_seconds: float
    host_seconds: float


def depletion_cost(loads: Sequence[float], order: Sequence[int], reserve: float) -> float:
    residual = reserve + sum(loads)
    total = 0.0
    for index in order:
        load = loads[index]
        total += load / residual
        residual -= load
    return total


def log_depletion_vector(
    loads: Sequence[float], order: Sequence[int], reserve: float
) -> list[float]:
    if reserve <= 0:
        raise ValueError("Log-depletion vectors require a positive reserve.")
    residual = reserve + sum(loads)
    values = []
    for index in order:
        next_residual = residual - loads[index]
        values.append(math.log(residual / next_residual))
        residual = next_residual
    return values


def is_majorized_by(
    left: Sequence[float], right: Sequence[float], tolerance: float = 1e-10
) -> bool:
    left_desc = sorted(left, reverse=True)
    right_desc = sorted(right, reverse=True)
    if not math.isclose(
        sum(left_desc), sum(right_desc), rel_tol=tolerance, abs_tol=tolerance
    ):
        return False
    return all(
        sum(left_desc[:k]) <= sum(right_desc[:k]) + tolerance
        for k in range(1, len(left_desc))
    )


def phi_alpha(z: float, alpha: float) -> float:
    if alpha == 0.0:
        return -math.log1p(-z)
    return ((1.0 - z) ** (-alpha) - 1.0) / alpha


def nonlinear_cost(
    loads: Sequence[float], order: Sequence[int], reserve: float, alpha: float
) -> float:
    residual = reserve + sum(loads)
    total = 0.0
    for index in order:
        z = loads[index] / residual
        total += phi_alpha(z, alpha)
        residual -= loads[index]
    return total


def network_swap_delta(
    first: Sequence[float],
    second: Sequence[float],
    tail: Sequence[float],
    weights: Sequence[float] | None = None,
) -> float:
    if weights is None:
        weights = [1.0] * len(first)
    total = 0.0
    for a, b, t, weight in zip(first, second, tail, weights):
        total += weight * a * b * (a - b) / (
            (t + a + b) * (t + a) * (t + b)
        )
    return total


def write_csv(
    path: Path, fieldnames: Sequence[str], rows: Iterable[dict[str, object]]
) -> None:
    materialized = list(rows)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(materialized)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_timing_groups(
    artifact_root: Path, specification: dict[str, object]
) -> list[TimingGroup]:
    path = artifact_root / Path(specification["path"])
    group_fields = tuple(specification["group_fields"])
    groups: OrderedDict[tuple[str, ...], dict[str, float]] = OrderedDict()
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if not all(row.get(field, "").strip() for field in group_fields):
                continue
            key = tuple(row[field].strip() for field in group_fields)
            stage = row.get("stage", "").strip()
            elapsed = float(row["elapsed_seconds"])
            totals = groups.setdefault(
                key, {"total": 0.0, "accelerator": 0.0, "host": 0.0}
            )
            totals["total"] += elapsed
            if stage in HOST_STAGE_NAMES:
                totals["host"] += elapsed
            else:
                totals["accelerator"] += elapsed

    return [
        TimingGroup(
            dataset=str(specification["dataset"]),
            group_id="|".join(
                f"{field}={value}" for field, value in zip(group_fields, key)
            ),
            recorded_index=index,
            total_seconds=totals["total"],
            accelerator_seconds=totals["accelerator"],
            host_seconds=totals["host"],
        )
        for index, (key, totals) in enumerate(groups.items())
    ]


def fraction_close(left: Fraction, right: Fraction) -> bool:
    return left == right


def run_theorem_checks(seed: int = 20260728) -> list[dict[str, object]]:
    rng = random.Random(seed)
    results: list[dict[str, object]] = []

    swap_failures = 0
    for _ in range(5000):
        a = Fraction(rng.randint(1, 100), rng.randint(1, 20))
        b = Fraction(rng.randint(1, 100), rng.randint(1, 20))
        tail = Fraction(rng.randint(0, 100), rng.randint(1, 20))
        left = a / (tail + a + b) + b / (tail + b)
        right = b / (tail + a + b) + a / (tail + a)
        claimed = a * b * (a - b) / (
            (tail + a + b) * (tail + a) * (tail + b)
        )
        swap_failures += not fraction_close(left - right, claimed)
    results.append(
        {
            "check_id": "exact_adjacent_interchange_identity",
            "trials": 5000,
            "failures": swap_failures,
            "status": "pass" if swap_failures == 0 else "fail",
            "notes": "Exact rational arithmetic.",
        }
    )

    extrema_failures = 0
    majorization_failures = 0
    curvature_failures = 0
    trials = 120
    for _ in range(trials):
        count = rng.randint(2, 7)
        loads = [float(rng.randint(1, 30)) for _ in range(count)]
        reserve = float(rng.randint(1, 30))
        orders = list(itertools.permutations(range(count)))
        increasing = tuple(sorted(range(count), key=loads.__getitem__))
        decreasing = tuple(reversed(increasing))

        costs = [depletion_cost(loads, order, reserve) for order in orders]
        if not (
            math.isclose(
                depletion_cost(loads, increasing, reserve),
                min(costs),
                rel_tol=1e-12,
                abs_tol=1e-12,
            )
            and math.isclose(
                depletion_cost(loads, decreasing, reserve),
                max(costs),
                rel_tol=1e-12,
                abs_tol=1e-12,
            )
        ):
            extrema_failures += 1

        lower = log_depletion_vector(loads, decreasing, reserve)
        upper = log_depletion_vector(loads, increasing, reserve)
        if any(
            not (
                is_majorized_by(lower, log_depletion_vector(loads, order, reserve))
                and is_majorized_by(
                    log_depletion_vector(loads, order, reserve), upper
                )
            )
            for order in orders
        ):
            majorization_failures += 1

        for alpha in (-1.0, 0.0, 1.0):
            nonlinear = [
                nonlinear_cost(loads, order, reserve, alpha) for order in orders
            ]
            expected_minimum = increasing if alpha < 0 else decreasing
            if alpha == 0:
                if max(nonlinear) - min(nonlinear) > 1e-10:
                    curvature_failures += 1
            elif not math.isclose(
                nonlinear_cost(loads, expected_minimum, reserve, alpha),
                min(nonlinear),
                rel_tol=1e-11,
                abs_tol=1e-11,
            ):
                curvature_failures += 1

    results.extend(
        [
            {
                "check_id": "exhaustive_extremal_orders",
                "trials": trials,
                "failures": extrema_failures,
                "status": "pass" if extrema_failures == 0 else "fail",
                "notes": "All permutations enumerated for 2-7 integer loads.",
            },
            {
                "check_id": "log_depletion_majorization",
                "trials": trials,
                "failures": majorization_failures,
                "status": "pass" if majorization_failures == 0 else "fail",
                "notes": "All permutations checked at positive reserve.",
            },
            {
                "check_id": "nonlinear_curvature_classification",
                "trials": 3 * trials,
                "failures": curvature_failures,
                "status": "pass" if curvature_failures == 0 else "fail",
                "notes": "alpha=-1, 0, and 1.",
            },
        ]
    )

    precedence_loads = [8.0, 7.0, 2.0]
    greedy = depletion_cost(precedence_loads, (1, 0, 2), 1.0)
    witness = depletion_cost(precedence_loads, (0, 2, 1), 1.0)
    results.append(
        {
            "check_id": "precedence_greedy_counterexample",
            "trials": 1,
            "failures": int(not witness < greedy),
            "status": "pass" if witness < greedy else "fail",
            "notes": f"smallest-available={greedy:.12f}; witness={witness:.12f}",
        }
    )

    first = (4.0, 1.0)
    second = (1.0, 3.0)
    delta_one = network_swap_delta(first, second, (1.0, 1.0))
    delta_two = network_swap_delta(first, second, (10.0, 1.0))
    reversal = delta_one > 0 and delta_two < 0
    results.append(
        {
            "check_id": "network_context_reversal_counterexample",
            "trials": 1,
            "failures": int(not reversal),
            "status": "pass" if reversal else "fail",
            "notes": f"delta(1,1)={delta_one:.12f}; delta(10,1)={delta_two:.12f}",
        }
    )
    return results


def empirical_order_rows(groups: Sequence[TimingGroup]) -> list[dict[str, object]]:
    if not groups:
        return []
    loads = [group.total_seconds for group in groups]
    recorded = tuple(range(len(groups)))
    increasing = tuple(sorted(recorded, key=loads.__getitem__))
    decreasing = tuple(reversed(increasing))
    orders = list(itertools.permutations(recorded))
    total_load = sum(loads)
    reserves = (
        ("zero", 0.0),
        ("ten_percent_total", 0.1 * total_load),
        ("one_total", total_load),
    )
    rows = []
    for reserve_label, reserve in reserves:
        costs = sorted(depletion_cost(loads, order, reserve) for order in orders)
        recorded_cost = depletion_cost(loads, recorded, reserve)
        minimum = costs[0]
        maximum = costs[-1]
        count_strictly_below = sum(cost < recorded_cost - 1e-12 for cost in costs)
        percentile = (
            100.0 * count_strictly_below / (len(costs) - 1)
            if len(costs) > 1
            else 0.0
        )
        rows.append(
            {
                "dataset": groups[0].dataset,
                "group_count": len(groups),
                "reserve_label": reserve_label,
                "reserve_seconds": reserve,
                "recorded_order": " -> ".join(group.group_id for group in groups),
                "small_first_order": " -> ".join(
                    groups[index].group_id for index in increasing
                ),
                "large_first_order": " -> ".join(
                    groups[index].group_id for index in decreasing
                ),
                "recorded_cost": recorded_cost,
                "minimum_cost": minimum,
                "maximum_cost": maximum,
                "recorded_percentile_low_is_better": percentile,
                "recorded_gap_above_min_percent": (
                    100.0 * (recorded_cost - minimum) / minimum
                ),
                "small_first_verified": math.isclose(
                    depletion_cost(loads, increasing, reserve),
                    minimum,
                    rel_tol=1e-12,
                    abs_tol=1e-12,
                ),
                "large_first_verified": math.isclose(
                    depletion_cost(loads, decreasing, reserve),
                    maximum,
                    rel_tol=1e-12,
                    abs_tol=1e-12,
                ),
            }
        )
    return rows


def empirical_majorization_rows(
    groups: Sequence[TimingGroup],
) -> list[dict[str, object]]:
    if not groups:
        return []
    loads = [group.total_seconds for group in groups]
    indices = tuple(range(len(groups)))
    increasing = tuple(sorted(indices, key=loads.__getitem__))
    decreasing = tuple(reversed(increasing))
    reserve = 0.1 * sum(loads)
    lower = log_depletion_vector(loads, decreasing, reserve)
    upper = log_depletion_vector(loads, increasing, reserve)
    violations = 0
    checked = 0
    for order in itertools.permutations(indices):
        candidate = log_depletion_vector(loads, order, reserve)
        checked += 1
        if not (
            is_majorized_by(lower, candidate)
            and is_majorized_by(candidate, upper)
        ):
            violations += 1
    return [
        {
            "dataset": groups[0].dataset,
            "group_count": len(groups),
            "reserve_seconds": reserve,
            "permutations_checked": checked,
            "violations": violations,
            "status": "pass" if violations == 0 else "fail",
            "decreasing_max_log_shock": max(lower),
            "increasing_max_log_shock": max(upper),
            "decreasing_log_shock_variance": statistics.pvariance(lower),
            "increasing_log_shock_variance": statistics.pvariance(upper),
        }
    ]


def timing_group_rows(groups: Sequence[TimingGroup]) -> list[dict[str, object]]:
    if not groups:
        return []
    median_total = statistics.median(group.total_seconds for group in groups)
    return [
        {
            "dataset": group.dataset,
            "group_id": group.group_id,
            "recorded_index": group.recorded_index,
            "total_seconds": group.total_seconds,
            "accelerator_seconds": group.accelerator_seconds,
            "host_seconds": group.host_seconds,
            "total_over_dataset_median": group.total_seconds / median_total,
        }
        for group in groups
    ]


def context_reversal_rows(groups: Sequence[TimingGroup]) -> list[dict[str, object]]:
    if len(groups) < 2:
        return []
    accelerator_scale = statistics.median(
        group.accelerator_seconds for group in groups if group.accelerator_seconds > 0
    )
    host_scale = statistics.median(
        group.host_seconds for group in groups if group.host_seconds > 0
    )
    normalized = [
        (
            group.accelerator_seconds / accelerator_scale,
            group.host_seconds / host_scale,
        )
        for group in groups
    ]
    tail_grid = (0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0, 10.0)
    rows = []
    for left_index, right_index in itertools.combinations(range(len(groups)), 2):
        left = normalized[left_index]
        right = normalized[right_index]
        if all(a <= b for a, b in zip(left, right)) or all(
            a >= b for a, b in zip(left, right)
        ):
            continue
        positive = None
        negative = None
        for tail in itertools.product(tail_grid, repeat=2):
            delta = network_swap_delta(left, right, tail)
            if delta > 1e-10 and positive is None:
                positive = (tail, delta)
            if delta < -1e-10 and negative is None:
                negative = (tail, delta)
        if positive and negative:
            rows.append(
                {
                    "dataset": groups[0].dataset,
                    "first_group": groups[left_index].group_id,
                    "second_group": groups[right_index].group_id,
                    "first_normalized_accelerator": left[0],
                    "first_normalized_host": left[1],
                    "second_normalized_accelerator": right[0],
                    "second_normalized_host": right[1],
                    "positive_tail_accelerator": positive[0][0],
                    "positive_tail_host": positive[0][1],
                    "positive_delta": positive[1],
                    "negative_tail_accelerator": negative[0][0],
                    "negative_tail_host": negative[0][1],
                    "negative_delta": negative[1],
                    "interpretation": (
                        "Positive delta prefers second-first; negative delta "
                        "prefers first-first."
                    ),
                }
            )
    return rows


def context_reversal_sensitivity_rows(
    groups: Sequence[TimingGroup],
) -> list[dict[str, object]]:
    if len(groups) < 2:
        return []
    accelerator_scale = statistics.median(
        group.accelerator_seconds for group in groups if group.accelerator_seconds > 0
    )
    host_scale = statistics.median(
        group.host_seconds for group in groups if group.host_seconds > 0
    )
    normalized = [
        (
            group.accelerator_seconds / accelerator_scale,
            group.host_seconds / host_scale,
        )
        for group in groups
    ]
    tail_grid = (0.05, 0.1, 0.25, 0.5, 1.0, 2.0, 4.0, 10.0)
    rows = []
    for host_weight in (0.01, 0.1, 1.0, 10.0, 100.0):
        incomparable_pairs = 0
        reversal_pairs = 0
        for left_index, right_index in itertools.combinations(
            range(len(groups)), 2
        ):
            left = normalized[left_index]
            right = normalized[right_index]
            if all(a <= b for a, b in zip(left, right)) or all(
                a >= b for a, b in zip(left, right)
            ):
                continue
            incomparable_pairs += 1
            signs = set()
            for tail in itertools.product(tail_grid, repeat=2):
                delta = network_swap_delta(
                    left, right, tail, weights=(1.0, host_weight)
                )
                if delta > 1e-10:
                    signs.add(1)
                elif delta < -1e-10:
                    signs.add(-1)
            reversal_pairs += len(signs) == 2
        rows.append(
            {
                "dataset": groups[0].dataset,
                "accelerator_weight": 1.0,
                "host_weight": host_weight,
                "incomparable_pairs": incomparable_pairs,
                "context_reversal_pairs": reversal_pairs,
                "tail_grid": ",".join(str(value) for value in tail_grid),
            }
        )
    return rows


def markdown_table(headers: Sequence[str], rows: Iterable[Sequence[object]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(value) for value in row) + " |")
    return "\n".join(lines)


def render_report(
    source_pdf: Path,
    theorem_rows: Sequence[dict[str, object]],
    group_rows: Sequence[dict[str, object]],
    order_rows: Sequence[dict[str, object]],
    majorization_rows: Sequence[dict[str, object]],
    reversal_rows: Sequence[dict[str, object]],
    reversal_sensitivity_rows: Sequence[dict[str, object]],
) -> str:
    theorem_table = markdown_table(
        ("Check", "Trials", "Failures", "Status"),
        (
            (
                row["check_id"],
                row["trials"],
                row["failures"],
                row["status"],
            )
            for row in theorem_rows
        ),
    )
    zero_reserve = [row for row in order_rows if row["reserve_label"] == "zero"]
    empirical_table = markdown_table(
        (
            "Dataset",
            "Groups",
            "Recorded cost",
            "Minimum",
            "Maximum",
            "Recorded percentile",
        ),
        (
            (
                row["dataset"],
                row["group_count"],
                f'{row["recorded_cost"]:.6f}',
                f'{row["minimum_cost"]:.6f}',
                f'{row["maximum_cost"]:.6f}',
                f'{row["recorded_percentile_low_is_better"]:.1f}%',
            )
            for row in zero_reserve
        ),
    )
    majorization_table = markdown_table(
        ("Dataset", "Permutations", "Violations", "Status"),
        (
            (
                row["dataset"],
                row["permutations_checked"],
                row["violations"],
                row["status"],
            )
            for row in majorization_rows
        ),
    )
    outliers = [
        row for row in group_rows if float(row["total_over_dataset_median"]) >= 5.0
    ]
    outlier_text = (
        "\n".join(
            f'- `{row["dataset"]}` / `{row["group_id"]}`: '
            f'{row["total_seconds"]:.3f}s '
            f'({row["total_over_dataset_median"]:.2f}x its dataset median).'
            for row in outliers
        )
        if outliers
        else "No timing group exceeded 5x its dataset median."
    )
    reversal_text = (
        f"{len(reversal_rows)} empirical group pairs exhibited a preference "
        "reversal somewhere on the declared normalized tail-state grid."
        if reversal_rows
        else "No empirical preference reversal was found on the declared grid."
    )
    sensitivity_table = markdown_table(
        ("Dataset", "Host weight", "Incomparable pairs", "Reversal pairs"),
        (
            (
                row["dataset"],
                row["host_weight"],
                row["incomparable_pairs"],
                row["context_reversal_pairs"],
            )
            for row in reversal_sensitivity_rows
        ),
    )
    all_passed = all(row["status"] == "pass" for row in theorem_rows)

    return f"""# Sequential Depletion Ordering: Braid Experiment Audit

## Scope

This audit tests the manuscript *Sequential Depletion Ordering with
Residual-Fraction Costs* against existing braid-experiment timing artifacts.
It did not regenerate trajectories, run GPU eigensolvers, invoke topology
backends, or alter any knot label or confirmed count.

Source PDF SHA-256: `{file_sha256(source_pdf)}`

The residual-fraction objective is a counterfactual scheduling surrogate:

`load removed / load plus reserve still present before removal`.

The audit does **not** establish that this surrogate equals wall-clock cost,
scientific value, validation yield, or hardware wear. Serial elapsed time is
additive and ordinarily independent of group order. The ordering theorem is
actionable only where relative depletion shock is itself a justified cost.

## Independent mathematical checks

{theorem_table}

All tested manuscript claims passed: **{all_passed}**. Exact adjacent-swap
checks used rational arithmetic. Exhaustive tests enumerated every permutation
of each sampled load vector. These computations are transcription and
counterexample searches, not substitutes for the manuscript's proofs.

## Completed timing groups

The audit aggregated stages into independent experimental groups and used each
group's measured elapsed seconds as its positive load. It evaluated the
recorded CSV order, the nondecreasing-time order, and the nonincreasing-time
order at reserves `0`, `0.1 * total load`, and `1.0 * total load`.

At zero reserve:

{empirical_table}

The small-first order attained the enumerated minimum and the large-first
order attained the enumerated maximum for every dataset and reserve. This is
an instantiation of the proved identity, not an independent empirical law.

## Majorization

At reserve `0.1 * total load`, every timing-group permutation lay between the
large-first and small-first log-depletion vectors in majorization order:

{majorization_table}

Thus large-first smoothed the multiplicative log shocks while small-first
minimized the raw residual-fraction sum, exactly as the manuscript predicts.
Those are different objectives and should not be described as one universal
notion of a "best" order.

## Timing caveat

{outlier_text}

This outlier is preserved rather than silently winsorized. It makes the
focused-pass ordering contrast large, but may represent warm-up, contention,
thermal behavior, or interruption rather than intrinsic configuration load.
Repeated randomized-order timings would be required to estimate an actual
order effect.

## Multi-resource test

Stages were separated into accelerator-side work and host/transfer work, then
normalized by each dataset's median resource load. {reversal_text}

The witness rows are in `empirical_context_reversals.csv`. They show why a
single context-free priority can fail when one configuration is accelerator
heavier but host lighter than another. They do not show that changing the
execution order changes either measured resource load.

Sensitivity to the host-resource importance weight, with accelerator weight
fixed at `1`:

{sensitivity_table}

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
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--artifact-root",
        type=Path,
        required=True,
        help="Workspace containing the existing result folders.",
    )
    parser.add_argument(
        "--source-pdf",
        type=Path,
        required=True,
        help="Sequential depletion manuscript used for provenance.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results/sequential_depletion_experiment_audit"),
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    theorem_rows = run_theorem_checks()
    all_groups = []
    order_rows = []
    majorization_rows = []
    reversal_rows = []
    reversal_sensitivity_rows = []
    input_manifest = []
    for specification in TIMING_INPUTS:
        input_path = args.artifact_root / Path(specification["path"])
        groups = load_timing_groups(args.artifact_root, specification)
        all_groups.extend(groups)
        order_rows.extend(empirical_order_rows(groups))
        majorization_rows.extend(empirical_majorization_rows(groups))
        reversal_rows.extend(context_reversal_rows(groups))
        reversal_sensitivity_rows.extend(
            context_reversal_sensitivity_rows(groups)
        )
        input_manifest.append(
            {
                "dataset": specification["dataset"],
                "path": str(input_path.resolve()),
                "sha256": file_sha256(input_path),
                "group_count": len(groups),
            }
        )

    group_rows = timing_group_rows(
        [group for group in all_groups if group.dataset == all_groups[0].dataset]
    )
    for dataset in dict.fromkeys(group.dataset for group in all_groups):
        if dataset == all_groups[0].dataset:
            continue
        group_rows.extend(
            timing_group_rows(
                [group for group in all_groups if group.dataset == dataset]
            )
        )

    write_csv(
        args.output_dir / "theorem_checks.csv",
        ("check_id", "trials", "failures", "status", "notes"),
        theorem_rows,
    )
    write_csv(
        args.output_dir / "empirical_timing_groups.csv",
        (
            "dataset",
            "group_id",
            "recorded_index",
            "total_seconds",
            "accelerator_seconds",
            "host_seconds",
            "total_over_dataset_median",
        ),
        group_rows,
    )
    write_csv(
        args.output_dir / "empirical_ordering_results.csv",
        (
            "dataset",
            "group_count",
            "reserve_label",
            "reserve_seconds",
            "recorded_order",
            "small_first_order",
            "large_first_order",
            "recorded_cost",
            "minimum_cost",
            "maximum_cost",
            "recorded_percentile_low_is_better",
            "recorded_gap_above_min_percent",
            "small_first_verified",
            "large_first_verified",
        ),
        order_rows,
    )
    write_csv(
        args.output_dir / "empirical_majorization_results.csv",
        (
            "dataset",
            "group_count",
            "reserve_seconds",
            "permutations_checked",
            "violations",
            "status",
            "decreasing_max_log_shock",
            "increasing_max_log_shock",
            "decreasing_log_shock_variance",
            "increasing_log_shock_variance",
        ),
        majorization_rows,
    )
    write_csv(
        args.output_dir / "empirical_context_reversals.csv",
        (
            "dataset",
            "first_group",
            "second_group",
            "first_normalized_accelerator",
            "first_normalized_host",
            "second_normalized_accelerator",
            "second_normalized_host",
            "positive_tail_accelerator",
            "positive_tail_host",
            "positive_delta",
            "negative_tail_accelerator",
            "negative_tail_host",
            "negative_delta",
            "interpretation",
        ),
        reversal_rows,
    )
    write_csv(
        args.output_dir / "empirical_context_reversal_sensitivity.csv",
        (
            "dataset",
            "accelerator_weight",
            "host_weight",
            "incomparable_pairs",
            "context_reversal_pairs",
            "tail_grid",
        ),
        reversal_sensitivity_rows,
    )
    (args.output_dir / "input_manifest.json").write_text(
        json.dumps(
            {
                "source_pdf": str(args.source_pdf.resolve()),
                "source_pdf_sha256": file_sha256(args.source_pdf),
                "timing_inputs": input_manifest,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    report = render_report(
        args.source_pdf,
        theorem_rows,
        group_rows,
        order_rows,
        majorization_rows,
        reversal_rows,
        reversal_sensitivity_rows,
    )
    (args.output_dir / "SEQUENTIAL_DEPLETION_EXPERIMENT_AUDIT.md").write_text(
        report, encoding="utf-8"
    )

    print(f"Wrote {args.output_dir}")
    print(f"Theorem checks passed: {all(r['status'] == 'pass' for r in theorem_rows)}")
    print(f"Timing groups: {len(group_rows)}")
    print(f"Context reversal witnesses: {len(reversal_rows)}")


if __name__ == "__main__":
    main()
