"""Finite projective-character shadows for probability laws on B3."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from typing import Mapping, Sequence

from src.braid_padic_sofic import require_prime
from src.dehn_twist_geometric_learning import faithful_b3_signature


Word = tuple[int, ...]
Matrix2 = tuple[tuple[int, int], tuple[int, int]]
B3Signature = tuple[Matrix2, int]
ProjectivePoint = int | None


def projective_line(prime: int) -> tuple[ProjectivePoint, ...]:
    """Return ``P^1(F_p)`` with ``None`` representing infinity."""

    p = require_prime(prime)
    return tuple(range(p)) + (None,)


def projective_action(
    matrix: Sequence[Sequence[int]],
    point: ProjectivePoint,
    *,
    prime: int,
) -> ProjectivePoint:
    """Apply a determinant-one matrix to ``P^1(F_p)``."""

    p = require_prime(prime)
    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        raise ValueError("matrix must be 2x2")
    a, b = int(matrix[0][0]) % p, int(matrix[0][1]) % p
    c, d = int(matrix[1][0]) % p, int(matrix[1][1]) % p
    if (a * d - b * c) % p == 0:
        raise ValueError("matrix must be invertible modulo prime")
    if point is None:
        return None if c == 0 else (a * pow(c, -1, p)) % p
    x = int(point)
    if x < 0 or x >= p:
        raise ValueError("finite projective point must lie in F_p")
    numerator = (a * x + b) % p
    denominator = (c * x + d) % p
    if denominator == 0:
        return None
    return (numerator * pow(denominator, -1, p)) % p


def projective_fixed_count(word: Sequence[int], *, prime: int) -> int:
    """Count fixed points of the B3 Dehn matrix on ``P^1(F_p)``."""

    matrix, _ = faithful_b3_signature(tuple(word))
    return sum(
        projective_action(matrix, point, prime=prime) == point
        for point in projective_line(prime)
    )


def normalized_projective_character(
    word: Sequence[int],
    *,
    prime: int,
) -> Fraction:
    """Return the normalized permutation character exactly."""

    p = require_prime(prime)
    return Fraction(projective_fixed_count(word, prime=p), p + 1)


def _validated_law(
    law: Mapping[Word, Fraction | int],
) -> dict[Word, Fraction]:
    if not law:
        raise ValueError("probability law must be nonempty")
    normalized: dict[Word, Fraction] = {}
    for word, weight in law.items():
        value = weight if isinstance(weight, Fraction) else Fraction(weight)
        if value < 0:
            raise ValueError("probability weights must be nonnegative")
        normalized[tuple(word)] = value
    if sum(normalized.values(), Fraction(0)) != 1:
        raise ValueError("probability weights must sum to one")
    return normalized


def projective_character_expectation(
    law: Mapping[Word, Fraction | int],
    *,
    prime: int,
) -> Fraction:
    """Return the expected normalized projective character."""

    p = require_prime(prime)
    return sum(
        (
            weight * normalized_projective_character(word, prime=p)
            for word, weight in _validated_law(law).items()
        ),
        Fraction(0),
    )


def character_tv_lower_bound(
    left_law: Mapping[Word, Fraction | int],
    right_law: Mapping[Word, Fraction | int],
    *,
    prime: int,
) -> Fraction:
    """Return the ``[0,1]``-valued character lower bound on variation."""

    difference = abs(
        projective_character_expectation(left_law, prime=prime)
        - projective_character_expectation(right_law, prime=prime)
    )
    return difference


def aggregate_b3_law(
    law: Mapping[Word, Fraction | int],
) -> dict[B3Signature, Fraction]:
    """Aggregate a word law by the faithful exact B3 signature."""

    aggregated: defaultdict[B3Signature, Fraction] = defaultdict(Fraction)
    for word, weight in _validated_law(law).items():
        aggregated[faithful_b3_signature(word)] += weight
    return dict(aggregated)


def exact_b3_total_variation(
    left_law: Mapping[Word, Fraction | int],
    right_law: Mapping[Word, Fraction | int],
) -> Fraction:
    """Return exact total variation for finitely supported B3 laws."""

    left = aggregate_b3_law(left_law)
    right = aggregate_b3_law(right_law)
    support = set(left) | set(right)
    return sum(
        (abs(left.get(key, 0) - right.get(key, 0)) for key in support),
        Fraction(0),
    ) / 2
