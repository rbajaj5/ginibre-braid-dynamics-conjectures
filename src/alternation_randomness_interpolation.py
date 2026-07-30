"""Exact symmetric interpolation between alternation and fair randomness.

For ``alpha_n in [0,1]``, set

    P(X_{n+1} != X_n) = (1 + alpha_n) / 2.

The endpoint ``alpha=1`` alternates deterministically and ``alpha=0`` is a
fair transition.  With a fair initial bit, the process is invariant under
global bit complementation.
"""

from __future__ import annotations

from fractions import Fraction
import math
from typing import Iterable, Sequence


def validate_alpha(alpha: Fraction | int | float) -> Fraction:
    """Return an exact alpha in the closed unit interval."""

    value = alpha if isinstance(alpha, Fraction) else Fraction(alpha)
    if value < 0 or value > 1:
        raise ValueError("alpha must lie in [0,1]")
    return value


def alternation_probability(alpha: Fraction | int | float) -> Fraction:
    """Return ``(1+alpha)/2`` exactly."""

    return (1 + validate_alpha(alpha)) / 2


def endpoint_spin_correlation(
    alphas: Iterable[Fraction | int | float],
) -> Fraction:
    """Return ``E[(-1)^X_1 (-1)^X_(m+1)]`` exactly."""

    product = Fraction(1)
    count = 0
    for alpha in alphas:
        product *= validate_alpha(alpha)
        count += 1
    return (-1 if count % 2 else 1) * product


def path_probability(
    bits: Sequence[int],
    alphas: Sequence[Fraction | int | float],
) -> Fraction:
    """Return the exact path probability with a fair initial bit."""

    if len(bits) != len(alphas) + 1:
        raise ValueError("a path needs one more bit than transition parameters")
    if not bits or any(bit not in (0, 1) for bit in bits):
        raise ValueError("bits must be a nonempty binary sequence")
    probability = Fraction(1, 2)
    for left, right, alpha in zip(bits, bits[1:], alphas):
        flip_probability = alternation_probability(alpha)
        probability *= (
            flip_probability if left != right else 1 - flip_probability
        )
    return probability


def binary_entropy(probability: Fraction | float) -> float:
    """Return binary entropy in bits."""

    value = float(probability)
    if value < 0 or value > 1:
        raise ValueError("probability must lie in [0,1]")
    if value in (0.0, 1.0):
        return 0.0
    return -value * math.log2(value) - (1.0 - value) * math.log2(1.0 - value)


def path_entropy_bits(
    alphas: Iterable[Fraction | int | float],
) -> float:
    """Return exact-form Shannon entropy evaluated in floating point."""

    values = tuple(validate_alpha(alpha) for alpha in alphas)
    return 1.0 + sum(
        binary_entropy(alternation_probability(alpha)) for alpha in values
    )


def kl_from_fair_bits(
    alphas: Iterable[Fraction | int | float],
) -> float:
    """Return ``D(P_path || Uniform)`` in bits."""

    values = tuple(validate_alpha(alpha) for alpha in alphas)
    return sum(
        1.0 - binary_entropy(alternation_probability(alpha))
        for alpha in values
    )


def ravi_schedule(step_count: int) -> tuple[Fraction, ...]:
    """Return ``alpha_n=1/n`` for transition indices ``1,...,step_count``."""

    if step_count < 0:
        raise ValueError("step_count must be nonnegative")
    return tuple(Fraction(1, index) for index in range(1, step_count + 1))
