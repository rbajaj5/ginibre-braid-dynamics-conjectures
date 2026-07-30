from fractions import Fraction

from src.loop_equation_transfer_gate import (
    add,
    beta_two_branch_exponents,
    beta_two_scalar_monodromy_gate,
    branch_factor_requirement_rows,
    exact_loop_contraction_fixture,
    exact_resolvent_fixture,
    ensemble_loop_route_rows,
    identity,
    inverse,
    matrix,
    multiply,
    off_diagonal_factorization,
    resolvent,
    scale,
    symmetric_entry_update,
    transfer_requirement_rows,
    woodbury_resolvent_update,
)


def test_fraction_matrix_inverse_is_exact() -> None:
    value = matrix(((2, 1), (1, 3)))
    assert multiply(value, inverse(value)) == identity(2)


def test_exact_resolvent_derivative_and_woodbury_fixture() -> None:
    fixture = exact_resolvent_fixture()
    assert fixture["arithmetic"] == "exact_rational"
    assert fixture["first_derivative_inverse_equation_zero"]
    assert fixture["second_derivative_inverse_equation_zero"]
    assert fixture["woodbury_matches_direct_inverse"]
    assert fixture["normalized_trace_derivative_matches"]


def test_exact_loop_contraction_fixture() -> None:
    fixture = exact_loop_contraction_fixture()
    assert fixture["arithmetic"] == "exact_rational"
    assert fixture["ordered_sum_matches_m2_plus_trace_g2"]
    assert fixture["all_normalized_trace_entry_derivatives_match"]
    assert fixture["divided_difference_identity_matches"]


def test_off_diagonal_factorization_matches_symmetric_update() -> None:
    u, v = off_diagonal_factorization(4, 1, 3)
    assert multiply(u, tuple(zip(*v, strict=True))) == symmetric_entry_update(
        4,
        1,
        3,
    )


def test_woodbury_matches_direct_resolvent_for_second_fixture() -> None:
    operator = matrix(((4, 1), (1, 2)))
    spectral_parameter = Fraction(-2)
    base = resolvent(operator, spectral_parameter)
    delta = symmetric_entry_update(2, 0, 1)
    u, v = off_diagonal_factorization(2, 0, 1)
    amount = Fraction(-1, 3)
    shifted = add(
        operator,
        scale(-spectral_parameter, identity(2)),
    )
    direct = inverse(add(shifted, scale(amount, delta)))
    assert woodbury_resolvent_update(base, amount, u, v) == direct


def test_transfer_matrix_keeps_nonnormal_claims_blocked() -> None:
    rows = transfer_requirement_rows()
    assert len(rows) >= 8
    assert all(
        row["nonnormal_ginibre_braid_status"]
        == "missing_or_requires_reformulation"
        for row in rows
    )
    assert any(
        row["requirement"] == "hierarchy_uniqueness"
        and row["hermitian_beta_ensemble_status"] == "paper_result"
        for row in rows
    )


def test_beta_two_branch_exponents_are_integral_and_single_valued() -> None:
    rows = beta_two_branch_exponents((1, -1, 1, -1), 2)
    assert {row["reduced_exponent"] for row in rows} == {-1, 0}
    assert {row["lifted_exponent"] for row in rows} == {-1, 0, 1}

    gate = beta_two_scalar_monodromy_gate(2, 2)
    assert gate["sign_pattern_count"] == 16
    assert gate["collision_factor_count"] == 96
    assert gate["all_collision_exponents_integral"]
    assert gate["scalar_collision_monodromy"] == "trivial"


def test_branch_factor_inventory_distinguishes_analytic_and_braid_roles() -> None:
    rows = branch_factor_requirement_rows()
    assert len(rows) == 5
    assert all(row["paper_status"] == "proved" for row in rows)
    assert any(
        row["paper_component"] == "spectral_gap_and_volterra_contraction"
        for row in rows
    )


def test_ensemble_routes_do_not_ignore_pocket_conditioning() -> None:
    rows = ensemble_loop_route_rows()
    statuses = {
        row["ensemble_or_conditioning"]: row["project_status"]
        for row in rows
    }
    assert statuses["independent_wigner_entries"] == "background_only"
    assert (
        statuses["spectral_pocket_conditioned_goe_gue"]
        == "blocked_after_adaptive_selection"
    )
    assert statuses["time_dependent_nonnormal_ginibre_braid"] == "blocked"
