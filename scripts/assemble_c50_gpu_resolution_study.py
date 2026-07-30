"""Assemble the adaptive-resolution C50 GPU study.

This script selects the highest declared optimization resolution for each q
from the bounded runs. It reports sampled upper-construction diagnostics only.
"""

from __future__ import annotations

import csv
import json
from math import log
from pathlib import Path
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "results" / "c50_gpu_resolution_study"

SOURCES: tuple[tuple[str, str, Callable[[int], bool]], ...] = (
    (
        "pilot",
        "results/c50_gpu_isotopy_pilot/c50_gpu_isotopy_summary.csv",
        lambda q: q in {4, 7, 10, 13},
    ),
    (
        "extended_q",
        "results/c50_gpu_isotopy_extended_q/c50_gpu_isotopy_summary.csv",
        lambda q: q in {16, 19, 25},
    ),
    (
        "high_q_refinement",
        "results/c50_gpu_isotopy_high_q_refinement/"
        "c50_gpu_isotopy_summary.csv",
        lambda q: q == 31,
    ),
    (
        "ultra_q_refinement",
        "results/c50_gpu_isotopy_ultra_q_refinement/"
        "c50_gpu_isotopy_summary.csv",
        lambda q: q in {37, 43, 49},
    ),
)

EXPECTED_Q = (4, 7, 10, 13, 16, 19, 25, 31, 37, 43, 49)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return [dict(row) for row in csv.DictReader(handle)]


def log_log_slope(rows: list[dict[str, Any]], key: str) -> float:
    x_values = [log(float(row["q"])) for row in rows]
    y_values = [log(float(row[key])) for row in rows]
    x_mean = sum(x_values) / len(x_values)
    y_mean = sum(y_values) / len(y_values)
    numerator = sum(
        (x - x_mean) * (y - y_mean)
        for x, y in zip(x_values, y_values)
    )
    denominator = sum((x - x_mean) ** 2 for x in x_values)
    return numerator / denominator


def resolution_label(ratio: float) -> str:
    if ratio <= 1.02:
        return "stable_within_2pct"
    if ratio <= 1.05:
        return "moderate_2_to_5pct"
    return "sensitive_over_5pct"


def assemble() -> list[dict[str, Any]]:
    selected: dict[int, dict[str, Any]] = {}
    for tier, relative_path, include in SOURCES:
        path = ROOT / relative_path
        for raw in read_csv(path):
            q = int(raw["q"])
            if not include(q):
                continue
            correction = float(raw["candidate_resolution_increase_ratio"])
            row: dict[str, Any] = {
                "q": q,
                "source_tier": tier,
                "source_csv": relative_path,
                "restarts": int(raw["restarts"]),
                "optimization_samples": int(raw["samples"]),
                "validation_samples": int(raw["validation_samples"]),
                "iterations": int(raw["iterations"]),
                "layers": int(raw["layers"]),
                "standard_sampled_distortion": float(
                    raw["validation_standard_sampled_distortion"]
                ),
                "candidate_sampled_distortion": float(
                    raw["validation_candidate_sampled_distortion"]
                ),
                "standard_over_candidate_ratio": float(
                    raw["validation_baseline_over_candidate_ratio"]
                ),
                "candidate_resolution_increase_ratio": correction,
                "candidate_resolution_increase_percent": 100 * (
                    correction - 1
                ),
                "resolution_label": resolution_label(correction),
                "best_candidate_aspect_ratio": float(
                    raw["best_candidate_aspect_ratio"]
                ),
                "fixed_axis_winding_diagnostic": float(
                    raw["best_sampled_axis_winding"]
                ),
                "fixed_axis_winding_equals_q": abs(
                    float(raw["best_sampled_axis_winding"]) - q
                )
                <= 0.01,
                "min_axis_radius": float(raw["best_min_axis_radius"]),
                "min_nonlocal_chord": float(
                    raw["best_min_nonlocal_chord"]
                ),
                "optimization_seconds": float(raw["optimization_seconds"]),
                "peak_cuda_memory_allocated_bytes": int(
                    raw["peak_cuda_memory_allocated_bytes"]
                ),
                "analytic_isotopy_family": True,
                "sampled_only_not_certified_distortion": True,
            }
            if q in selected:
                raise ValueError(f"duplicate selected q={q}")
            selected[q] = row

    if tuple(sorted(selected)) != EXPECTED_Q:
        raise ValueError(
            f"selected q values {tuple(sorted(selected))} != {EXPECTED_Q}"
        )
    return [selected[q] for q in EXPECTED_Q]


def main() -> None:
    rows = assemble()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = OUTPUT_DIR / "c50_gpu_resolution_study.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    high_rows = [row for row in rows if int(row["q"]) >= 16]
    summary = {
        "q_values": [row["q"] for row in rows],
        "selected_candidate_count": len(rows),
        "total_optimized_candidates_across_source_runs": (
            24 * 4 + 128 * 7 + 64 * 4 + 16 * 3
        ),
        "combined_standard_log_log_slope": log_log_slope(
            rows, "standard_sampled_distortion"
        ),
        "combined_candidate_log_log_slope": log_log_slope(
            rows, "candidate_sampled_distortion"
        ),
        "q_ge_16_standard_log_log_slope": log_log_slope(
            high_rows, "standard_sampled_distortion"
        ),
        "q_ge_16_candidate_log_log_slope": log_log_slope(
            high_rows, "candidate_sampled_distortion"
        ),
        "maximum_improvement_ratio": max(
            row["standard_over_candidate_ratio"] for row in rows
        ),
        "maximum_improvement_q": max(
            rows, key=lambda row: row["standard_over_candidate_ratio"]
        )["q"],
        "resolution_sensitive_q": [
            row["q"]
            for row in rows
            if row["resolution_label"] == "sensitive_over_5pct"
        ],
        "interpretation": (
            "adaptive sampled upper-construction evidence; no certified "
            "continuous distortion and no proof or disproof of C50"
        ),
    }
    (OUTPUT_DIR / "c50_gpu_resolution_scaling.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
