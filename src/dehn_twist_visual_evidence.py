"""Exact iterate data and torus curves for Dehn-twist visual evidence."""

from __future__ import annotations

from math import acos
from typing import Sequence

import numpy as np

from src.dehn_twist_dwell import Matrix2, two_block_matrix


Vector2 = tuple[int, int]

PARABOLIC_1122_MATRIX = two_block_matrix(2, 2)
HYPERBOLIC_11_NEG22_MATRIX = two_block_matrix(2, -2)


def apply_matrix(matrix: Sequence[Sequence[int]], vector: Vector2) -> Vector2:
    """Apply an integral 2x2 matrix to a column vector."""

    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        raise ValueError("matrix must be 2x2")
    p, q = map(int, vector)
    return (
        int(matrix[0][0]) * p + int(matrix[0][1]) * q,
        int(matrix[1][0]) * p + int(matrix[1][1]) * q,
    )


def homology_iterates(
    matrix: Matrix2,
    initial: Vector2 = (1, 0),
    *,
    max_iteration: int,
) -> list[Vector2]:
    """Return ``initial, M initial, ..., M^k initial`` exactly."""

    if max_iteration < 0:
        raise ValueError("max_iteration must be nonnegative")
    values = [(int(initial[0]), int(initial[1]))]
    for _ in range(max_iteration):
        values.append(apply_matrix(matrix, values[-1]))
    return values


def parabolic_1122_closed_form(iteration: int) -> Vector2:
    """Return ``(A^2 B^2)^k (1,0)`` in closed form."""

    if iteration < 0:
        raise ValueError("iteration must be nonnegative")
    sign = -1 if iteration % 2 else 1
    return sign * (2 * iteration + 1), sign * (2 * iteration)


def hyperbolic_l1_recurrence(max_iteration: int) -> list[int]:
    """Return the L1 norms for ``(A^2 B^-2)^k (1,0)``.

    The characteristic polynomial is ``x^2 - 6x + 1``.  Positivity of the
    iterates makes their L1 norms satisfy the same recurrence.
    """

    if max_iteration < 0:
        raise ValueError("max_iteration must be nonnegative")
    if max_iteration == 0:
        return [1]
    values = [1, 7]
    for _ in range(2, max_iteration + 1):
        values.append(6 * values[-1] - values[-2])
    return values


def torus_curve(
    p: int,
    q: int,
    *,
    samples: int = 4096,
    major_radius: float = 2.2,
    minor_radius: float = 0.7,
) -> np.ndarray:
    """Sample the primitive ``(p,q)`` curve on a standard embedded torus."""

    if samples < 32:
        raise ValueError("samples must be at least 32")
    if major_radius <= minor_radius or minor_radius <= 0:
        raise ValueError("require major_radius > minor_radius > 0")
    if np.gcd(abs(int(p)), abs(int(q))) != 1:
        raise ValueError("(p,q) must be primitive")
    parameter = np.linspace(0.0, 2.0 * np.pi, samples + 1)
    longitude = int(p) * parameter
    meridian = int(q) * parameter
    radial = major_radius + minor_radius * np.cos(meridian)
    return np.column_stack(
        (
            radial * np.cos(longitude),
            radial * np.sin(longitude),
            minor_radius * np.sin(meridian),
        )
    )


def closed_polyline_length(points: np.ndarray) -> float:
    """Return the sampled length of a closed polyline."""

    values = np.asarray(points, dtype=float)
    if values.ndim != 2 or values.shape[1] != 3 or len(values) < 3:
        raise ValueError("points must have shape [samples,3]")
    if not np.allclose(values[0], values[-1]):
        values = np.vstack((values, values[0]))
    return float(np.linalg.norm(np.diff(values, axis=0), axis=1).sum())


def principal_turn_angles(points: np.ndarray) -> np.ndarray:
    """Return bounded principal turning angles of a closed sampled polygon."""

    values = np.asarray(points, dtype=float)
    if values.ndim != 2 or values.shape[1] != 3 or len(values) < 4:
        raise ValueError("points must have shape [samples,3]")
    if np.allclose(values[0], values[-1]):
        values = values[:-1]
    edges = np.roll(values, -1, axis=0) - values
    norms = np.linalg.norm(edges, axis=1)
    if np.any(norms == 0):
        raise ValueError("polygon contains a zero-length edge")
    tangents = edges / norms[:, None]
    dots = np.sum(np.roll(tangents, 1, axis=0) * tangents, axis=1)
    return np.array([acos(float(np.clip(value, -1.0, 1.0))) for value in dots])

