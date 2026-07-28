"""Exact two-block Dehn-twist formulas for B3 dwell motifs.

With the repository convention

    A = [[1,1],[0,1]],  B = [[1,0],[-1,1]],

the ordered two-block word ``sigma_1^a sigma_2^b`` has matrix

    A^a B^b = [[1-ab,a],[-b,1]]

and trace ``2-ab``.  The absolute trace gives the genus-one
Nielsen-Thurston shadow.  These formulas concern the mapping class represented
by a braid word, not the knot type of its closure.
"""

from __future__ import annotations

from math import floor, log, sqrt
from typing import Sequence


Matrix2 = tuple[tuple[int, int], tuple[int, int]]


def two_block_matrix(a: int, b: int) -> Matrix2:
    """Return the exact homology action of ``sigma_1^a sigma_2^b``."""

    a = int(a)
    b = int(b)
    return ((1 - a * b, a), (-b, 1))


def two_block_trace(a: int, b: int) -> int:
    return 2 - int(a) * int(b)


def mapping_class_shadow_from_trace(trace: int) -> str:
    """Return the genus-one type encoded by an SL(2,Z) trace."""

    trace = int(trace)
    if abs(trace) < 2:
        return "elliptic_periodic_shadow"
    if abs(trace) == 2:
        return "parabolic_reducible_shadow"
    return "hyperbolic_pseudo_anosov_shadow"


def two_block_mapping_class_shadow(a: int, b: int) -> str:
    if int(a) == 0 and int(b) == 0:
        return "identity_homology_shadow"
    return mapping_class_shadow_from_trace(two_block_trace(a, b))


def spectral_radius_from_trace(trace: int) -> float:
    """Return the spectral radius of a determinant-one 2x2 matrix."""

    absolute_trace = abs(int(trace))
    if absolute_trace <= 2:
        return 1.0
    return (absolute_trace + sqrt(absolute_trace * absolute_trace - 4)) / 2


def two_block_dilatation(a: int, b: int) -> float:
    """Return the genus-one stretch factor, equal to one off the hyperbolic set."""

    return spectral_radius_from_trace(two_block_trace(a, b))


def two_block_entropy(a: int, b: int) -> float:
    return log(two_block_dilatation(a, b))


def opposite_sign_fixed_budget_optimum(total_dwell: int) -> dict[str, int | float]:
    """Optimize opposite-sign two-block stretch at fixed absolute word length.

    For ``|a|+|b|=L`` and ``ab<0``, the trace magnitude and stretch factor are
    strictly increasing in ``|ab|``.  The integer product is maximized by the
    balanced split ``floor(L/2), ceil(L/2)``.
    """

    total_dwell = int(total_dwell)
    if total_dwell < 2:
        raise ValueError("total_dwell must be at least two")
    first = floor(total_dwell / 2)
    second = total_dwell - first
    product = first * second
    trace = 2 + product
    return {
        "total_dwell": total_dwell,
        "optimal_abs_a": first,
        "optimal_abs_b": second,
        "maximum_abs_product": product,
        "optimal_trace": trace,
        "optimal_dilatation": spectral_radius_from_trace(trace),
        "optimal_entropy": log(spectral_radius_from_trace(trace)),
    }


def matrix_determinant(matrix: Sequence[Sequence[int]]) -> int:
    return (
        int(matrix[0][0]) * int(matrix[1][1])
        - int(matrix[0][1]) * int(matrix[1][0])
    )
