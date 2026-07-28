"""Generate reproducible 2D and 3D evidence for two-block Dehn twists."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import sys
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.dehn_twist_dwell import (
    two_block_dilatation,
    two_block_entropy,
    two_block_mapping_class_shadow,
    two_block_matrix,
    two_block_trace,
)
from src.dehn_twist_visual_evidence import (
    HYPERBOLIC_11_NEG22_MATRIX,
    PARABOLIC_1122_MATRIX,
    closed_polyline_length,
    homology_iterates,
    hyperbolic_l1_recurrence,
    parabolic_1122_closed_form,
    principal_turn_angles,
    torus_curve,
)


CLASS_CODES = {
    "elliptic_periodic_shadow": 0,
    "parabolic_reducible_shadow": 1,
    "hyperbolic_pseudo_anosov_shadow": 2,
}
CLASS_LABELS = ("elliptic", "parabolic", "hyperbolic")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def phase_rows(max_abs_exponent: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for a in range(-max_abs_exponent, max_abs_exponent + 1):
        for b in range(-max_abs_exponent, max_abs_exponent + 1):
            if a == 0 or b == 0:
                continue
            trace = two_block_trace(a, b)
            shadow = two_block_mapping_class_shadow(a, b)
            matrix = two_block_matrix(a, b)
            rows.append(
                {
                    "a": a,
                    "b": b,
                    "product_ab": a * b,
                    "trace": trace,
                    "absolute_trace": abs(trace),
                    "matrix_00": matrix[0][0],
                    "matrix_01": matrix[0][1],
                    "matrix_10": matrix[1][0],
                    "matrix_11": matrix[1][1],
                    "mapping_class_shadow": shadow,
                    "classification_code": CLASS_CODES[shadow],
                    "dilatation": f"{two_block_dilatation(a, b):.15g}",
                    "entropy": f"{two_block_entropy(a, b):.15g}",
                    "threshold_rule": (
                        "abs(trace)<2:elliptic;"
                        "abs(trace)==2:parabolic;"
                        "abs(trace)>2:hyperbolic"
                    ),
                    "closure_knot_type_claimed": False,
                }
            )
    return rows


def iterate_rows(
    max_iteration: int,
    *,
    samples: int,
    major_radius: float,
    minor_radius: float,
) -> list[dict[str, Any]]:
    examples = (
        (
            "parabolic_1122",
            2,
            2,
            PARABOLIC_1122_MATRIX,
        ),
        (
            "hyperbolic_11_neg22",
            2,
            -2,
            HYPERBOLIC_11_NEG22_MATRIX,
        ),
    )
    rows: list[dict[str, Any]] = []
    expected_hyperbolic = hyperbolic_l1_recurrence(max_iteration)
    for name, a, b, matrix in examples:
        vectors = homology_iterates(matrix, max_iteration=max_iteration)
        for iteration, (p, q) in enumerate(vectors):
            curve = torus_curve(
                p,
                q,
                samples=samples,
                major_radius=major_radius,
                minor_radius=minor_radius,
            )
            turns = principal_turn_angles(curve)
            l1_norm = abs(p) + abs(q)
            if name == "parabolic_1122":
                exact_check = (p, q) == parabolic_1122_closed_form(iteration)
                expected_l1 = 4 * iteration + 1
            else:
                expected_l1 = expected_hyperbolic[iteration]
                exact_check = l1_norm == expected_l1
            rows.append(
                {
                    "example": name,
                    "a": a,
                    "b": b,
                    "iteration": iteration,
                    "p": p,
                    "q": q,
                    "homology_l1_norm": l1_norm,
                    "expected_l1_norm": expected_l1,
                    "exact_iterate_check": exact_check,
                    "trace": two_block_trace(a, b),
                    "mapping_class_shadow": two_block_mapping_class_shadow(a, b),
                    "dilatation": f"{two_block_dilatation(a, b):.15g}",
                    "sampled_curve_length": f"{closed_polyline_length(curve):.15g}",
                    "max_principal_turn_angle": f"{turns.max():.15g}",
                    "total_sampled_turn_angle": f"{turns.sum():.15g}",
                    "torus_samples": samples,
                    "torus_major_radius": major_radius,
                    "torus_minor_radius": minor_radius,
                    "three_dimensional_curve_is_illustrative": True,
                }
            )
    return rows


def plot_phase_diagram(
    output_path: Path,
    rows: list[dict[str, Any]],
    max_abs_exponent: int,
) -> None:
    size = 2 * max_abs_exponent + 1
    values = np.full((size, size), np.nan)
    for row in rows:
        a = int(row["a"])
        b = int(row["b"])
        values[b + max_abs_exponent, a + max_abs_exponent] = int(
            row["classification_code"]
        )
    cmap = ListedColormap(("#277da1", "#f9c74f", "#c44536"))
    cmap.set_bad("#f2f2f2")
    norm = BoundaryNorm((-0.5, 0.5, 1.5, 2.5), cmap.N)
    fig, ax = plt.subplots(figsize=(8.4, 7.0), constrained_layout=True)
    image = ax.imshow(
        values,
        origin="lower",
        extent=(
            -max_abs_exponent - 0.5,
            max_abs_exponent + 0.5,
            -max_abs_exponent - 0.5,
            max_abs_exponent + 0.5,
        ),
        cmap=cmap,
        norm=norm,
        interpolation="nearest",
    )
    ax.axhline(0, color="#333333", linewidth=0.8)
    ax.axvline(0, color="#333333", linewidth=0.8)
    ax.scatter((2, 2), (2, -2), color="#111111", s=35, zorder=3)
    ax.annotate("1122", (2, 2), xytext=(6, 6), textcoords="offset points")
    ax.annotate(
        "11 -2 -2",
        (2, -2),
        xytext=(6, -14),
        textcoords="offset points",
    )
    ax.set_xlabel(r"first dwell exponent $a$")
    ax.set_ylabel(r"second dwell exponent $b$")
    ax.set_title(
        r"Exact two-block Dehn-twist type: "
        r"$\mathrm{tr}(A^aB^b)=2-ab$"
    )
    colorbar = fig.colorbar(image, ax=ax, ticks=(0, 1, 2), shrink=0.82)
    colorbar.ax.set_yticklabels(CLASS_LABELS)
    colorbar.set_label("genus-one mapping-class shadow")
    ax.text(
        0.01,
        -0.11,
        "Gray axes are one-block cases and are outside this two-block display.",
        transform=ax.transAxes,
        fontsize=9,
    )
    fig.savefig(output_path, dpi=220)
    plt.close(fig)


def torus_surface(
    major_radius: float,
    minor_radius: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    longitude = np.linspace(0.0, 2.0 * np.pi, 96)
    meridian = np.linspace(0.0, 2.0 * np.pi, 36)
    u, v = np.meshgrid(longitude, meridian)
    radius = major_radius + minor_radius * np.cos(v)
    return radius * np.cos(u), radius * np.sin(u), minor_radius * np.sin(v)


def set_equal_3d_axes(ax: Any, radius: float) -> None:
    ax.set_xlim(-radius, radius)
    ax.set_ylim(-radius, radius)
    ax.set_zlim(-radius, radius)
    ax.set_box_aspect((1, 1, 0.75))
    ax.set_axis_off()


def plot_torus_iterates(
    output_path: Path,
    *,
    samples: int,
    major_radius: float,
    minor_radius: float,
) -> None:
    examples = (
        (
            "Parabolic 1122",
            PARABOLIC_1122_MATRIX,
            r"$\|M^k(1,0)\|_1=4k+1$",
        ),
        (
            "Hyperbolic 11 -2 -2",
            HYPERBOLIC_11_NEG22_MATRIX,
            r"$s_{k+2}=6s_{k+1}-s_k$",
        ),
    )
    colors = ("#277da1", "#43aa8b", "#c44536")
    x_surface, y_surface, z_surface = torus_surface(
        major_radius, minor_radius
    )
    fig = plt.figure(figsize=(12.0, 5.4), constrained_layout=True)
    for index, (title, matrix, subtitle) in enumerate(examples, start=1):
        ax = fig.add_subplot(1, 2, index, projection="3d")
        ax.plot_surface(
            x_surface,
            y_surface,
            z_surface,
            color="#d9d9d9",
            alpha=0.18,
            linewidth=0,
            shade=False,
        )
        vectors = homology_iterates(matrix, max_iteration=2)
        for iteration, ((p, q), color) in enumerate(zip(vectors, colors)):
            curve = torus_curve(
                p,
                q,
                samples=samples,
                major_radius=major_radius,
                minor_radius=minor_radius,
            )
            ax.plot(
                curve[:, 0],
                curve[:, 1],
                curve[:, 2],
                color=color,
                linewidth=1.8 if iteration < 2 else 1.2,
                label=rf"$k={iteration}$: $({p},{q})$",
            )
        ax.set_title(f"{title}\n{subtitle}", fontsize=12)
        set_equal_3d_axes(ax, major_radius + minor_radius + 0.1)
        ax.view_init(elev=26, azim=38)
        ax.legend(loc="upper left", fontsize=8, frameon=False)
    fig.suptitle(
        "Homology classes under repeated Dehn-twist action",
        fontsize=15,
    )
    fig.savefig(output_path, dpi=220)
    plt.close(fig)


def report_text(
    phase: list[dict[str, Any]],
    iterates: list[dict[str, Any]],
    *,
    max_abs_exponent: int,
    max_iteration: int,
    samples: int,
    major_radius: float,
    minor_radius: float,
) -> str:
    counts: dict[str, int] = {}
    for row in phase:
        label = str(row["mapping_class_shadow"])
        counts[label] = counts.get(label, 0) + 1
    parabolic_last = next(
        row
        for row in iterates
        if row["example"] == "parabolic_1122"
        and int(row["iteration"]) == max_iteration
    )
    hyperbolic_last = next(
        row
        for row in iterates
        if row["example"] == "hyperbolic_11_neg22"
        and int(row["iteration"]) == max_iteration
    )
    return f"""# Dehn-Twist Visual Evidence Report

## Hypothesis

For the two-block word `sigma_1^a sigma_2^b`, the exponent product controls
the genus-one mapping-class shadow through

```text
trace(A^a B^b) = 2 - ab.
```

Repeated action of the repository motif `1122` is parabolic and has linear
homology growth. Repeated action of `11 -2 -2` is hyperbolic and has
exponential homology growth. The figures test presentation consistency with
these exact statements; they do not classify braid closures as knots.

## Data generation

- Exponent grid: all nonzero `a,b` in
  `[-{max_abs_exponent},{max_abs_exponent}]`.
- Grid rows: **{len(phase)}**.
- Iterate range: `k=0,...,{max_iteration}`.
- Initial homology vector: `(1,0)`.
- Torus embedding radii: `R={major_radius}`, `r={minor_radius}`.
- Samples per displayed torus curve: **{samples}**.
- Randomness: **none**.

The CSV files are generated directly from the exact integer functions in
`src/dehn_twist_dwell.py` and `src/dehn_twist_visual_evidence.py`.

## Declared thresholds

For an `SL(2,Z)` matrix with trace `t`:

- `|t| < 2`: elliptic/periodic shadow;
- `|t| = 2`: parabolic/reducible shadow;
- `|t| > 2`: hyperbolic/pseudo-Anosov shadow.

These are exact algebraic thresholds, not fitted plotting cutoffs.

## Two-dimensional phase diagram

![Exact two-block phase diagram](dehn_twist_phase_diagram_2d.png)

Counts in the bounded display:

- elliptic: **{counts.get("elliptic_periodic_shadow", 0)}**;
- parabolic: **{counts.get("parabolic_reducible_shadow", 0)}**;
- hyperbolic: **{counts.get("hyperbolic_pseudo_anosov_shadow", 0)}**.

The figure supports the sign-organization claim: same-sign target motifs can
be elliptic or parabolic, whereas every nonzero opposite-sign two-block word
is hyperbolic in this shadow.

## Three-dimensional torus illustration

![Repeated torus homology curves](dehn_twist_torus_iterates_3d.png)

Let `P=A^2B^2` and `H=A^2B^-2`. Direct nilpotent expansion gives

```text
P^k (1,0) = (-1)^k (2k+1, 2k),
||P^k (1,0)||_1 = 4k+1.
```

The matrix `H` has characteristic polynomial `x^2-6x+1`. Positivity of its
iterates gives

```text
s_0=1, s_1=7, s_(k+2)=6s_(k+1)-s_k,
lim s_(k+1)/s_k = 3+2 sqrt(2).
```

At `k={max_iteration}`, the exact L1 norms are
**{parabolic_last["homology_l1_norm"]}** for `P` and
**{hyperbolic_last["homology_l1_norm"]}** for `H`.

The 3D curves illustrate these changing primitive homology classes on one
chosen standard torus. Euclidean curve length depends on that embedding and
is descriptive only. The figure does not prove ambient-isotopy, clearance,
minimal length, or closure knot type.

## Angular boundedness

Every sampled principal turn is in `[0,pi]`. The recorded maximum and total
sampled turns are discretization diagnostics, not smooth-curvature
certificates. Homology coordinates and continuously lifted winding can grow
without bound even though each principal angular coordinate is bounded.

## Reproducibility gate

`visual_evidence_manifest.json` records:

- script and library versions;
- all generation parameters;
- the exact classification thresholds;
- the claim supported by each figure;
- limitations; and
- SHA-256 hashes of every generated artifact.

No figure is used as standalone proof. Exact formulas and CSV checks carry the
claim; the figures expose their geometric meaning and possible interpretive
limits.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-abs-exponent", type=int, default=12)
    parser.add_argument("--max-iteration", type=int, default=8)
    parser.add_argument("--torus-samples", type=int, default=4096)
    parser.add_argument("--major-radius", type=float, default=2.2)
    parser.add_argument("--minor-radius", type=float, default=0.7)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "dehn_twist_visual_evidence",
    )
    args = parser.parse_args()
    if args.max_abs_exponent < 2:
        raise ValueError("--max-abs-exponent must be at least two")
    if args.max_iteration < 2:
        raise ValueError("--max-iteration must be at least two")
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    phase = phase_rows(args.max_abs_exponent)
    iterates = iterate_rows(
        args.max_iteration,
        samples=args.torus_samples,
        major_radius=args.major_radius,
        minor_radius=args.minor_radius,
    )
    phase_path = output_dir / "dehn_twist_phase_diagram_data.csv"
    iterate_path = output_dir / "dehn_twist_iterate_growth.csv"
    phase_figure = output_dir / "dehn_twist_phase_diagram_2d.png"
    torus_figure = output_dir / "dehn_twist_torus_iterates_3d.png"
    report_path = output_dir / "DEHN_TWIST_VISUAL_EVIDENCE_REPORT.md"
    write_csv(phase_path, phase)
    write_csv(iterate_path, iterates)
    plot_phase_diagram(phase_figure, phase, args.max_abs_exponent)
    plot_torus_iterates(
        torus_figure,
        samples=args.torus_samples,
        major_radius=args.major_radius,
        minor_radius=args.minor_radius,
    )
    report_path.write_text(
        report_text(
            phase,
            iterates,
            max_abs_exponent=args.max_abs_exponent,
            max_iteration=args.max_iteration,
            samples=args.torus_samples,
            major_radius=args.major_radius,
            minor_radius=args.minor_radius,
        ),
        encoding="utf-8",
    )
    artifacts = (
        phase_path,
        iterate_path,
        phase_figure,
        torus_figure,
        report_path,
    )
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "matplotlib_version": matplotlib.__version__,
        "generator": str(Path(__file__).resolve().relative_to(ROOT)),
        "generator_sha256": sha256(Path(__file__).resolve()),
        "parameters": {
            "max_abs_exponent": args.max_abs_exponent,
            "max_iteration": args.max_iteration,
            "torus_samples": args.torus_samples,
            "major_radius": args.major_radius,
            "minor_radius": args.minor_radius,
            "random_seed": None,
        },
        "thresholds": {
            "elliptic": "abs(trace) < 2",
            "parabolic": "abs(trace) == 2",
            "hyperbolic": "abs(trace) > 2",
        },
        "hypothesis": (
            "two-block trace type predicts linear versus exponential "
            "homology growth for the selected parabolic and hyperbolic motifs"
        ),
        "figure_claims": {
            phase_figure.name: (
                "visualizes the exact trace classification on a bounded grid"
            ),
            torus_figure.name: (
                "illustrates exact primitive homology iterates on a chosen torus"
            ),
        },
        "limitations": [
            "mapping-class homology shadows do not classify braid closures",
            "the 3D torus embedding is illustrative rather than variational",
            "sampled turn angles are not smooth-curvature certificates",
            "no knot count or final validation status is changed",
        ],
        "all_exact_iterate_checks_pass": all(
            bool(row["exact_iterate_check"]) for row in iterates
        ),
        "artifacts": {
            path.name: {
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            }
            for path in artifacts
        },
    }
    (output_dir / "visual_evidence_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"wrote {len(phase)} phase rows and {len(iterates)} iterate rows "
        f"to {output_dir}",
        flush=True,
    )


if __name__ == "__main__":
    main()
