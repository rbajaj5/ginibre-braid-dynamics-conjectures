"""CUDA audit of naive multiscale GFF vector-field visualizations.

The computed paths are smooth ODE trajectories in finite spectral
truncations.  They are deliberately labelled as visualization probes, not
Miller--Sheffield imaginary-geometry flow lines.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import platform
import subprocess
import sys
import time
from typing import Any

import torch

from src.imaginary_geometry_multiscale import (
    adjacent_scale_diagnostics,
    integrate_mollified_flow,
    nested_periodic_gff,
    pairwise_winding_diagnostics,
)


ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "results" / "imaginary_geometry_multiscale_audit"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=64)
    parser.add_argument("--grid-size", type=int, default=128)
    parser.add_argument("--cutoffs", default="8,16,32,48")
    parser.add_argument("--steps", type=int, default=384)
    parser.add_argument("--step-size", type=float, default=0.0025)
    parser.add_argument("--chi", type=float, default=1.0)
    parser.add_argument("--angle-spread", type=float, default=0.45)
    parser.add_argument("--random-seed", type=int, default=20260727)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def synchronize() -> None:
    torch.cuda.synchronize()


def nvidia_smi() -> str:
    try:
        result = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,driver_version,memory.total,memory.used,"
                "utilization.gpu",
                "--format=csv,noheader",
            ],
            check=False,
            capture_output=True,
            text=True,
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return f"unavailable: {type(exc).__name__}: {exc}"
    return result.stdout.strip() or result.stderr.strip()


def device_audit(output_dir: Path) -> dict[str, Any]:
    available = bool(torch.cuda.is_available())
    report: dict[str, Any] = {
        "python_executable": sys.executable,
        "python_version": platform.python_version(),
        "torch_version": torch.__version__,
        "torch_cuda_is_available": available,
        "torch_cuda_version": torch.version.cuda,
        "selected_device": "cuda:0" if available else "unavailable",
        "gpu_name": torch.cuda.get_device_name(0) if available else "",
        "gpu_capability": (
            list(torch.cuda.get_device_capability(0)) if available else []
        ),
        "dtype": "torch.float32",
        "nvidia_smi": nvidia_smi(),
        "uses_gpu_acceleration": available,
        "gff_backend": "torch.fft.rfft2/irfft2 on CUDA",
        "flow_backend": "batched midpoint ODE integration on CUDA",
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "device_report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    (output_dir / "device_report.md").write_text(
        "# Device Report\n\n"
        + "\n".join(f"- **{key}:** `{value}`" for key, value in report.items())
        + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report, indent=2), flush=True)
    if not available:
        raise RuntimeError("CUDA is unavailable; no CPU fallback is allowed")
    return report


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else float("nan")


def quantile(values: list[float], probability: float) -> float:
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = probability * (len(ordered) - 1)
    lower = int(index)
    upper = min(lower + 1, len(ordered) - 1)
    weight = index - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def create_visualization(
    path: Path,
    fields: dict[int, torch.Tensor],
    paths: dict[int, torch.Tensor],
) -> str:
    try:
        import matplotlib.pyplot as plt
        import numpy as np
    except ImportError as exc:
        return f"unavailable: {type(exc).__name__}: {exc}"

    cutoffs = tuple(fields)
    figure, axes = plt.subplots(
        2,
        2,
        figsize=(11, 10),
        squeeze=False,
        layout="constrained",
    )
    for axis, cutoff in zip(axes.flat, cutoffs):
        field = fields[cutoff][0].detach().cpu().numpy()
        axis.imshow(field, origin="lower", extent=(0, 1, 0, 1), cmap="coolwarm")
        trajectory = paths[cutoff][0].detach().cpu().numpy() % 1.0
        for line_index, color in enumerate(("black", "gold", "lime")):
            line = trajectory[:, line_index].copy()
            jumps = np.linalg.norm(np.diff(line, axis=0), axis=1) > 0.5
            line[1:][jumps] = np.nan
            axis.plot(line[:, 0], line[:, 1], color=color, linewidth=1.5)
            axis.scatter(
                line[0, 0],
                line[0, 1],
                color=color,
                edgecolor="white",
                s=24,
                zorder=3,
            )
        axis.set_title(f"Spectral cutoff {cutoff}")
        axis.set_xlim(0, 1)
        axis.set_ylim(0, 1)
        axis.set_aspect("equal")
    figure.suptitle(
        "Mollified-GFF ODE visualization (not imaginary-geometry flow lines)",
        fontsize=13,
    )
    figure.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(figure)
    return "written"


def build_report(
    *,
    output_dir: Path,
    args: argparse.Namespace,
    device: dict[str, Any],
    flow_rows: list[dict[str, Any]],
    stability_rows: list[dict[str, Any]],
    timing_rows: list[dict[str, Any]],
    visualization_status: str,
) -> None:
    cutoffs = sorted({int(row["spectral_cutoff"]) for row in flow_rows})
    scale_lines = []
    for cutoff in cutoffs:
        rows = [row for row in flow_rows if int(row["spectral_cutoff"]) == cutoff]
        scale_lines.append(
            "| {cutoff} | {field_std:.4f} | {winding:.4f} | {clearance:.4f} |".format(
                cutoff=cutoff,
                field_std=mean([float(row["field_std"]) for row in rows]),
                winding=mean(
                    [float(row["total_absolute_pair_winding"]) for row in rows]
                ),
                clearance=mean(
                    [float(row["minimum_pair_clearance"]) for row in rows]
                ),
            )
        )

    stability_lines = []
    all_stable: list[bool] = []
    for coarse, fine in zip(cutoffs, cutoffs[1:]):
        rows = [
            row
            for row in stability_rows
            if int(row["coarse_cutoff"]) == coarse
            and int(row["fine_cutoff"]) == fine
        ]
        stable = [row["discrete_scale_stable_probe"] is True for row in rows]
        all_stable.extend(stable)
        stability_lines.append(
            "| {coarse}->{fine} | {winding:.4f} | {trajectory:.4f} | "
            "{stable_count}/{count} ({fraction:.3f}) |".format(
                coarse=coarse,
                fine=fine,
                winding=mean(
                    [float(row["maximum_pair_winding_delta"]) for row in rows]
                ),
                trajectory=mean(
                    [float(row["trajectory_rms_delta"]) for row in rows]
                ),
                stable_count=sum(stable),
                count=len(stable),
                fraction=sum(stable) / len(stable) if stable else float("nan"),
            )
        )

    fine_pair = [
        row
        for row in stability_rows
        if int(row["fine_cutoff"]) == cutoffs[-1]
    ]
    fine_stable_count = sum(
        row["discrete_scale_stable_probe"] is True for row in fine_pair
    )
    fine_stable_fraction = fine_stable_count / len(fine_pair)
    fine_winding_delta = [
        float(row["maximum_pair_winding_delta"]) for row in fine_pair
    ]
    stable_by_seed: dict[int, list[bool]] = {}
    for row in stability_rows:
        stable_by_seed.setdefault(int(row["seed_index"]), []).append(
            row["discrete_scale_stable_probe"] is True
        )
    all_refinements_stable = sum(
        all(values) for values in stable_by_seed.values()
    )
    certified_count = sum(
        row["clearance_homotopy_certificate"] is True
        for row in stability_rows
    )
    stable_clearances = [
        float(row["coarse_minimum_pair_clearance"])
        for row in stability_rows
        if row["discrete_scale_stable_probe"] is True
    ]
    unstable_clearances = [
        float(row["coarse_minimum_pair_clearance"])
        for row in stability_rows
        if row["discrete_scale_stable_probe"] is False
    ]
    total_elapsed = sum(float(row["elapsed_seconds"]) for row in timing_rows)

    report = f"""# Imaginary-Geometry Multiscale Discretization Audit

## Scope

This branch tests a deliberately naive visualization construction:

1. draw one periodic Gaussian field realization on a `{args.grid_size} x {args.grid_size}` grid;
2. reveal the same Fourier realization through nested spectral cutoffs;
3. form the smooth vector field
   `exp(i(h_cutoff / chi + theta))`;
4. integrate three ordinary midpoint-ODE trajectories; and
5. measure pair-angle change and stability under refinement.

This is **not** a construction of Miller--Sheffield imaginary-geometry flow
lines.  The continuum GFF is a random distribution rather than a pointwise
function.  Imaginary-geometry flow lines are defined by a GFF--SLE coupling,
not by taking an undocumented pixel limit of these ODE paths.

The periodic spectral field is itself a controlled proxy: each realization is
scaled once so that its finest truncation has unit spatial standard deviation.
That normalization is useful for a bounded refinement audit, but it is not a
canonical continuum-GFF normalization or the boundary-value problem in the
imaginary-geometry papers.

## GPU Audit

- CUDA used: `{device["torch_cuda_is_available"]}`
- GPU: `{device["gpu_name"]}`
- GFF backend: `{device["gff_backend"]}`
- Flow backend: `{device["flow_backend"]}`
- Seeds: `{args.seeds}`
- Cutoffs: `{cutoffs}`
- Steps per path: `{args.steps}`
- Total recorded CUDA-stage time: `{total_elapsed:.3f}` seconds
- Visualization: `{visualization_status}`

## Scale Diagnostics

| Cutoff | Mean field std | Mean total absolute pair winding | Mean minimum pair clearance |
|---:|---:|---:|---:|
{chr(10).join(scale_lines)}

The pair-winding values above are open-trajectory angle changes.  They are not
integer braid coordinates because the trajectories were not conditioned to
return to their initial configuration.

## Adjacent-Scale Stability

The descriptive gate `discrete_scale_stable_probe` requires both:

- maximum pair-winding change at most `0.25` turn; and
- trajectory RMS change at most `0.10` unit-square length.

These thresholds are diagnostics, not convergence criteria from the
imaginary-geometry literature.

| Refinement | Mean max winding delta | Mean trajectory RMS delta | Stable probes |
|---|---:|---:|---:|
{chr(10).join(stability_lines)}

At the finest `{cutoffs[-2]}->{cutoffs[-1]}` refinement,
`{fine_stable_count}/{len(fine_pair)}` realizations
(`{fine_stable_fraction:.3f}`) pass this descriptive gate.  The median and
90th percentile maximum pair-winding changes are
`{quantile(fine_winding_delta, 0.5):.4f}` and
`{quantile(fine_winding_delta, 0.9):.4f}`.
Across the complete refinement ladder, `{all_refinements_stable}/{len(stable_by_seed)}`
realizations pass at every adjacent scale.

## Exact Clearance Certificate

For relative paths `z` and `z_tilde`, let

```text
rho   = inf_t |z(t)|,
delta = sup_t |z_tilde(t)-z(t)|.
```

If `delta < rho`, the straight-line homotopy between the paths avoids the
origin.  Closed relative paths therefore have the same integer winding.
For open relative paths, compatible continuous arguments obey

```text
|Delta arg(z_tilde)-Delta arg(z)| / (2 pi)
    <= asin(delta/rho) / pi.
```

The implementation applies the strongest common `delta` and weakest `rho`
across all three pairs.  It certifies `{certified_count}/{len(stability_rows)}`
adjacent-scale comparisons.  Failure to certify is inconclusive; it says only
that this sufficient tube is too large relative to clearance.

The arbitrary stability gate also exposes the expected near-collision
sensitivity.  Mean coarse clearance is `{mean(stable_clearances):.4f}` for
passing comparisons and `{mean(unstable_clearances):.4f}` for failing
comparisons.  This is descriptive finite-sample evidence, not a limit law.

## Interpretation

The useful multiscale object is the **stability profile**, not any one
rendered path.  A feature seen at one cutoff but lost at the next is a
discretization artifact for purposes of this branch.  Even a feature that
passes every finite gate remains only a `discrete_regularization_stable_probe`.

There is also a categorical obstruction to identifying this ODE with
imaginary geometry.  For a smooth vector field, same-angle integral curves
obey ordinary ODE uniqueness.  In Miller--Sheffield imaginary geometry,
same-angle flow lines started at different points merge upon intersection,
while different-angle paths have specific crossing and bouncing rules.
Finite smoothing changes the interaction law itself.

Accordingly:

- the pictures are instructive discrete probability visualizations;
- pairwise winding is a useful multiscale descriptor;
- no row is a continuum SLE claim;
- no row is a braid-group or knot classification;
- no apparent stability result is promoted to a theorem.

## Literature Boundary

- Miller and Sheffield, *Imaginary Geometry I: Interacting SLEs*,
  <https://arxiv.org/abs/1201.1496>.
- Miller and Sheffield, *Imaginary Geometry IV: Interior Rays,
  Whole-Plane Reversibility, and Space-Filling Trees*,
  <https://arxiv.org/abs/1302.4738>.
- Sheffield, *Gaussian Free Fields for Mathematicians*,
  <https://arxiv.org/abs/math/0312099>.
- Schramm and Sheffield, *Contour Lines of the Two-Dimensional Discrete
  Gaussian Free Field*, <https://arxiv.org/abs/math/0605337>.
- Schramm and Sheffield, *A Contour Line of the Continuum Gaussian Free
  Field*, <https://arxiv.org/abs/1008.2447>.

I did not locate a primary source connecting a specific Geoffrey Grimmett
endorsement directly to imaginary geometry.  His work and texts strongly
support discrete probability as a serious mathematical laboratory, but this
report does not turn that general methodological affinity into a quotation or
an attribution that was not verified.

## Decision

Keep the layer as a multiscale visualization and falsification tool.  A future
continuum-facing branch should compare an observable whose discrete-to-SLE
convergence is actually established, rather than treating smoothed-field ODE
trajectories as imaginary-geometry paths.
"""
    (output_dir / "IMAGINARY_GEOMETRY_MULTISCALE_AUDIT.md").write_text(
        report, encoding="utf-8"
    )


def main() -> None:
    args = parse_args()
    if args.seeds < 1:
        raise ValueError("--seeds must be positive")
    cutoffs = tuple(int(value) for value in args.cutoffs.split(","))
    if tuple(sorted(set(cutoffs))) != cutoffs:
        raise ValueError("--cutoffs must be strictly increasing")

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    device_report = device_audit(output_dir)
    device = torch.device("cuda:0")
    dtype = torch.float32
    generator = torch.Generator(device=device).manual_seed(args.random_seed)

    synchronize()
    start = time.perf_counter()
    white = torch.randn(
        (args.seeds, args.grid_size, args.grid_size),
        generator=generator,
        device=device,
        dtype=dtype,
    )
    fields = nested_periodic_gff(white, cutoffs)
    synchronize()
    field_elapsed = time.perf_counter() - start
    print(f"generated nested fields in {field_elapsed:.3f}s", flush=True)

    starts = torch.tensor(
        ((0.43, 0.50), (0.50, 0.50), (0.57, 0.50)),
        device=device,
        dtype=dtype,
    )
    offsets = torch.tensor(
        (-args.angle_spread, 0.0, args.angle_spread),
        device=device,
        dtype=dtype,
    )

    flow_rows: list[dict[str, Any]] = []
    stability_rows: list[dict[str, Any]] = []
    timing_rows: list[dict[str, Any]] = [
        {
            "stage": "nested_gff_generation",
            "spectral_cutoff": "",
            "elapsed_seconds": field_elapsed,
        }
    ]
    paths: dict[int, torch.Tensor] = {}
    diagnostics_by_cutoff: dict[int, dict[str, torch.Tensor]] = {}
    for cutoff in cutoffs:
        synchronize()
        start = time.perf_counter()
        path = integrate_mollified_flow(
            fields[cutoff],
            starts,
            offsets,
            chi=args.chi,
            steps=args.steps,
            step_size=args.step_size,
        )
        diagnostics = pairwise_winding_diagnostics(path)
        synchronize()
        elapsed = time.perf_counter() - start
        paths[cutoff] = path
        diagnostics_by_cutoff[cutoff] = diagnostics
        timing_rows.append(
            {
                "stage": "flow_integration_and_diagnostics",
                "spectral_cutoff": cutoff,
                "elapsed_seconds": elapsed,
            }
        )
        field_stds = fields[cutoff].std(dim=(-2, -1)).detach().cpu().tolist()
        windings = diagnostics["pair_winding"].detach().cpu().tolist()
        totals = (
            diagnostics["total_absolute_pair_winding"].detach().cpu().tolist()
        )
        clearances = diagnostics["minimum_clearance"].detach().cpu().tolist()
        finite = diagnostics["finite"].detach().cpu().tolist()
        for seed_index in range(args.seeds):
            flow_rows.append(
                {
                    "seed_index": seed_index,
                    "batch_random_seed": args.random_seed,
                    "grid_size": args.grid_size,
                    "spectral_cutoff": cutoff,
                    "chi": args.chi,
                    "angle_spread": args.angle_spread,
                    "steps": args.steps,
                    "step_size": args.step_size,
                    "field_std": field_stds[seed_index],
                    "pair_winding_01": windings[seed_index][0],
                    "pair_winding_02": windings[seed_index][1],
                    "pair_winding_12": windings[seed_index][2],
                    "total_absolute_pair_winding": totals[seed_index],
                    "minimum_pair_clearance": clearances[seed_index],
                    "finite": bool(finite[seed_index]),
                    "trajectory_status": "mollified_gff_ode_probe",
                    "imaginary_geometry_flow_line": False,
                    "braid_or_knot_classification": False,
                }
            )
        print(
            f"cutoff={cutoff} integrated {args.seeds}x3 paths in {elapsed:.3f}s",
            flush=True,
        )

    for coarse, fine in zip(cutoffs, cutoffs[1:]):
        diagnostics = adjacent_scale_diagnostics(paths[coarse], paths[fine])
        values = {
            key: tensor.detach().cpu().tolist()
            for key, tensor in diagnostics.items()
        }
        for seed_index in range(args.seeds):
            winding_delta = values["maximum_pair_winding_delta"][seed_index]
            trajectory_delta = values["trajectory_rms_delta"][seed_index]
            stability_rows.append(
                {
                    "seed_index": seed_index,
                    "batch_random_seed": args.random_seed,
                    "coarse_cutoff": coarse,
                    "fine_cutoff": fine,
                    "maximum_pair_winding_delta": winding_delta,
                    "mean_pair_winding_delta": values[
                        "mean_pair_winding_delta"
                    ][seed_index],
                    "trajectory_rms_delta": trajectory_delta,
                    "endpoint_rms_delta": values["endpoint_rms_delta"][
                        seed_index
                    ],
                    "maximum_relative_pair_deviation": values[
                        "maximum_relative_pair_deviation"
                    ][seed_index],
                    "coarse_minimum_pair_clearance": values[
                        "coarse_minimum_pair_clearance"
                    ][seed_index],
                    "clearance_homotopy_certificate": values[
                        "clearance_homotopy_certificate"
                    ][seed_index],
                    "certified_open_winding_bound_turns": values[
                        "certified_open_winding_bound_turns"
                    ][seed_index],
                    "winding_tolerance": 0.25,
                    "trajectory_rms_tolerance": 0.10,
                    "discrete_scale_stable_probe": (
                        winding_delta <= 0.25 and trajectory_delta <= 0.10
                    ),
                    "continuum_convergence_claim": False,
                }
            )

    write_csv(output_dir / "multiscale_flow_rows.csv", flow_rows)
    write_csv(output_dir / "multiscale_scale_stability.csv", stability_rows)
    write_csv(output_dir / "multiscale_gpu_timing.csv", timing_rows)

    summary_rows: list[dict[str, Any]] = []
    for cutoff in cutoffs:
        rows = [row for row in flow_rows if int(row["spectral_cutoff"]) == cutoff]
        summary_rows.append(
            {
                "row_type": "cutoff",
                "coarse_cutoff": "",
                "fine_cutoff": cutoff,
                "row_count": len(rows),
                "mean_field_std": mean(
                    [float(row["field_std"]) for row in rows]
                ),
                "mean_total_absolute_pair_winding": mean(
                    [float(row["total_absolute_pair_winding"]) for row in rows]
                ),
                "mean_minimum_pair_clearance": mean(
                    [float(row["minimum_pair_clearance"]) for row in rows]
                ),
                "mean_maximum_pair_winding_delta": "",
                "mean_trajectory_rms_delta": "",
                "discrete_scale_stable_count": "",
                "discrete_scale_stable_fraction": "",
                "clearance_certificate_count": "",
                "clearance_certificate_fraction": "",
            }
        )
    for coarse, fine in zip(cutoffs, cutoffs[1:]):
        rows = [
            row
            for row in stability_rows
            if int(row["coarse_cutoff"]) == coarse
            and int(row["fine_cutoff"]) == fine
        ]
        stable_count = sum(
            row["discrete_scale_stable_probe"] is True for row in rows
        )
        certificate_count = sum(
            row["clearance_homotopy_certificate"] is True for row in rows
        )
        summary_rows.append(
            {
                "row_type": "refinement",
                "coarse_cutoff": coarse,
                "fine_cutoff": fine,
                "row_count": len(rows),
                "mean_field_std": "",
                "mean_total_absolute_pair_winding": "",
                "mean_minimum_pair_clearance": "",
                "mean_maximum_pair_winding_delta": mean(
                    [float(row["maximum_pair_winding_delta"]) for row in rows]
                ),
                "mean_trajectory_rms_delta": mean(
                    [float(row["trajectory_rms_delta"]) for row in rows]
                ),
                "discrete_scale_stable_count": stable_count,
                "discrete_scale_stable_fraction": stable_count / len(rows),
                "clearance_certificate_count": certificate_count,
                "clearance_certificate_fraction": certificate_count / len(rows),
            }
        )
    write_csv(output_dir / "multiscale_summary.csv", summary_rows)

    visualization_status = create_visualization(
        output_dir / "mollified_flow_scale_examples.png",
        fields,
        paths,
    )
    build_report(
        output_dir=output_dir,
        args=args,
        device=device_report,
        flow_rows=flow_rows,
        stability_rows=stability_rows,
        timing_rows=timing_rows,
        visualization_status=visualization_status,
    )
    print(f"wrote audit artifacts to {output_dir}", flush=True)


if __name__ == "__main__":
    main()
