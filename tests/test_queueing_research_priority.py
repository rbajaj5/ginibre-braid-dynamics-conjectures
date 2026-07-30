from __future__ import annotations

import itertools

import pytest

from scripts.check_queueing_research_priority import (
    adjacent_swap_difference,
    build_audit,
    meta_measure_waits,
    pollaczek_khinchine_mean_wait,
    simulate_fcfs_mg1,
    smith_order,
    weighted_completion_cost,
)


def test_adjacent_swap_identity() -> None:
    first_processing = 4.0
    first_weight = 3.0
    second_processing = 2.0
    second_weight = 5.0
    direct = (
        first_weight * first_processing
        + second_weight * (first_processing + second_processing)
        - second_weight * second_processing
        - first_weight * (second_processing + first_processing)
    )
    assert direct == pytest.approx(
        adjacent_swap_difference(
            first_processing,
            first_weight,
            second_processing,
            second_weight,
        )
    )


def test_smith_order_is_exhaustive_minimum() -> None:
    processing_times = {"A": 8.0, "B": 2.0, "C": 5.0, "D": 1.0}
    weights = {"A": 2.0, "B": 5.0, "C": 3.0, "D": 1.0}
    expected = smith_order(processing_times, weights)
    scored = sorted(
        (
            weighted_completion_cost(order, processing_times, weights),
            order,
        )
        for order in itertools.permutations(processing_times)
    )
    assert expected == scored[0][1]


def test_pollaczek_khinchine_variability_penalty() -> None:
    deterministic = pollaczek_khinchine_mean_wait(0.6, 1.0, 1.0)
    exponential = pollaczek_khinchine_mean_wait(0.6, 1.0, 2.0)
    variable = pollaczek_khinchine_mean_wait(0.6, 1.0, 6.76)
    assert deterministic == pytest.approx(0.75)
    assert exponential == pytest.approx(1.5)
    assert variable == pytest.approx(5.07)
    assert deterministic < exponential < variable


def test_pollaczek_khinchine_rejects_unstable_queue() -> None:
    with pytest.raises(ValueError, match="load below one"):
        pollaczek_khinchine_mean_wait(1.0, 1.0, 2.0)


def test_small_event_simulation_matches_deterministic_formula() -> None:
    simulated_wait, simulated_response = simulate_fcfs_mg1(
        arrival_rate=0.5,
        service_sampler=lambda rng: 1.0,
        jobs=100_000,
        warmup=5_000,
        seed=404,
    )
    exact_wait = pollaczek_khinchine_mean_wait(0.5, 1.0, 1.0)
    assert simulated_wait == pytest.approx(exact_wait, rel=0.08)
    assert simulated_response == pytest.approx(exact_wait + 1.0, rel=0.04)


def test_frozen_deterministic_meta_measure_exceeds_jobwise_mixture() -> None:
    frozen, mixture = meta_measure_waits(
        0.6,
        [
            (0.5, 0.5, 0.5**2),
            (0.5, 1.4, 1.4**2),
        ],
    )
    assert frozen == pytest.approx(1.8910714285714283)
    assert mixture == pytest.approx(0.7709302325581392)
    assert frozen > mixture


def test_constant_mean_meta_measure_commutes_with_pk_wait() -> None:
    frozen, mixture = meta_measure_waits(
        0.6,
        [
            (0.25, 1.0, 1.0),
            (0.75, 1.0, 3.0),
        ],
    )
    assert frozen == pytest.approx(mixture)


def test_generated_audit_passes() -> None:
    audit = build_audit()
    assert audit["smith_fixture"]["passed"]
    assert audit["mg1_fixture"]["exact_wait_increases_with_second_moment"]
    assert audit["mg1_fixture"]["max_simulation_relative_error"] < 0.08
    assert audit["service_meta_measure_fixture"]["frozen_exceeds_mixture"]
