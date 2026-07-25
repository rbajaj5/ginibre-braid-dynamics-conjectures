"""Check exact nonlinear moving-well and synchronized-clock braid fixtures."""

from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import (  # noqa: E402
    discriminant_winding,
    pure_pair_winding_vector,
    reduced_burau_minus_one,
    reduced_burau_mod,
)
from src.controlled_braids import (  # noqa: E402
    extract_artin_word_from_point_path,
    path_min_pair_distance,
)
from src.moving_well_braids import (  # noqa: E402
    apply_matrix,
    clock_discriminant_winding,
    clock_energy_pi_squared_coefficient,
    clock_full_twist_word_b3,
    clock_minimum_clearance,
    clock_pair_winding_vector,
    moving_well_reference_path_b3,
    quartic_mean_square_upper_bound,
    quartic_stationary_normalization,
    regular_polygon_clock_path,
    splay_hessian_matrix,
    splay_relative_linear_rate,
)


def check_clock_topology() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for n_agents in (3, 4, 5):
        for turns in (-2, -1, 1, 2):
            path = regular_polygon_clock_path(
                n_agents=n_agents,
                radius=1.0,
                turns=turns,
                sample_count=720 * abs(turns) + 1,
            )
            observed_clearance = path_min_pair_distance(path)
            expected_clearance = clock_minimum_clearance(n_agents, 1.0)
            observed_discriminant = discriminant_winding(path)
            expected_discriminant = clock_discriminant_winding(
                n_agents,
                turns,
            )
            if not math.isclose(
                observed_clearance,
                expected_clearance,
                rel_tol=1e-10,
                abs_tol=1e-10,
            ):
                raise AssertionError("clock clearance fixture failed")
            if not math.isclose(
                observed_discriminant,
                expected_discriminant,
                rel_tol=1e-10,
                abs_tol=1e-8,
            ):
                raise AssertionError("clock discriminant fixture failed")

            row: dict[str, object] = {
                "n_agents": n_agents,
                "turns": turns,
                "samples": len(path),
                "expected_clearance": expected_clearance,
                "observed_clearance": observed_clearance,
                "expected_pair_winding": list(
                    clock_pair_winding_vector(n_agents, turns)
                ),
                "expected_discriminant_winding": expected_discriminant,
                "observed_discriminant_winding": observed_discriminant,
            }
            if n_agents == 3:
                extracted_word = extract_artin_word_from_point_path(path)
                canonical_word = clock_full_twist_word_b3(turns)
                pair_winding = pure_pair_winding_vector(extracted_word)
                if pair_winding != clock_pair_winding_vector(3, turns):
                    raise AssertionError("B3 clock pair winding fixture failed")
                if reduced_burau_minus_one(
                    extracted_word
                ) != reduced_burau_minus_one(canonical_word):
                    raise AssertionError("B3 clock central word fixture failed")
                row.update(
                    {
                        "extracted_word": list(extracted_word),
                        "canonical_full_twist_word": list(canonical_word),
                        "observed_pair_winding": list(pair_winding),
                    }
                )
            rows.append(row)
    return rows


def check_quartic_wells() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for a, b, diffusion in (
        (1.0, 0.0, 0.25),
        (1.0, 1.0, 0.25),
        (2.0, 0.5, 0.5),
    ):
        rows.append(
            {
                "linear_strength": a,
                "quartic_strength": b,
                "diffusion": diffusion,
                "stationary_normalization": (
                    quartic_stationary_normalization(a, b, diffusion)
                ),
                "mean_square_bound_t1_from_r2_1": (
                    quartic_mean_square_upper_bound(
                        initial_squared_radius=1.0,
                        linear_strength=a,
                        diffusion=diffusion,
                        time=1.0,
                    )
                ),
                "stationary_mean_square_upper_bound": 2.0 * diffusion / a,
            }
        )
    return rows


def check_splay_hessian() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for n_agents in (3, 4, 5, 6):
        for coupling in (Fraction(1, 2), Fraction(1), Fraction(2)):
            matrix = splay_hessian_matrix(n_agents, coupling)
            zero_mode = (Fraction(1),) * n_agents
            if apply_matrix(matrix, zero_mode) != (Fraction(),) * n_agents:
                raise AssertionError("splay Hessian did not kill global phase")
            rate = splay_relative_linear_rate(n_agents, coupling)
            for index in range(n_agents - 1):
                relative_mode = [Fraction() for _ in range(n_agents)]
                relative_mode[index] = Fraction(1)
                relative_mode[-1] = Fraction(-1)
                if apply_matrix(matrix, relative_mode) != tuple(
                    rate * value for value in relative_mode
                ):
                    raise AssertionError("splay relative mode fixture failed")
            rows.append(
                {
                    "n_agents": n_agents,
                    "coupling": str(coupling),
                    "global_phase_eigenvalue": "0",
                    "relative_eigenvalue": str(rate),
                    "relative_multiplicity": n_agents - 1,
                }
            )
    return rows


def check_clock_energy() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for n_agents in (3, 4, 5):
        for turns in (1, 2, 3):
            coefficient = clock_energy_pi_squared_coefficient(
                n_agents=n_agents,
                radius=1,
                turns=turns,
                horizon=1,
            )
            expected = Fraction(2 * n_agents * turns * turns)
            if coefficient != expected:
                raise AssertionError("clock energy fixture failed")
            rows.append(
                {
                    "n_agents": n_agents,
                    "turns": turns,
                    "radius": "1",
                    "horizon": "1",
                    "energy_pi_squared_coefficient": str(coefficient),
                }
            )
    return rows


def check_clock_quotient_support() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    turns = tuple(range(-8, 9))
    for prime in (2, 3, 5, 7, 11):
        states = {
            reduced_burau_mod(clock_full_twist_word_b3(turn), prime)
            for turn in turns
        }
        expected_count = 1 if prime == 2 else 2
        if len(states) != expected_count:
            raise AssertionError("clock quotient support fixture failed")
        rows.append(
            {
                "prime": prime,
                "turn_range": [min(turns), max(turns)],
                "observed_state_count": len(states),
                "expected_state_count": expected_count,
                "full_group_order": prime * (prime * prime - 1),
            }
        )
    return rows


def check_moving_well_compiler() -> list[dict[str, object]]:
    fixtures = (
        (1, 1, 2, 2),
        (1, -2, 1, -2),
        (-1, -1, -1, -2),
        (2, 1, 2, 1, 2, 1),
    )
    rows: list[dict[str, object]] = []
    for word in fixtures:
        centers = moving_well_reference_path_b3(
            word,
            steps_per_letter=17,
        )
        extracted = extract_artin_word_from_point_path(centers)
        if extracted != word:
            raise AssertionError("moving-well word compiler fixture failed")
        rows.append(
            {
                "target_word": list(word),
                "extracted_word": list(extracted),
                "sample_count": len(centers),
                "minimum_clearance": path_min_pair_distance(centers),
            }
        )
    return rows


def render_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Nonlinear Moving-Well Braid Results",
        "",
        f"Generated: `{payload['generated_utc']}`",
        "",
        "These are deterministic symbolic or bounded numerical regression",
        "fixtures. No stochastic trajectory sweep or knot validation was run.",
        "",
        "## Rotating Clock Wells",
        "",
        "| n | turns | clearance | discriminant winding | B3 extracted word |",
        "| ---: | ---: | ---: | ---: | --- |",
    ]
    for row in payload["clock_topology"]:
        word = row.get("extracted_word", "")
        lines.append(
            f"| {row['n_agents']} | {row['turns']} | "
            f"{row['observed_clearance']:.8f} | "
            f"{row['observed_discriminant_winding']:.8f} | `{word}` |"
        )

    lines.extend(
        [
            "",
            "Every labelled pair winds by the declared integer number of turns.",
            "For B3 the extracted word has the same Burau image as the central",
            "full twist `(sigma_1 sigma_2)^(3m)`.",
            "",
            "## Quartic Co-Moving Wells",
            "",
            "| a | b | D | Gibbs normalizer | E|Y(1)|^2 upper bound |",
            "| ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in payload["quartic_wells"]:
        lines.append(
            f"| {row['linear_strength']:.2f} | "
            f"{row['quartic_strength']:.2f} | {row['diffusion']:.2f} | "
            f"{row['stationary_normalization']:.8f} | "
            f"{row['mean_square_bound_t1_from_r2_1']:.8f} |"
        )

    lines.extend(
        [
            "",
            "The quartic well has density proportional to",
            "`exp(-(a|y|^2/2+b|y|^4/4)/D)` in the feed-forward co-moving",
            "frame. The second-moment bound uses strong convexity `a`; the",
            "quartic term can improve localization but was discarded in this",
            "conservative bound.",
            "",
            "## Splay-Locked Clock Stability",
            "",
            "| n | K | global mode | relative rate | multiplicity |",
            "| ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in payload["splay_hessian"]:
        lines.append(
            f"| {row['n_agents']} | `{row['coupling']}` | "
            f"`{row['global_phase_eigenvalue']}` | "
            f"`{row['relative_eigenvalue']}` | "
            f"{row['relative_multiplicity']} |"
        )

    lines.extend(
        [
            "",
            "The zero mode is collective rotation. All relative phase modes",
            "contract at linear rate `nK`. This is phase-offset synchronization:",
            "ordinary in-phase synchronization would collapse equal-radius",
            "particles instead of protecting a braid.",
            "",
            "## Minimum Clock Energy",
            "",
            "For radius `R`, winding `m`, and horizon `T`,",
            "",
            "```text",
            "E_min = 2 pi^2 n R^2 m^2 / T.",
            "```",
            "",
            "Constant angular speed attains equality.",
            "",
            "## Finite-Quotient Bottleneck",
            "",
            "| p | clock states observed | full SL(2,F_p) order |",
            "| ---: | ---: | ---: |",
        ]
    )
    for row in payload["clock_quotient_support"]:
        lines.append(
            f"| {row['prime']} | {row['observed_state_count']} | "
            f"{row['full_group_order']} |"
        )

    lines.extend(
        [
            "",
            "A rigid synchronized clock is nontrivially braided but remains in",
            "the center. Under the `t=-1` Burau quotient it exposes only parity",
            "of the full-twist count for odd primes, and only the identity for",
            "`p=2`. It is therefore not a rich random-braid generator by itself.",
            "",
            "## Universal Controlled Moving-Well Compiler",
            "",
            "| target word | extracted word | samples | clearance |",
            "| --- | --- | ---: | ---: |",
        ]
    )
    for row in payload["moving_well_compiler"]:
        lines.append(
            f"| `{row['target_word']}` | `{row['extracted_word']}` | "
            f"{row['sample_count']} | {row['minimum_clearance']:.8f} |"
        )

    lines.extend(
        [
            "",
            "Any signed B3 word can be programmed into the moving centers. With",
            "zero noise and initialization at the centers, the co-moving error",
            "stays exactly zero. Endpoint-pinned errors below half the center",
            "clearance preserve the same full braid by T22.",
            "",
            "## Scope",
            "",
            "- The co-moving reduction requires explicit center-velocity",
            "  feed-forward; a passively dragged well has an extra lag term.",
            "- Gibbs density and phase-locking do not prove pathwise braid",
            "  fidelity. Endpoint closure and collision avoidance remain",
            "  separate obligations.",
            "- The clock construction proves a central-braid baseline, not",
            "  nonabelian braid grammar.",
            "- No new Ginibre asymptotic theorem or cryptographic entropy claim",
            "  is made.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-results", action="store_true")
    args = parser.parse_args()

    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "exact moving-well and synchronized-clock braid fixtures",
        "clock_topology": check_clock_topology(),
        "quartic_wells": check_quartic_wells(),
        "splay_hessian": check_splay_hessian(),
        "clock_energy": check_clock_energy(),
        "clock_quotient_support": check_clock_quotient_support(),
        "moving_well_compiler": check_moving_well_compiler(),
        "stochastic_simulations_run": 0,
        "new_ginibre_asymptotic_theorems": [],
    }
    markdown = render_markdown(payload)
    print(markdown)

    if args.write_results:
        results_dir = ROOT / "results"
        results_dir.mkdir(exist_ok=True)
        (results_dir / "moving_well_braid_results.json").write_text(
            json.dumps(payload, indent=2) + "\n",
            encoding="utf-8",
        )
        (results_dir / "MOVING_WELL_BRAID_RESULTS.md").write_text(
            markdown,
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
