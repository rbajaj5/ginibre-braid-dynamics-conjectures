"""Exact regression table for the positive-B3 two-block theorem."""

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
    two_block_positive_b3_h_coefficients,
)


def build_rows(max_parameter: int) -> list[dict[str, object]]:
    if max_parameter < 0:
        raise ValueError("max_parameter must be nonnegative")
    rows: list[dict[str, object]] = []
    for a in range(max_parameter + 1):
        for b in range(max_parameter + 1):
            word = (1,) * (2 * a + 1) + (2,) * (2 * b + 1)
            direct = dunfield_tiozzo_h_coefficients(word)
            formula = two_block_positive_b3_h_coefficients(a, b)
            rows.append(
                {
                    "a": a,
                    "b": b,
                    "word_length": len(word),
                    "h_coefficients": json.dumps(direct),
                    "closed_formula_coefficients": json.dumps(formula),
                    "formula_matches_direct_burau": direct == formula,
                    "minimum_h_coefficient": min(direct),
                    "all_h_coefficients_positive": all(
                        coefficient > 0 for coefficient in direct
                    ),
                }
            )
    return rows


def render_report(rows: list[dict[str, object]], max_parameter: int) -> str:
    all_match = all(row["formula_matches_direct_burau"] for row in rows)
    all_positive = all(row["all_h_coefficients_positive"] for row in rows)
    minimum = min(int(row["minimum_h_coefficient"]) for row in rows)
    maximum_length = max(int(row["word_length"]) for row in rows)
    return "\n".join(
        [
            "# Positive B3 Two-Block Theorem Check",
            "",
            "## Theorem",
            "",
            "For all nonnegative integers `a,b`, let",
            "",
            "```text",
            "w(a,b) = sigma_1^(2a+1) sigma_2^(2b+1).",
            "```",
            "",
            "Its closure is a knot. If `V_n(y)` is the positive Fibonacci",
            "polynomial",
            "",
            "```text",
            "V_n(y) = sum_k C(n-k,k)y^(n-2k),",
            "```",
            "",
            "then for `b>=1` the Conjecture 7.10 polynomial is",
            "",
            "```text",
            "h_(a,b)(y) = V_a V_(b+1) + V_(a-1) V_(b-2),",
            "```",
            "",
            "where negative-index terms are zero. For `b=0`,",
            "`h_(a,0)=V_(a+1)`. Every allowed coefficient is strictly positive.",
            "",
            "The proof is in `POSITIVE_B3_TWO_BLOCK_THEOREM.md`. The generated",
            "table is a regression check of the closed formula against direct",
            "exact polynomial Burau arithmetic, not the proof itself.",
            "",
            "## Regression Scope",
            "",
            f"- Parameter range: `0 <= a,b <= {max_parameter}`",
            f"- Parameter pairs checked: `{len(rows)}`",
            f"- Maximum word length checked: `{maximum_length}`",
            f"- Formula matches direct Burau in every row: `{str(all_match).lower()}`",
            f"- Every checked coefficient positive: `{str(all_positive).lower()}`",
            f"- Minimum checked coefficient: `{minimum}`",
            "- Theorem status: `proved_exact`",
            "- Novelty status:",
            "  `apparently_unrecorded_specialization_pending_specialist_confirmation`",
            "- Novelty audit: `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`",
            "",
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-parameter", type=int, default=12)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "positive_b3_two_block",
    )
    args = parser.parse_args()
    rows = build_rows(args.max_parameter)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir / "positive_b3_two_block_check.csv").open(
        "w", encoding="utf-8", newline=""
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.output_dir / "POSITIVE_B3_TWO_BLOCK_THEOREM_CHECK.md").write_text(
        render_report(rows, args.max_parameter),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
