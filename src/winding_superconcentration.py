"""Exact second-moment identities for exchangeable winding observables."""

from __future__ import annotations

from fractions import Fraction
from numbers import Rational


def _fraction(value: Rational) -> Fraction:
    if not isinstance(value, Rational):
        raise TypeError("moment data must be rational")
    return Fraction(value)


def exchangeable_pair_difference(
    single_variance: Rational,
    pair_covariance: Rational,
) -> Fraction:
    """Return E[(W_1-W_2)^2] for exchangeable equal-mean variables."""

    variance = _fraction(single_variance)
    covariance = _fraction(pair_covariance)
    if variance < 0:
        raise ValueError("single_variance must be nonnegative")
    return 2 * (variance - covariance)


def exchangeable_mean_variance_from_covariance(
    count: int,
    single_variance: Rational,
    pair_covariance: Rational,
) -> Fraction:
    """Return the variance of the empirical mean from exchangeable moments."""

    if count < 1:
        raise ValueError("count must be positive")
    variance = _fraction(single_variance)
    covariance = _fraction(pair_covariance)
    if variance < 0:
        raise ValueError("single_variance must be nonnegative")
    result = (variance + (count - 1) * covariance) / count
    if result < 0:
        raise ValueError("moments do not define a nonnegative mean variance")
    return result


def exchangeable_mean_variance_from_pair_difference(
    count: int,
    single_variance: Rational,
    pair_squared_difference: Rational,
) -> Fraction:
    """Return Var(mean W_i) using the pair-difference identity.

    For exchangeable equal-mean variables,

        Var(mean W_i)
        = Var(W_1) - (m-1)/(2m) E[(W_1-W_2)^2].
    """

    if count < 1:
        raise ValueError("count must be positive")
    variance = _fraction(single_variance)
    difference = _fraction(pair_squared_difference)
    if variance < 0 or difference < 0:
        raise ValueError("variance and squared difference must be nonnegative")
    result = variance - Fraction(count - 1, 2 * count) * difference
    if result < 0:
        raise ValueError("moments violate exchangeable covariance positivity")
    return result


def exchangeable_moment_bounds(
    count: int,
    single_variance: Rational,
) -> tuple[Fraction, Fraction]:
    """Return the admissible covariance interval for exchangeable moments."""

    if count < 1:
        raise ValueError("count must be positive")
    variance = _fraction(single_variance)
    if variance < 0:
        raise ValueError("single_variance must be nonnegative")
    if count == 1:
        return variance, variance
    return -variance / (count - 1), variance
