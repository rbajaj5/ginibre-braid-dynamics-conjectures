#!/usr/bin/env python3
"""Write deterministic regression fixtures for T56-T57."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.discriminant_angular_clock import (  # noqa: E402
    braid_exponent_tail_bound,
    discriminant_angular_clock_rate,
    ou_log_discriminant_drift,
    vandermonde_log_gradient,
    vandermonde_scaling_identity,
)


RESULTS = ROOT / "results"


def as_pair(value: complex) -> list[float]:
    return [float(value.real), float(value.imag)]


def main() -> None:
    eigenvalues = (0j, 1 + 1j, -2 + 0.5j)
    identity_overlap = (
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
    )
    gradient = vandermonde_log_gradient(eigenvalues)
    scaling = vandermonde_scaling_identity(eigenvalues)
    clock_rate = discriminant_angular_clock_rate(
        matrix_size=3,
        eigenvalues=eigenvalues,
        overlap=identity_overlap,
    )

    two_particle_gap = 2 - 1j
    two_particle_rate = discriminant_angular_clock_rate(
        matrix_size=2,
        eigenvalues=(two_particle_gap, 0j),
        overlap=((1, 0), (0, 1)),
    )
    two_particle_pair_rate = 1.0 / (2.0 * abs(two_particle_gap) ** 2)

    payload = {
        "claim_scope": "deterministic symbolic-regression fixtures only",
        "theorems": ["T56", "T57"],
        "novelty_status": (
            "apparently_unrecorded_synthesis_pending_specialist_review"
        ),
        "three_particle_fixture": {
            "eigenvalues": [as_pair(value) for value in eigenvalues],
            "vandermonde_log_gradient": [as_pair(value) for value in gradient],
            "scaling_identity_actual": as_pair(scaling),
            "scaling_identity_expected": 3.0,
            "identity_overlap_clock_rate": clock_rate,
            "ou_log_discriminant_drift_mass_0_7": (
                ou_log_discriminant_drift(matrix_size=3, mass=0.7)
            ),
        },
        "two_particle_normalization": {
            "gap": as_pair(two_particle_gap),
            "pair_angle_clock_rate": two_particle_pair_rate,
            "discriminant_angle_clock_rate": two_particle_rate,
            "ratio": two_particle_rate / two_particle_pair_rate,
        },
        "tail_fixture": {
            "clock_cap": 4.0,
            "one_exponent_unit": braid_exponent_tail_bound(
                exponent_threshold=1,
                clock_cap=4.0,
            ),
            "two_exponent_units": braid_exponent_tail_bound(
                exponent_threshold=2,
                clock_cap=4.0,
            ),
        },
    }

    RESULTS.mkdir(parents=True, exist_ok=True)
    json_path = RESULTS / "discriminant_angular_clock_results.json"
    md_path = RESULTS / "DISCRIMINANT_ANGULAR_CLOCK_RESULTS.md"
    json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(
        "\n".join(
            [
                "# Discriminant Angular Clock Results",
                "",
                "These deterministic fixtures check constants and index ordering",
                "for T56-T57. They do not simulate a matrix process, establish a",
                "Ginibre clock-tail law, or prove literature novelty.",
                "",
                "## Scaling and OU Fixture",
                "",
                "- `sum_i lambda_i b_i`: "
                f"`{scaling.real:.12g} + {scaling.imag:.12g}i`",
                "- Expected `N(N-1)/2`: `3`",
                f"- Identity-overlap clock rate: `{clock_rate:.12g}`",
                "- OU log-discriminant drift at `N=3`, `mass=0.7`: "
                f"`{payload['three_particle_fixture']['ou_log_discriminant_drift_mass_0_7']:.12g}`",
                "",
                "## Two-Particle Factor-of-Four Check",
                "",
                f"- Pair-angle clock rate: `{two_particle_pair_rate:.12g}`",
                f"- Discriminant-angle clock rate: `{two_particle_rate:.12g}`",
                "- Ratio: "
                f"`{payload['two_particle_normalization']['ratio']:.12g}`",
                "",
                "The ratio is four because the discriminant angle is twice the",
                "relative pair angle.",
                "",
                "## Clock-Capped Braid Tail Fixture",
                "",
                "- Clock cap: `4`",
                "- One exponent unit: "
                f"`{payload['tail_fixture']['one_exponent_unit']:.12g}`",
                "- Two exponent units: "
                f"`{payload['tail_fixture']['two_exponent_units']:.12g}`",
                "",
                "## Novelty Boundary",
                "",
                "Yabuoku already records the reciprocal-Vandermonde local",
                "martingale, overlap-dependent quadratic variations, and a",
                "Brownian time change. The discriminant-angle and braid-tail",
                "chain is retained only as an apparently unrecorded synthesis",
                "pending specialist review.",
                "",
                "The braid statement applies on a genuine closed-loop event",
                "under the same local-martingale law. Conditioning a matrix",
                "diffusion to close changes its drift and requires a separate",
                "bridge analysis.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(json_path)
    print(md_path)


if __name__ == "__main__":
    main()
