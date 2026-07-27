"""CUDA sweep for clearance-weighted multiscale winding sensitivity."""

from __future__ import annotations

import argparse
import csv
import json
from math import sqrt
from pathlib import Path
import time
from typing import Any

import torch

from src.imaginary_geometry_multiscale import (
    adjacent_scale_diagnostics,
    frozen_path_increment_sensitivity,
    integrate_mollified_flow,
    nested_periodic_gff,
)


ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "results" / "imaginary_geometry_clearance_sensitivity"


def parse_float_tuple(text: str) -> tuple[float, ...]:
    values = tuple(float(value) for value in text.split(","))
    if not values:
        raise ValueError("at least one value is required")
    return values


def parse_int_tuple(text: str) -> tuple[int, ...]:
    values = tuple(int(value) for value in text.split(","))
    if not values:
        raise ValueError("at least one value is required")
    return values


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--seeds", type=int, default=512)
    parser.add_argument("--grid-size", type=int, default=128)
    parser.add_argument("--cutoffs", default="8,16,32,48")
    parser.add_argument("--steps", type=int, default=384)
    parser.add_argument("--step-size", type=float, default=0.0025)
    parser.add_argument("--chi-values", default="0.7,1.0,1.4")
    parser.add_argument("--angle-spreads", default="0.25,0.45,0.70")
    parser.add_argument("--random-seed", type=int, default=20260728)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else float("nan")


def pearson(first: list[float], second: list[float]) -> float:
    if len(first) != len(second) or len(first) < 2:
        return float("nan")
    first_mean = mean(first)
    second_mean = mean(second)
    numerator = sum(
        (x - first_mean) * (y - second_mean)
        for x, y in zip(first, second)
    )
    first_norm = sqrt(sum((x - first_mean) ** 2 for x in first))
    second_norm = sqrt(sum((y - second_mean) ** 2 for y in second))
    if first_norm == 0 or second_norm == 0:
        return float("nan")
    return numerator / (first_norm * second_norm)


def rank_auc(scores: list[float], labels: list[bool]) -> float:
    """Return tie-aware ROC AUC for a larger-score-positive convention."""

    positives = sum(labels)
    negatives = len(labels) - positives
    if positives == 0 or negatives == 0:
        return float("nan")
    ordered = sorted(enumerate(scores), key=lambda item: item[1])
    ranks = [0.0] * len(scores)
    start = 0
    while start < len(ordered):
        stop = start + 1
        while stop < len(ordered) and ordered[stop][1] == ordered[start][1]:
            stop += 1
        average_rank = 0.5 * ((start + 1) + stop)
        for index in range(start, stop):
            ranks[ordered[index][0]] = average_rank
        start = stop
    positive_rank_sum = sum(
        rank for rank, label in zip(ranks, labels) if label
    )
    return (
        positive_rank_sum - positives * (positives + 1) / 2
    ) / (positives * negatives)


def stratified_rank_auc(
    rows: list[dict[str, Any]],
    *,
    group_fields: tuple[str, ...],
) -> float:
    """Return concordance restricted to pairs in the same declared stratum."""

    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for row in rows:
        key = tuple(row[field] for field in group_fields)
        grouped.setdefault(key, []).append(row)
    weighted_auc = 0.0
    comparable_pairs = 0
    for group in grouped.values():
        scores = [
            float(row["integrated_frozen_path_angular_rate_bound"])
            for row in group
        ]
        labels = [
            row["descriptive_instability_probe"] is True for row in group
        ]
        positives = sum(labels)
        negatives = len(labels) - positives
        if positives == 0 or negatives == 0:
            continue
        pair_count = positives * negatives
        weighted_auc += rank_auc(scores, labels) * pair_count
        comparable_pairs += pair_count
    if comparable_pairs == 0:
        return float("nan")
    return weighted_auc / comparable_pairs


def summarize_rows(
    rows: list[dict[str, Any]],
    *,
    group_fields: tuple[str, ...],
) -> list[dict[str, Any]]:
    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    for row in rows:
        key = tuple(row[field] for field in group_fields)
        grouped.setdefault(key, []).append(row)

    output: list[dict[str, Any]] = []
    for key, group in grouped.items():
        scores = [
            float(row["integrated_frozen_path_angular_rate_bound"])
            for row in group
        ]
        winding_deltas = [
            float(row["maximum_pair_winding_delta"]) for row in group
        ]
        labels = [
            row["descriptive_instability_probe"] is True for row in group
        ]
        output.append(
            {
                **dict(zip(group_fields, key)),
                "row_count": len(group),
                "instability_count": sum(labels),
                "instability_fraction": sum(labels) / len(labels),
                "clearance_certificate_count": sum(
                    row["clearance_homotopy_certificate"] is True
                    for row in group
                ),
                "clearance_certificate_fraction": sum(
                    row["clearance_homotopy_certificate"] is True
                    for row in group
                )
                / len(group),
                "mean_maximum_pair_winding_delta": mean(winding_deltas),
                "mean_trajectory_rms_delta": mean(
                    [float(row["trajectory_rms_delta"]) for row in group]
                ),
                "mean_integrated_frozen_path_angular_rate_bound": mean(scores),
                "mean_coarse_minimum_pair_clearance": mean(
                    [
                        float(row["coarse_minimum_pair_clearance"])
                        for row in group
                    ]
                ),
                "sensitivity_auc_for_instability": rank_auc(scores, labels),
                "sensitivity_pearson_vs_winding_delta": pearson(
                    scores, winding_deltas
                ),
            }
        )
    return sorted(output, key=lambda row: tuple(row[field] for field in group_fields))


def create_scatter(
    path: Path,
    rows: list[dict[str, Any]],
) -> str:
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        return f"unavailable: {type(exc).__name__}: {exc}"
    stable = [
        row for row in rows if row["descriptive_instability_probe"] is False
    ]
    unstable = [
        row for row in rows if row["descriptive_instability_probe"] is True
    ]
    figure, axis = plt.subplots(figsize=(9, 6), layout="constrained")
    for group, label, color, alpha in (
        (stable, "descriptively stable", "#2468b4", 0.25),
        (unstable, "instability probe", "#bd2d28", 0.65),
    ):
        axis.scatter(
            [
                max(
                    float(row["integrated_frozen_path_angular_rate_bound"]),
                    1e-8,
                )
                for row in group
            ],
            [
                max(float(row["maximum_pair_winding_delta"]), 1e-8)
                for row in group
            ],
            s=10,
            alpha=alpha,
            label=label,
            color=color,
            edgecolors="none",
        )
    axis.set_xscale("log")
    axis.set_yscale("log")
    axis.set_xlabel("Frozen-path integrated angular-rate bound")
    axis.set_ylabel("Observed maximum pair-winding delta (turns)")
    axis.set_title("Fine-scale sensitivity versus adjacent-cutoff winding change")
    axis.legend()
    figure.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(figure)
    return "written"


def build_report(
    *,
    output_dir: Path,
    args: argparse.Namespace,
    rows: list[dict[str, Any]],
    refinement_summary: list[dict[str, Any]],
    config_summary: list[dict[str, Any]],
    timings: list[dict[str, Any]],
    peak_memory_bytes: int,
    visualization_status: str,
) -> None:
    finite_auc = [
        row
        for row in refinement_summary
        if row["sensitivity_auc_for_instability"]
        == row["sensitivity_auc_for_instability"]
    ]
    if finite_auc:
        best_auc = max(
            finite_auc, key=lambda row: row["sensitivity_auc_for_instability"]
        )
        worst_auc = min(
            finite_auc, key=lambda row: row["sensitivity_auc_for_instability"]
        )
        auc_extrema_text = (
            "The strongest refinement-level AUC is "
            f"`{best_auc['sensitivity_auc_for_instability']:.4f}` at "
            f"`chi={best_auc['chi']}`, angle spread "
            f"`{best_auc['angle_spread']}`, and cutoff "
            f"`{best_auc['coarse_cutoff']}->{best_auc['fine_cutoff']}`. "
            "The weakest finite AUC is "
            f"`{worst_auc['sensitivity_auc_for_instability']:.4f}` at "
            f"`chi={worst_auc['chi']}`, angle spread "
            f"`{worst_auc['angle_spread']}`, and cutoff "
            f"`{worst_auc['coarse_cutoff']}->{worst_auc['fine_cutoff']}`."
        )
    else:
        auc_extrema_text = (
            "No refinement group contained both descriptive classes, so "
            "refinement-level AUC extrema are not estimable in this run."
        )
    all_scores = [
        float(row["integrated_frozen_path_angular_rate_bound"]) for row in rows
    ]
    all_labels = [
        row["descriptive_instability_probe"] is True for row in rows
    ]
    all_winding = [
        float(row["maximum_pair_winding_delta"]) for row in rows
    ]
    pooled_auc = rank_auc(all_scores, all_labels)
    config_stratified_auc = stratified_rank_auc(
        rows, group_fields=("chi", "angle_spread")
    )
    refinement_stratified_auc = stratified_rank_auc(
        rows,
        group_fields=(
            "chi",
            "angle_spread",
            "coarse_cutoff",
            "fine_cutoff",
        ),
    )
    total_seconds = sum(float(row["elapsed_seconds"]) for row in timings)
    config_lines = []
    for row in config_summary:
        config_lines.append(
            "| {chi} | {spread} | {fail:.3f} | {cert:.3f} | "
            "{auc:.3f} | {corr:.3f} |".format(
                chi=row["chi"],
                spread=row["angle_spread"],
                fail=row["instability_fraction"],
                cert=row["clearance_certificate_fraction"],
                auc=row["sensitivity_auc_for_instability"],
                corr=row["sensitivity_pearson_vs_winding_delta"],
            )
        )

    report = f"""# CUDA Imaginary-Geometry Clearance Sensitivity

## Question

Does a fine-scale field increment, weighted by the pair clearance along a
coarse trajectory, predict when an open pair-winding descriptor changes under
the next spectral refinement?

This is a finite diagnostic for mollified periodic-GFF ODE paths.  It is not a
simulation of Miller--Sheffield flow lines and is not a continuum theorem.

## CUDA Computation

- Shared Gaussian samples: `{args.seeds}`
- Grid: `{args.grid_size} x {args.grid_size}`
- Spectral cutoffs: `{args.cutoffs}`
- `chi` values: `{args.chi_values}`
- Angle spreads: `{args.angle_spreads}`
- ODE steps: `{args.steps}`
- Adjacent-scale rows: `{len(rows)}`
- Peak allocated CUDA memory: `{peak_memory_bytes / 2**20:.1f} MiB`
- Recorded CUDA-stage time: `{total_seconds:.3f}` seconds
- Scatter plot: `{visualization_status}`

The Gaussian realizations are paired across every `chi` and angle-spread
configuration.  FFT synthesis, path integration, field sampling, and
fine-scale sensitivity evaluation all run on CUDA tensors.  Only CSV/report
assembly and plotting occur after transfer to CPU.

## Sensitivity Score

Along each coarse trajectory, both the coarse and fine vector fields are
evaluated at the same positions.  For each pair, the added relative velocity
is divided by current pair clearance and integrated in time.  This is a
frozen-path angular-rate bound:

```text
S = integral max_(i<j)
      |Delta v_i(t)-Delta v_j(t)| / |x_i(t)-x_j(t)| dt.
```

It is a local susceptibility score, not the exact T64 homotopy certificate.
It ignores the later divergence of the two trajectories.

## Aggregate Result

Across all configurations and refinements:

- descriptive instability fraction: `{sum(all_labels) / len(all_labels):.4f}`;
- pooled score AUC for that label: `{pooled_auc:.4f}`;
- AUC restricted within each `chi`/angle configuration:
  `{config_stratified_auc:.4f}`;
- AUC restricted within each configuration and refinement:
  `{refinement_stratified_auc:.4f}`;
- score correlation with maximum winding change:
  `{pearson(all_scores, all_winding):.4f}`.

An AUC of `0.5` is chance ranking and `1.0` is perfect ranking.  This audit
uses the same data to define and evaluate the diagnostic, so even a strong AUC
is exploratory rather than out-of-sample validation.

The stratified values are the scientifically relevant ones.  The larger
pooled AUC is confounded by parameter regime: low `chi` raises both the score
and the instability frequency.  Once comparisons are restricted to the same
configuration and refinement, the score has only weak ranking power.

## Configuration Summary

| chi | Angle spread | Instability fraction | Certificate fraction | Score AUC | Score/winding correlation |
|---:|---:|---:|---:|---:|---:|
{chr(10).join(config_lines)}

{auc_extrema_text}

## Interpretation

The exact T64 certificate remains the only topological guarantee in this
branch.  The new score asks where added fine-scale field structure is amplified
by small pair clearance.  The stratified result says the current scalar score
mostly separates rough parameter regimes and is only a weak within-regime
predictor.  It should not yet drive adaptive mesh allocation by itself.

No result here establishes:

- convergence to an imaginary-geometry flow line;
- a braid-group element for these open paths;
- a knot invariant;
- statistical universality; or
- predictive validity on independently generated configurations.

## Decision

Retain the score only as a negative-control CUDA observable.  A stronger
version should preserve time localization instead of collapsing the whole
path to one scalar, and should combine wavelet-band increments with the exact
clearance tube.  The next mathematically calibrated test should then apply
that continuity diagnostic to discrete-GFF contour lines in the
Schramm--Sheffield SLE4 convergence setting.
"""
    (output_dir / "CUDA_CLEARANCE_SENSITIVITY_REPORT.md").write_text(
        report, encoding="utf-8"
    )


def main() -> None:
    args = parse_args()
    if args.smoke:
        args.seeds = 16
        args.grid_size = 64
        args.cutoffs = "4,8,16,24"
        args.steps = 64
        args.chi_values = "1.0"
        args.angle_spreads = "0.45"
        if args.output_dir == DEFAULT_OUTPUT:
            args.output_dir = (
                ROOT / "results" / "imaginary_geometry_clearance_sensitivity_smoke"
            )
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable; no CPU fallback is allowed")

    cutoffs = parse_int_tuple(args.cutoffs)
    chi_values = parse_float_tuple(args.chi_values)
    angle_spreads = parse_float_tuple(args.angle_spreads)
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    device = torch.device("cuda:0")
    generator = torch.Generator(device=device).manual_seed(args.random_seed)
    torch.cuda.reset_peak_memory_stats()

    metadata = {
        "backend": "PyTorch CUDA",
        "cuda_required": True,
        "gpu": torch.cuda.get_device_name(0),
        "torch_version": torch.__version__,
        "seeds": args.seeds,
        "grid_size": args.grid_size,
        "cutoffs": list(cutoffs),
        "steps": args.steps,
        "chi_values": list(chi_values),
        "angle_spreads": list(angle_spreads),
        "paired_realizations_across_configurations": True,
    }
    (output_dir / "cuda_run_metadata.json").write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )

    torch.cuda.synchronize()
    start = time.perf_counter()
    white = torch.randn(
        (args.seeds, args.grid_size, args.grid_size),
        device=device,
        dtype=torch.float32,
        generator=generator,
    )
    fields = nested_periodic_gff(white, cutoffs)
    torch.cuda.synchronize()
    timings: list[dict[str, Any]] = [
        {
            "stage": "paired_nested_field_generation",
            "chi": "",
            "angle_spread": "",
            "spectral_cutoff": "",
            "elapsed_seconds": time.perf_counter() - start,
        }
    ]
    del white

    starts = torch.tensor(
        ((0.43, 0.50), (0.50, 0.50), (0.57, 0.50)),
        device=device,
        dtype=torch.float32,
    )
    rows: list[dict[str, Any]] = []
    for chi in chi_values:
        for angle_spread in angle_spreads:
            offsets = torch.tensor(
                (-angle_spread, 0.0, angle_spread),
                device=device,
                dtype=torch.float32,
            )
            paths: dict[int, torch.Tensor] = {}
            for cutoff in cutoffs:
                torch.cuda.synchronize()
                start = time.perf_counter()
                paths[cutoff] = integrate_mollified_flow(
                    fields[cutoff],
                    starts,
                    offsets,
                    chi=chi,
                    steps=args.steps,
                    step_size=args.step_size,
                )
                torch.cuda.synchronize()
                elapsed = time.perf_counter() - start
                timings.append(
                    {
                        "stage": "flow_integration",
                        "chi": chi,
                        "angle_spread": angle_spread,
                        "spectral_cutoff": cutoff,
                        "elapsed_seconds": elapsed,
                    }
                )
                print(
                    f"chi={chi} spread={angle_spread} cutoff={cutoff} "
                    f"paths={args.seeds} elapsed={elapsed:.3f}s",
                    flush=True,
                )

            for coarse, fine in zip(cutoffs, cutoffs[1:]):
                torch.cuda.synchronize()
                start = time.perf_counter()
                adjacent = adjacent_scale_diagnostics(
                    paths[coarse], paths[fine]
                )
                sensitivity = frozen_path_increment_sensitivity(
                    fields[coarse],
                    fields[fine],
                    paths[coarse],
                    offsets,
                    chi=chi,
                    step_size=args.step_size,
                )
                torch.cuda.synchronize()
                elapsed = time.perf_counter() - start
                timings.append(
                    {
                        "stage": "adjacent_sensitivity",
                        "chi": chi,
                        "angle_spread": angle_spread,
                        "spectral_cutoff": f"{coarse}->{fine}",
                        "elapsed_seconds": elapsed,
                    }
                )
                adjacent_cpu = {
                    key: value.detach().cpu().tolist()
                    for key, value in adjacent.items()
                }
                sensitivity_cpu = {
                    key: value.detach().cpu().tolist()
                    for key, value in sensitivity.items()
                }
                for seed_index in range(args.seeds):
                    winding_delta = adjacent_cpu[
                        "maximum_pair_winding_delta"
                    ][seed_index]
                    trajectory_delta = adjacent_cpu[
                        "trajectory_rms_delta"
                    ][seed_index]
                    rows.append(
                        {
                            "seed_index": seed_index,
                            "batch_random_seed": args.random_seed,
                            "chi": chi,
                            "angle_spread": angle_spread,
                            "coarse_cutoff": coarse,
                            "fine_cutoff": fine,
                            "maximum_pair_winding_delta": winding_delta,
                            "trajectory_rms_delta": trajectory_delta,
                            "endpoint_rms_delta": adjacent_cpu[
                                "endpoint_rms_delta"
                            ][seed_index],
                            "coarse_minimum_pair_clearance": adjacent_cpu[
                                "coarse_minimum_pair_clearance"
                            ][seed_index],
                            "maximum_relative_pair_deviation": adjacent_cpu[
                                "maximum_relative_pair_deviation"
                            ][seed_index],
                            "clearance_homotopy_certificate": adjacent_cpu[
                                "clearance_homotopy_certificate"
                            ][seed_index],
                            "certified_open_winding_bound_turns": adjacent_cpu[
                                "certified_open_winding_bound_turns"
                            ][seed_index],
                            "mean_absolute_phase_increment": sensitivity_cpu[
                                "mean_absolute_phase_increment"
                            ][seed_index],
                            "maximum_absolute_phase_increment": sensitivity_cpu[
                                "maximum_absolute_phase_increment"
                            ][seed_index],
                            "mean_phase_increment_energy": sensitivity_cpu[
                                "mean_phase_increment_energy"
                            ][seed_index],
                            "integrated_frozen_path_angular_rate_bound": (
                                sensitivity_cpu[
                                    "integrated_frozen_path_angular_rate_bound"
                                ][seed_index]
                            ),
                            "maximum_frozen_path_angular_rate_bound": (
                                sensitivity_cpu[
                                    "maximum_frozen_path_angular_rate_bound"
                                ][seed_index]
                            ),
                            "mean_inverse_pair_clearance": sensitivity_cpu[
                                "mean_inverse_pair_clearance"
                            ][seed_index],
                            "descriptive_instability_probe": (
                                winding_delta > 0.25
                                or trajectory_delta > 0.10
                            ),
                            "continuum_claim": False,
                            "braid_or_knot_classification": False,
                        }
                    )
            del paths

    refinement_summary = summarize_rows(
        rows,
        group_fields=(
            "chi",
            "angle_spread",
            "coarse_cutoff",
            "fine_cutoff",
        ),
    )
    config_summary = summarize_rows(
        rows,
        group_fields=("chi", "angle_spread"),
    )
    write_csv(output_dir / "clearance_sensitivity_rows.csv", rows)
    write_csv(
        output_dir / "clearance_sensitivity_by_refinement.csv",
        refinement_summary,
    )
    write_csv(
        output_dir / "clearance_sensitivity_by_config.csv",
        config_summary,
    )
    write_csv(output_dir / "cuda_timing.csv", timings)
    visualization_status = create_scatter(
        output_dir / "clearance_sensitivity_scatter.png", rows
    )
    peak_memory = torch.cuda.max_memory_allocated()
    build_report(
        output_dir=output_dir,
        args=args,
        rows=rows,
        refinement_summary=refinement_summary,
        config_summary=config_summary,
        timings=timings,
        peak_memory_bytes=peak_memory,
        visualization_status=visualization_status,
    )
    print(
        f"wrote {len(rows)} rows; peak CUDA memory "
        f"{peak_memory / 2**20:.1f} MiB",
        flush=True,
    )


if __name__ == "__main__":
    main()
