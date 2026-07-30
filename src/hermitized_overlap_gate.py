"""Exact obstruction to closing nonnormal observables on eigenvalues alone."""

from __future__ import annotations

from fractions import Fraction
from typing import Iterable

from src.loop_equation_transfer_gate import (
    Matrix,
    add,
    first_resolvent_derivative,
    identity,
    inverse,
    is_zero,
    matrix,
    multiply,
    scale,
    second_resolvent_derivative,
    shape,
    subtract,
    trace,
    transpose,
    zeros,
)


def determinant(value: Matrix) -> Fraction:
    """Return the determinant using exact Gaussian elimination."""

    row_count, column_count = shape(value)
    if row_count != column_count:
        raise ValueError("determinant requires a square matrix")

    work = [list(row) for row in value]
    result = Fraction(1)
    for column in range(row_count):
        pivot = next(
            (
                row
                for row in range(column, row_count)
                if work[row][column] != 0
            ),
            None,
        )
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result *= -1
        pivot_value = work[column][column]
        result *= pivot_value
        for row in range(column + 1, row_count):
            factor = work[row][column] / pivot_value
            for entry in range(column + 1, row_count):
                work[row][entry] -= factor * work[column][entry]
    return result


def block_matrix(
    upper_left: Matrix,
    upper_right: Matrix,
    lower_left: Matrix,
    lower_right: Matrix,
) -> Matrix:
    """Join four compatible matrices into one block matrix."""

    ul_rows, ul_columns = shape(upper_left)
    ur_rows, ur_columns = shape(upper_right)
    ll_rows, ll_columns = shape(lower_left)
    lr_rows, lr_columns = shape(lower_right)
    if ul_rows != ur_rows or ll_rows != lr_rows:
        raise ValueError("block row heights must match")
    if ul_columns != ll_columns or ur_columns != lr_columns:
        raise ValueError("block column widths must match")
    return tuple(
        tuple(upper_left[i]) + tuple(upper_right[i])
        for i in range(ul_rows)
    ) + tuple(
        tuple(lower_left[i]) + tuple(lower_right[i])
        for i in range(ll_rows)
    )


def triangular_nonnormal_matrix(
    coupling: int | Fraction,
) -> Matrix:
    """Return X_a = [[1, a], [0, 2]]."""

    return matrix(((1, Fraction(coupling)), (0, 2)))


def shifted_matrix(
    value: Matrix,
    center: int | Fraction,
) -> Matrix:
    row_count, column_count = shape(value)
    if row_count != column_count:
        raise ValueError("center shift requires a square matrix")
    return subtract(value, scale(Fraction(center), identity(row_count)))


def hermitization(
    value: Matrix,
    center: int | Fraction = 0,
) -> Matrix:
    """Return [[0, X-zI], [(X-zI)^T, 0]] for a real fixture."""

    shifted = shifted_matrix(value, center)
    size = shape(value)[0]
    zero = zeros(size, size)
    return block_matrix(zero, shifted, transpose(shifted), zero)


def center_derivative(size: int) -> Matrix:
    """Return dH/dz for the real-centered Hermitization."""

    zero = zeros(size, size)
    minus_identity = scale(-1, identity(size))
    return block_matrix(
        zero,
        minus_identity,
        minus_identity,
        zero,
    )


def diagonal_overlap(coupling: int | Fraction) -> Fraction:
    """Return ||l_i||^2 ||r_i||^2 for either eigenvalue."""

    a = Fraction(coupling)
    return 1 + a * a


def same_spectrum_rows(
    couplings: Iterable[int | Fraction] = (0, 1, 2),
    *,
    center: int | Fraction = 0,
    regulator: int | Fraction = 3,
) -> list[dict[str, object]]:
    """Evaluate exact overlap and Hermitization data for an isospectral family."""

    z = Fraction(center)
    w = Fraction(regulator)
    rows: list[dict[str, object]] = []
    for coupling in couplings:
        a = Fraction(coupling)
        value = triangular_nonnormal_matrix(a)
        shifted = shifted_matrix(value, z)
        hermitized = hermitization(value, z)
        shifted_hermitized = subtract(
            hermitized,
            scale(w, identity(4)),
        )
        resolvent = inverse(shifted_hermitized)
        squared = multiply(hermitized, hermitized)
        rows.append(
            {
                "coupling_a": a,
                "eigenvalues": "1;2",
                "characteristic_polynomial": "lambda^2-3*lambda+2",
                "biorthogonal_pairings": "1;1",
                "diagonal_overlap_1": diagonal_overlap(a),
                "diagonal_overlap_2": diagonal_overlap(a),
                "det_X_minus_zI": determinant(shifted),
                "det_hermitization": determinant(hermitized),
                "trace_H_squared": trace(squared),
                "normalized_second_moment": trace(squared) / 4,
                "regulator_w": w,
                "trace_hermitized_resolvent": trace(resolvent),
            }
        )
    return rows


def exact_derivative_fixture() -> dict[str, object]:
    """Check differentiated inverse identities for a Hermitized resolvent."""

    coupling = Fraction(2)
    center = Fraction(1, 3)
    regulator = Fraction(4)
    value = triangular_nonnormal_matrix(coupling)
    hermitized = hermitization(value, center)
    delta = center_derivative(2)
    shifted = subtract(
        hermitized,
        scale(regulator, identity(4)),
    )
    resolvent = inverse(shifted)
    first = first_resolvent_derivative(resolvent, delta)
    second = second_resolvent_derivative(resolvent, delta)

    first_inverse_equation = add(
        multiply(delta, resolvent),
        multiply(shifted, first),
    )
    second_inverse_equation = add(
        scale(2, multiply(delta, first)),
        multiply(shifted, second),
    )

    centered = shifted_matrix(value, center)
    expected_zero_regulator_inverse = block_matrix(
        zeros(2, 2),
        inverse(transpose(centered)),
        inverse(centered),
        zeros(2, 2),
    )
    zero_regulator_inverse = inverse(hermitized)

    return {
        "arithmetic": "exact_rational",
        "coupling_a": coupling,
        "center_z": center,
        "regulator_w": regulator,
        "first_derivative_inverse_equation_zero": is_zero(
            first_inverse_equation
        ),
        "second_derivative_inverse_equation_zero": is_zero(
            second_inverse_equation
        ),
        "zero_regulator_block_inverse_matches": (
            zero_regulator_inverse == expected_zero_regulator_inverse
        ),
        "normalized_trace_resolvent": trace(resolvent) / 4,
        "normalized_trace_first_derivative": trace(first) / 4,
        "normalized_trace_second_derivative": trace(second) / 4,
    }


def closure_gate_summary() -> dict[str, object]:
    """Summarize the finite obstruction without making an asymptotic claim."""

    rows = same_spectrum_rows()
    eigenvalue_signatures = {row["eigenvalues"] for row in rows}
    determinants = {row["det_hermitization"] for row in rows}
    overlaps = {row["diagonal_overlap_1"] for row in rows}
    second_moments = {row["normalized_second_moment"] for row in rows}
    resolvent_traces = {
        row["trace_hermitized_resolvent"]
        for row in rows
    }
    return {
        "fixture_count": len(rows),
        "same_eigenvalues": len(eigenvalue_signatures) == 1,
        "same_zero_regulator_hermitization_determinant": (
            len(determinants) == 1
        ),
        "different_diagonal_overlaps": len(overlaps) == len(rows),
        "different_hermitized_second_moments": (
            len(second_moments) == len(rows)
        ),
        "different_regulated_resolvent_traces": (
            len(resolvent_traces) == len(rows)
        ),
        "eigenvalue_only_closure_status": "obstructed",
        "asymptotic_claim": False,
        "new_literature_theorem_claimed": False,
        "simulation_used": False,
        "gpu_used": False,
    }
