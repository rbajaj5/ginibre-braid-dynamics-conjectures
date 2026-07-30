"""Run a bounded CUDA stress test of Fourier winding certificates."""

from __future__ import annotations

import argparse
import csv
import json
import platform
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.fourier_winding_certificate import (  # noqa: E402
    compare_truncation,
    random_perturbed_mode_loops,
)


DEFAULT_OUTPUT = ROOT / "results" / "fourier_winding_certificate"
TARGET_WINDINGS = (1, 2, 3)
ROUGHNESSES = (0.02, 0.08, 0.20)
CUTOFFS = (2, 4, 8, 12)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--replicates", type=int, default=1024)
    parser.add_argument("--batch-size", type=int, default=256)
    parser.add_argument("--sample-count", type=int, default=1024)
    parser.add_argument("--max-mode", type=int, default=24)
    parser.add_argument("--seed", type=int, default=20260730)
    parser.add_argument(
        "--cpu",
        action="store_true",
        help="Use CPU for portability; the recorded experiment uses CUDA.",
    )
    return parser.parse_args()


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        raise ValueError(f"refusing to write empty CSV: {path}")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def aggregate(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[tuple[int, float, int], list[dict[str, object]]] = defaultdict(
        list
    )
    for row in rows:
        grouped[
            (
                int(row["target_winding"]),
                float(row["roughness"]),
                int(row["cutoff"]),
            )
        ].append(row)

    summary = []
    for key, group in sorted(grouped.items()):
        count = len(group)

        def rate(column: str) -> float:
            return sum(bool(row[column]) for row in group) / count

        certified = [row for row in group if bool(row["certified"])]
        max_confident = [
            row for row in group if bool(row["maximum_radius_heuristic"])
        ]
        summary.append(
            {
                "target_winding": key[0],
                "roughness": key[1],
                "cutoff": key[2],
                "rows": count,
                "certificate_rate": rate("certified"),
                "winding_match_rate": rate("winding_match"),
                "uncertified_mismatch_rate": (
                    sum(
                        (not bool(row["certified"]))
                        and (not bool(row["winding_match"]))
                        for row in group
                    )
                    / count
                ),
                "certified_mismatch_count": sum(
                    not bool(row["winding_match"]) for row in certified
                ),
                "maximum_radius_heuristic_rate": rate(
                    "maximum_radius_heuristic"
                ),
                "maximum_radius_false_confidence_count": sum(
                    not bool(row["winding_match"]) for row in max_confident
                ),
                "mean_tail_bound": sum(
                    float(row["tail_uniform_bound"]) for row in group
                )
                / count,
                "mean_clearance_lower_bound": sum(
                    float(row["clearance_lower_bound"]) for row in group
                )
                / count,
            }
        )
    return summary


def select_cases(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    categories = {
        "certified_match": lambda row: bool(row["certified"])
        and bool(row["winding_match"]),
        "unsafe_mismatch": lambda row: not bool(row["certified"])
        and not bool(row["winding_match"]),
        "maximum_radius_false_confidence": lambda row: bool(
            row["maximum_radius_heuristic"]
        )
        and not bool(row["winding_match"]),
    }
    selected: list[dict[str, object]] = []
    for label, predicate in categories.items():
        candidates = [row for row in rows if predicate(row)]
        candidates.sort(
            key=lambda row: (
                float(row["tail_uniform_bound"])
                / max(abs(float(row["clearance_lower_bound"])), 1e-12),
                int(row["row_id"]),
            )
        )
        for row in candidates[:40]:
            selected.append({"case_type": label, **row})
    return selected


def plot_summary(
    path: Path,
    summary: list[dict[str, object]],
) -> None:
    """Render certificate, mismatch, and false-confidence phase maps."""

    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    row_keys = [
        (target, roughness)
        for target in TARGET_WINDINGS
        for roughness in ROUGHNESSES
    ]
    lookup = {
        (
            int(row["target_winding"]),
            float(row["roughness"]),
            int(row["cutoff"]),
        ): row
        for row in summary
    }
    matrices = []
    for metric in (
        "certificate_rate",
        "winding_mismatch_rate",
        "maximum_radius_false_confidence_rate",
    ):
        matrix = []
        for target, roughness in row_keys:
            values = []
            for cutoff in CUTOFFS:
                row = lookup[(target, roughness, cutoff)]
                if metric == "winding_mismatch_rate":
                    value = 1 - float(row["winding_match_rate"])
                elif metric == "maximum_radius_false_confidence_rate":
                    value = (
                        int(row["maximum_radius_false_confidence_count"])
                        / int(row["rows"])
                    )
                else:
                    value = float(row[metric])
                values.append(value)
            matrix.append(values)
        matrices.append(matrix)

    titles = (
        "Certified fraction",
        "Observed mismatch fraction",
        "Maximum-radius false confidence",
    )
    cmaps = ("viridis", "magma", "Reds")
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 5.8), constrained_layout=True)
    for axis, matrix, title, cmap in zip(axes, matrices, titles, cmaps, strict=True):
        image = axis.imshow(matrix, vmin=0, vmax=1, cmap=cmap, aspect="auto")
        axis.set_title(title)
        axis.set_xticks(range(len(CUTOFFS)), labels=CUTOFFS)
        axis.set_xlabel("Fourier cutoff")
        axis.set_yticks(
            range(len(row_keys)),
            labels=[
                f"w={target}, r={roughness:.2f}"
                for target, roughness in row_keys
            ],
        )
        for row_index, values in enumerate(matrix):
            for column_index, value in enumerate(values):
                if cmap in ("viridis", "magma"):
                    text_color = "white" if value < 0.55 else "black"
                else:
                    text_color = "white" if value > 0.55 else "black"
                axis.text(
                    column_index,
                    row_index,
                    f"{value:.2f}",
                    ha="center",
                    va="center",
                    color=text_color,
                    fontsize=8,
                )
        fig.colorbar(image, ax=axis, shrink=0.82)
    fig.suptitle("Finite-Fourier winding truncation gate", fontsize=15)
    fig.savefig(path, dpi=180)
    plt.close(fig)


def render_report(
    audit: dict[str, object],
    summary: list[dict[str, object]],
    rows: list[dict[str, object]],
    elapsed: float,
) -> str:
    certified_rows = [row for row in rows if bool(row["certified"])]
    unsafe_rows = [row for row in rows if not bool(row["certified"])]
    max_confident = [
        row for row in rows if bool(row["maximum_radius_heuristic"])
    ]
    certified_mismatches = sum(
        not bool(row["winding_match"]) for row in certified_rows
    )
    unsafe_mismatches = sum(
        not bool(row["winding_match"]) for row in unsafe_rows
    )
    false_confidence = sum(
        not bool(row["winding_match"]) for row in max_confident
    )
    lines = [
        "# Fourier Winding Certificate GPU Report",
        "",
        f"Generated: `{datetime.now(timezone.utc).isoformat()}`",
        "",
        "## Question",
        "",
        "The 2015 *Technical insights* blog post proposed using Fourier",
        "approximations to compute pairwise eigenvalue winding. This experiment",
        "tests the finite-Fourier version of that idea. The blog is an idea",
        "source, not evidence for the result.",
        "",
        "Source: "
        "<https://rabajaj.wordpress.com/2015/05/26/technical-insights/comment-page-1/>",
        "",
        "## Exact Gate",
        "",
        "For a nonvanishing closed loop `z` and truncation `p`,",
        "",
        "```text",
        "||z-p||_infinity < inf_t |z(t)|  =>  wind(z) = wind(p).",
        "```",
        "",
        "The left side is bounded by the l1 norm of discarded Fourier",
        "coefficients. The continuous minimum radius is bounded below by a",
        "sampled minimum minus a derivative correction. The relevant geometric",
        "quantity is the **minimum** distance to the origin, not the maximum.",
        "",
        "## GPU Audit",
        "",
        f"- device: `{audit['device']}`",
        f"- GPU: `{audit['gpu_name']}`",
        f"- CUDA available: `{audit['cuda_available']}`",
        f"- torch CUDA: `{audit['torch_cuda']}`",
        f"- coefficient tensors on CUDA: `{audit['coefficients_cuda']}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "- phase map: `fourier_winding_phase_map.png`",
        "",
        "## Aggregate Findings",
        "",
        f"- evaluated comparisons: **{len(rows)}**",
        f"- certified comparisons: **{len(certified_rows)}**",
        f"- certified winding mismatches: **{certified_mismatches}**",
        f"- uncertified mismatches: **{unsafe_mismatches}**",
        "- maximum-radius false-confidence mismatches: "
        f"**{false_confidence}**",
        "",
        "| target | roughness | cutoff | cert rate | match rate | "
        "cert mismatches | max-radius false confidence |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in summary:
        lines.append(
            f"| {row['target_winding']} | {row['roughness']:.2f} | "
            f"{row['cutoff']} | {row['certificate_rate']:.3f} | "
            f"{row['winding_match_rate']:.3f} | "
            f"{row['certified_mismatch_count']} | "
            f"{row['maximum_radius_false_confidence_count']} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "The certified region is a one-sided guarantee: failure to certify",
            "does not imply that winding changes. Mismatches outside the gate",
            "show why a clearance condition is necessary. False-confidence",
            "cases for the maximum-radius shortcut directly diagnose the",
            "geometric error in the informal 2015 argument.",
            "",
            "This is a finite Fourier-loop stress test. It is not a simulation of",
            "Ginibre eigenvalue dynamics, not evidence for a temperature phase",
            "transition, and not a new knot invariant. Its useful output is a",
            "certified preprocessing rule that future Brownian/Ginibre path",
            "simulations can apply before trusting spectrally smoothed winding.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    args = parse_args()
    if args.replicates < 1 or args.batch_size < 1:
        raise ValueError("replicates and batch-size must be positive")
    if args.sample_count < 64:
        raise ValueError("sample-count must be at least 64")

    if args.cpu:
        device = torch.device("cpu")
    else:
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA is required unless --cpu is passed")
        device = torch.device("cuda:0")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    generator = torch.Generator(device=device).manual_seed(args.seed)
    rows: list[dict[str, object]] = []
    started = time.perf_counter()
    row_id = 0
    coefficients_cuda = True

    for target_winding in TARGET_WINDINGS:
        for roughness in ROUGHNESSES:
            completed = 0
            while completed < args.replicates:
                batch = min(args.batch_size, args.replicates - completed)
                coefficients, modes = random_perturbed_mode_loops(
                    batch_size=batch,
                    max_mode=args.max_mode,
                    target_winding=target_winding,
                    roughness=roughness,
                    generator=generator,
                    device=device,
                )
                coefficients_cuda &= coefficients.is_cuda
                for cutoff in CUTOFFS:
                    comparison = compare_truncation(
                        coefficients,
                        modes,
                        cutoff=cutoff,
                        sample_count=args.sample_count,
                    )
                    columns = {
                        "original_winding": comparison.original_winding,
                        "truncated_winding": comparison.truncated_winding,
                        "winding_match": comparison.winding_match,
                        "tail_uniform_bound": comparison.tail_uniform_bound,
                        "clearance_lower_bound": (
                            comparison.original_clearance_lower_bound
                        ),
                        "sampled_minimum_radius": (
                            comparison.sampled_minimum_radius
                        ),
                        "sampled_maximum_radius": (
                            comparison.sampled_maximum_radius
                        ),
                        "certified": comparison.homotopy_certificate,
                        "maximum_radius_heuristic": (
                            comparison.maximum_radius_heuristic
                        ),
                        "original_sampling_certificate": (
                            comparison.original_sampling_certificate
                        ),
                        "truncated_sampling_certificate": (
                            comparison.truncated_sampling_certificate
                        ),
                    }
                    cpu = {
                        name: tensor.detach().cpu().tolist()
                        for name, tensor in columns.items()
                    }
                    for index in range(batch):
                        rows.append(
                            {
                                "row_id": row_id,
                                "target_winding": target_winding,
                                "roughness": roughness,
                                "cutoff": cutoff,
                                **{
                                    name: values[index]
                                    for name, values in cpu.items()
                                },
                            }
                        )
                        row_id += 1
                completed += batch
            print(
                "completed "
                f"target={target_winding} roughness={roughness:.2f} "
                f"rows={len(rows)}",
                flush=True,
            )

    if device.type == "cuda":
        torch.cuda.synchronize(device)
    elapsed = time.perf_counter() - started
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
        "coefficients_cuda": coefficients_cuda,
        "seed": args.seed,
        "replicates": args.replicates,
        "sample_count": args.sample_count,
        "max_mode": args.max_mode,
    }
    if device.type == "cuda" and not coefficients_cuda:
        raise AssertionError("main coefficient tensors were not CUDA tensors")

    summary = aggregate(rows)
    cases = select_cases(rows)
    write_csv(args.output_dir / "fourier_winding_rows.csv", rows)
    write_csv(args.output_dir / "fourier_winding_summary.csv", summary)
    write_csv(args.output_dir / "fourier_winding_cases.csv", cases)
    plot_summary(
        args.output_dir / "fourier_winding_phase_map.png",
        summary,
    )
    (args.output_dir / "gpu_audit.json").write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )
    (args.output_dir / "FOURIER_WINDING_CERTIFICATE_REPORT.md").write_text(
        render_report(audit, summary, rows, elapsed),
        encoding="utf-8",
    )
    print(
        f"wrote {len(rows)} comparisons to {args.output_dir} "
        f"in {elapsed:.3f}s",
        flush=True,
    )


if __name__ == "__main__":
    main()
