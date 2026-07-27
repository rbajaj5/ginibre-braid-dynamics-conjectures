"""Bounded exact check of Dunfield--Tiozzo Conjecture 7.10."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import closure_component_count  # noqa: E402
from src.positive_b3_alexander import (  # noqa: E402
    dunfield_tiozzo_h_coefficients,
    positive_burau_determinant_minus_identity,
    symmetric_trace_coordinate_polynomial,
)


def serialize_polynomial(polynomial: tuple[int, ...]) -> str:
    return json.dumps(list(polynomial), separators=(",", ":"))


def check_bound(max_length: int) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    if max_length < 2:
        raise ValueError("max_length must be at least two")

    summaries: list[dict[str, object]] = []
    counterexamples: list[dict[str, object]] = []
    for length in range(2, max_length + 1, 2):
        started = time.perf_counter()
        knot_words = 0
        minimum_coefficient: int | None = None
        minimum_word: tuple[int, ...] | None = None
        coefficient_checks = 0

        for word in product((1, 2), repeat=length):
            if closure_component_count(word) != 1:
                continue
            knot_words += 1
            coefficients = dunfield_tiozzo_h_coefficients(word)
            coefficient_checks += len(coefficients)
            local_minimum = min(coefficients)
            if minimum_coefficient is None or local_minimum < minimum_coefficient:
                minimum_coefficient = local_minimum
                minimum_word = word
            if local_minimum <= 0:
                determinant = positive_burau_determinant_minus_identity(word)
                trace_polynomial = symmetric_trace_coordinate_polynomial(
                    determinant,
                    length,
                )
                counterexamples.append(
                    {
                        "word_length": length,
                        "word": serialize_polynomial(word),
                        "determinant_polynomial": serialize_polynomial(determinant),
                        "trace_coordinate_polynomial": serialize_polynomial(
                            trace_polynomial
                        ),
                        "h_coefficients": serialize_polynomial(coefficients),
                        "minimum_h_coefficient": local_minimum,
                    }
                )

        summaries.append(
            {
                "word_length": length,
                "positive_words": 2**length,
                "knot_closure_words": knot_words,
                "h_coefficients_checked": coefficient_checks,
                "minimum_h_coefficient": minimum_coefficient,
                "minimum_word": serialize_polynomial(minimum_word or ()),
                "counterexamples": sum(
                    row["word_length"] == length for row in counterexamples
                ),
                "elapsed_seconds": round(time.perf_counter() - started, 6),
            }
        )
        print(
            f"length={length} knot_words={knot_words} "
            f"min_b={minimum_coefficient} "
            f"counterexamples={summaries[-1]['counterexamples']}"
        )
    return summaries, counterexamples


def write_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def render_report(
    max_length: int,
    summaries: list[dict[str, object]],
    counterexamples: list[dict[str, object]],
) -> str:
    total_words = sum(int(row["positive_words"]) for row in summaries)
    total_knots = sum(int(row["knot_closure_words"]) for row in summaries)
    total_coefficients = sum(
        int(row["h_coefficients_checked"]) for row in summaries
    )
    status = (
        "counterexample_found"
        if counterexamples
        else "no_counterexample_within_bound"
    )
    lines = [
        "# Positive B3 Coefficient-Positivity Check",
        "",
        "## Scope",
        "",
        "This is an exact bounded enumeration of positive three-braid words,",
        "using the polynomial reduced Burau representation. It tests",
        "Dunfield--Tiozzo Conjecture 7.10 for every word in the declared",
        "bound whose standard closure has one component.",
        "",
        f"- Maximum word length: `{max_length}`",
        f"- Positive words enumerated: `{total_words}`",
        f"- One-component words tested: `{total_knots}`",
        f"- Individual `h` coefficients checked: `{total_coefficients}`",
        f"- Status: `{status}`",
        "",
        "No-counterexample evidence within a finite word bound is not a proof",
        "of the published conjecture.",
        "",
        "## Results By Length",
        "",
        "| Length | Positive words | Knot words | Coefficients | Minimum b | Counterexamples | Seconds |",
        "| ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in summaries:
        lines.append(
            f"| {row['word_length']} | {row['positive_words']} | "
            f"{row['knot_closure_words']} | {row['h_coefficients_checked']} | "
            f"{row['minimum_h_coefficient']} | {row['counterexamples']} | "
            f"{row['elapsed_seconds']} |"
        )
    lines.extend(
        [
            "",
            "## Provenance",
            "",
            "The target is Conjecture 7.10 in:",
            "",
            "Nathan M. Dunfield and Giulio Tiozzo, *Roots of Alexander",
            "polynomials of random positive 3-braids*, Advances in Mathematics",
            "471 (2025), 110254. https://doi.org/10.1016/j.aim.2025.110254",
            "",
            "The repository does not claim authorship of the conjecture.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-length", type=int, default=18)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "positive_b3_coefficient_positivity",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    summaries, counterexamples = check_bound(args.max_length)

    write_csv(
        args.output_dir / "positive_b3_positivity_summary.csv",
        summaries,
        [
            "word_length",
            "positive_words",
            "knot_closure_words",
            "h_coefficients_checked",
            "minimum_h_coefficient",
            "minimum_word",
            "counterexamples",
            "elapsed_seconds",
        ],
    )
    write_csv(
        args.output_dir / "positive_b3_positivity_counterexamples.csv",
        counterexamples,
        [
            "word_length",
            "word",
            "determinant_polynomial",
            "trace_coordinate_polynomial",
            "h_coefficients",
            "minimum_h_coefficient",
        ],
    )
    (args.output_dir / "POSITIVE_B3_COEFFICIENT_POSITIVITY_REPORT.md").write_text(
        render_report(args.max_length, summaries, counterexamples),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

