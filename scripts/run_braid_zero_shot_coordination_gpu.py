"""Run the finite OvercookedV2-inspired braid coordination gate on CUDA."""

from __future__ import annotations

import argparse
import csv
import json
import platform
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_zero_shot_coordination import (  # noqa: E402
    coverage_only_success_rate,
    exact_cross_play_rows,
    exact_mean_cross_play_rate,
    ordered_elimination_failure_bound,
    simulate_online_protocol_learning,
)


DEFAULT_OUTPUT = ROOT / "results" / "braid_zero_shot_coordination"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--pair-count", type=int, default=131072)
    parser.add_argument("--episodes", type=int, default=64)
    parser.add_argument("--seed", type=int, default=20260730)
    parser.add_argument("--cpu", action="store_true")
    return parser.parse_args()


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        raise ValueError(f"refusing to write empty CSV: {path}")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def plot_curves(path: Path, rows: list[dict[str, object]]) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    episodes = [int(row["episode"]) for row in rows]
    fixed = [float(row["fixed_cross_play_success"]) for row in rows]
    adaptive = [float(row["adaptive_success"]) for row in rows]
    cumulative = [float(row["adaptive_cumulative_success"]) for row in rows]

    fig, axis = plt.subplots(figsize=(9.5, 5.4), constrained_layout=True)
    axis.plot(episodes, fixed, color="#b42318", label="Fixed private convention")
    axis.plot(episodes, adaptive, color="#006d77", label="Online adaptation")
    axis.plot(
        episodes,
        cumulative,
        color="#4f46e5",
        linestyle="--",
        label="Adaptive cumulative success",
    )
    axis.axhline(0.25, color="#111827", linewidth=1, linestyle=":")
    axis.set_ylim(0, 1.03)
    axis.set_xlabel("Test-time episode")
    axis.set_ylabel("Success rate")
    axis.set_title("Four-action braid protocol cross-play")
    axis.grid(alpha=0.25)
    axis.legend(loc="lower right")
    fig.savefig(path, dpi=180)
    plt.close(fig)


def render_report(
    summary: dict[str, object],
    audit: dict[str, object],
) -> str:
    return f"""# Braid Zero-Shot Coordination GPU Report

Generated: `{datetime.now(timezone.utc).isoformat()}`

## Motivation

The experiment applies the diagnostic distinction in Gessler et al.,
*OvercookedV2* (ICLR 2025): missing state coverage is not the same failure as
incompatible conventions requiring test-time adaptation.

Source: <https://arxiv.org/abs/2503.17821>

Kong, Ram, and Yu show that strong aggregate play need not preserve exact
oracle-optimal trajectories. We therefore count exact signed-generator
agreement and report a worst-case mistake bound, rather than using a looser
task reward.

Exactness source: <https://arxiv.org/abs/2607.08984>

## Exact Results

- action alphabet: `sigma_1, sigma_1^-1, sigma_2, sigma_2^-1`
- exact convention pairs enumerated: **{summary['exact_convention_pairs']}**
- exact mean fixed cross-play success: **{summary['exact_mean_cross_play']:.6f}**
- fully state-augmented grounded success: **1.000000**
- state-augmented private-convention success: **{summary['exact_mean_cross_play']:.6f}**
- sharp online elimination failure bound per partner:
  **{summary['theoretical_failure_bound']}**

Complete state coverage therefore repairs the grounded lookup fixture but does
not repair incompatible private semantics.

## CUDA Experiment

- pairs: **{summary['pair_count']}**
- episodes: **{summary['episodes']}**
- observed mean fixed cross-play success: **{summary['observed_fixed_mean']:.6f}**
- adaptive final-episode oracle consistency: **{summary['adaptive_final_success']:.6f}**
- adaptive cumulative oracle consistency: **{summary['adaptive_cumulative_final']:.6f}**
- maximum adaptive failures for any pair: **{summary['maximum_adaptive_failures']}**

Device: `{audit['device']}`

GPU: `{audit['gpu_name']}`

CUDA available: `{audit['cuda_available']}`

Torch CUDA: `{audit['torch_cuda']}`

Main tensors on CUDA: `{audit['main_tensors_cuda']}`

Elapsed seconds: `{summary['elapsed_seconds']:.3f}`

## Interpretation

This finite experiment reproduces the paper's conceptual boundary in a local
braid-action alphabet. A benchmark that only varies state coverage can mistake
generalization failure for coordination failure. Conversely, exposing every
signal does not solve a private-convention mismatch. Grounding or online
adaptation is required.

This is not an OvercookedV2 replication, a trained MARL result, a braid-group
invariant, or evidence of topological quantum computation.
"""


def main() -> None:
    args = parse_args()
    if args.pair_count < 1 or args.episodes < 1:
        raise ValueError("pair-count and episodes must be positive")
    if args.cpu:
        device = torch.device("cpu")
    else:
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA is required unless --cpu is passed")
        device = torch.device("cuda:0")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    exact_rows = exact_cross_play_rows(4)
    coverage_rows = [
        {
            "covered_actions": covered,
            "action_count": 4,
            "grounded_success_rate": coverage_only_success_rate(covered, 4),
        }
        for covered in range(5)
    ]

    started = time.perf_counter()
    simulation = simulate_online_protocol_learning(
        pair_count=args.pair_count,
        episodes=args.episodes,
        action_count=4,
        seed=args.seed,
        device=device,
    )
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    elapsed = time.perf_counter() - started

    fixed = simulation.fixed_cross_play_success.detach().cpu()
    adaptive = simulation.adaptive_success.detach().cpu()
    cumulative = simulation.adaptive_cumulative_success.detach().cpu()
    curve_rows = [
        {
            "episode": episode + 1,
            "fixed_cross_play_success": float(fixed[episode]),
            "adaptive_success": float(adaptive[episode]),
            "adaptive_cumulative_success": float(cumulative[episode]),
        }
        for episode in range(args.episodes)
    ]
    summary = {
        "exact_convention_pairs": len(exact_rows),
        "exact_mean_cross_play": exact_mean_cross_play_rate(4),
        "pair_count": args.pair_count,
        "episodes": args.episodes,
        "observed_fixed_mean": float(fixed.mean()),
        "adaptive_final_success": float(adaptive[-1]),
        "adaptive_cumulative_final": float(cumulative[-1]),
        "maximum_adaptive_failures": int(
            simulation.adaptive_total_failures.max().item()
        ),
        "theoretical_failure_bound": ordered_elimination_failure_bound(4),
        "mean_adaptive_failures": float(
            simulation.adaptive_total_failures.float().mean().item()
        ),
        "elapsed_seconds": elapsed,
    }
    audit = {
        "python": platform.python_version(),
        "torch": torch.__version__,
        "cuda_available": torch.cuda.is_available(),
        "torch_cuda": torch.version.cuda,
        "device": str(device),
        "gpu_name": (
            torch.cuda.get_device_name(device)
            if device.type == "cuda"
            else "CPU"
        ),
        "main_tensors_cuda": simulation.sender_conventions.is_cuda
        and simulation.receiver_conventions.is_cuda,
        "seed": args.seed,
    }
    if device.type == "cuda" and not audit["main_tensors_cuda"]:
        raise AssertionError("main protocol tensors were not CUDA tensors")

    write_csv(args.output_dir / "exact_cross_play_matrix.csv", exact_rows)
    write_csv(args.output_dir / "coverage_gate.csv", coverage_rows)
    write_csv(args.output_dir / "online_adaptation_curve.csv", curve_rows)
    plot_curves(args.output_dir / "online_adaptation_curve.png", curve_rows)
    (args.output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    (args.output_dir / "gpu_audit.json").write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )
    (args.output_dir / "BRAID_ZERO_SHOT_COORDINATION_REPORT.md").write_text(
        render_report(summary, audit),
        encoding="utf-8",
    )
    print(
        f"completed {args.pair_count} pairs x {args.episodes} episodes "
        f"on {device} in {elapsed:.3f}s",
        flush=True,
    )


if __name__ == "__main__":
    main()
