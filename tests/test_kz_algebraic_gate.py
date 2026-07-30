from fractions import Fraction

import pytest

from src.kz_algebraic_gate import (
    commutator,
    discriminant,
    expected_swap_channel_ranks,
    infinitesimal_braid_failures,
    identity_matrix,
    is_zero_matrix,
    kz_connection_components,
    kz_curvature_commutators,
    rational_matrix_rank,
    residue,
    scale_one_residue,
    swap_channel_projectors,
    tensor_swap_residues,
)


@pytest.mark.parametrize(
    ("strand_count", "local_dimension"),
    ((3, 2), (4, 2), (3, 3)),
)
def test_tensor_swaps_satisfy_infinitesimal_braid_relations(
    strand_count: int,
    local_dimension: int,
) -> None:
    residues = tensor_swap_residues(strand_count, local_dimension)
    assert infinitesimal_braid_failures(residues, strand_count) == []


def test_kz_connection_is_flat_at_exact_rational_points() -> None:
    coordinates = (Fraction(0), Fraction(1), Fraction(3), Fraction(7))
    residues = tensor_swap_residues(4, 2)
    assert discriminant(coordinates) != 0
    curvature = kz_curvature_commutators(coordinates, residues)
    assert curvature
    assert all(is_zero_matrix(component) for component in curvature.values())


def test_connection_rejects_collision_divisor() -> None:
    residues = tensor_swap_residues(3, 2)
    with pytest.raises(ValueError, match="collision divisor"):
        kz_connection_components(
            (Fraction(0), Fraction(1), Fraction(1)),
            residues,
        )


def test_misnormalized_residue_breaks_relations_and_flatness() -> None:
    residues = tensor_swap_residues(3, 2)
    mutated = scale_one_residue(residues, (0, 2), 2)
    assert infinitesimal_braid_failures(mutated, 3)
    curvature = kz_curvature_commutators(
        (Fraction(0), Fraction(1), Fraction(3)),
        mutated,
    )
    assert any(not is_zero_matrix(component) for component in curvature.values())


def test_degree_two_packet_order_is_noncommutative() -> None:
    residues = tensor_swap_residues(3, 2)
    bracket = commutator(
        residue(residues, 0, 1),
        residue(residues, 1, 2),
    )
    assert rational_matrix_rank(bracket) == 4
    assert sum(value * value for row in bracket for value in row) == 12


@pytest.mark.parametrize(
    ("strand_count", "local_dimension"),
    ((3, 2), (4, 2), (3, 3)),
)
def test_collision_residue_channel_projectors(
    strand_count: int,
    local_dimension: int,
) -> None:
    residues = tensor_swap_residues(strand_count, local_dimension)
    swap = residue(residues, 0, 1)
    symmetric, antisymmetric = swap_channel_projectors(swap)
    expected = expected_swap_channel_ranks(strand_count, local_dimension)
    assert (
        rational_matrix_rank(symmetric),
        rational_matrix_rank(antisymmetric),
    ) == expected

    size = local_dimension**strand_count
    identity = identity_matrix(size)
    assert tuple(
        tuple(symmetric[i][j] + antisymmetric[i][j] for j in range(size))
        for i in range(size)
    ) == identity
    product = tuple(
        tuple(
            sum(symmetric[i][k] * antisymmetric[k][j] for k in range(size))
            for j in range(size)
        )
        for i in range(size)
    )
    assert is_zero_matrix(product)
