"""Generate closed-form regression tables for the restricted C50 theorem."""

from __future__ import annotations

import argparse
import csv
import sys
from math import gcd, log
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.standard_torus_distortion import (  # noqa: E402
    balanced_aspect_ratio,
    combined_standard_embedding_bound,
    square_root_corollary_bound,
    uniform_standard_embedding_bound,
)


def build_rows(max_n: int) -> list[dict[str, object]]:
    if max_n < 4:
        raise ValueError("max_n must be at least four")

    rows: list[dict[str, object]] = []
    for n in range(4, max_n + 1):
        if gcd(3, n) != 1:
            continue
        x_star = balanced_aspect_ratio(n)
        exact_bound = uniform_standard_embedding_bound(n)
        square_root_bound = square_root_corollary_bound(n)
        # Set r=1 and R=1+x*. This evaluates the two witness bounds
        # exactly at their balancing aspect ratio.
        evaluated = combined_standard_embedding_bound(n, 1 + x_star, 1)
        rows.append(
            {
                "n": n,
                "balanced_inner_ratio_x": f"{x_star:.15g}",
                "uniform_exact_bound": f"{exact_bound:.15g}",
                "balanced_evaluation": f"{evaluated:.15g}",
                "square_root_corollary_bound": f"{square_root_bound:.15g}",
                "exact_to_sqrt_bound_ratio": (
                    f"{exact_bound / square_root_bound:.15g}"
                ),
                "pardon_all_embedding_parameter_bound": "3/160",
                "hill_fixed_p_upper_expression": f"{7 * n / log(n):.15g}",
                "hill_upper_bound_scope": (
                    "sufficiently_large_n; threshold_not_inferred"
                ),
                "alexander_span_T60": 2 * (n - 1),
                "balanced_identity_passed": abs(evaluated - exact_bound)
                <= 1e-12 * exact_bound,
                "sqrt_corollary_passed": exact_bound
                >= square_root_bound,
            }
        )
    return rows


def render_report(rows: list[dict[str, object]], max_n: int) -> str:
    return "\n".join(
        [
            "# Standard Torus B3 Distortion Bound Check",
            "",
            "## Result",
            "",
            "For the torus-of-revolution embedding",
            "",
            "```text",
            "gamma(t)=((R+r cos(3t))cos(nt),",
            "          (R+r cos(3t))sin(nt),",
            "          r sin(3t)),",
            "```",
            "",
            "with `R>r>0`, `n>=4`, and `gcd(3,n)=1`, the symbolic",
            "argument in `STANDARD_TORUS_B3_DISTORTION_BOUND.md` proves",
            "",
            "```text",
            "distortion(gamma)",
            "  >= pi sqrt(2/(sqrt(3) sin(3pi/n)))",
            "  >= sqrt(2pi n/(3sqrt(3))).",
            "```",
            "",
            "The first bound is uniform over the aspect ratio `R/r`.",
            "Hill's separate nonstandard construction gives",
            "`delta(T(3,n)) < 7n/log(n)` for sufficiently large coprime",
            "`n`; this checker records the expression but does not infer the",
            "unspecified threshold.",
            "",
            "## Regression Scope",
            "",
            f"- Knot parameters checked: `4 <= n <= {max_n}`, `gcd(3,n)=1`",
            f"- Rows: `{len(rows)}`",
            "- Closed-form balancing identities passed: "
            f"`{str(all(row['balanced_identity_passed'] for row in rows)).lower()}`",
            "- Square-root corollaries passed: "
            f"`{str(all(row['sqrt_corollary_passed'] for row in rows)).lower()}`",
            "",
            "## Scope Boundary",
            "",
            "This table evaluates formulas; it is not a numerical distortion",
            "optimization and is not the proof. The theorem concerns only the",
            "displayed torus-of-revolution family. Knot distortion takes an",
            "infimum over every embedding in the isotopy class, so this",
            "restricted result does not prove C50.",
            "",
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=120)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "standard_torus_b3_distortion",
    )
    args = parser.parse_args()

    rows = build_rows(args.max_n)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "standard_torus_b3_distortion_bounds.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (
        args.output_dir / "STANDARD_TORUS_B3_DISTORTION_CHECK.md"
    ).write_text(render_report(rows, args.max_n), encoding="utf-8")


if __name__ == "__main__":
    main()
