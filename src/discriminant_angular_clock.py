"""Deterministic formulas for the spectral-discriminant angular clock."""

from __future__ import annotations

import math
from collections.abc import Sequence


def vandermonde_log_gradient(
    eigenvalues: Sequence[complex],
) -> tuple[complex, ...]:
    """Return b_i = sum_(j != i) 1 / (lambda_i - lambda_j)."""

    values = tuple(complex(value) for value in eigenvalues)
    if len(values) < 2:
        raise ValueError("at least two eigenvalues are required")
    if len(set(values)) != len(values):
        raise ValueError("eigenvalues must be distinct")
    return tuple(
        sum(
            1.0 / (value_i - value_j)
            for j, value_j in enumerate(values)
            if i != j
        )
        for i, value_i in enumerate(values)
    )


def overlap_quadratic_form(
    gradient: Sequence[complex],
    overlap: Sequence[Sequence[complex]],
) -> float:
    """Return sum_(i,j) b_i O_ij conjugate(b_j).

    This ordering matches the covariance convention
    d<M_i, conjugate(M_j)> = O_ij dt / N. For Hermitian
    positive-semidefinite O, the result is real and nonnegative.
    """

    b = tuple(complex(value) for value in gradient)
    matrix = tuple(tuple(complex(value) for value in row) for row in overlap)
    if len(matrix) != len(b) or any(len(row) != len(b) for row in matrix):
        raise ValueError("overlap must be a square matrix matching gradient")
    value = sum(
        b[i] * matrix[i][j] * b[j].conjugate()
        for i in range(len(b))
        for j in range(len(b))
    )
    tolerance = 1e-10 * max(1.0, abs(value.real))
    if abs(value.imag) > tolerance:
        raise ValueError("quadratic form is not real; check Hermitian convention")
    if value.real < -tolerance:
        raise ValueError("quadratic form is negative; overlap may not be PSD")
    return max(0.0, float(value.real))


def discriminant_angular_clock_rate(
    *,
    matrix_size: int,
    eigenvalues: Sequence[complex],
    overlap: Sequence[Sequence[complex]],
) -> float:
    """Return d<arg Disc>/dt in the declared circular-noise convention."""

    if matrix_size != len(eigenvalues):
        raise ValueError("matrix_size must match the number of eigenvalues")
    gradient = vandermonde_log_gradient(eigenvalues)
    return 2.0 * overlap_quadratic_form(gradient, overlap) / matrix_size


def vandermonde_scaling_identity(
    eigenvalues: Sequence[complex],
) -> complex:
    """Return sum_i lambda_i b_i, theoretically N(N-1)/2."""

    gradient = vandermonde_log_gradient(eigenvalues)
    return sum(
        complex(value) * gradient_i
        for value, gradient_i in zip(eigenvalues, gradient)
    )


def ou_log_discriminant_drift(*, matrix_size: int, mass: float) -> float:
    """Return the real OU drift of log Disc: -mass*N*(N-1)."""

    if matrix_size < 2:
        raise ValueError("matrix_size must be at least two")
    if mass < 0:
        raise ValueError("mass must be nonnegative")
    return -mass * matrix_size * (matrix_size - 1)


def braid_exponent_tail_bound(
    *,
    exponent_threshold: int,
    clock_cap: float,
) -> float:
    """Return 2 exp(-2*pi^2*k^2/v), clipped at one."""

    if exponent_threshold < 1:
        raise ValueError("exponent_threshold must be at least one")
    if clock_cap < 0:
        raise ValueError("clock_cap must be nonnegative")
    if clock_cap == 0:
        return 0.0
    exponent = -(
        2.0
        * math.pi**2
        * exponent_threshold**2
        / clock_cap
    )
    return min(1.0, 2.0 * math.exp(exponent))
