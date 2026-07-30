"""Kolmogorov and Borel-Cantelli gates for independent winding blocks."""

from __future__ import annotations

import math
from collections.abc import Iterable, Sequence


def coordinate_maximal_bound(
    coordinate_variances: Sequence[float],
    threshold: float,
) -> float:
    """Bound a vector partial-sum excursion by coordinatewise Kolmogorov."""

    if threshold <= 0 or not math.isfinite(threshold):
        raise ValueError("threshold must be positive and finite")
    if not coordinate_variances:
        raise ValueError("at least one coordinate variance is required")
    if any(value < 0 or not math.isfinite(value) for value in coordinate_variances):
        raise ValueError("variances must be nonnegative and finite")
    return min(1.0, math.fsum(coordinate_variances) / threshold**2)


def borel_cantelli_classification(
    event_probabilities: Iterable[float],
    *,
    infinite_series_known: bool = False,
) -> str:
    """Classify an independent ``A_n infinitely often`` event.

    A finite supplied sum proves probability zero only when it is the complete
    series. To certify probability one, the caller must separately establish
    divergence of the infinite series.
    """

    probabilities = tuple(event_probabilities)
    if any(value < 0 or value > 1 or not math.isfinite(value) for value in probabilities):
        raise ValueError("event probabilities must lie in [0, 1]")
    if infinite_series_known:
        return "probability_one_under_independence"
    return "probability_zero_if_complete_sum" if probabilities else "undetermined"


def partial_probability_mass(event_probabilities: Iterable[float]) -> float:
    """Return a stable finite partial sum for an audit trail."""

    probabilities = tuple(event_probabilities)
    if any(value < 0 or value > 1 or not math.isfinite(value) for value in probabilities):
        raise ValueError("event probabilities must lie in [0, 1]")
    return math.fsum(probabilities)
