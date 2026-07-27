"""Exact regression table for the positive B3 torus-family theorem."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.positive_b3_alexander import (  # noqa: E402
    dunfield_tiozzo_h_coefficients,
    positive_burau_determinant_minus_identity,
    torus_three_braid_h_coefficients,
)


def build_rows(max_power: int) -> list[dict[str, object]]:
    if max_power < 1:
        raise ValueError("max_power must be positive")
    rows: list[dict[str, object]] = []
    for power in range(1, max_power + 1):
        if power % 3 == 0:
            continue
        word = (1, 2) * power
        direct = dunfield_tiozzo_h_coefficients(word)
        formula = torus_three_braid_h_coefficients(power)
        determinant = positive_burau_determinant_minus_identity(word)
        expected_determinant = tuple(
            1 if degree in (0, power, 2 * power) else 0
            for degree in range(2 * power + 1)
        )
        rows.append(
            {
                "power_n": power,
                "word_length": len(word),
                "knot_type": f"T(3,{power})",
                "determinant_is_1_plus_tn_plus_t2n": (
                    determinant == expected_determinant
                ),
                "h_coefficients": json.dumps(direct),
                "lucas_formula_coefficients": json.dumps(formula),
                "formula_matches_direct_burau": direct == formula,
                "minimum_h_coefficient": min(direct),
                "all_h_coefficients_positive": all(
                    coefficient > 0 for coefficient in direct
                ),
            }
        )
    return rows


def render_report(rows: list[dict[str, object]], max_power: int) -> str:
    return "\n".join(
        [
            "# Positive B3 Torus-Family Theorem Check",
            "",
            "## Theorem",
            "",
            "For every positive integer `n` not divisible by three, the closure",
            "of `(sigma_1 sigma_2)^n` is the torus knot `T(3,n)` and satisfies",
            "Dunfield--Tiozzo Conjecture 7.10.",
            "",
            "The determinant and transformed polynomial are",
            "",
            "```text",
            "det(B_t((sigma_1 sigma_2)^n)-I) = 1+t^n+t^(2n),",
            "h_n(y) = L_n(y) + 1_(n even)(-1)^(n/2),",
            "```",
            "",
            "where `L_n` is the positive Lucas polynomial. Its nonconstant",
            "coefficients are positive, and its constant coefficient is `1` or",
            "`3` when present.",
            "",
            "The proof is in `POSITIVE_B3_TORUS_FAMILY_THEOREM.md`. This table",
            "checks the formula against direct exact Burau arithmetic.",
            "",
            "## Regression Scope",
            "",
            f"- Powers considered: `1 <= n <= {max_power}`, `3` not dividing `n`",
            f"- Knot-family rows checked: `{len(rows)}`",
            f"- Maximum word length checked: `{max(int(row['word_length']) for row in rows)}`",
            f"- Determinant identity passed: `{str(all(row['determinant_is_1_plus_tn_plus_t2n'] for row in rows)).lower()}`",
            f"- Lucas formula passed: `{str(all(row['formula_matches_direct_burau'] for row in rows)).lower()}`",
            f"- Every checked coefficient positive: `{str(all(row['all_h_coefficients_positive'] for row in rows)).lower()}`",
            f"- Minimum checked coefficient: `{min(int(row['minimum_h_coefficient']) for row in rows)}`",
            "- Theorem status: `proved_exact`",
            "- Novelty status: `standard_torus_formula_in_new_conjecture_coordinates`",
            "- Novelty audit: `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`",
            "",
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-power", type=int, default=60)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "positive_b3_torus_family",
    )
    args = parser.parse_args()
    rows = build_rows(args.max_power)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir / "positive_b3_torus_family_check.csv").open(
        "w", encoding="utf-8", newline=""
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.output_dir / "POSITIVE_B3_TORUS_FAMILY_THEOREM_CHECK.md").write_text(
        render_report(rows, args.max_power),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
