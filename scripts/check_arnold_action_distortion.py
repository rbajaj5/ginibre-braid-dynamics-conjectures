"""Generate regression fixtures for the axis-action distortion theorem."""

from __future__ import annotations

import argparse
import csv
from math import gcd
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.arnold_action_distortion import (  # noqa: E402
    standard_torus_action_distortion_bound,
    standard_torus_axis_action,
    standard_torus_diameter_upper_bound,
    standard_torus_uniform_action_bound,
)


def build_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for p in (2, 3, 4, 5):
        for q in (3, 5, 7, 11, 17, 29):
            if gcd(p, q) != 1:
                continue
            for ratio in (1.01, 1.25, 2.0, 5.0, 20.0):
                major_radius = ratio
                minor_radius = 1.0
                action = standard_torus_axis_action(
                    p, q, major_radius, minor_radius
                )
                diameter_bound = standard_torus_diameter_upper_bound(
                    major_radius, minor_radius
                )
                action_bound = standard_torus_action_distortion_bound(
                    p, q, major_radius, minor_radius
                )
                uniform_bound = standard_torus_uniform_action_bound(q)
                rows.append(
                    {
                        "meridional_winding_p": p,
                        "longitudinal_winding_q": q,
                        "major_radius_R": major_radius,
                        "minor_radius_r": minor_radius,
                        "axis_action": action,
                        "diameter_upper_bound": diameter_bound,
                        "action_distortion_bound": action_bound,
                        "uniform_pi_q_over_4": uniform_bound,
                        "uniform_bound_pass": action_bound > uniform_bound,
                    }
                )
    return rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_report(path: Path, rows: list[dict[str, object]]) -> None:
    failures = sum(not bool(row["uniform_bound_pass"]) for row in rows)
    path.write_text(
        "\n".join(
            [
                "# Arnold Action-Diameter Regression Check",
                "",
                f"- Rows: `{len(rows)}`",
                f"- Uniform-bound failures: `{failures}`",
                "- Arithmetic backend: Python standard library",
                "",
                "For the standard torus-of-revolution curve",
                "",
                "```text",
                "gamma_(p,q)(t)=((R+r cos(pt))cos(qt),",
                "                  (R+r cos(pt))sin(qt),",
                "                  r sin(pt)),",
                "```",
                "",
                "the angular one-form `rho dtheta` has unit comass and",
                "exact action `2 pi q R`. The curve has diameter at most",
                "`2(R+r)`, so the action-diameter lemma gives",
                "",
                "```text",
                "distortion(gamma_(p,q))",
                "  >= pi |q| R / (2(R+r))",
                "  >  pi |q| / 4.",
                "```",
                "",
                "This finite table regression-checks the formulas over",
                "several coprime winding pairs and aspect ratios. The",
                "symbolic proof is in `ARNOLD_GEOMETRIC_READING_OF_PARDON.md`.",
                "It is a statement about displayed embeddings, not the",
                "infimal distortion of the knot type.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "arnold_action_distortion",
    )
    args = parser.parse_args()
    rows = build_rows()
    write_csv(args.output_dir / "arnold_action_distortion.csv", rows)
    write_report(
        args.output_dir / "ARNOLD_ACTION_DISTORTION_CHECK.md", rows
    )
    print(f"wrote {len(rows)} rows to {args.output_dir}")


if __name__ == "__main__":
    main()
