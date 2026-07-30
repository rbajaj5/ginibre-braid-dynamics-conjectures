import math

import pytest

from src.score_feedback_dynamics import (
    centered_expected_map,
    inverse_propensity_coordinate_variance,
    inverse_propensity_expected_centered_drift,
    symmetric_mode_is_locally_stable,
    symmetric_mode_multiplier,
    two_agent_difference_map,
)


def test_centered_map_preserves_zero_sum() -> None:
    updated = centered_expected_map(
        (0.4, -0.1, -0.3),
        beta=1.2,
        reward=0.8,
        decay=0.25,
    )
    assert math.fsum(updated) == pytest.approx(0.0, abs=1e-14)


def test_two_agent_formula_matches_vector_map() -> None:
    difference = 0.7
    vector = centered_expected_map(
        (difference / 2.0, -difference / 2.0),
        beta=1.5,
        reward=0.9,
        decay=0.2,
    )
    assert vector[0] - vector[1] == pytest.approx(
        two_agent_difference_map(
            difference,
            beta=1.5,
            reward=0.9,
            decay=0.2,
        )
    )


def test_exact_symmetric_stability_boundary() -> None:
    unstable = {
        "agent_count": 4,
        "beta": 2.0,
        "reward": 1.0,
        "decay": 0.4,
    }
    stable = {**unstable, "decay": 0.6}
    assert symmetric_mode_multiplier(**unstable) == pytest.approx(1.1)
    assert not symmetric_mode_is_locally_stable(**unstable)
    assert symmetric_mode_multiplier(**stable) == pytest.approx(0.9)
    assert symmetric_mode_is_locally_stable(**stable)


def test_graph_mode_uses_laplacian_eigenvalue() -> None:
    base = symmetric_mode_multiplier(
        agent_count=8,
        beta=2.0,
        reward=1.0,
        decay=0.3,
    )
    diffused = symmetric_mode_multiplier(
        agent_count=8,
        beta=2.0,
        reward=1.0,
        decay=0.3,
        diffusion=0.1,
        laplacian_eigenvalue=2.0,
    )
    assert base - diffused == pytest.approx(0.2)


def test_inverse_propensity_removes_drift_but_has_variance() -> None:
    assert inverse_propensity_expected_centered_drift(
        (0.9, 0.1),
        reward=1.0,
    ) == (0.0, 0.0)
    common = inverse_propensity_coordinate_variance(
        0.5,
        agent_count=10,
        reward=1.0,
    )
    rare = inverse_propensity_coordinate_variance(
        0.01,
        agent_count=10,
        reward=1.0,
    )
    assert common == pytest.approx(0.01)
    assert rare == pytest.approx(0.99)
    assert rare > common
