"""Exact bounded check of the positive-B3 four-odd-block conjecture."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.positive_b3_alexander import (  # noqa: E402
    four_odd_block_positive_b3_h_coefficients,
    four_odd_block_product_gap_coefficients,
    polynomial_multiply,
    two_block_positive_b3_h_polynomial,
)


def build_rows(max_parameter: int) -> list[dict[str, object]]:
    if max_parameter < 0:
        raise ValueError("max_parameter must be nonnegative")
    rows: list[dict[str, object]] = []
    for a, b, c, d in product(range(max_parameter + 1), repeat=4):
        direct = four_odd_block_positive_b3_h_coefficients(a, b, c, d)
        gap = four_odd_block_product_gap_coefficients(a, b, c, d)
        half_length = a + b + c + d + 2
        product_polynomial = polynomial_multiply(
            two_block_positive_b3_h_polynomial(a, b),
            two_block_positive_b3_h_polynomial(c, d),
        )
        product_coefficients = tuple(
            product_polynomial[half_length - 2 * index]
            if half_length - 2 * index < len(product_polynomial)
            else 0
            for index in range(half_length // 2 + 1)
        )
        rows.append(
            {
                "a": a,
                "b": b,
                "c": c,
                "d": d,
                "word_length": 2 * half_length,
                "h_coefficients": json.dumps(direct),
                "paired_two_block_product_coefficients": json.dumps(
                    product_coefficients
                ),
                "gap_coefficients": json.dumps(gap),
                "all_h_coefficients_positive": all(
                    value > 0 for value in direct
                ),
                "product_gap_coefficientwise_nonnegative": all(
                    value >= 0 for value in gap
                ),
                "minimum_gap_coefficient": min(gap),
            }
        )
    return rows


def render_report(rows: list[dict[str, object]], max_parameter: int) -> str:
    no_counterexample = all(
        row["product_gap_coefficientwise_nonnegative"] for row in rows
    )
    all_positive = all(row["all_h_coefficients_positive"] for row in rows)
    maximum_length = max(int(row["word_length"]) for row in rows)
    minimum_gap = min(int(row["minimum_gap_coefficient"]) for row in rows)
    return f"""# Positive B3 Four-Odd-Block Exact Check

## Candidate Inequality

For nonnegative `a,b,c,d`, let

```text
w = sigma1^(2a+1) sigma2^(2b+1)
    sigma1^(2c+1) sigma2^(2d+1).
```

Let `H4(a,b,c,d)` be its Dunfield--Tiozzo `h` polynomial and let
`H2(a,b)` be the proved two-block polynomial. The checked strengthening is

```text
H4(a,b,c,d) - H2(a,b) H2(c,d)
```

having nonnegative coefficients. If true for all parameters, strict positivity
of the two-block factors would prove Conjecture 7.10 for this four-syllable
family.

## Exact Scope

- Parameter box: `0 <= a,b,c,d <= {max_parameter}`
- Parameter tuples checked: `{len(rows)}`
- Maximum braid-word length: `{maximum_length}`
- Every four-block `h` coefficient positive: `{str(all_positive).lower()}`
- No coefficientwise-domination counterexample: `{str(no_counterexample).lower()}`
- Minimum checked gap coefficient: `{minimum_gap}`

All rows use exact integer polynomial Burau arithmetic. This is exhaustive only
inside the displayed parameter box. It is not a proof of the unbounded
inequality or of Dunfield--Tiozzo Conjecture 7.10.

## Decision

The four-odd-block inequality is a sharper symbolic target than an unspecified
"invariant cone": prove the displayed gap formula coefficientwise, or find its
first exact counterexample. Status: `open_with_bounded_exact_no_counterexample`.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-parameter", type=int, default=10)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "positive_b3_four_odd_block",
    )
    args = parser.parse_args()
    rows = build_rows(args.max_parameter)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir / "positive_b3_four_odd_block_check.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (
        args.output_dir / "POSITIVE_B3_FOUR_ODD_BLOCK_CHECK.md"
    ).write_text(render_report(rows, args.max_parameter), encoding="utf-8")
    print(
        f"checked {len(rows)} four-block tuples; "
        "counterexample="
        f"{not all(row['product_gap_coefficientwise_nonnegative'] for row in rows)}"
    )


if __name__ == "__main__":
    main()
