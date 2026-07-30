"""Exact finite-matrix identities used by the loop-equation transfer gate."""

from __future__ import annotations

from fractions import Fraction
import itertools
from typing import Iterable, Sequence


Scalar = Fraction
Matrix = tuple[tuple[Scalar, ...], ...]


def matrix(rows: Iterable[Iterable[int | Fraction]]) -> Matrix:
    out = tuple(tuple(Fraction(value) for value in row) for row in rows)
    if not out or not out[0]:
        raise ValueError("matrix must be nonempty")
    width = len(out[0])
    if any(len(row) != width for row in out):
        raise ValueError("matrix rows must have equal length")
    return out


def shape(value: Matrix) -> tuple[int, int]:
    return len(value), len(value[0])


def identity(size: int) -> Matrix:
    if size <= 0:
        raise ValueError("size must be positive")
    return tuple(
        tuple(Fraction(i == j) for j in range(size))
        for i in range(size)
    )


def zeros(row_count: int, column_count: int) -> Matrix:
    if row_count <= 0 or column_count <= 0:
        raise ValueError("matrix dimensions must be positive")
    return tuple(
        tuple(Fraction(0) for _ in range(column_count))
        for _ in range(row_count)
    )


def add(left: Matrix, right: Matrix) -> Matrix:
    if shape(left) != shape(right):
        raise ValueError("matrix shapes must match")
    return tuple(
        tuple(a + b for a, b in zip(row_a, row_b, strict=True))
        for row_a, row_b in zip(left, right, strict=True)
    )


def scale(factor: int | Fraction, value: Matrix) -> Matrix:
    scalar = Fraction(factor)
    return tuple(
        tuple(scalar * entry for entry in row)
        for row in value
    )


def subtract(left: Matrix, right: Matrix) -> Matrix:
    return add(left, scale(-1, right))


def transpose(value: Matrix) -> Matrix:
    row_count, column_count = shape(value)
    return tuple(
        tuple(value[i][j] for i in range(row_count))
        for j in range(column_count)
    )


def multiply(left: Matrix, right: Matrix) -> Matrix:
    left_rows, left_columns = shape(left)
    right_rows, right_columns = shape(right)
    if left_columns != right_rows:
        raise ValueError("inner matrix dimensions must match")
    return tuple(
        tuple(
            sum(
                (left[i][k] * right[k][j] for k in range(left_columns)),
                Fraction(0),
            )
            for j in range(right_columns)
        )
        for i in range(left_rows)
    )


def inverse(value: Matrix) -> Matrix:
    row_count, column_count = shape(value)
    if row_count != column_count:
        raise ValueError("only square matrices are invertible")

    augmented = [
        list(value[i]) + list(identity(row_count)[i])
        for i in range(row_count)
    ]
    for column in range(row_count):
        pivot = next(
            (
                row
                for row in range(column, row_count)
                if augmented[row][column] != 0
            ),
            None,
        )
        if pivot is None:
            raise ValueError("matrix is singular")
        augmented[column], augmented[pivot] = (
            augmented[pivot],
            augmented[column],
        )
        pivot_value = augmented[column][column]
        augmented[column] = [
            entry / pivot_value
            for entry in augmented[column]
        ]
        for row in range(row_count):
            if row == column:
                continue
            factor = augmented[row][column]
            augmented[row] = [
                entry - factor * pivot_entry
                for entry, pivot_entry in zip(
                    augmented[row],
                    augmented[column],
                    strict=True,
                )
            ]
    return tuple(
        tuple(row[row_count:])
        for row in augmented
    )


def trace(value: Matrix) -> Fraction:
    row_count, column_count = shape(value)
    if row_count != column_count:
        raise ValueError("trace requires a square matrix")
    return sum((value[i][i] for i in range(row_count)), Fraction(0))


def is_zero(value: Matrix) -> bool:
    return all(entry == 0 for row in value for entry in row)


def matrix_equal(left: Matrix, right: Matrix) -> bool:
    return left == right


def symmetric_entry_update(size: int, i: int, j: int) -> Matrix:
    if not (0 <= i < size and 0 <= j < size):
        raise IndexError("matrix index out of range")
    rows = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    rows[i][j] = Fraction(1)
    if i != j:
        rows[j][i] = Fraction(1)
    return tuple(tuple(row) for row in rows)


def resolvent(operator: Matrix, spectral_parameter: int | Fraction) -> Matrix:
    row_count, column_count = shape(operator)
    if row_count != column_count:
        raise ValueError("operator must be square")
    shifted = subtract(
        operator,
        scale(Fraction(spectral_parameter), identity(row_count)),
    )
    return inverse(shifted)


def first_resolvent_derivative(
    resolvent_matrix: Matrix,
    update: Matrix,
) -> Matrix:
    return scale(
        -1,
        multiply(multiply(resolvent_matrix, update), resolvent_matrix),
    )


def second_resolvent_derivative(
    resolvent_matrix: Matrix,
    update: Matrix,
) -> Matrix:
    return scale(
        2,
        multiply(
            multiply(
                multiply(
                    multiply(resolvent_matrix, update),
                    resolvent_matrix,
                ),
                update,
            ),
            resolvent_matrix,
        ),
    )


def off_diagonal_factorization(
    size: int,
    i: int,
    j: int,
) -> tuple[Matrix, Matrix]:
    if i == j:
        raise ValueError("off-diagonal factorization requires i != j")
    if not (0 <= i < size and 0 <= j < size):
        raise IndexError("matrix index out of range")
    u = tuple(
        (
            Fraction(row == i),
            Fraction(row == j),
        )
        for row in range(size)
    )
    v = tuple(
        (
            Fraction(row == j),
            Fraction(row == i),
        )
        for row in range(size)
    )
    return u, v


def woodbury_resolvent_update(
    base_resolvent: Matrix,
    update_size: int | Fraction,
    u: Matrix,
    v: Matrix,
) -> Matrix:
    """Return `(A+t U V^T)^-1` from `A^-1` using Woodbury."""

    t = Fraction(update_size)
    v_transpose = transpose(v)
    middle = add(
        identity(shape(v_transpose)[0]),
        scale(t, multiply(multiply(v_transpose, base_resolvent), u)),
    )
    correction = multiply(
        multiply(
            multiply(
                multiply(base_resolvent, u),
                inverse(middle),
            ),
            v_transpose,
        ),
        base_resolvent,
    )
    return subtract(base_resolvent, scale(t, correction))


def exact_resolvent_fixture() -> dict[str, object]:
    """Evaluate the identities behind Lemma 2.7 on one rational fixture."""

    operator = matrix(
        (
            (2, 1, 0),
            (1, 3, 1),
            (0, 1, 5),
        )
    )
    spectral_parameter = Fraction(-1)
    shifted = subtract(
        operator,
        scale(spectral_parameter, identity(3)),
    )
    base_resolvent = resolvent(operator, spectral_parameter)
    update = symmetric_entry_update(3, 0, 1)
    first = first_resolvent_derivative(base_resolvent, update)
    second = second_resolvent_derivative(base_resolvent, update)

    first_inverse_equation = add(
        multiply(shifted, first),
        multiply(update, base_resolvent),
    )
    second_inverse_equation = add(
        multiply(shifted, second),
        scale(2, multiply(update, first)),
    )

    update_size = Fraction(2, 5)
    u, v = off_diagonal_factorization(3, 0, 1)
    direct = inverse(add(shifted, scale(update_size, update)))
    woodbury = woodbury_resolvent_update(
        base_resolvent,
        update_size,
        u,
        v,
    )

    normalized_trace_derivative = trace(first) / 3
    derivative_trace_formula = (
        -trace(multiply(multiply(base_resolvent, update), base_resolvent))
        / 3
    )

    return {
        "fixture": "rational_symmetric_3x3_offdiagonal_update",
        "spectral_parameter": str(spectral_parameter),
        "update_size": str(update_size),
        "first_derivative_inverse_equation_zero": is_zero(
            first_inverse_equation
        ),
        "second_derivative_inverse_equation_zero": is_zero(
            second_inverse_equation
        ),
        "woodbury_matches_direct_inverse": matrix_equal(direct, woodbury),
        "normalized_trace_derivative_matches": (
            normalized_trace_derivative == derivative_trace_formula
        ),
        "normalized_trace_derivative": str(normalized_trace_derivative),
        "arithmetic": "exact_rational",
    }


def exact_loop_contraction_fixture() -> dict[str, object]:
    """Check the derivative contractions used in equations (2.44)-(2.49)."""

    operator = matrix(
        (
            (2, 1, 0),
            (1, 3, 1),
            (0, 1, 5),
        )
    )
    size = len(operator)
    z = Fraction(-1)
    za = Fraction(-2)
    g = resolvent(operator, z)
    ga = resolvent(operator, za)
    g_squared = multiply(g, g)
    ga_squared = multiply(ga, ga)

    ordered_derivative_sum = Fraction(0)
    trace_derivative_checks: list[bool] = []
    for i in range(size):
        for j in range(size):
            delta = symmetric_entry_update(size, i, j)
            derivative = first_resolvent_derivative(g, delta)
            diagonal_weight = 1 + int(i == j)
            ordered_derivative_sum += (
                diagonal_weight * derivative[i][j]
            )
            trace_derivative_checks.append(
                diagonal_weight * trace(derivative) / size
                == -Fraction(2, size) * g_squared[i][j]
            )
    ordered_derivative_sum /= size * size

    normalized_trace = trace(g) / size
    contracted_formula = (
        -(normalized_trace * normalized_trace)
        - trace(g_squared) / (size * size)
    )

    mz = trace(g) / size
    ma = trace(ga) / size
    ma_derivative = trace(ga_squared) / size
    divided_difference_derivative = (
        -ma_derivative * (z - za) + (mz - ma)
    ) / ((z - za) * (z - za))
    divided_difference_trace_formula = (
        trace(multiply(g, ga_squared)) / size
    )

    return {
        "fixture": "rational_3x3_loop_contraction",
        "ordered_derivative_sum": str(ordered_derivative_sum),
        "contracted_formula": str(contracted_formula),
        "ordered_sum_matches_m2_plus_trace_g2": (
            ordered_derivative_sum == contracted_formula
        ),
        "all_normalized_trace_entry_derivatives_match": all(
            trace_derivative_checks
        ),
        "divided_difference_derivative": str(
            divided_difference_derivative
        ),
        "divided_difference_trace_formula": str(
            divided_difference_trace_formula
        ),
        "divided_difference_identity_matches": (
            divided_difference_derivative
            == divided_difference_trace_formula
        ),
        "arithmetic": "exact_rational",
    }


def transfer_requirement_rows() -> list[dict[str, str]]:
    requirements = (
        (
            "resolvent_representation",
            "available",
            "ordinary Hermitian resolvent",
            "hermitization required; eigenvalue paths alone are insufficient",
        ),
        (
            "integration_by_parts_or_cumulant_expansion",
            "available",
            "entrywise cumulant expansion",
            "possible at matrix-entry level but not yet closed on braid observables",
        ),
        (
            "single_entry_resolvent_stability",
            "available",
            "finite-rank resolvent identity and Woodbury",
            "requires hermitized nonnormal stability estimates",
        ),
        (
            "local_law",
            "available",
            "bulk or edge local law",
            "a local nonnormal law is needed at the scale of the braid observable",
        ),
        (
            "ward_identity",
            "available",
            "Hermitian Ward identity",
            "no direct replacement supplied for the proposed braid statistic",
        ),
        (
            "moment_hierarchy_closure",
            "available",
            "loop hierarchy closes on local point-process observables",
            "missing after adding winding, labels, and eigenvector-overlap data",
        ),
        (
            "microscopic_rescaling",
            "available",
            "bulk Sine_beta and edge Airy_beta scaling",
            "complex-plane scaling and time scaling must be derived",
        ),
        (
            "hierarchy_uniqueness",
            "paper_result",
            "uniqueness characterizes Sine_beta and Airy_beta",
            "no corresponding uniqueness theorem for a nonnormal braid law",
        ),
        (
            "que_for_variance_profiles",
            "conditional",
            "needed when the variance profile obstructs cancellation",
            "eigenvector overlaps are expected to be state variables, not removable errors",
        ),
    )
    rows: list[dict[str, str]] = []
    for requirement, hermitian_status, hermitian_evidence, ginibre_gap in requirements:
        rows.append(
            {
                "requirement": requirement,
                "hermitian_beta_ensemble_status": hermitian_status,
                "hermitian_evidence": hermitian_evidence,
                "nonnormal_ginibre_braid_status": "missing_or_requires_reformulation",
                "nonnormal_gap": ginibre_gap,
            }
        )
    return rows


def beta_two_branch_exponents(
    sign_pattern: Sequence[int],
    first_block_size: int,
) -> list[dict[str, int | str]]:
    """Return collision exponents in the explicit beta=2 branch formula."""

    if not 0 < first_block_size < len(sign_pattern):
        raise ValueError("both variable blocks must be nonempty")
    if any(sign not in (-1, 1) for sign in sign_pattern):
        raise ValueError("sign pattern entries must be -1 or 1")

    rows: list[dict[str, int | str]] = []
    for left in range(len(sign_pattern)):
        for right in range(left + 1, len(sign_pattern)):
            same_block = (
                (left < first_block_size and right < first_block_size)
                or (
                    left >= first_block_size
                    and right >= first_block_size
                )
            )
            product = sign_pattern[left] * sign_pattern[right]
            reduced_exponent = (product - 1) // 2
            if same_block:
                lifted_exponent = reduced_exponent
                factor_type = "within_block"
            else:
                lifted_exponent = (1 + product) // 2
                factor_type = "mixed_after_vandermonde_lift"
            rows.append(
                {
                    "left_index": left,
                    "right_index": right,
                    "factor_type": factor_type,
                    "reduced_exponent": reduced_exponent,
                    "lifted_exponent": lifted_exponent,
                }
            )
    return rows


def beta_two_scalar_monodromy_gate(
    first_block_size: int = 2,
    second_block_size: int = 2,
) -> dict[str, object]:
    """Check integrality of every explicit beta=2 collision exponent."""

    if first_block_size <= 0 or second_block_size <= 0:
        raise ValueError("both block sizes must be positive")
    strand_count = first_block_size + second_block_size
    exponent_rows: list[dict[str, int | str]] = []
    for pattern in itertools.product((-1, 1), repeat=strand_count):
        for row in beta_two_branch_exponents(pattern, first_block_size):
            exponent_rows.append(
                {
                    "sign_pattern": " ".join(map(str, pattern)),
                    **row,
                }
            )

    reduced_values = sorted(
        {int(row["reduced_exponent"]) for row in exponent_rows}
    )
    lifted_values = sorted(
        {int(row["lifted_exponent"]) for row in exponent_rows}
    )
    all_integral = all(
        isinstance(row["reduced_exponent"], int)
        and isinstance(row["lifted_exponent"], int)
        for row in exponent_rows
    )
    return {
        "fixture": (
            f"beta_2_explicit_branches_{first_block_size}_"
            f"{second_block_size}"
        ),
        "sign_pattern_count": 2**strand_count,
        "collision_factor_count": len(exponent_rows),
        "reduced_exponent_values": " ".join(map(str, reduced_values)),
        "lifted_exponent_values": " ".join(map(str, lifted_values)),
        "all_collision_exponents_integral": all_integral,
        "scalar_collision_monodromy": (
            "trivial" if all_integral else "potentially_nontrivial"
        ),
        "scope": "explicit_scalar_beta_2_solution_basis_only",
    }


def branch_factor_requirement_rows() -> list[dict[str, str]]:
    return [
        {
            "paper_component": "sectorial_shifted_rays",
            "paper_status": "proved",
            "role": (
                "avoid collisions, the real axis, and the principal-branch cut "
                "while separation grows linearly"
            ),
            "braid_transfer": (
                "analytic continuation control, not a stochastic braid path"
            ),
        },
        {
            "paper_component": "square_free_derivative_reduction",
            "paper_status": "proved",
            "role": (
                "reduce the PDE hierarchy to a finite radial block system"
            ),
            "braid_transfer": (
                "a possible closure template; no winding observable included"
            ),
        },
        {
            "paper_component": "spectral_gap_and_volterra_contraction",
            "paper_status": "proved",
            "role": (
                "construct one normalized holomorphic solution per sign sector"
            ),
            "braid_transfer": (
                "uniqueness at infinity; no path-law uniqueness follows"
            ),
        },
        {
            "paper_component": "beta_2_mixed_vandermonde_gauge",
            "paper_status": "proved",
            "role": (
                "reduce the deformed system to a scalar A-type CMS system"
            ),
            "braid_transfer": (
                "explicit scalar collision exponents are integral"
            ),
        },
        {
            "paper_component": "beta_2_bulk_and_edge_bases",
            "paper_status": "proved",
            "role": (
                "plane-wave rational factors in bulk and Airy determinant "
                "factors at the edge"
            ),
            "braid_transfer": (
                "displayed scalar branches are single-valued; no nontrivial "
                "scalar collision phase"
            ),
        },
    ]


def ensemble_loop_route_rows() -> list[dict[str, str]]:
    """Inventory ensemble-specific routes to an approximate loop equation."""

    return [
        {
            "ensemble_or_conditioning": "independent_wigner_entries",
            "integration_by_parts_route": "entrywise_cumulant_expansion",
            "additional_input": "local_law_and_ward_estimates",
            "paper_status": "demonstrated",
            "project_status": "background_only",
        },
        {
            "ensemble_or_conditioning": "general_variance_profile",
            "integration_by_parts_route": "weighted_entrywise_cumulants",
            "additional_input": "quantum_unique_ergodicity_cancellation",
            "paper_status": "conditional_route_explained",
            "project_status": "background_only",
        },
        {
            "ensemble_or_conditioning": "random_regular_graph_growing_degree",
            "integration_by_parts_route": "discrete_switching_identity",
            "additional_input": (
                "linearized_switching_derivative_local_law_and_ward"
            ),
            "paper_status": "demonstrated",
            "project_status": "not_the_current_ensemble",
        },
        {
            "ensemble_or_conditioning": "random_regular_graph_fixed_degree_edge",
            "integration_by_parts_route": (
                "direct_approximate_edge_loop_equation"
            ),
            "additional_input": "typical_tree_excess_event_and_edge_local_law",
            "paper_status": "direct_characterization_route",
            "project_status": "not_the_current_ensemble",
        },
        {
            "ensemble_or_conditioning": "spectral_pocket_conditioned_goe_gue",
            "integration_by_parts_route": "not_supplied",
            "additional_input": (
                "conditional_integration_by_parts_or_selection_boundary_terms"
            ),
            "paper_status": "outside_scope",
            "project_status": "blocked_after_adaptive_selection",
        },
        {
            "ensemble_or_conditioning": "time_dependent_nonnormal_ginibre_braid",
            "integration_by_parts_route": "not_supplied",
            "additional_input": (
                "hermitization_overlap_state_and_time_dependent_closure"
            ),
            "paper_status": "outside_scope",
            "project_status": "blocked",
        },
    ]
