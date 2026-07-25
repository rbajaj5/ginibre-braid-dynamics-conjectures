#!/usr/bin/env python3
"""Write exact finite fixtures for T54-T55."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ising_boltzmann import (  # noqa: E402
    compound_poisson_character,
    invert_parity_character_transform,
    one_pair_parity_probabilities,
    parity_character_transform,
)


RESULTS = ROOT / "results"


def main() -> None:
    law = {
        (0, 0, 0): 0.15,
        (0, 0, 1): 0.05,
        (0, 1, 0): 0.10,
        (0, 1, 1): 0.20,
        (1, 0, 0): 0.05,
        (1, 0, 1): 0.15,
        (1, 1, 0): 0.10,
        (1, 1, 1): 0.20,
    }
    transform = parity_character_transform(law)
    recovered = invert_parity_character_transform(transform)
    max_error = max(abs(law[state] - recovered[state]) for state in law)

    rates = {(1, 0, 0): 0.4, (0, 1, 1): 0.25}
    time = 2.0
    character = (1, 0, 0)
    kinetic_character = compound_poisson_character(character, rates, time)
    even, odd = one_pair_parity_probabilities(0.4, time)

    payload = {
        "claim_scope": "exact finite algebra; no Ginibre kinetic limit",
        "theorems": ["T54", "T55"],
        "walsh_inversion_max_error": max_error,
        "marked_rates": {"100": 0.4, "011": 0.25},
        "time": time,
        "character_100": kinetic_character,
        "one_pair_even_probability": even,
        "one_pair_odd_probability": odd,
    }
    RESULTS.mkdir(parents=True, exist_ok=True)
    json_path = RESULTS / "ising_boltzmann_results.json"
    md_path = RESULTS / "ISING_BOLTZMANN_RESULTS.md"
    json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(
        "\n".join(
            [
                "# Ising-Boltzmann Finite Results",
                "",
                "These fixtures check finite Fourier inversion and the exact",
                "compound-Poisson character formula. They do not derive a",
                "Boltzmann equation from Ginibre matrix dynamics.",
                "",
                f"- Walsh inversion maximum error: `{max_error:.3g}`",
                f"- Character `(1,0,0)` at time `{time:g}`: "
                f"`{kinetic_character:.12g}`",
                f"- One-pair even probability: `{even:.12g}`",
                f"- One-pair odd probability: `{odd:.12g}`",
                "",
                "C44-C46 remain open.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(json_path)
    print(md_path)


if __name__ == "__main__":
    main()
