#!/usr/bin/env python3
"""Regression fixtures for the global-frame full-twist theorem."""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Iterable, Sequence


Matrix2 = tuple[tuple[int, int], tuple[int, int]]


def matrix_multiply(left: Matrix2, right: Matrix2) -> Matrix2:
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


def burau_b3_word(word: Iterable[int], parameter: int = 2) -> Matrix2:
    """Evaluate a positive B3 word in the reduced Burau representation."""
    sigma_1: Matrix2 = ((-parameter, 1), (0, 1))
    sigma_2: Matrix2 = ((1, 0), (parameter, -parameter))
    generators = {1: sigma_1, 2: sigma_2}
    result: Matrix2 = ((1, 0), (0, 1))
    for generator in word:
        if generator not in generators:
            raise ValueError("this exact fixture accepts positive B3 words only")
        result = matrix_multiply(result, generators[generator])
    return result


def full_twist_word(strand_count: int) -> tuple[int, ...]:
    if strand_count < 2:
        raise ValueError("at least two strands are required")
    packet = tuple(range(1, strand_count))
    return packet * strand_count


def unwrap_increment(previous: float, current: float) -> float:
    increment = current - previous
    while increment <= -math.pi:
        increment += 2.0 * math.pi
    while increment > math.pi:
        increment -= 2.0 * math.pi
    return increment


def apply_frame(
    point: complex,
    time: float,
    winding: int,
    stretch_amplitude: float,
) -> complex:
    """Apply R(2 pi m t) diag(exp(s), exp(-s)) with det=1."""
    stretch = stretch_amplitude * math.sin(2.0 * math.pi * time)
    stretched = complex(
        math.exp(stretch) * point.real,
        math.exp(-stretch) * point.imag,
    )
    angle = 2.0 * math.pi * winding * time
    return complex(math.cos(angle), math.sin(angle)) * stretched


def pair_winding_rows(
    points: Sequence[complex],
    winding: int,
    stretch_amplitude: float,
    steps: int,
) -> list[dict[str, object]]:
    if len(set(points)) != len(points):
        raise ValueError("configuration points must be distinct")
    if steps < 8 * max(1, abs(winding)):
        raise ValueError("steps are too coarse to unwrap the requested winding")

    rows = []
    for first in range(len(points)):
        for second in range(first + 1, len(points)):
            previous_angle = None
            total_angle = 0.0
            minimum_distance = math.inf
            for step in range(steps + 1):
                time = step / steps
                first_point = apply_frame(
                    points[first],
                    time,
                    winding,
                    stretch_amplitude,
                )
                second_point = apply_frame(
                    points[second],
                    time,
                    winding,
                    stretch_amplitude,
                )
                difference = second_point - first_point
                minimum_distance = min(minimum_distance, abs(difference))
                angle = math.atan2(difference.imag, difference.real)
                if previous_angle is not None:
                    total_angle += unwrap_increment(previous_angle, angle)
                previous_angle = angle

            measured = total_angle / (2.0 * math.pi)
            rows.append(
                {
                    "first_index": first,
                    "second_index": second,
                    "declared_frame_winding": winding,
                    "measured_pair_winding": measured,
                    "absolute_winding_error": abs(measured - winding),
                    "minimum_pair_distance": minimum_distance,
                    "stretch_amplitude": stretch_amplitude,
                    "steps": steps,
                }
            )
    return rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run_checks() -> tuple[dict[str, object], list[dict[str, object]]]:
    points = (
        complex(-1.2, -0.3),
        complex(0.7, -0.8),
        complex(1.1, 0.9),
        complex(-0.4, 1.3),
    )
    rows = []
    for winding in (-2, -1, 0, 1, 2):
        rows.extend(
            pair_winding_rows(
                points,
                winding=winding,
                stretch_amplitude=0.65,
                steps=1024,
            )
        )

    maximum_winding_error = max(
        float(row["absolute_winding_error"]) for row in rows
    )
    minimum_pair_distance = min(
        float(row["minimum_pair_distance"]) for row in rows
    )

    full_twist_b3 = full_twist_word(3)
    full_twist_matrix = burau_b3_word(full_twist_b3)
    sigma_1 = burau_b3_word((1,))
    sigma_2 = burau_b3_word((2,))
    commutes_sigma_1 = (
        matrix_multiply(full_twist_matrix, sigma_1)
        == matrix_multiply(sigma_1, full_twist_matrix)
    )
    commutes_sigma_2 = (
        matrix_multiply(full_twist_matrix, sigma_2)
        == matrix_multiply(sigma_2, full_twist_matrix)
    )

    word_checks = []
    for strand_count in range(2, 9):
        word = full_twist_word(strand_count)
        word_checks.append(
            {
                "strand_count": strand_count,
                "word_length": len(word),
                "expected_word_length": strand_count * (strand_count - 1),
                "exponent_sum": sum(1 for _ in word),
                "expected_exponent_sum": strand_count * (strand_count - 1),
            }
        )

    status = (
        "pass"
        if maximum_winding_error < 1e-10
        and minimum_pair_distance > 0.0
        and full_twist_matrix == ((8, 0), (0, 8))
        and commutes_sigma_1
        and commutes_sigma_2
        and all(
            row["word_length"] == row["expected_word_length"]
            and row["exponent_sum"] == row["expected_exponent_sum"]
            for row in word_checks
        )
        else "fail"
    )
    summary = {
        "status": status,
        "frame_group": "SL(2,R) subset of GL+(2,R)",
        "configuration_points": len(points),
        "pair_rows": len(rows),
        "maximum_pair_winding_error": maximum_winding_error,
        "minimum_pair_distance": minimum_pair_distance,
        "b3_full_twist_word": list(full_twist_b3),
        "b3_burau_parameter": 2,
        "b3_full_twist_burau_matrix": [
            list(full_twist_matrix[0]),
            list(full_twist_matrix[1]),
        ],
        "b3_full_twist_commutes_with_sigma_1": commutes_sigma_1,
        "b3_full_twist_commutes_with_sigma_2": commutes_sigma_2,
        "word_checks": word_checks,
        "claim_scope": (
            "regression fixtures for a standard-results topological proof; "
            "not an orbit-closure or measure-rigidity computation"
        ),
    }
    return summary, rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results/moduli_frame_braid_twist"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    summary, rows = run_checks()
    (args.output_dir / "verification.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    write_csv(args.output_dir / "pair_winding_checks.csv", rows)
    print(json.dumps(summary, indent=2))
    if summary["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
