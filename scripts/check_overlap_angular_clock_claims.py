#!/usr/bin/env python3
"""Write deterministic regression fixtures for T51-T53."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.overlap_angular_clock import (  # noqa: E402
    angular_clock_cap,
    relative_overlap_intensity,
    winding_bound_under_caps,
)


RESULTS = ROOT / "results"


def main() -> None:
    fixtures = [
        {
            "fixture": "orthogonal_relative_noise",
            "overlap_ii": 1.0,
            "overlap_jj": 1.0,
            "overlap_ij": [0.0, 0.0],
        },
        {
            "fixture": "perfect_common_noise_semidefinite_boundary",
            "overlap_ii": 1.0,
            "overlap_jj": 1.0,
            "overlap_ij": [1.0, 0.0],
        },
        {
            "fixture": "complex_positive_definite_overlap",
            "overlap_ii": 4.0,
            "overlap_jj": 3.0,
            "overlap_ij": [1.0, 2.0],
        },
    ]
    for row in fixtures:
        overlap_ij = complex(*row["overlap_ij"])
        row["relative_overlap_intensity"] = relative_overlap_intensity(
            row["overlap_ii"],
            row["overlap_jj"],
            overlap_ij,
        )

    cap_fixture = {
        "matrix_size": 20,
        "diagonal_overlap_cap": 3.0,
        "gap_floor": 0.5,
        "horizon": 2.0,
    }
    cap_arguments = dict(cap_fixture)
    cap_fixture["angular_clock_cap"] = angular_clock_cap(**cap_arguments)
    cap_fixture["one_turn_probability_bound"] = winding_bound_under_caps(
        winding_turns=1,
        **cap_arguments,
    )
    cap_fixture["two_turn_probability_bound"] = winding_bound_under_caps(
        winding_turns=2,
        **cap_arguments,
    )

    payload = {
        "claim_scope": "deterministic regression only",
        "theorems": ["T51", "T52", "T53"],
        "overlap_fixtures": fixtures,
        "cap_fixture": cap_fixture,
    }
    RESULTS.mkdir(parents=True, exist_ok=True)
    json_path = RESULTS / "overlap_angular_clock_results.json"
    md_path = RESULTS / "OVERLAP_ANGULAR_CLOCK_RESULTS.md"
    json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(
        "\n".join(
            [
                "# Overlap Angular Clock Results",
                "",
                "These are deterministic formula checks, not simulations and not",
                "evidence for a Ginibre asymptotic law.",
                "",
                "## Relative-Overlap Fixtures",
                "",
                "| Fixture | Relative intensity |",
                "| --- | ---: |",
                *[
                    f"| `{row['fixture']}` | "
                    f"{row['relative_overlap_intensity']:.6g} |"
                    for row in fixtures
                ],
                "",
                "## Gap-Overlap Cap Fixture",
                "",
                f"- Angular clock cap: `{cap_fixture['angular_clock_cap']:.6g}`",
                "- One-turn bound: "
                f"`{cap_fixture['one_turn_probability_bound']:.6g}`",
                "- Two-turn bound: "
                f"`{cap_fixture['two_turn_probability_bound']:.6g}`",
                "",
                "The bounds are the exact formulas in T52-T53 evaluated at one",
                "declared parameter fixture. They do not estimate the probability",
                "that stationary Ginibre paths satisfy the required caps.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(json_path)
    print(md_path)


if __name__ == "__main__":
    main()
