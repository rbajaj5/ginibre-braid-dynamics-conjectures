"""GPU search for low sampled distortion inside certified isotopy families."""

from __future__ import annotations

import argparse
import csv
import json
from math import gcd, log
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
from typing import Any

import torch

from src.c50_gpu_isotopy import (
    apply_ambient_diffeomorphism,
    curve_diagnostics,
    sampled_distortion,
    standard_torus_points,
    standard_torus_points_from_gap,
)


ROOT = Path(__file__).resolve().parent


def nvidia_smi_output() -> str:
    try:
        completed = subprocess.run(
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
    output = completed.stdout.strip() or completed.stderr.strip()
    return output or f"nvidia-smi exited {completed.returncode}"


def synchronize(device: torch.device) -> None:
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def device_audit(output_dir: Path) -> tuple[torch.device, dict[str, Any]]:
    cuda_available = bool(torch.cuda.is_available())
    report: dict[str, Any] = {
        "python_executable": sys.executable,
        "python_version": platform.python_version(),
        "torch_version": torch.__version__,
        "torch_cuda_is_available": cuda_available,
        "torch_cuda_version": torch.version.cuda,
        "selected_device": "cuda:0" if cuda_available else "unavailable",
        "dtype": "torch.float32",
        "nvidia_smi": nvidia_smi_output(),
        "uses_gpu_acceleration": cuda_available,
        "optimization_backend": "PyTorch CUDA autograd",
        "scientific_role": "sampled upper-bound/counterexample search only",
    }
    if cuda_available:
        report.update(
            {
                "gpu_name": torch.cuda.get_device_name(0),
                "gpu_capability": list(torch.cuda.get_device_capability(0)),
                "gpu_memory_total_bytes": int(
                    torch.cuda.get_device_properties(0).total_memory
                ),
            }
        )
    else:
        report.update(
            {
                "gpu_name": "",
                "gpu_capability": [],
                "gpu_memory_total_bytes": 0,
            }
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "device_report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    (output_dir / "device_report.txt").write_text(
        "\n".join(f"{key}: {value}" for key, value in report.items()) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report, indent=2), flush=True)
    if not cuda_available:
        raise RuntimeError(
            "CUDA is unavailable; this GPU branch does not fall back to CPU"
        )
    return torch.device("cuda:0"), report


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return [dict(row) for row in csv.DictReader(handle)]


def restore_csv_types(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Restore scalar CSV values needed by resumed reporting."""

    restored: list[dict[str, Any]] = []
    for row in rows:
        typed: dict[str, Any] = {}
        for key, value in row.items():
            if key.endswith("_json"):
                typed[key] = value
                continue
            if value == "True":
                typed[key] = True
                continue
            if value == "False":
                typed[key] = False
                continue
            try:
                typed[key] = int(value)
                continue
            except ValueError:
                pass
            try:
                typed[key] = float(value)
                continue
            except ValueError:
                typed[key] = value
        restored.append(typed)
    return restored


def mode_defaults(args: argparse.Namespace) -> dict[str, Any]:
    if args.smoke:
        return {
            "mode": "smoke",
            "q_values": [4],
            "restarts": 6,
            "samples": 256,
            "iterations": 25,
            "layers": 2,
            "learning_rate": 0.035,
            "output_dir": ROOT / "results" / "c50_gpu_isotopy_smoke",
        }
    if args.extended_q:
        return {
            "mode": "extended_q",
            "q_values": [16, 19, 25, 31, 37, 43, 49],
            "restarts": 128,
            "samples": 1024,
            "iterations": 300,
            "layers": 6,
            "learning_rate": 0.02,
            "output_dir": ROOT / "results" / "c50_gpu_isotopy_extended_q",
        }
    return {
        "mode": "pilot",
        "q_values": [4, 7, 10, 13],
        "restarts": 24,
        "samples": 512,
        "iterations": 120,
        "layers": 4,
        "learning_rate": 0.025,
        "output_dir": ROOT / "results" / "c50_gpu_isotopy_pilot",
    }


def resolve_config(args: argparse.Namespace) -> dict[str, Any]:
    config = mode_defaults(args)
    for name in (
        "restarts",
        "samples",
        "iterations",
        "layers",
        "learning_rate",
    ):
        value = getattr(args, name)
        if value is not None:
            config[name] = value
    if args.q:
        config["q_values"] = args.q
    if args.output_dir is not None:
        config["output_dir"] = args.output_dir
    return config


def tensor_values(tensor: torch.Tensor) -> list[float]:
    return [float(value) for value in tensor.detach().cpu().tolist()]


def log_log_slope(rows: list[dict[str, Any]], value_key: str) -> float:
    """Return the least-squares slope of log(value) against log(q)."""

    x_values = [log(float(row["q"])) for row in rows]
    y_values = [log(float(row[value_key])) for row in rows]
    x_mean = sum(x_values) / len(x_values)
    y_mean = sum(y_values) / len(y_values)
    numerator = sum(
        (x - x_mean) * (y - y_mean)
        for x, y in zip(x_values, y_values)
    )
    denominator = sum((x - x_mean) ** 2 for x in x_values)
    return numerator / denominator


def optimize_one_q(
    *,
    q: int,
    config: dict[str, Any],
    device: torch.device,
    seed: int,
    pair_chunk: int,
    softmax_beta: float,
    progress_rows: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any], dict[str, Any]]:
    p = 3
    if gcd(p, q) != 1:
        raise ValueError(f"T(3,{q}) is not a knot")
    dtype = torch.float32
    samples = int(config["samples"])
    restarts = int(config["restarts"])
    layers = int(config["layers"])
    iterations = int(config["iterations"])
    learning_rate = float(config["learning_rate"])
    minor_radius = 1.0
    coordinate_scale = 3.0

    generator = torch.Generator(device=device)
    generator.manual_seed(seed + 1009 * q)
    fixed_aspect_standard = standard_torus_points(
        p,
        q,
        2.0,
        minor_radius,
        samples,
        device=device,
        dtype=dtype,
    ).unsqueeze(0)
    if not fixed_aspect_standard.is_cuda:
        raise RuntimeError("standard curve tensor is not on CUDA")
    with torch.no_grad():
        fixed_aspect_distortion, _ = sampled_distortion(
            fixed_aspect_standard, pair_chunk=pair_chunk
        )
        gap_grid = torch.logspace(
            -2,
            1,
            steps=64,
            device=device,
            dtype=dtype,
        )
        aspect_scan_points = standard_torus_points_from_gap(
            p, q, gap_grid, samples
        )
        aspect_scan_distortion, _ = sampled_distortion(
            aspect_scan_points, pair_chunk=pair_chunk
        )
        baseline_index = int(
            torch.argmin(aspect_scan_distortion).item()
        )
        baseline_gap = float(gap_grid[baseline_index].item())
        baseline_distortion = aspect_scan_distortion[baseline_index]
        standard = aspect_scan_points[baseline_index : baseline_index + 1]
        baseline_diagnostics = curve_diagnostics(standard)

    initial_log_gaps = torch.linspace(
        torch.log(torch.tensor(0.02, device=device, dtype=dtype)),
        torch.log(torch.tensor(5.0, device=device, dtype=dtype)),
        steps=restarts,
        device=device,
        dtype=dtype,
    )
    permutation = torch.randperm(
        restarts, generator=generator, device=device
    )
    log_major_minor_gap = torch.nn.Parameter(
        initial_log_gaps[permutation].clone()
    )
    standard_batch = standard_torus_points_from_gap(
        p, q, torch.exp(log_major_minor_gap), samples
    )
    with torch.no_grad():
        if not torch.isfinite(standard_batch).all():
            raise RuntimeError("nonfinite standard aspect initialization")

    log_scales = torch.nn.Parameter(
        0.04
        * torch.randn(
            (restarts, 3),
            generator=generator,
            device=device,
            dtype=dtype,
        )
    )
    shear_parameters = torch.nn.Parameter(
        0.04
        * torch.randn(
            (restarts, layers, 9),
            generator=generator,
            device=device,
            dtype=dtype,
        )
    )
    optimizer = torch.optim.Adam(
        (log_major_minor_gap, log_scales, shear_parameters),
        lr=learning_rate,
    )
    best_distortions = torch.full(
        (restarts,), torch.inf, device=device, dtype=dtype
    )
    best_log_scales = torch.zeros_like(log_scales)
    best_shear_parameters = torch.zeros_like(shear_parameters)
    best_log_major_minor_gap = torch.zeros_like(log_major_minor_gap)

    synchronize(device)
    start_time = time.perf_counter()
    for iteration in range(iterations):
        optimizer.zero_grad(set_to_none=True)
        base_points = standard_torus_points_from_gap(
            p, q, torch.exp(log_major_minor_gap), samples
        )
        transformed = apply_ambient_diffeomorphism(
            base_points,
            log_scales,
            shear_parameters,
            coordinate_scale=coordinate_scale,
        )
        if not transformed.is_cuda:
            raise RuntimeError("transformed curve tensor left CUDA")
        exact, smooth = sampled_distortion(
            transformed,
            pair_chunk=pair_chunk,
            softmax_beta=softmax_beta,
        )
        assert smooth is not None
        with torch.no_grad():
            improved = exact < best_distortions
            best_distortions = torch.where(
                improved, exact, best_distortions
            )
            best_log_scales[improved] = log_scales[improved]
            best_shear_parameters[improved] = shear_parameters[improved]
            best_log_major_minor_gap[improved] = (
                log_major_minor_gap[improved]
            )
        regularizer = 0.001 * (
            log_scales.square().mean(dim=1)
            + shear_parameters.square().mean(dim=(1, 2))
        ) + 0.00001 * log_major_minor_gap.square()
        loss = (smooth + regularizer).mean()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(
            (log_major_minor_gap, log_scales, shear_parameters), max_norm=20
        )
        optimizer.step()
        with torch.no_grad():
            log_major_minor_gap.clamp_(-4.6051702, 2.3025851)
            log_scales.clamp_(-1.5, 1.5)
            shear_parameters.clamp_(-2.5, 2.5)

        should_log = (
            iteration == 0
            or (iteration + 1) % max(1, iterations // 5) == 0
            or iteration + 1 == iterations
        )
        if should_log:
            synchronize(device)
            elapsed = time.perf_counter() - start_time
            progress = {
                "q": q,
                "iteration": iteration + 1,
                "iterations": iterations,
                "best_sampled_distortion": float(
                    best_distortions.min().item()
                ),
                "mean_sampled_distortion": float(exact.mean().item()),
                "baseline_sampled_distortion": float(
                    baseline_distortion.item()
                ),
                "loss": float(loss.item()),
                "elapsed_seconds": elapsed,
                "cuda_memory_allocated_bytes": int(
                    torch.cuda.memory_allocated(device)
                ),
                "cuda_memory_reserved_bytes": int(
                    torch.cuda.memory_reserved(device)
                ),
            }
            progress_rows.append(progress)
            print(
                f"q={q} iteration={iteration + 1}/{iterations} "
                f"best={progress['best_sampled_distortion']:.6f} "
                f"baseline={progress['baseline_sampled_distortion']:.6f} "
                f"elapsed={elapsed:.2f}s",
                flush=True,
            )

    synchronize(device)
    optimization_seconds = time.perf_counter() - start_time
    with torch.no_grad():
        current_base_points = standard_torus_points_from_gap(
            p, q, torch.exp(log_major_minor_gap), samples
        )
        current_points = apply_ambient_diffeomorphism(
            current_base_points,
            log_scales,
            shear_parameters,
            coordinate_scale=coordinate_scale,
        )
        current_distortion, _ = sampled_distortion(
            current_points, pair_chunk=pair_chunk
        )
        improved = current_distortion < best_distortions
        best_log_major_minor_gap[improved] = log_major_minor_gap[improved]
        best_log_scales[improved] = log_scales[improved]
        best_shear_parameters[improved] = shear_parameters[improved]
        best_base_points = standard_torus_points_from_gap(
            p, q, torch.exp(best_log_major_minor_gap), samples
        )
        final_points = apply_ambient_diffeomorphism(
            best_base_points,
            best_log_scales,
            best_shear_parameters,
            coordinate_scale=coordinate_scale,
        )
        final_distortion, _ = sampled_distortion(
            final_points, pair_chunk=pair_chunk
        )
        final_diagnostics = curve_diagnostics(final_points)

    distortions = tensor_values(final_distortion)
    baseline_value = float(baseline_distortion.item())
    fixed_aspect_value = float(fixed_aspect_distortion.item())
    gap_values = tensor_values(torch.exp(best_log_major_minor_gap))
    scale_rows = best_log_scales.detach().cpu().tolist()
    shear_rows = best_shear_parameters.detach().cpu().tolist()
    diagnostic_values = {
        key: tensor_values(value)
        for key, value in final_diagnostics.items()
    }
    run_rows: list[dict[str, Any]] = []
    for restart in range(restarts):
        run_rows.append(
            {
                "mode": config["mode"],
                "p": p,
                "q": q,
                "restarts": restarts,
                "restart_id": restart,
                "samples": samples,
                "iterations": iterations,
                "layers": layers,
                "seed": seed + 1009 * q,
                "major_radius": 1 + gap_values[restart],
                "minor_radius": minor_radius,
                "major_minor_gap": gap_values[restart],
                "major_to_minor_ratio": 1 + gap_values[restart],
                "fixed_R2_r1_sampled_distortion": fixed_aspect_value,
                "best_standard_aspect_gap": baseline_gap,
                "baseline_sampled_distortion": baseline_value,
                "final_sampled_distortion": distortions[restart],
                "baseline_over_final_ratio": (
                    baseline_value / distortions[restart]
                ),
                "total_length": diagnostic_values["total_length"][restart],
                "diameter": diagnostic_values["diameter"][restart],
                "sampled_axis_action": diagnostic_values[
                    "sampled_axis_action"
                ][restart],
                "sampled_axis_winding": diagnostic_values[
                    "sampled_axis_winding"
                ][restart],
                "sampled_action_bound": diagnostic_values[
                    "sampled_action_bound"
                ][restart],
                "min_axis_radius": diagnostic_values[
                    "min_axis_radius"
                ][restart],
                "min_nonlocal_chord": diagnostic_values[
                    "min_nonlocal_chord"
                ][restart],
                "finite_curve": bool(
                    torch.isfinite(final_points[restart]).all().item()
                ),
                "analytic_isotopy_family": True,
                "sampled_only_not_certified_distortion": True,
                "log_scales_json": json.dumps(scale_rows[restart]),
                "shear_parameters_json": json.dumps(shear_rows[restart]),
            }
        )

    best_index = min(range(restarts), key=distortions.__getitem__)
    validation_samples = 4 * samples
    with torch.no_grad():
        validation_gap = torch.exp(
            best_log_major_minor_gap[best_index : best_index + 1]
        )
        validation_base = standard_torus_points_from_gap(
            p, q, validation_gap, validation_samples
        )
        validation_candidate = apply_ambient_diffeomorphism(
            validation_base,
            best_log_scales[best_index : best_index + 1],
            best_shear_parameters[best_index : best_index + 1],
            coordinate_scale=coordinate_scale,
        )
        validation_distortion, _ = sampled_distortion(
            validation_candidate, pair_chunk=pair_chunk
        )
        validation_standard = standard_torus_points(
            p,
            q,
            1 + baseline_gap,
            1,
            validation_samples,
            device=device,
            dtype=dtype,
        ).unsqueeze(0)
        validation_baseline_distortion, _ = sampled_distortion(
            validation_standard, pair_chunk=pair_chunk
        )
    validation_value = float(validation_distortion.item())
    validation_baseline_value = float(
        validation_baseline_distortion.item()
    )
    summary = {
        "mode": config["mode"],
        "p": p,
        "q": q,
        "restarts": restarts,
        "samples": samples,
        "iterations": iterations,
        "layers": layers,
        "fixed_R2_r1_sampled_distortion": fixed_aspect_value,
        "best_standard_aspect_gap": baseline_gap,
        "best_standard_aspect_ratio": 1 + baseline_gap,
        "baseline_sampled_distortion": baseline_value,
        "best_restart_id": best_index,
        "best_sampled_distortion": distortions[best_index],
        "validation_samples": validation_samples,
        "validation_standard_sampled_distortion": (
            validation_baseline_value
        ),
        "validation_candidate_sampled_distortion": validation_value,
        "validation_baseline_over_candidate_ratio": (
            validation_baseline_value / validation_value
        ),
        "candidate_resolution_increase_ratio": (
            validation_value / distortions[best_index]
        ),
        "best_candidate_gap": gap_values[best_index],
        "best_candidate_aspect_ratio": 1 + gap_values[best_index],
        "baseline_over_best_ratio": (
            baseline_value / distortions[best_index]
        ),
        "best_sampled_axis_action": diagnostic_values[
            "sampled_axis_action"
        ][best_index],
        "standard_sampled_axis_action": float(
            baseline_diagnostics["sampled_axis_action"].item()
        ),
        "best_sampled_axis_winding": diagnostic_values[
            "sampled_axis_winding"
        ][best_index],
        "best_sampled_action_bound": diagnostic_values[
            "sampled_action_bound"
        ][best_index],
        "best_min_axis_radius": diagnostic_values["min_axis_radius"][
            best_index
        ],
        "best_min_nonlocal_chord": diagnostic_values[
            "min_nonlocal_chord"
        ][best_index],
        "optimization_seconds": optimization_seconds,
        "peak_cuda_memory_allocated_bytes": int(
            torch.cuda.max_memory_allocated(device)
        ),
    }
    timing = {
        "mode": config["mode"],
        "q": q,
        "restarts": restarts,
        "samples": samples,
        "iterations": iterations,
        "optimization_seconds": optimization_seconds,
        "candidate_iterations_per_second": (
            restarts * iterations / optimization_seconds
        ),
        "peak_cuda_memory_allocated_bytes": int(
            torch.cuda.max_memory_allocated(device)
        ),
    }
    return run_rows, summary, timing


def write_report(
    path: Path,
    *,
    config: dict[str, Any],
    device_report: dict[str, Any],
    summaries: list[dict[str, Any]],
    timings: list[dict[str, Any]],
) -> None:
    total_seconds = sum(float(row["optimization_seconds"]) for row in timings)
    standard_slope = (
        log_log_slope(
            summaries, "validation_standard_sampled_distortion"
        )
        if len(summaries) >= 2
        else float("nan")
    )
    candidate_slope = (
        log_log_slope(
            summaries, "validation_candidate_sampled_distortion"
        )
        if len(summaries) >= 2
        else float("nan")
    )
    lines = [
        "# C50 GPU Ambient-Isotopy Search",
        "",
        "## Scope",
        "",
        "This is a GPU search for low sampled distortion in explicit",
        "ambient-isotopy families of `T(3,q)`. It is not a proof or",
        "disproof of C50. Vertex-pair sampled distortion can underestimate",
        "the continuous-curve supremum.",
        "",
        "## GPU Audit",
        "",
        f"- CUDA used: `{device_report['torch_cuda_is_available']}`",
        f"- GPU: `{device_report['gpu_name']}`",
        f"- Torch: `{device_report['torch_version']}`",
        f"- CUDA runtime: `{device_report['torch_cuda_version']}`",
        f"- Dtype: `{device_report['dtype']}`",
        f"- Total optimization time: `{total_seconds:.3f}` seconds",
        "",
        "## Topology Control",
        "",
        "Every candidate is obtained from the standard torus knot by",
        "positive diagonal scaling followed by triangular smooth shears.",
        "Each shear changes one coordinate by a function of the other two",
        "and has an explicit reverse shear. Scaling coefficients from zero",
        "to their learned values gives an ambient isotopy. Thus topology is",
        "controlled analytically, not inferred from sampled clearance.",
        "The script asserts that standard and transformed curve tensors",
        "remain CUDA tensors.",
        "",
        "## Results",
        "",
        f"| q | best standard delta {config['samples']} -> "
        f"{4 * int(config['samples'])} (R/r) | "
        f"best deformed delta {config['samples']} -> "
        f"{4 * int(config['samples'])} (R/r) | "
        f"improvement at {4 * int(config['samples'])} | "
        "axis action: standard -> best | axis winding | min chord |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in summaries:
        lines.append(
            f"| {row['q']} "
            f"| {row['baseline_sampled_distortion']:.6f} -> "
            f"{row['validation_standard_sampled_distortion']:.6f} "
            f"({row['best_standard_aspect_ratio']:.4f}) "
            f"| {row['best_sampled_distortion']:.6f} -> "
            f"{row['validation_candidate_sampled_distortion']:.6f} "
            f"({row['best_candidate_aspect_ratio']:.4f}) "
            f"| {row['validation_baseline_over_candidate_ratio']:.4f}x "
            f"| {row['standard_sampled_axis_action']:.6f} -> "
            f"{row['best_sampled_axis_action']:.6f} "
            f"| {row['best_sampled_axis_winding']:.6f} "
            f"| {row['best_min_nonlocal_chord']:.6f} |"
        )
    if len(summaries) >= 2:
        scaling_lines = [
            "",
            f"Across these {len(summaries)} pilot values only, the",
            "descriptive log-log slope is "
            f"`{standard_slope:.4f}` for the aspect-scanned standard",
            f"controls and `{candidate_slope:.4f}` for the deformed",
            "candidates. This finite optimizer does not establish an",
            "asymptotic exponent.",
        ]
    else:
        scaling_lines = [
            "",
            "A scaling fit is omitted because this mode contains one",
            "`q` value.",
        ]
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "A lower sampled value is evidence that the standard embedding",
            "is not optimal inside this finite diffeomorphism family. It is",
            "not a certified upper bound until all point pairs are bounded.",
            "Failure to find a lower value is not a lower-bound theorem.",
            "The baseline is the best of a 64-point logarithmic scan over",
            "`(R-r)/r` from `0.01` through `10`, rather than a fixed 2:1",
            "torus alone.",
            "",
            "The fixed-axis action is recorded to test T63's limitation.",
            "It may change because the angular one-form is not closed and",
            "the learned ambient diffeomorphism need not preserve the",
            "original axis. This is diagnostic evidence about the method,",
            "not about the knot invariant.",
            *scaling_lines,
            "",
            "## Configuration",
            "",
            "```json",
            json.dumps(
                {
                    key: str(value) if isinstance(value, Path) else value
                    for key, value in config.items()
                },
                indent=2,
            ),
            "```",
            "",
            "## Decision Rule",
            "",
            "- Use promising candidates to design symbolic or certified",
            "  geometric constructions.",
            "- Do not change C50's status from this search.",
            "- Do not describe sampled minima as minimal distortion.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--smoke", action="store_true")
    mode.add_argument("--pilot", action="store_true")
    mode.add_argument("--extended-q", action="store_true")
    parser.add_argument("--q", type=int, action="append")
    parser.add_argument("--restarts", type=int)
    parser.add_argument("--samples", type=int)
    parser.add_argument("--iterations", type=int)
    parser.add_argument("--layers", type=int)
    parser.add_argument("--learning-rate", type=float)
    parser.add_argument("--pair-chunk", type=int, default=64)
    parser.add_argument("--softmax-beta", type=float, default=12.0)
    parser.add_argument("--seed", type=int, default=20260727)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--resume", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = resolve_config(args)
    output_dir = Path(config["output_dir"])
    if args.overwrite and args.resume:
        raise ValueError("--overwrite and --resume are mutually exclusive")
    if (
        output_dir.exists()
        and any(output_dir.iterdir())
        and not args.overwrite
        and not args.resume
    ):
        raise FileExistsError(
            f"{output_dir} is nonempty; pass --overwrite or --resume"
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    device, report = device_audit(output_dir)
    torch.manual_seed(args.seed)
    torch.cuda.manual_seed_all(args.seed)
    torch.backends.cuda.matmul.allow_tf32 = False

    run_rows: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    timings: list[dict[str, Any]] = []
    progress_rows: list[dict[str, Any]] = []
    if args.resume:
        run_rows = restore_csv_types(
            read_csv(output_dir / "c50_gpu_isotopy_runs.csv")
        )
        summaries = restore_csv_types(
            read_csv(output_dir / "c50_gpu_isotopy_summary.csv")
        )
        timings = restore_csv_types(
            read_csv(output_dir / "c50_gpu_isotopy_timing.csv")
        )
        progress_rows = restore_csv_types(
            read_csv(output_dir / "c50_gpu_isotopy_progress.csv")
        )
    completed_q = {int(row["q"]) for row in summaries}
    print(f"configuration={json.dumps(config, default=str)}", flush=True)
    if completed_q:
        print(
            f"resume completed_q={sorted(completed_q)} "
            f"preserved_rows={len(run_rows)}",
            flush=True,
        )

    for q in config["q_values"]:
        if int(q) in completed_q:
            print(f"skip completed q={q}", flush=True)
            continue
        torch.cuda.reset_peak_memory_stats(device)
        q_rows, summary, timing = optimize_one_q(
            q=int(q),
            config=config,
            device=device,
            seed=args.seed,
            pair_chunk=args.pair_chunk,
            softmax_beta=args.softmax_beta,
            progress_rows=progress_rows,
        )
        run_rows.extend(q_rows)
        summaries.append(summary)
        timings.append(timing)
        write_csv(output_dir / "c50_gpu_isotopy_runs.csv", run_rows)
        write_csv(output_dir / "c50_gpu_isotopy_summary.csv", summaries)
        write_csv(output_dir / "c50_gpu_isotopy_progress.csv", progress_rows)
        write_csv(output_dir / "c50_gpu_isotopy_timing.csv", timings)
        write_report(
            output_dir / "C50_GPU_ISOTOPY_SEARCH_REPORT.md",
            config=config,
            device_report=report,
            summaries=summaries,
            timings=timings,
        )
        print(
            f"checkpoint q={q} rows={len(run_rows)} output={output_dir}",
            flush=True,
        )

    print(
        f"complete mode={config['mode']} q_count={len(summaries)} "
        f"rows={len(run_rows)}",
        flush=True,
    )


if __name__ == "__main__":
    main()
