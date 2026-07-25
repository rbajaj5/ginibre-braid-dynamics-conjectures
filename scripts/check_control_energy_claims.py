"""Check exact canonical-control energy and bridge-action claims."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import all_words  # noqa: E402
from src.controlled_braids import (  # noqa: E402
    braid_safe_tube_exit_action,
    burau_shortest_word_map,
    canonical_word_energy_pi_squared_coefficient,
    optimal_canonical_durations,
    optimal_canonical_energy_pi_squared_coefficient,
    pinned_bridge_tent_action,
    pinned_bridge_tube_exit_action,
    scheduled_canonical_energy_pi_squared_coefficient,
)


def fraction_payload(value: Fraction) -> dict[str, int | str]:
    return {
        "numerator": value.numerator,
        "denominator": value.denominator,
        "text": str(value),
    }


def check_equal_spacing_energy(
    max_word_length: int,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for length in range(max_word_length + 1):
        expected = Fraction(length * length, 2)
        checked = 0
        for word in all_words(length):
            observed = canonical_word_energy_pi_squared_coefficient(word, 1)
            if observed != expected:
                raise AssertionError(
                    f"word {word} has energy coefficient {observed}, "
                    f"expected {expected}"
                )
            checked += 1
        rows.append(
            {
                "word_length": length,
                "words_checked": checked,
                "energy_pi_squared_coefficient": fraction_payload(expected),
            }
        )
    return rows


def check_weighted_schedule() -> dict[str, object]:
    distances = (Fraction(1), Fraction(2), Fraction(2), Fraction(2))
    durations = optimal_canonical_durations(distances, 1)
    optimum = optimal_canonical_energy_pi_squared_coefficient(distances, 1)
    scheduled = scheduled_canonical_energy_pi_squared_coefficient(
        distances,
        durations,
    )
    if scheduled != optimum:
        raise AssertionError("proportional schedule did not attain the optimum")
    return {
        "primitive_distances": [str(value) for value in distances],
        "optimal_durations": [str(value) for value in durations],
        "energy_pi_squared_coefficient": fraction_payload(optimum),
    }


def check_quotient_compiler(
    primes: tuple[int, ...],
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for prime in primes:
        words = burau_shortest_word_map(prime)
        lengths = [len(word) for word in words.values()]
        coefficients = [
            canonical_word_energy_pi_squared_coefficient(word, 1)
            for word in words.values()
        ]
        rows.append(
            {
                "prime": prime,
                "state_count": len(words),
                "cayley_diameter": max(lengths),
                "maximum_energy_pi_squared_coefficient": fraction_payload(
                    max(coefficients)
                ),
                "mean_energy_pi_squared_coefficient": fraction_payload(
                    sum(coefficients, Fraction()) / len(coefficients)
                ),
            }
        )
    return rows


def check_bridge_actions() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for clearance in (Fraction(1, 2), Fraction(1), Fraction(2)):
        radius = clearance / 2
        midpoint = pinned_bridge_tent_action(radius, 1, Fraction(1, 2))
        optimum = pinned_bridge_tube_exit_action(radius, 1)
        safe_tube = braid_safe_tube_exit_action(clearance, 1)
        if midpoint != optimum or optimum != safe_tube:
            raise AssertionError("bridge action formulas disagree")
        rows.append(
            {
                "clearance": str(clearance),
                "safe_tube_radius": str(radius),
                "horizon": "1",
                "minimum_action": fraction_payload(optimum),
                "small_noise_log_probability_rate": (
                    f"-{optimum}/sigma^2"
                ),
            }
        )
    return rows


def render_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Braid Control Energy Results",
        "",
        f"Generated: `{payload['generated_utc']}`",
        "",
        "## Canonical Equal-Spacing Compiler",
        "",
        "For a signed word of length `L` executed in horizon `T=1`, the",
        "optimally scheduled canonical semicircle compiler has energy",
        "",
        "```text",
        "E = (L^2/2) pi^2.",
        "```",
        "",
        "| L | words checked | coefficient of pi^2 |",
        "| ---: | ---: | ---: |",
    ]
    for row in payload["equal_spacing_energy"]:
        coefficient = row["energy_pi_squared_coefficient"]["text"]
        lines.append(
            f"| {row['word_length']} | {row['words_checked']} | "
            f"`{coefficient}` |"
        )

    weighted = payload["weighted_schedule"]
    lines.extend(
        [
            "",
            "## Unequal-Distance Timing Fixture",
            "",
            (
                f"- Primitive distances: `{weighted['primitive_distances']}`"
            ),
            f"- Optimal durations: `{weighted['optimal_durations']}`",
            (
                "- Energy coefficient: "
                f"`{weighted['energy_pi_squared_coefficient']['text']}`"
            ),
            "",
            "Time is allocated in proportion to exchange distance.",
            "",
            "## Finite-Quotient Compiler",
            "",
            "| p | states | diameter | max coefficient | mean coefficient |",
            "| ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in payload["quotient_compiler"]:
        lines.append(
            f"| {row['prime']} | {row['state_count']} | "
            f"{row['cayley_diameter']} | "
            f"`{row['maximum_energy_pi_squared_coefficient']['text']}` | "
            f"`{row['mean_energy_pi_squared_coefficient']['text']}` |"
        )

    lines.extend(
        [
            "",
            "Because equal-spacing canonical energy is strictly increasing in",
            "word length, the breadth-first word from T21 minimizes energy among",
            "canonical compiled words reaching the same finite quotient state.",
            "",
            "## Pinned-Bridge Safe-Tube Exit",
            "",
            "| clearance | tube radius | minimum action |",
            "| ---: | ---: | ---: |",
        ]
    )
    for row in payload["bridge_actions"]:
        lines.append(
            f"| `{row['clearance']}` | `{row['safe_tube_radius']}` | "
            f"`{row['minimum_action']['text']}` |"
        )

    lines.extend(
        [
            "",
            "For clearance `Delta` and horizon `T`, the sufficient braid-safe",
            "tube has radius `Delta/2`, and its exact Cameron-Martin exit action",
            "is `Delta^2/(2T)`. The pinned Gaussian path large-deviation",
            "principle therefore gives the logarithmic tube-exit exponent",
            "`-Delta^2/(2T)` at speed `1/sigma^2`.",
            "",
            "This is the exit rate of the sufficient tracking tube, not the",
            "failure rate of the braid class itself. A path may leave this tube",
            "and still realize the target braid.",
            "",
            "## Interpretation",
            "",
            "- The baseline compiler is exactly order-blind at equal spacing.",
            "- Any packet-order energy effect must enter through geometry,",
            "  obstacles, dynamics, actuation, or robustness constraints.",
            "- The same quadratic action appears as deterministic control",
            "  energy and as the stochastic small-noise rate function.",
            "- No Ginibre asymptotic, physical-drone optimum, or quantum",
            "  computation claim is established.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-word-length", type=int, default=7)
    parser.add_argument("--write-results", action="store_true")
    args = parser.parse_args()
    if args.max_word_length < 0:
        parser.error("--max-word-length must be nonnegative")

    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "scope": (
            "exact rational checks of the canonical compiler and bridge action"
        ),
        "configuration": {
            "max_word_length": args.max_word_length,
            "horizon": 1,
            "primes": [2, 3, 5, 7],
        },
        "equal_spacing_energy": check_equal_spacing_energy(
            args.max_word_length
        ),
        "weighted_schedule": check_weighted_schedule(),
        "quotient_compiler": check_quotient_compiler((2, 3, 5, 7)),
        "bridge_actions": check_bridge_actions(),
        "new_ginibre_asymptotic_theorems": [],
    }

    if args.write_results:
        results_dir = ROOT / "results"
        results_dir.mkdir(exist_ok=True)
        (results_dir / "control_energy_results.json").write_text(
            json.dumps(payload, indent=2) + "\n",
            encoding="utf-8",
        )
        (results_dir / "CONTROL_ENERGY_RESULTS.md").write_text(
            render_markdown(payload),
            encoding="utf-8",
        )

    print(render_markdown(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
