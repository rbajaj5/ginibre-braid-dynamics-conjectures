#!/usr/bin/env python3
"""Numerical checks for the Sequential Depletion Ordering manuscript.

These tests support transcription/debugging only; the paper contains proofs.
Run with: python scripts/sequential_depletion_verification.py
"""

from __future__ import annotations

import itertools
import math
import random
from collections.abc import Sequence
from dataclasses import dataclass


def cost(order: Sequence[float], q: float) -> float:
    if q < 0:
        raise ValueError("q must be nonnegative")
    if any(not math.isfinite(x) or x <= 0 for x in order):
        raise ValueError("depletion sizes must be positive and finite")

    remaining = q + sum(order)
    total = 0.0
    for x in order:
        total += x / remaining
        remaining -= x
    return total


def log_shocks(order: Sequence[float], q: float) -> list[float]:
    if q <= 0:
        raise ValueError("q must be positive for log shocks")
    if any(not math.isfinite(x) or x <= 0 for x in order):
        raise ValueError("depletion sizes must be positive and finite")

    remaining = q + sum(order)
    out: list[float] = []
    for x in order:
        after = remaining - x
        out.append(math.log(remaining / after))
        remaining = after
    return out


def is_majorized_by(
    x: Sequence[float], y: Sequence[float], tol: float = 1e-10
) -> bool:
    """Return True when x is majorized by y."""
    if len(x) != len(y):
        raise ValueError("majorization vectors must have equal length")
    xs = sorted(x, reverse=True)
    ys = sorted(y, reverse=True)
    if abs(sum(xs) - sum(ys)) > tol:
        return False
    return all(sum(xs[:k]) <= sum(ys[:k]) + tol for k in range(1, len(xs)))


def swap_identity(a: float, b: float, tail: float) -> tuple[float, float]:
    lhs = a / (tail + a + b) + b / (tail + b)
    lhs -= b / (tail + a + b) + a / (tail + a)
    rhs = a * b * (a - b) / (
        (tail + a + b) * (tail + a) * (tail + b)
    )
    return lhs, rhs


def check_random_deterministic(trials: int = 2_000) -> None:
    rng = random.Random(20260724)
    for _ in range(trials):
        n = rng.randint(2, 8)
        xs = [10 ** rng.uniform(-1.0, 1.0) for _ in range(n)]
        q = 10 ** rng.uniform(-1.0, 1.0)

        a, b = rng.sample(xs, 2)
        tail = 10 ** rng.uniform(-1.0, 1.0)
        lhs, rhs = swap_identity(a, b, tail)
        assert math.isclose(lhs, rhs, rel_tol=1e-11, abs_tol=1e-11)

        ascending = sorted(xs)
        descending = sorted(xs, reverse=True)
        permutation = rng.sample(xs, len(xs))
        assert cost(ascending, q) <= cost(permutation, q) + 1e-11
        assert cost(permutation, q) <= cost(descending, q) + 1e-11

        ascending_shocks = log_shocks(ascending, q)
        descending_shocks = log_shocks(descending, q)
        permutation_shocks = log_shocks(permutation, q)
        assert is_majorized_by(descending_shocks, permutation_shocks)
        assert is_majorized_by(permutation_shocks, ascending_shocks)


def precedence_counterexample() -> None:
    q = 1.0
    greedy = cost([7.0, 8.0, 2.0], q)  # B, A, C
    better = cost([8.0, 2.0, 7.0], q)  # A, C, B
    assert better < greedy
    print(f"Precedence example: greedy={greedy:.8f}, better={better:.8f}")


def network_delta(
    a: Sequence[float],
    b: Sequence[float],
    tail: Sequence[float],
    weights: Sequence[float] | None = None,
) -> float:
    if weights is None:
        weights = [1.0] * len(a)
    if not (len(a) == len(b) == len(tail) == len(weights)):
        raise ValueError("network vectors and weights must have equal length")
    return sum(
        w * ar * br * (ar - br)
        / ((tr + ar + br) * (tr + ar) * (tr + br))
        for ar, br, tr, w in zip(a, b, tail, weights, strict=True)
    )


def network_context_reversal() -> None:
    a = (4.0, 1.0)
    b = (1.0, 3.0)
    first = network_delta(a, b, (1.0, 1.0))
    second = network_delta(a, b, (10.0, 1.0))
    assert first > 0 > second
    print(
        f"Network reversal: delta(1,1)={first:.8f}, "
        f"delta(10,1)={second:.8f}"
    )


@dataclass(frozen=True)
class PairedMonteCarloResult:
    first_mean: float
    second_mean: float
    mean_difference: float
    difference_standard_error: float


def paired_mc_expected_costs(
    rates: Sequence[float],
    first_order: Sequence[int],
    second_order: Sequence[int],
    q: float,
    samples: int,
    seed: int,
) -> PairedMonteCarloResult:
    if samples < 2:
        raise ValueError("at least two samples are required")

    rng = random.Random(seed)
    first_total = 0.0
    second_total = 0.0
    difference_mean = 0.0
    difference_m2 = 0.0
    for sample_index in range(samples):
        # Common random numbers reduce variance in the schedule difference.
        sizes = [-math.log1p(-rng.random()) / rate for rate in rates]
        first = cost([sizes[i] for i in first_order], q)
        second = cost([sizes[i] for i in second_order], q)
        first_total += first
        second_total += second

        difference = second - first
        count = sample_index + 1
        delta = difference - difference_mean
        difference_mean += delta / count
        difference_m2 += delta * (difference - difference_mean)

    difference_variance = difference_m2 / (samples - 1)
    return PairedMonteCarloResult(
        first_mean=first_total / samples,
        second_mean=second_total / samples,
        mean_difference=difference_mean,
        difference_standard_error=math.sqrt(difference_variance / samples),
    )


def stochastic_exponential_check(samples: int = 300_000) -> None:
    # Larger exponential rate means a smaller variable in likelihood-ratio order.
    rates = (5.0, 2.0, 0.8)
    likelihood_ratio_order = (0, 1, 2)
    reverse_order = tuple(reversed(likelihood_ratio_order))
    result = paired_mc_expected_costs(
        rates,
        likelihood_ratio_order,
        reverse_order,
        q=1.0,
        samples=samples,
        seed=11,
    )
    assert result.first_mean < result.second_mean
    assert (
        result.mean_difference > 6.0 * result.difference_standard_error
    ), "stochastic-order gap was not resolved at six standard errors"
    print(
        f"Exponential paired MC: LR-order={result.first_mean:.8f}, "
        f"reverse={result.second_mean:.8f}, "
        f"gap={result.mean_difference:.8f}, "
        f"SE={result.difference_standard_error:.8f}"
    )


def exhaustive_small_instance() -> None:
    xs = (1.0, 2.0, 4.0, 9.0)
    q = 1.5
    scored = sorted((cost(order, q), order) for order in itertools.permutations(xs))
    assert scored[0][1] == tuple(sorted(xs))
    assert scored[-1][1] == tuple(sorted(xs, reverse=True))
    print(
        f"Exhaustive 4-item min={scored[0][0]:.8f}, "
        f"max={scored[-1][0]:.8f}"
    )


def main() -> None:
    check_random_deterministic()
    exhaustive_small_instance()
    precedence_counterexample()
    network_context_reversal()
    stochastic_exponential_check()
    print("All verification checks passed.")


if __name__ == "__main__":
    main()
