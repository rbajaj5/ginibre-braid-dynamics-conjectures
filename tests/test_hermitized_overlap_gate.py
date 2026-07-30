from fractions import Fraction

from src.hermitized_overlap_gate import (
    closure_gate_summary,
    determinant,
    diagonal_overlap,
    exact_derivative_fixture,
    hermitization,
    same_spectrum_rows,
    triangular_nonnormal_matrix,
)
from src.loop_equation_transfer_gate import matrix, transpose


def test_determinant_is_exact() -> None:
    value = matrix(((2, 1, 0), (1, 3, 1), (0, 1, 4)))
    assert determinant(value) == 18


def test_hermitization_is_symmetric() -> None:
    hermitized = hermitization(
        triangular_nonnormal_matrix(Fraction(3, 2)),
        Fraction(1, 4),
    )
    assert hermitized == transpose(hermitized)


def test_biorthogonal_overlap_formula_changes_with_nonnormality() -> None:
    assert diagonal_overlap(0) == 1
    assert diagonal_overlap(1) == 2
    assert diagonal_overlap(2) == 5


def test_isospectral_family_has_distinct_hermitized_data() -> None:
    rows = same_spectrum_rows()
    assert {row["eigenvalues"] for row in rows} == {"1;2"}
    assert {row["det_X_minus_zI"] for row in rows} == {Fraction(2)}
    assert {row["det_hermitization"] for row in rows} == {Fraction(4)}
    assert {
        row["trace_H_squared"]
        for row in rows
    } == {Fraction(10), Fraction(12), Fraction(18)}
    assert {
        row["trace_hermitized_resolvent"]
        for row in rows
    } == {
        Fraction(-39, 20),
        Fraction(-72, 31),
        Fraction(-27, 2),
    }


def test_hermitized_resolvent_derivative_identities_are_exact() -> None:
    fixture = exact_derivative_fixture()
    assert fixture["arithmetic"] == "exact_rational"
    assert fixture["first_derivative_inverse_equation_zero"]
    assert fixture["second_derivative_inverse_equation_zero"]
    assert fixture["zero_regulator_block_inverse_matches"]


def test_closure_gate_records_only_the_finite_obstruction() -> None:
    summary = closure_gate_summary()
    assert summary["same_eigenvalues"]
    assert summary["same_zero_regulator_hermitization_determinant"]
    assert summary["different_diagonal_overlaps"]
    assert summary["different_hermitized_second_moments"]
    assert summary["different_regulated_resolvent_traces"]
    assert summary["eigenvalue_only_closure_status"] == "obstructed"
    assert not summary["asymptotic_claim"]
    assert not summary["new_literature_theorem_claimed"]
