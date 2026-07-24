"""Run a bounded control-and-Brownian-bridge braid sandbox."""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import (  # noqa: E402
    artin_word_point_path,
    discriminant_winding,
    induced_permutation,
    reduced_burau_mod,
)
from src.controlled_braids import (  # noqa: E402
    bridge_endpoint_error,
    brownian_bridge_fidelity_lower_bound,
    brownian_bridge_perturbations,
    burau_shortest_word_map,
    extract_artin_word_from_point_path,
    max_agent_perturbation,
    path_min_pair_distance,
    perturb_point_path,
    quotient_state_matches,
)

FIXTURES = (
    {
        "fixture_id": "pure_closed_1122",
        "word": (1, 1, 2, 2),
        "certificate_prime": 3,
        "closure_mode": "labelled_return",
    },
    {
        "fixture_id": "permuted_closed_12",
        "word": (1, 2),
        "certificate_prime": 2,
        "closure_mode": "unlabelled_return_with_permutation",
    },
)


def matrix_to_json(matrix: tuple[tuple[int, int], tuple[int, int]]) -> list[list[int]]:
    return [list(row) for row in matrix]


def quotient_control_summary(primes: tuple[int, ...]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for prime in primes:
        words = burau_shortest_word_map(prime)
        lengths = [len(word) for word in words.values()]
        rows.append(
            {
                "prime": prime,
                "state_count": len(words),
                "expected_sl2_order": prime * (prime * prime - 1),
                "cayley_diameter": max(lengths),
                "mean_shortest_word_length": statistics.fmean(lengths),
            }
        )
    return rows


def run_fixture(
    fixture: dict[str, object],
    trials: int,
    sigma: float,
    horizon: float,
    steps_per_letter: int,
    seed: int,
) -> dict[str, object]:
    word = tuple(fixture["word"])
    reference = artin_word_point_path(
        word,
        steps_per_letter=steps_per_letter,
    )
    extracted_reference = extract_artin_word_from_point_path(reference)
    if extracted_reference != word:
        raise AssertionError("canonical path extraction did not recover target word")
    clearance = path_min_pair_distance(reference)
    certificate_prime = int(fixture["certificate_prime"])
    target_state = reduced_burau_mod(word, certificate_prime)
    identity = ((1 % certificate_prime, 0), (0, 1 % certificate_prime))
    if target_state == identity:
        raise AssertionError("fixture quotient certificate is trivial")

    safe_tube_count = 0
    sampled_collision_free_count = 0
    quotient_match_count = 0
    exact_word_count = 0
    extraction_error_count = 0
    endpoint_error_max = 0.0
    maximum_perturbations: list[float] = []
    minimum_distances: list[float] = []
    differing_word_examples: list[dict[str, object]] = []

    for trial in range(trials):
        perturbations = brownian_bridge_perturbations(
            sample_count=len(reference),
            n_agents=3,
            sigma=sigma,
            horizon=horizon,
            seed=seed + trial,
        )
        maximum_perturbation = max_agent_perturbation(perturbations)
        maximum_perturbations.append(maximum_perturbation)
        if 2.0 * maximum_perturbation < clearance:
            safe_tube_count += 1
        endpoint_error_max = max(
            endpoint_error_max,
            bridge_endpoint_error(perturbations),
        )

        perturbed = perturb_point_path(reference, perturbations)
        minimum_distance = path_min_pair_distance(perturbed)
        minimum_distances.append(minimum_distance)
        if minimum_distance > 0.0:
            sampled_collision_free_count += 1

        try:
            extracted = extract_artin_word_from_point_path(perturbed)
        except ValueError as error:
            extraction_error_count += 1
            if len(differing_word_examples) < 5:
                differing_word_examples.append(
                    {
                        "trial": trial,
                        "status": "extraction_error",
                        "error": str(error),
                    }
                )
            continue

        quotient_match = quotient_state_matches(
            word,
            extracted,
            certificate_prime,
        )
        if quotient_match:
            quotient_match_count += 1
        if extracted == word:
            exact_word_count += 1
        elif len(differing_word_examples) < 5:
            differing_word_examples.append(
                {
                    "trial": trial,
                    "status": "different_projection_word",
                    "extracted_word": list(extracted),
                    "quotient_match": quotient_match,
                }
            )

    lower_bound = brownian_bridge_fidelity_lower_bound(
        n_agents=3,
        clearance=clearance,
        sigma=sigma,
        horizon=horizon,
    )
    target_word_map = burau_shortest_word_map(certificate_prime)
    shortest_quotient_word = target_word_map[target_state]
    return {
        **fixture,
        "word": list(word),
        "induced_permutation": list(induced_permutation(word)),
        "reference_sample_count": len(reference),
        "reference_clearance": clearance,
        "reference_discriminant_winding": discriminant_winding(reference),
        "target_quotient_state": matrix_to_json(target_state),
        "shortest_word_for_target_quotient": list(shortest_quotient_word),
        "shortest_quotient_word_length": len(shortest_quotient_word),
        "trials": trials,
        "sigma": sigma,
        "horizon": horizon,
        "continuous_bridge_fidelity_lower_bound": lower_bound,
        "safe_tube_count": safe_tube_count,
        "safe_tube_rate": safe_tube_count / trials,
        "sampled_collision_free_count": sampled_collision_free_count,
        "sampled_collision_free_rate": sampled_collision_free_count / trials,
        "quotient_match_count": quotient_match_count,
        "quotient_match_rate": quotient_match_count / trials,
        "exact_projection_word_count": exact_word_count,
        "exact_projection_word_rate": exact_word_count / trials,
        "extraction_error_count": extraction_error_count,
        "endpoint_error_max": endpoint_error_max,
        "mean_maximum_agent_perturbation": statistics.fmean(
            maximum_perturbations
        ),
        "minimum_sampled_pair_distance": min(minimum_distances),
        "different_word_examples": differing_word_examples,
    }


def render_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Controlled Braid Sandbox Results",
        "",
        f"Generated: `{payload['generated_utc']}`",
        "",
        "## Scope",
        "",
        "This bounded experiment perturbs explicit collision-free B3 reference",
        "paths by independent planar discrete Brownian bridges. It is a classical",
        "control/topology sandbox, not an anyonic quantum computation and not a",
        "Ginibre asymptotic result.",
        "",
        "## Finite-Quotient Control Graphs",
        "",
        "| p | states | diameter | mean shortest length |",
        "| ---: | ---: | ---: | ---: |",
    ]
    for row in payload["quotient_control"]:
        lines.append(
            f"| {row['prime']} | {row['state_count']} | "
            f"{row['cayley_diameter']} | "
            f"{row['mean_shortest_word_length']:.4f} |"
        )

    lines.extend(
        [
            "",
            "Every listed finite state is reachable by a shortest signed Artin",
            "control word. This is finite-state controllability of the modular",
            "Burau shadow, not controllability of a physical drone model.",
            "",
            "## Brownian-Bridge Fixtures",
            "",
            (
                "| fixture | sigma | target | closure | safe-tube rate | "
                "quotient-match rate | exact projection-word rate | "
                "analytic lower bound |"
            ),
            "| --- | ---: | --- | --- | ---: | ---: | ---: | ---: |",
        ]
    )
    for row in payload["fixtures"]:
        lines.append(
            f"| `{row['fixture_id']}` | {row['sigma']:.3f} | "
            f"`{row['word']}` | "
            f"`{row['closure_mode']}` | {row['safe_tube_rate']:.4f} | "
            f"{row['quotient_match_rate']:.4f} | "
            f"{row['exact_projection_word_rate']:.4f} | "
            f"{row['continuous_bridge_fidelity_lower_bound']:.4f} |"
        )

    lines.extend(
        [
            "",
            "The analytic probability is a conservative continuous-bridge lower",
            "bound. The Monte Carlo bridge is exact only on the selected sample",
            "grid. The safe-tube event certifies the full braid class; a matching",
            "finite quotient is only a weaker diagnostic.",
            "",
            "## Interpretation",
            "",
            "- `1122` is pure: all labelled agents return to their original",
            "  positions while a nonidentity modular image certifies a nontrivial",
            "  braid.",
            "- `12` closes only as an unordered configuration: labels undergo the",
            "  induced three-cycle.",
            "- Brownian endpoint pinning alone never guarantees the target braid.",
            "  Clearance and tracking error must also be controlled.",
            "- Unbounded Gaussian disturbance prevents an unconditional",
            "  always-correct guarantee. The theorem supplies a probability bound;",
            "  deterministic assurance requires a bounded-error controller or",
            "  runtime barrier.",
            "",
            "No knot closure was validated and no cryptographic or quantum",
            "computational claim is made.",
        ]
    )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=500)
    parser.add_argument("--sigmas", default="0.1,0.2,0.3,0.4")
    parser.add_argument("--horizon", type=float, default=1.0)
    parser.add_argument("--steps-per-letter", type=int, default=31)
    parser.add_argument("--seed", type=int, default=20260724)
    parser.add_argument("--write-results", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.trials < 1:
        raise ValueError("trials must be positive")
    sigmas = tuple(float(value) for value in args.sigmas.split(","))
    if not sigmas or any(value < 0.0 for value in sigmas):
        raise ValueError("sigmas must be a nonempty comma-separated list")
    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "configuration": {
            "trials": args.trials,
            "sigmas": list(sigmas),
            "horizon": args.horizon,
            "steps_per_letter": args.steps_per_letter,
            "seed": args.seed,
        },
        "quotient_control": quotient_control_summary((2, 3, 5, 7)),
        "fixtures": [
            run_fixture(
                fixture=fixture,
                trials=args.trials,
                sigma=sigma,
                horizon=args.horizon,
                steps_per_letter=args.steps_per_letter,
                seed=(
                    args.seed
                    + fixture_index * 1_000_000
                    + sigma_index * 100_000
                ),
            )
            for fixture_index, fixture in enumerate(FIXTURES)
            for sigma_index, sigma in enumerate(sigmas)
        ],
    }
    markdown = render_markdown(payload)
    print(markdown)
    if args.write_results:
        results_dir = ROOT / "results"
        results_dir.mkdir(exist_ok=True)
        (results_dir / "controlled_braid_sandbox.json").write_text(
            json.dumps(payload, indent=2) + "\n",
            encoding="utf-8",
        )
        (results_dir / "CONTROLLED_BRAID_SANDBOX_RESULTS.md").write_text(
            markdown,
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
