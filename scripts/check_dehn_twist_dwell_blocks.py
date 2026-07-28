"""Generate exact two-block Dehn-twist phase-diagram fixtures."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.dehn_twist_actors import python_braid_word_matrix
from src.dehn_twist_dwell import (
    matrix_determinant,
    opposite_sign_fixed_budget_optimum,
    two_block_dilatation,
    two_block_entropy,
    two_block_mapping_class_shadow,
    two_block_matrix,
    two_block_trace,
)


def word_for_blocks(a: int, b: int) -> tuple[int, ...]:
    return (
        (1 if a > 0 else -1,) * abs(a)
        + (2 if b > 0 else -2,) * abs(b)
    )


def word_text(word: tuple[int, ...]) -> str:
    return " ".join(str(value) for value in word)


def matrix_text(matrix: tuple[tuple[int, int], tuple[int, int]]) -> str:
    return (
        f"[[{matrix[0][0]},{matrix[0][1]}],"
        f"[{matrix[1][0]},{matrix[1][1]}]]"
    )


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def grid_rows(max_abs_exponent: int) -> list[dict[str, Any]]:
    rows = []
    for a in range(-max_abs_exponent, max_abs_exponent + 1):
        for b in range(-max_abs_exponent, max_abs_exponent + 1):
            if a == 0 or b == 0:
                continue
            matrix = two_block_matrix(a, b)
            direct = python_braid_word_matrix(word_for_blocks(a, b))
            rows.append(
                {
                    "a": a,
                    "b": b,
                    "a_times_b": a * b,
                    "absolute_word_length": abs(a) + abs(b),
                    "trace": two_block_trace(a, b),
                    "determinant": matrix_determinant(matrix),
                    "matrix": matrix_text(matrix),
                    "mapping_class_shadow": two_block_mapping_class_shadow(a, b),
                    "dilatation": two_block_dilatation(a, b),
                    "entropy": two_block_entropy(a, b),
                    "direct_word_matrix_matches": matrix == direct,
                    "closure_knot_type_claimed": False,
                }
            )
    return rows


def motif_rows() -> list[dict[str, Any]]:
    motifs = {
        "alternating_positive_12": (1, 1),
        "pair_hold_1122": (2, 2),
        "pair_hold_1222": (1, 3),
        "pair_hold_neg1112": (-3, -1),
        "pair_hold_neg1222": (-1, -3),
        "mixed_sign_11_neg22": (2, -2),
        "same_sign_threshold_122222": (1, 5),
    }
    rows = []
    for name, (a, b) in motifs.items():
        word = word_for_blocks(a, b)
        matrix = two_block_matrix(a, b)
        rows.append(
            {
                "motif": name,
                "a": a,
                "b": b,
                "word": word_text(word),
                "word_length": len(word),
                "trace": two_block_trace(a, b),
                "matrix": matrix_text(matrix),
                "mapping_class_shadow": two_block_mapping_class_shadow(a, b),
                "dilatation": two_block_dilatation(a, b),
                "entropy": two_block_entropy(a, b),
                "is_hyperbolic_shadow": abs(two_block_trace(a, b)) > 2,
                "is_knot_or_closure_classification": False,
            }
        )
    return rows


def optimum_rows(max_budget: int) -> list[dict[str, Any]]:
    return [
        opposite_sign_fixed_budget_optimum(length)
        for length in range(2, max_budget + 1)
    ]


def report_text(
    grid: list[dict[str, Any]],
    motifs: list[dict[str, Any]],
    optima: list[dict[str, Any]],
) -> str:
    class_counts: dict[str, int] = {}
    for row in grid:
        key = str(row["mapping_class_shadow"])
        class_counts[key] = class_counts.get(key, 0) + 1
    classes = "\n".join(
        f"- `{key}`: {value}"
        for key, value in sorted(class_counts.items())
    )
    motif_table = "\n".join(
        "| {motif} | `{word}` | {trace} | `{mapping_class_shadow}` | "
        "{dilatation:.6f} |".format(**row)
        for row in motifs
    )
    return f"""# Dehn-Twist Dwell-Block Report

## Exact statement

With `A=[[1,1],[0,1]]` and `B=[[1,0],[-1,1]]`,

```text
A^a B^b = [[1-ab,a],[-b,1]],
trace(A^a B^b) = 2-ab,
det(A^a B^b) = 1.
```

For nonzero integer exponents:

- `ab` in `{{1,2,3}}` gives an elliptic/periodic genus-one shadow;
- `ab=4` gives a parabolic/reducible shadow;
- `ab<0` or `ab>4` gives a hyperbolic/pseudo-Anosov shadow.

On the hyperbolic set, the stretch factor is

```text
lambda = (|2-ab| + sqrt((2-ab)^2-4))/2.
```

At fixed opposite-sign dwell budget `L=|a|+|b|`, this factor is maximized
when `|a|` and `|b|` are as balanced as possible, because their product is
then `floor(L^2/4)`.

## Repository motifs

| Motif | Word | Trace | Mapping-class shadow | Stretch |
| --- | --- | ---: | --- | ---: |
{motif_table}

The existing `1122` motif is parabolic in this shadow. The `1222`,
`-1 -1 -1 -2`, and `-1 -2 -2 -2` motifs are elliptic. Opposite-sign
two-block dwell is always hyperbolic for nonzero blocks. Thus a target motif
hit is not automatically evidence of pseudo-Anosov mapping-class complexity,
and neither property classifies the knot type of the braid closure.

## Bounded regression

- Exponent grid rows: **{len(grid)}**
- Opposite-sign fixed-budget rows: **{len(optima)}**
- Every closed-form matrix matched direct arbitrary-precision word evaluation:
  **{all(bool(row['direct_word_matrix_matches']) for row in grid)}**
- Every determinant was one:
  **{all(int(row['determinant']) == 1 for row in grid)}**

Grid type counts:

{classes}

The finite grid checks the implementation. The unbounded formula and phase
diagram follow symbolically from matrix multiplication and the genus-one trace
classification.

## Literature and novelty

The Dehn-twist braid relation, torus homology action, and trace classification
are standard mapping-class facts. Work on subgroups generated by powers of
torus twists supplies a broader literature setting. This repository's
motif-specific phase table and fixed-budget statement are elementary exact
corollaries. They are useful diagnostics, not claimed literature-new theorems.

## Decision

Add `log(lambda)` as a mapping-class stretch diagnostic for ordered B3 packet
blocks, alongside pair winding and word grammar. Keep it separate from closure
knot names, polynomial invariants, and final topology statuses.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-abs-exponent", type=int, default=16)
    parser.add_argument("--max-budget", type=int, default=32)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "dehn_twist_dwell_blocks",
    )
    args = parser.parse_args()
    if args.max_abs_exponent < 1:
        raise ValueError("--max-abs-exponent must be positive")
    if args.max_budget < 2:
        raise ValueError("--max-budget must be at least two")
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    grid = grid_rows(args.max_abs_exponent)
    motifs = motif_rows()
    optima = optimum_rows(args.max_budget)
    write_csv(output_dir / "dehn_twist_dwell_grid.csv", grid)
    write_csv(output_dir / "dehn_twist_dwell_motifs.csv", motifs)
    write_csv(output_dir / "dehn_twist_dwell_budget_optima.csv", optima)
    (output_dir / "DEHN_TWIST_DWELL_BLOCK_REPORT.md").write_text(
        report_text(grid, motifs, optima),
        encoding="utf-8",
    )
    print(
        f"wrote {len(grid)} grid rows, {len(motifs)} motifs, "
        f"and {len(optima)} budget optima",
        flush=True,
    )


if __name__ == "__main__":
    main()
