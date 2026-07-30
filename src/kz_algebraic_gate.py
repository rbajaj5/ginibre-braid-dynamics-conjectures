"""Exact finite-matrix checks for the KZ infinitesimal-braid connection."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from typing import TypeAlias


Scalar: TypeAlias = int | Fraction
Matrix: TypeAlias = tuple[tuple[Scalar, ...], ...]


def zero_matrix(size: int) -> Matrix:
    return tuple(tuple(0 for _ in range(size)) for _ in range(size))


def identity_matrix(size: int) -> Matrix:
    return tuple(
        tuple(1 if row == column else 0 for column in range(size))
        for row in range(size)
    )


def matrix_add(first: Matrix, second: Matrix) -> Matrix:
    return tuple(
        tuple(left + right for left, right in zip(row_a, row_b, strict=True))
        for row_a, row_b in zip(first, second, strict=True)
    )


def matrix_subtract(first: Matrix, second: Matrix) -> Matrix:
    return tuple(
        tuple(left - right for left, right in zip(row_a, row_b, strict=True))
        for row_a, row_b in zip(first, second, strict=True)
    )


def matrix_scale(scalar: Scalar, matrix: Matrix) -> Matrix:
    return tuple(tuple(scalar * value for value in row) for row in matrix)


def matrix_multiply(first: Matrix, second: Matrix) -> Matrix:
    size = len(first)
    return tuple(
        tuple(
            sum(first[row][index] * second[index][column] for index in range(size))
            for column in range(size)
        )
        for row in range(size)
    )


def commutator(first: Matrix, second: Matrix) -> Matrix:
    return matrix_subtract(
        matrix_multiply(first, second),
        matrix_multiply(second, first),
    )


def is_zero_matrix(matrix: Matrix) -> bool:
    return all(value == 0 for row in matrix for value in row)


def matrix_trace(matrix: Matrix) -> Scalar:
    return sum(matrix[index][index] for index in range(len(matrix)))


def rational_matrix_rank(matrix: Matrix) -> int:
    reduced = [[Fraction(value) for value in row] for row in matrix]
    row_count = len(reduced)
    column_count = len(reduced[0]) if reduced else 0
    rank = 0
    for column in range(column_count):
        pivot = next(
            (
                candidate
                for candidate in range(rank, row_count)
                if reduced[candidate][column]
            ),
            None,
        )
        if pivot is None:
            continue
        reduced[rank], reduced[pivot] = reduced[pivot], reduced[rank]
        pivot_value = reduced[rank][column]
        reduced[rank] = [value / pivot_value for value in reduced[rank]]
        for row in range(row_count):
            if row == rank:
                continue
            factor = reduced[row][column]
            if factor:
                reduced[row] = [
                    value - factor * pivot_entry
                    for value, pivot_entry in zip(
                        reduced[row], reduced[rank], strict=True
                    )
                ]
        rank += 1
        if rank == row_count:
            break
    return rank


def tensor_swap_operator(
    strand_count: int,
    local_dimension: int,
    first: int,
    second: int,
) -> Matrix:
    """Return the exact factor-swap operator on ``V^tensor strand_count``."""

    if strand_count < 2 or local_dimension < 1:
        raise ValueError("invalid tensor dimensions")
    if not (0 <= first < second < strand_count):
        raise ValueError("factor indices must satisfy 0 <= first < second < n")
    basis = tuple(product(range(local_dimension), repeat=strand_count))
    index = {word: position for position, word in enumerate(basis)}
    size = len(basis)
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    for column, word in enumerate(basis):
        swapped = list(word)
        swapped[first], swapped[second] = swapped[second], swapped[first]
        matrix[index[tuple(swapped)]][column] = 1
    return tuple(tuple(row) for row in matrix)


def tensor_swap_residues(
    strand_count: int,
    local_dimension: int,
) -> dict[tuple[int, int], Matrix]:
    return {
        pair: tensor_swap_operator(
            strand_count,
            local_dimension,
            *pair,
        )
        for pair in combinations(range(strand_count), 2)
    }


def residue(
    residues: dict[tuple[int, int], Matrix],
    first: int,
    second: int,
) -> Matrix:
    return residues[tuple(sorted((first, second)))]


def infinitesimal_braid_failures(
    residues: dict[tuple[int, int], Matrix],
    strand_count: int,
) -> list[dict[str, object]]:
    failures: list[dict[str, object]] = []
    for first, second, third, fourth in combinations(range(strand_count), 4):
        pairings = (
            ((first, second), (third, fourth)),
            ((first, third), (second, fourth)),
            ((first, fourth), (second, third)),
        )
        for left, right in pairings:
            bracket = commutator(
                residue(residues, *left),
                residue(residues, *right),
            )
            if not is_zero_matrix(bracket):
                failures.append(
                    {
                        "relation": "disjoint_commutator",
                        "indices": (*left, *right),
                        "rank": rational_matrix_rank(bracket),
                    }
                )
    for first, second, third in combinations(range(strand_count), 3):
        triples = (
            (first, second, third),
            (first, third, second),
            (second, third, first),
        )
        for left, middle, right in triples:
            bracket = commutator(
                residue(residues, left, middle),
                matrix_add(
                    residue(residues, left, right),
                    residue(residues, middle, right),
                ),
            )
            if not is_zero_matrix(bracket):
                failures.append(
                    {
                        "relation": "three_index_commutator",
                        "indices": (left, middle, right),
                        "rank": rational_matrix_rank(bracket),
                    }
                )
    return failures


def discriminant(coordinates: tuple[Fraction, ...]) -> Fraction:
    value = Fraction(1)
    for first, second in combinations(range(len(coordinates)), 2):
        value *= coordinates[first] - coordinates[second]
    return value


def kz_connection_components(
    coordinates: tuple[Fraction, ...],
    residues: dict[tuple[int, int], Matrix],
    *,
    coupling: Fraction = Fraction(1),
) -> tuple[Matrix, ...]:
    """Return exact coordinate components of ``sum t_ij dlog(z_i-z_j)``."""

    if discriminant(coordinates) == 0:
        raise ValueError("KZ connection is singular on the collision divisor")
    size = len(next(iter(residues.values())))
    components: list[Matrix] = []
    for first, coordinate in enumerate(coordinates):
        component = zero_matrix(size)
        for second, other in enumerate(coordinates):
            if first == second:
                continue
            component = matrix_add(
                component,
                matrix_scale(
                    coupling / (coordinate - other),
                    residue(residues, first, second),
                ),
            )
        components.append(component)
    return tuple(components)


def kz_curvature_commutators(
    coordinates: tuple[Fraction, ...],
    residues: dict[tuple[int, int], Matrix],
    *,
    coupling: Fraction = Fraction(1),
) -> dict[tuple[int, int], Matrix]:
    """Return curvature components; the logarithmic one-forms are closed."""

    components = kz_connection_components(
        coordinates,
        residues,
        coupling=coupling,
    )
    return {
        pair: commutator(components[pair[0]], components[pair[1]])
        for pair in combinations(range(len(coordinates)), 2)
    }


def scale_one_residue(
    residues: dict[tuple[int, int], Matrix],
    pair: tuple[int, int],
    factor: Scalar,
) -> dict[tuple[int, int], Matrix]:
    mutated = dict(residues)
    mutated[tuple(sorted(pair))] = matrix_scale(
        factor,
        mutated[tuple(sorted(pair))],
    )
    return mutated


def swap_channel_projectors(swap: Matrix) -> tuple[Matrix, Matrix]:
    """Return exact symmetric and antisymmetric projectors for an involution."""

    size = len(swap)
    identity = identity_matrix(size)
    if matrix_multiply(swap, swap) != identity:
        raise ValueError("channel decomposition requires an involution")
    return (
        matrix_scale(Fraction(1, 2), matrix_add(identity, swap)),
        matrix_scale(Fraction(1, 2), matrix_subtract(identity, swap)),
    )


def expected_swap_channel_ranks(
    strand_count: int,
    local_dimension: int,
) -> tuple[int, int]:
    """Return symmetric/antisymmetric ranks on ``V^tensor strand_count``."""

    if strand_count < 2 or local_dimension < 1:
        raise ValueError("invalid tensor dimensions")
    common = local_dimension ** (strand_count - 1)
    return (
        common * (local_dimension + 1) // 2,
        common * (local_dimension - 1) // 2,
    )
