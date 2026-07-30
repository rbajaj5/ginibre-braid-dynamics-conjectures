"""Audit ordinal aggregation and cardinal Boltzmann research allocation."""

from __future__ import annotations

import csv
import itertools
import json
import math
from pathlib import Path
from typing import Iterable, Mapping, Sequence


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "results" / "arrow_boltzmann_priority_audit"
QUEUE_PATH = ROOT / "references" / "conjecture_source_index_v2.csv"


def validate_profile(profile: Sequence[Sequence[str]]) -> tuple[str, ...]:
    if not profile:
        raise ValueError("profile must contain at least one ranking")
    alternatives = tuple(profile[0])
    if len(alternatives) < 2 or len(set(alternatives)) != len(alternatives):
        raise ValueError("rankings must contain distinct alternatives")
    expected = set(alternatives)
    for ranking in profile:
        if len(ranking) != len(alternatives) or set(ranking) != expected:
            raise ValueError("every ranking must be a permutation of one set")
    return alternatives


def pairwise_counts(
    profile: Sequence[Sequence[str]],
) -> dict[tuple[str, str], int]:
    alternatives = validate_profile(profile)
    counts: dict[tuple[str, str], int] = {}
    positions = [{item: i for i, item in enumerate(ranking)} for ranking in profile]
    for a, b in itertools.permutations(alternatives, 2):
        counts[a, b] = sum(pos[a] < pos[b] for pos in positions)
    return counts


def majority_edges(
    profile: Sequence[Sequence[str]],
) -> set[tuple[str, str]]:
    alternatives = validate_profile(profile)
    counts = pairwise_counts(profile)
    return {
        (a, b)
        for a, b in itertools.permutations(alternatives, 2)
        if counts[a, b] > counts[b, a]
    }


def majority_cycles(
    profile: Sequence[Sequence[str]],
) -> list[tuple[str, str, str]]:
    alternatives = validate_profile(profile)
    edges = majority_edges(profile)
    cycles: set[tuple[str, str, str]] = set()
    for a, b, c in itertools.permutations(alternatives, 3):
        if (a, b) in edges and (b, c) in edges and (c, a) in edges:
            rotations = ((a, b, c), (b, c, a), (c, a, b))
            cycles.add(min(rotations))
    return sorted(cycles)


def borda_scores(profile: Sequence[Sequence[str]]) -> dict[str, int]:
    alternatives = validate_profile(profile)
    maximum = len(alternatives) - 1
    scores = {item: 0 for item in alternatives}
    for ranking in profile:
        for position, item in enumerate(ranking):
            scores[item] += maximum - position
    return scores


def borda_order(profile: Sequence[Sequence[str]]) -> list[str]:
    scores = borda_scores(profile)
    return sorted(scores, key=lambda item: (-scores[item], item))


def restrict_profile(
    profile: Sequence[Sequence[str]], retained: Iterable[str]
) -> list[tuple[str, ...]]:
    keep = set(retained)
    restricted = [tuple(item for item in ranking if item in keep) for ranking in profile]
    validate_profile(restricted)
    return restricted


def softmax_allocation(
    scores: Mapping[str, float], beta: float
) -> dict[str, float]:
    if not scores:
        raise ValueError("scores must not be empty")
    if beta < 0 or not math.isfinite(beta):
        raise ValueError("beta must be finite and nonnegative")
    if any(not math.isfinite(value) for value in scores.values()):
        raise ValueError("scores must be finite")
    if beta == 0:
        probability = 1.0 / len(scores)
        return {name: probability for name in scores}
    maximum = max(scores.values())
    weights = {
        name: math.exp(beta * (value - maximum))
        for name, value in scores.items()
    }
    total = sum(weights.values())
    return {name: weight / total for name, weight in weights.items()}


def exponential_mechanism(
    utilities: Mapping[str, float],
    epsilon: float,
    sensitivity: float,
) -> dict[str, float]:
    if epsilon < 0 or not math.isfinite(epsilon):
        raise ValueError("epsilon must be finite and nonnegative")
    if sensitivity <= 0 or not math.isfinite(sensitivity):
        raise ValueError("sensitivity must be finite and positive")
    return softmax_allocation(utilities, epsilon / (2.0 * sensitivity))


def entropy(probabilities: Mapping[str, float]) -> float:
    return -sum(value * math.log(value) for value in probabilities.values() if value)


def expected_score(
    scores: Mapping[str, float], probabilities: Mapping[str, float]
) -> float:
    return sum(scores[name] * probability for name, probability in probabilities.items())


def score_variance(
    scores: Mapping[str, float], probabilities: Mapping[str, float]
) -> float:
    mean = expected_score(scores, probabilities)
    return sum(
        probability * (scores[name] - mean) ** 2
        for name, probability in probabilities.items()
    )


def spma_bandit_step(
    probabilities: Mapping[str, float],
    scores: Mapping[str, float],
    eta: float,
) -> dict[str, float]:
    if probabilities.keys() != scores.keys():
        raise ValueError("probabilities and scores must have identical keys")
    if eta < 0 or not math.isfinite(eta):
        raise ValueError("eta must be finite and nonnegative")
    if any(value < 0 or not math.isfinite(value) for value in probabilities.values()):
        raise ValueError("probabilities must be finite and nonnegative")
    if not math.isclose(sum(probabilities.values()), 1.0, abs_tol=1e-12):
        raise ValueError("probabilities must sum to one")
    mean = expected_score(scores, probabilities)
    updated = {
        name: probability * (1.0 + eta * (scores[name] - mean))
        for name, probability in probabilities.items()
    }
    if min(updated.values()) < -1e-12:
        raise ValueError("eta makes an SPMA probability negative")
    return {name: max(0.0, value) for name, value in updated.items()}


def load_queue() -> list[dict[str, str]]:
    with QUEUE_PATH.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: Sequence[Mapping[str, object]], fields: Sequence[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def build_audit() -> dict[str, object]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    cycle_profile = [
        ("A", "B", "C"),
        ("B", "C", "A"),
        ("C", "A", "B"),
    ]
    counts = pairwise_counts(cycle_profile)
    cycles = majority_cycles(cycle_profile)
    cycle_rows = [
        {
            "reviewer": index,
            "ranking": ">".join(ranking),
        }
        for index, ranking in enumerate(cycle_profile, start=1)
    ]
    write_csv(
        OUTPUT_DIR / "condorcet_cycle.csv",
        cycle_rows,
        ("reviewer", "ranking"),
    )

    spoiler_profile = [
        ("A", "C", "B"),
        ("A", "C", "B"),
        ("B", "A", "C"),
        ("B", "A", "C"),
        ("B", "A", "C"),
    ]
    reduced_profile = restrict_profile(spoiler_profile, ("A", "B"))
    full_borda = borda_scores(spoiler_profile)
    reduced_borda = borda_scores(reduced_profile)
    spoiler_rows = []
    for index, (full, reduced) in enumerate(
        zip(spoiler_profile, reduced_profile, strict=True), start=1
    ):
        spoiler_rows.append(
            {
                "reviewer": index,
                "full_ranking": ">".join(full),
                "ranking_without_C": ">".join(reduced),
            }
        )
    write_csv(
        OUTPUT_DIR / "borda_spoiler.csv",
        spoiler_rows,
        ("reviewer", "full_ranking", "ranking_without_C"),
    )

    synthetic_scores = {"A": 3.0, "B": 2.0, "C": 0.0}
    sweep_rows: list[dict[str, object]] = []
    previous_expected = -math.inf
    previous_entropy = math.inf
    monotone_expected = True
    monotone_entropy = True
    for beta in (0.0, 0.25, 0.5, 1.0, 2.0, 5.0):
        probabilities = softmax_allocation(synthetic_scores, beta)
        current_expected = expected_score(synthetic_scores, probabilities)
        current_entropy = entropy(probabilities)
        variance = score_variance(synthetic_scores, probabilities)
        monotone_expected &= current_expected >= previous_expected - 1e-12
        monotone_entropy &= current_entropy <= previous_entropy + 1e-12
        previous_expected = current_expected
        previous_entropy = current_entropy
        for target, probability in probabilities.items():
            sweep_rows.append(
                {
                    "fixture": "synthetic_cardinal_scores_not_queue_ranks",
                    "beta": beta,
                    "target": target,
                    "score": synthetic_scores[target],
                    "allocation_probability": probability,
                    "expected_score": current_expected,
                    "score_variance": variance,
                    "entropy": current_entropy,
                }
            )
    write_csv(
        OUTPUT_DIR / "boltzmann_temperature_sweep.csv",
        sweep_rows,
        (
            "fixture",
            "beta",
            "target",
            "score",
            "allocation_probability",
            "expected_score",
            "score_variance",
            "entropy",
        ),
    )

    spma_probabilities = {
        name: 1.0 / len(synthetic_scores) for name in synthetic_scores
    }
    spma_rows: list[dict[str, object]] = []
    spma_identity_max_error = 0.0
    eta = 0.25
    for iteration in range(9):
        mean_before = expected_score(synthetic_scores, spma_probabilities)
        variance_before = score_variance(synthetic_scores, spma_probabilities)
        for target, probability in spma_probabilities.items():
            spma_rows.append(
                {
                    "iteration": iteration,
                    "target": target,
                    "score": synthetic_scores[target],
                    "allocation_probability": probability,
                    "expected_score": mean_before,
                    "score_variance": variance_before,
                    "eta": eta,
                }
            )
        if iteration < 8:
            updated = spma_bandit_step(
                spma_probabilities, synthetic_scores, eta
            )
            realized_gain = (
                expected_score(synthetic_scores, updated) - mean_before
            )
            predicted_gain = eta * variance_before
            spma_identity_max_error = max(
                spma_identity_max_error,
                abs(realized_gain - predicted_gain),
            )
            spma_probabilities = updated
    write_csv(
        OUTPUT_DIR / "spma_fixed_score_trajectory.csv",
        spma_rows,
        (
            "iteration",
            "target",
            "score",
            "allocation_probability",
            "expected_score",
            "score_variance",
            "eta",
        ),
    )

    private_utilities_x = {"A": 2.0, "B": 0.5, "C": 1.0}
    private_utilities_y = {"A": 1.0, "B": 1.0, "C": 0.5}
    privacy_epsilon = 1.0
    utility_sensitivity = 1.0
    private_x = exponential_mechanism(
        private_utilities_x, privacy_epsilon, utility_sensitivity
    )
    private_y = exponential_mechanism(
        private_utilities_y, privacy_epsilon, utility_sensitivity
    )
    privacy_rows: list[dict[str, object]] = []
    max_absolute_log_ratio = 0.0
    for target in private_utilities_x:
        log_ratio = math.log(private_x[target] / private_y[target])
        max_absolute_log_ratio = max(max_absolute_log_ratio, abs(log_ratio))
        privacy_rows.append(
            {
                "target": target,
                "utility_x": private_utilities_x[target],
                "utility_y": private_utilities_y[target],
                "probability_x": private_x[target],
                "probability_y": private_y[target],
                "log_probability_ratio_x_over_y": log_ratio,
                "epsilon": privacy_epsilon,
                "sensitivity": utility_sensitivity,
                "within_epsilon": abs(log_ratio) <= privacy_epsilon + 1e-12,
            }
        )
    write_csv(
        OUTPUT_DIR / "exponential_mechanism_privacy_fixture.csv",
        privacy_rows,
        (
            "target",
            "utility_x",
            "utility_y",
            "probability_x",
            "probability_y",
            "log_probability_ratio_x_over_y",
            "epsilon",
            "sensitivity",
            "within_epsilon",
        ),
    )

    queue = load_queue()
    ranks = [int(row["rank"]) for row in queue]
    queue_rows = [
        {
            "rank": row["rank"],
            "target_id": row["target_id"],
            "provenance": row["provenance"],
            "current_status": row["current_status"],
            "has_cardinal_priority_score": False,
            "boltzmann_allocation_permitted": False,
        }
        for row in queue
    ]
    write_csv(
        OUTPUT_DIR / "current_queue_audit.csv",
        queue_rows,
        (
            "rank",
            "target_id",
            "provenance",
            "current_status",
            "has_cardinal_priority_score",
            "boltzmann_allocation_permitted",
        ),
    )

    shifted = {name: value + 17.0 for name, value in synthetic_scores.items()}
    base_probabilities = softmax_allocation(synthetic_scores, 1.3)
    shifted_probabilities = softmax_allocation(shifted, 1.3)
    shift_error = max(
        abs(base_probabilities[name] - shifted_probabilities[name])
        for name in synthetic_scores
    )

    audit: dict[str, object] = {
        "theorem_boundary": {
            "arrow_applies_to_unrestricted_complete_ordinal_aggregation": True,
            "arrow_directly_applies_to_current_editorial_queue": False,
            "reasons_current_queue_leaves_arrow_domain": [
                "hard evidence and provenance gates",
                "cardinal evidence dimensions",
                "abstention and unranked items",
                "no independence-of-irrelevant-alternatives claim",
                "no unrestricted-domain neutrality claim",
            ],
        },
        "condorcet_fixture": {
            "cycles": [list(cycle) for cycle in cycles],
            "pairwise_counts": {
                f"{a}>{b}": count for (a, b), count in sorted(counts.items())
            },
            "passed": cycles == [("A", "B", "C")],
        },
        "borda_spoiler_fixture": {
            "full_scores": full_borda,
            "full_order": borda_order(spoiler_profile),
            "reduced_scores": reduced_borda,
            "reduced_order": borda_order(reduced_profile),
            "winner_reversal": (
                borda_order(spoiler_profile)[0] != borda_order(reduced_profile)[0]
            ),
        },
        "boltzmann_fixture": {
            "scores_are_synthetic_cardinal_values_not_queue_ranks": True,
            "beta_sweep_expected_score_nondecreasing": monotone_expected,
            "beta_sweep_entropy_nonincreasing": monotone_entropy,
            "score_shift_invariance_max_error": shift_error,
            "softmax_is_fairness_proof": False,
        },
        "spma_fixed_score_fixture": {
            "scores_are_synthetic_cardinal_values_not_queue_ranks": True,
            "eta": eta,
            "iterations": 8,
            "expected_score_gain_identity_max_error": spma_identity_max_error,
            "simplex_sum_error": abs(sum(spma_probabilities.values()) - 1.0),
            "published_convergence_claim_transferred_to_research_queue": False,
        },
        "exponential_mechanism_fixture": {
            "epsilon": privacy_epsilon,
            "utility_sensitivity": utility_sensitivity,
            "beta": privacy_epsilon / (2.0 * utility_sensitivity),
            "max_absolute_output_log_ratio": max_absolute_log_ratio,
            "epsilon_dp_bound_verified": (
                max_absolute_log_ratio <= privacy_epsilon + 1e-12
            ),
            "privacy_implies_fairness": False,
        },
        "current_queue": {
            "path": str(QUEUE_PATH.relative_to(ROOT)),
            "target_count": len(queue),
            "ranks_unique": len(ranks) == len(set(ranks)),
            "ranks_contiguous": sorted(ranks) == list(range(1, len(ranks) + 1)),
            "cardinal_priority_scores_available": False,
            "boltzmann_allocation_status": "blocked_pending_declared_cardinal_scores",
        },
    }
    with (OUTPUT_DIR / "arrow_boltzmann_audit.json").open(
        "w", encoding="utf-8"
    ) as handle:
        json.dump(audit, handle, indent=2)
        handle.write("\n")
    return audit


def main() -> None:
    audit = build_audit()
    assert audit["condorcet_fixture"]["passed"]
    assert audit["borda_spoiler_fixture"]["winner_reversal"]
    assert audit["boltzmann_fixture"]["beta_sweep_expected_score_nondecreasing"]
    assert audit["boltzmann_fixture"]["beta_sweep_entropy_nonincreasing"]
    assert (
        audit["spma_fixed_score_fixture"][
            "expected_score_gain_identity_max_error"
        ]
        < 1e-12
    )
    assert audit["exponential_mechanism_fixture"]["epsilon_dp_bound_verified"]
    assert audit["current_queue"]["ranks_unique"]
    assert audit["current_queue"]["ranks_contiguous"]
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
