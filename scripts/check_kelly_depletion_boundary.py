#!/usr/bin/env python3
"""Verify the mathematical boundary between Kelly growth and depletion order."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
from pathlib import Path
from typing import Sequence


def expected_log_growth(p: float, fraction: float, net_odds: float = 1.0) -> float:
    if not 0.0 <= p <= 1.0:
        raise ValueError("p must lie in [0, 1]")
    if net_odds <= 0.0:
        raise ValueError("net_odds must be positive")
    if not 0.0 <= fraction < 1.0:
        raise ValueError("fraction must lie in [0, 1)")
    return p * math.log1p(net_odds * fraction) + (
        1.0 - p
    ) * math.log1p(-fraction)


def kelly_fraction(p: float, net_odds: float = 1.0) -> float:
    if not 0.0 <= p <= 1.0:
        raise ValueError("p must lie in [0, 1]")
    if net_odds <= 0.0:
        raise ValueError("net_odds must be positive")
    unconstrained = (net_odds * p - (1.0 - p)) / net_odds
    return max(0.0, min(1.0, unconstrained))


def raw_depletion_cost(order: Sequence[float], reserve: float) -> float:
    if reserve < 0:
        raise ValueError("reserve must be nonnegative")
    remaining = reserve + sum(order)
    total = 0.0
    for size in order:
        total += size / remaining
        remaining -= size
    return total


def log_depletion_cost(order: Sequence[float], reserve: float) -> float:
    if reserve <= 0:
        raise ValueError("reserve must be positive")
    remaining = reserve + sum(order)
    total = 0.0
    for size in order:
        after = remaining - size
        total += math.log(remaining / after)
        remaining = after
    return total


def numeric_maximizer(
    p: float,
    net_odds: float,
    grid_size: int = 200_000,
) -> tuple[float, float]:
    best_fraction = 0.0
    best_growth = expected_log_growth(p, 0.0, net_odds)
    for index in range(1, grid_size):
        fraction = index / grid_size
        growth = expected_log_growth(p, fraction, net_odds)
        if growth > best_growth:
            best_fraction = fraction
            best_growth = growth
    return best_fraction, best_growth


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run_checks() -> tuple[dict[str, object], list[dict[str, object]]]:
    optimum_cases = (
        (0.50, 1.0),
        (2.0 / 3.0, 1.0),
        (0.60, 1.5),
        (0.40, 2.0),
    )
    optimum_errors = []
    optimum_rows = []
    for p, net_odds in optimum_cases:
        closed_form = kelly_fraction(p, net_odds)
        numeric, growth = numeric_maximizer(p, net_odds)
        error = abs(closed_form - numeric)
        optimum_errors.append(error)
        optimum_rows.append(
            {
                "true_p": p,
                "estimated_p": p,
                "net_odds": net_odds,
                "kelly_fraction_from_estimate": closed_form,
                "actual_expected_log_growth": growth,
                "scenario": "closed_form_grid_check",
            }
        )

    sizes = (1.0, 2.0, 4.0, 9.0)
    reserve = 1.5
    orders = list(itertools.permutations(sizes))
    raw_costs = [raw_depletion_cost(order, reserve) for order in orders]
    log_costs = [log_depletion_cost(order, reserve) for order in orders]
    telescoped = math.log((reserve + sum(sizes)) / reserve)

    true_p = 0.51
    estimated_probabilities = (0.51, 0.525, 0.55)
    edge_rows = []
    for estimated_p in estimated_probabilities:
        full_fraction = kelly_fraction(estimated_p)
        for multiplier, label in (
            (1.0, "full_estimated_kelly"),
            (0.5, "half_estimated_kelly"),
            (0.25, "quarter_estimated_kelly"),
        ):
            fraction = multiplier * full_fraction
            edge_rows.append(
                {
                    "true_p": true_p,
                    "estimated_p": estimated_p,
                    "net_odds": 1.0,
                    "kelly_fraction_from_estimate": fraction,
                    "actual_expected_log_growth": expected_log_growth(
                        true_p,
                        fraction,
                    ),
                    "scenario": label,
                }
            )

    overbet_row = next(
        row
        for row in edge_rows
        if row["estimated_p"] == 0.55
        and row["scenario"] == "full_estimated_kelly"
    )
    checks = {
        "status": "pass",
        "closed_form_optimum_max_grid_error": max(optimum_errors),
        "grid_resolution": 1.0 / 200_000,
        "depletion_permutations_checked": len(orders),
        "raw_depletion_min": min(raw_costs),
        "raw_depletion_max": max(raw_costs),
        "raw_depletion_order_sensitive": max(raw_costs) > min(raw_costs),
        "log_depletion_min": min(log_costs),
        "log_depletion_max": max(log_costs),
        "log_depletion_spread": max(log_costs) - min(log_costs),
        "telescoped_log_depletion": telescoped,
        "telescoping_max_error": max(
            abs(value - telescoped) for value in log_costs
        ),
        "estimated_p_055_fraction": overbet_row[
            "kelly_fraction_from_estimate"
        ],
        "true_p_051_growth_at_estimated_full_kelly": overbet_row[
            "actual_expected_log_growth"
        ],
        "overbet_fixture_has_negative_growth": (
            overbet_row["actual_expected_log_growth"] < 0.0
        ),
        "claim_scope": (
            "standard Kelly formulas and deterministic boundary fixtures; "
            "no wagering recommendation"
        ),
    }
    if (
        checks["closed_form_optimum_max_grid_error"] > 1.0 / 200_000 + 1e-12
        or checks["telescoping_max_error"] > 1e-12
        or not checks["raw_depletion_order_sensitive"]
        or not checks["overbet_fixture_has_negative_growth"]
    ):
        checks["status"] = "fail"
    return checks, optimum_rows + edge_rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results/kelly_depletion_boundary"),
    )
    args = parser.parse_args()

    checks, rows = run_checks()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "verification.json").write_text(
        json.dumps(checks, indent=2) + "\n",
        encoding="utf-8",
    )
    write_csv(args.output_dir / "estimated_edge_sensitivity.csv", rows)
    print(json.dumps(checks, indent=2))
    if checks["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
