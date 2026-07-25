"""Deterministic formulas for the eigenvector-overlap angular clock."""

from __future__ import annotations

import math


def relative_overlap_intensity(
    overlap_ii: float,
    overlap_jj: float,
    overlap_ij: complex,
) -> float:
    """Return O_ii + O_jj - 2 Re(O_ij)."""

    return float(overlap_ii + overlap_jj - 2.0 * overlap_ij.real)


def angular_clock_cap(
    *,
    matrix_size: int,
    diagonal_overlap_cap: float,
    gap_floor: float,
    horizon: float,
) -> float:
    """Return the T53 cap 2 K T / (N delta^2)."""

    if matrix_size <= 0:
        raise ValueError("matrix_size must be positive")
    if diagonal_overlap_cap < 0:
        raise ValueError("diagonal_overlap_cap must be nonnegative")
    if gap_floor <= 0:
        raise ValueError("gap_floor must be positive")
    if horizon < 0:
        raise ValueError("horizon must be nonnegative")
    return (
        2.0
        * diagonal_overlap_cap
        * horizon
        / (matrix_size * gap_floor * gap_floor)
    )


def clock_capped_excursion_bound(
    *,
    angle_threshold: float,
    clock_cap: float,
) -> float:
    """Return 2 exp(-a^2/(2v)), clipped at one."""

    if angle_threshold < 0:
        raise ValueError("angle_threshold must be nonnegative")
    if clock_cap < 0:
        raise ValueError("clock_cap must be nonnegative")
    if angle_threshold == 0:
        return 1.0
    if clock_cap == 0:
        return 0.0
    return min(1.0, 2.0 * math.exp(-(angle_threshold**2) / (2.0 * clock_cap)))


def winding_bound_under_caps(
    *,
    winding_turns: int,
    matrix_size: int,
    diagonal_overlap_cap: float,
    gap_floor: float,
    horizon: float,
) -> float:
    """Return the T53 completed-turn bound under deterministic caps."""

    if winding_turns < 1:
        raise ValueError("winding_turns must be at least one")
    clock_cap = angular_clock_cap(
        matrix_size=matrix_size,
        diagonal_overlap_cap=diagonal_overlap_cap,
        gap_floor=gap_floor,
        horizon=horizon,
    )
    return clock_capped_excursion_bound(
        angle_threshold=2.0 * math.pi * winding_turns,
        clock_cap=clock_cap,
    )

