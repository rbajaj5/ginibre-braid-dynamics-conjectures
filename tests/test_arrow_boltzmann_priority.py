from __future__ import annotations

import math

import pytest

from scripts.check_arrow_boltzmann_priority import (
    borda_order,
    build_audit,
    entropy,
    exponential_mechanism,
    expected_score,
    majority_cycles,
    restrict_profile,
    score_variance,
    softmax_allocation,
    spma_bandit_step,
)


def test_condorcet_cycle_fixture() -> None:
    profile = [
        ("A", "B", "C"),
        ("B", "C", "A"),
        ("C", "A", "B"),
    ]
    assert majority_cycles(profile) == [("A", "B", "C")]


def test_borda_spoiler_reverses_winner() -> None:
    profile = [
        ("A", "C", "B"),
        ("A", "C", "B"),
        ("B", "A", "C"),
        ("B", "A", "C"),
        ("B", "A", "C"),
    ]
    reduced = restrict_profile(profile, ("A", "B"))
    assert borda_order(profile)[0] == "A"
    assert borda_order(reduced)[0] == "B"


def test_softmax_uniform_shift_and_concentration() -> None:
    scores = {"A": 3.0, "B": 2.0, "C": 0.0}
    uniform = softmax_allocation(scores, 0.0)
    assert all(value == pytest.approx(1.0 / 3.0) for value in uniform.values())

    base = softmax_allocation(scores, 1.7)
    shifted = softmax_allocation(
        {name: value + 1000.0 for name, value in scores.items()}, 1.7
    )
    assert base == pytest.approx(shifted)

    concentrated = softmax_allocation(scores, 20.0)
    assert concentrated["A"] > 1.0 - 1e-8


def test_softmax_pairwise_odds() -> None:
    scores = {"A": 3.0, "B": 2.0, "C": 0.0}
    beta = 0.8
    probabilities = softmax_allocation(scores, beta)
    assert probabilities["A"] / probabilities["B"] == pytest.approx(
        math.exp(beta * (scores["A"] - scores["B"]))
    )


def test_beta_sweep_increases_score_and_decreases_entropy() -> None:
    scores = {"A": 3.0, "B": 2.0, "C": 0.0}
    allocations = [
        softmax_allocation(scores, beta)
        for beta in (0.0, 0.25, 0.5, 1.0, 2.0, 5.0)
    ]
    means = [expected_score(scores, allocation) for allocation in allocations]
    entropies = [entropy(allocation) for allocation in allocations]
    assert means == sorted(means)
    assert entropies == sorted(entropies, reverse=True)


def test_spma_bandit_step_preserves_simplex_and_gains_variance() -> None:
    scores = {"A": 3.0, "B": 2.0, "C": 0.0}
    probabilities = {"A": 0.2, "B": 0.3, "C": 0.5}
    eta = 0.2
    before = expected_score(scores, probabilities)
    variance = score_variance(scores, probabilities)
    updated = spma_bandit_step(probabilities, scores, eta)
    after = expected_score(scores, updated)
    assert sum(updated.values()) == pytest.approx(1.0)
    assert min(updated.values()) >= 0.0
    assert after - before == pytest.approx(eta * variance)


def test_spma_rejects_step_that_leaves_simplex() -> None:
    scores = {"A": 3.0, "B": 2.0, "C": 0.0}
    probabilities = {"A": 0.2, "B": 0.3, "C": 0.5}
    with pytest.raises(ValueError, match="negative"):
        spma_bandit_step(probabilities, scores, eta=2.0)


def test_exponential_mechanism_neighbor_ratio_is_bounded() -> None:
    utilities_x = {"A": 2.0, "B": 0.5, "C": 1.0}
    utilities_y = {"A": 1.0, "B": 1.0, "C": 0.5}
    epsilon = 1.0
    sensitivity = 1.0
    probabilities_x = exponential_mechanism(
        utilities_x, epsilon, sensitivity
    )
    probabilities_y = exponential_mechanism(
        utilities_y, epsilon, sensitivity
    )
    for target in utilities_x:
        ratio = probabilities_x[target] / probabilities_y[target]
        assert math.exp(-epsilon) <= ratio <= math.exp(epsilon)


def test_exponential_mechanism_beta_matches_softmax() -> None:
    utilities = {"A": 2.0, "B": 0.5, "C": 1.0}
    epsilon = 0.7
    sensitivity = 1.4
    assert exponential_mechanism(
        utilities, epsilon, sensitivity
    ) == pytest.approx(
        softmax_allocation(utilities, epsilon / (2.0 * sensitivity))
    )


def test_audit_current_queue_and_outputs() -> None:
    audit = build_audit()
    assert audit["current_queue"]["ranks_unique"]
    assert audit["current_queue"]["ranks_contiguous"]
    assert (
        audit["current_queue"]["boltzmann_allocation_status"]
        == "blocked_pending_declared_cardinal_scores"
    )
    assert (
        audit["spma_fixed_score_fixture"][
            "expected_score_gain_identity_max_error"
        ]
        < 1e-12
    )
    assert audit["exponential_mechanism_fixture"]["epsilon_dp_bound_verified"]
