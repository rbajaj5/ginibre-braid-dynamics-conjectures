"""Exact check of the general-Conway-bound obstruction to C47."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.positive_b3_alexander import (  # noqa: E402
    h_coefficients_from_conway_u,
    trefoil_sum_h_coefficients,
)


def build_rows(max_summands: int) -> list[dict[str, object]]:
    if max_summands < 1:
        raise ValueError("max_summands must be positive")
    rows: list[dict[str, object]] = []
    for q in range(1, max_summands + 1):
        conway = tuple(comb(q, degree) for degree in range(q + 1))
        transformed = h_coefficients_from_conway_u(conway)
        formula = trefoil_sum_h_coefficients(q)
        rows.append(
            {
                "trefoil_summands_q": q,
                "conway_coefficients_in_z_squared": json.dumps(conway),
                "h_coefficients": json.dumps(transformed),
                "closed_formula_matches": transformed == formula,
                "minimum_h_coefficient": min(transformed),
                "all_h_coefficients_positive": all(
                    coefficient > 0 for coefficient in transformed
                ),
                "first_nonleading_coefficient": (
                    transformed[1] if len(transformed) > 1 else ""
                ),
                "first_nonleading_formula": (
                    -q * (q - 3) // 2 if q >= 2 else ""
                ),
            }
        )
    return rows


def render_report(rows: list[dict[str, object]]) -> str:
    first_failure = next(
        (
            int(row["trefoil_summands_q"])
            for row in rows
            if not row["all_h_coefficients_positive"]
        ),
        None,
    )
    lines = [
        "# Conway-Bound Obstruction For C47",
        "",
        "## Exact Statement",
        "",
        "The Conway polynomial of a connected sum of `q` positive trefoils is",
        "",
        "```text",
        "Conway(z) = (1 + z^2)^q.",
        "```",
        "",
        "Its coefficients attain the lower edge of the general positive-braid",
        "coefficient bounds quoted by Dunfield--Tiozzo. Under the transform used",
        "in Conjecture 7.10,",
        "",
        "```text",
        "f(x) = (x + 1)(x - 1)^q,",
        "b_k = (-1)^k [C(q,2k) - C(q,2k-1)].",
        "```",
        "",
        "In particular,",
        "",
        "```text",
        "b_1 = -q(q-3)/2.",
        "```",
        "",
        "Thus `b_1=0` for `q=3` and `b_1<0` for every `q>=4`.",
        "",
        "This does not refute Conjecture 7.10: these connected sums are general",
        "positive-braid knots. Braid-index additivity under connected sum gives",
        "braid index `q+1`, so the nonpositive cases beginning at `q=3` are not",
        "three-braid knot closures. The calculation proves that Conway",
        "positivity and the quoted general coefficient bounds alone cannot prove",
        "the three-strand conjecture. A proof must use B3-specific constraints.",
        "",
        f"- First nonpositive case in the checked table: `{first_failure}`",
        f"- Maximum trefoil-summand count checked: `{len(rows)}`",
        "- Arithmetic status: `exact_integer_identity`",
        "",
        "## Checked Values",
        "",
        "| q | h coefficients | minimum | all positive |",
        "| ---: | --- | ---: | --- |",
    ]
    for row in rows:
        lines.append(
            f"| {row['trefoil_summands_q']} | `{row['h_coefficients']}` | "
            f"{row['minimum_h_coefficient']} | "
            f"{str(row['all_h_coefficients_positive']).lower()} |"
        )
    lines.extend(
        [
            "",
            "## Research Consequence",
            "",
            "The next proof search should characterize the strict subset of Conway",
            "coefficient sequences realizable by positive B3 knot closures. The",
            "existing positive-Burau definiteness theorem is a more promising",
            "source of such constraints than positivity of the Conway polynomial",
            "alone.",
            "",
            "## Novelty Boundary",
            "",
            "- Novelty status:",
            "  `apparently_unrecorded_proof_strategy_observation`",
            "- Interpretation: exact no-go result for one proof strategy, not a",
            "  claim of a new topological theorem.",
            "- Novelty audit: `POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md`",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-summands", type=int, default=12)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "conway_bound_obstruction",
    )
    args = parser.parse_args()
    rows = build_rows(args.max_summands)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir / "conway_bound_obstruction.csv").open(
        "w", encoding="utf-8", newline=""
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.output_dir / "CONWAY_BOUND_OBSTRUCTION_REPORT.md").write_text(
        render_report(rows),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
