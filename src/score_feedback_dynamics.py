"""Exact local stability formulas for score-driven allocation feedback."""

from __future__ import annotations

import math
from collections.abc import Sequence


def softmax_probabilities(
    scores: Sequence[float],
    beta: float,
) -> tuple[float, ...]:
    if not scores:
        raise ValueError("scores must not be empty")
    if beta < 0 or not math.isfinite(beta):
        raise ValueError("beta must be finite and nonnegative")
    if any(not math.isfinite(value) for value in scores):
        raise ValueError("scores must be finite")
    maximum = max(scores)
    weights = tuple(math.exp(beta * (value - maximum)) for value in scores)
    total = math.fsum(weights)
    return tuple(weight / total for weight in weights)


def center(values: Sequence[float]) -> tuple[float, ...]:
    if not values:
        raise ValueError("values must not be empty")
    mean = math.fsum(values) / len(values)
    return tuple(value - mean for value in values)


def centered_expected_map(
    scores: Sequence[float],
    *,
    beta: float,
    reward: float,
    decay: float,
) -> tuple[float, ...]:
    """One expected update modulo the irrelevant common-score direction."""

    if reward < 0 or not math.isfinite(reward):
        raise ValueError("reward must be finite and nonnegative")
    if decay < 0 or decay > 1 or not math.isfinite(decay):
        raise ValueError("decay must lie in [0, 1]")
    centered = center(scores)
    probabilities = softmax_probabilities(centered, beta)
    size = len(centered)
    return tuple(
        (1.0 - decay) * score + reward * (probability - 1.0 / size)
        for score, probability in zip(centered, probabilities, strict=True)
    )


def two_agent_difference_map(
    difference: float,
    *,
    beta: float,
    reward: float,
    decay: float,
) -> float:
    """Expected score-difference update for two equal-merit agents."""

    if beta < 0 or reward < 0:
        raise ValueError("beta and reward must be nonnegative")
    if decay < 0 or decay > 1:
        raise ValueError("decay must lie in [0, 1]")
    return (1.0 - decay) * difference + reward * math.tanh(
        beta * difference / 2.0
    )


def symmetric_mode_multiplier(
    *,
    agent_count: int,
    beta: float,
    reward: float,
    decay: float,
    diffusion: float = 0.0,
    laplacian_eigenvalue: float = 0.0,
) -> float:
    """Jacobian multiplier for a zero-sum graph-Laplacian mode."""

    if agent_count < 2:
        raise ValueError("agent_count must be at least two")
    if min(beta, reward, diffusion, laplacian_eigenvalue) < 0:
        raise ValueError("parameters must be nonnegative")
    if decay < 0 or decay > 1:
        raise ValueError("decay must lie in [0, 1]")
    return (
        1.0
        - decay
        - diffusion * laplacian_eigenvalue
        + reward * beta / agent_count
    )


def symmetric_mode_is_locally_stable(**parameters: float | int) -> bool:
    return abs(symmetric_mode_multiplier(**parameters)) < 1.0


def inverse_propensity_expected_centered_drift(
    probabilities: Sequence[float],
    *,
    reward: float,
) -> tuple[float, ...]:
    """Expected centered drift under an unbiased equal-merit IPS update."""

    if not probabilities or any(
        value <= 0 or not math.isfinite(value) for value in probabilities
    ):
        raise ValueError("probabilities must be positive and finite")
    if not math.isclose(math.fsum(probabilities), 1.0, abs_tol=1e-12):
        raise ValueError("probabilities must sum to one")
    if reward < 0 or not math.isfinite(reward):
        raise ValueError("reward must be finite and nonnegative")
    return (0.0,) * len(probabilities)


def inverse_propensity_coordinate_variance(
    probability: float,
    *,
    agent_count: int,
    reward: float,
) -> float:
    """Variance of ``reward * 1{I=i} / (n p_i)``."""

    if probability <= 0 or probability > 1 or not math.isfinite(probability):
        raise ValueError("probability must lie in (0, 1]")
    if agent_count < 2:
        raise ValueError("agent_count must be at least two")
    if reward < 0 or not math.isfinite(reward):
        raise ValueError("reward must be finite and nonnegative")
    return reward**2 * (1.0 / probability - 1.0) / agent_count**2
