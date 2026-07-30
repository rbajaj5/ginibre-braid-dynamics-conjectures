"""Exact congruence ultrametrics from the faithful B3 signature.

The faithful signature used here is

    Phi(w) = (rho(w), exp(w)) in SL(2,Z) x Z,

where ``rho`` is the standard Dehn-twist representation and ``exp`` is the
Artin exponent sum.  Reducing both coordinates modulo powers of a prime gives
a nested separating family of finite-index normal subgroups.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Iterable, Sequence

from src.dehn_twist_actors import python_matrix_multiply
from src.dehn_twist_geometric_learning import faithful_b3_signature


Matrix2 = tuple[tuple[int, int], tuple[int, int]]
FiniteSignature = tuple[Matrix2, int]

IDENTITY: Matrix2 = ((1, 0), (0, 1))


def require_prime(value: int) -> int:
    """Return ``value`` after deterministic trial-division validation."""

    prime = int(value)
    if prime < 2:
        raise ValueError("prime must be at least two")
    divisor = 2
    while divisor * divisor <= prime:
        if prime % divisor == 0:
            raise ValueError("modulus base must be prime")
        divisor += 1 if divisor == 2 else 2
    return prime


def inverse_sl2(matrix: Sequence[Sequence[int]]) -> Matrix2:
    """Invert a determinant-one 2x2 integer matrix."""

    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        raise ValueError("matrix must be 2x2")
    a, b = int(matrix[0][0]), int(matrix[0][1])
    c, d = int(matrix[1][0]), int(matrix[1][1])
    if a * d - b * c != 1:
        raise ValueError("matrix must have determinant one")
    return ((d, -b), (-c, a))


def finite_signature_mod(
    word: Iterable[int],
    *,
    prime: int,
    level: int,
) -> FiniteSignature:
    """Reduce the faithful B3 signature modulo ``prime**level``."""

    p = require_prime(prime)
    if level < 1:
        raise ValueError("level must be positive")
    modulus = p**int(level)
    matrix, exponent = faithful_b3_signature(tuple(word))
    reduced_matrix: Matrix2 = (
        (matrix[0][0] % modulus, matrix[0][1] % modulus),
        (matrix[1][0] % modulus, matrix[1][1] % modulus),
    )
    return reduced_matrix, exponent % modulus


def relative_signature(
    left_word: Iterable[int],
    right_word: Iterable[int],
) -> tuple[Matrix2, int]:
    """Return ``Phi(left)^-1 Phi(right)`` in exact integer coordinates."""

    left_matrix, left_exponent = faithful_b3_signature(tuple(left_word))
    right_matrix, right_exponent = faithful_b3_signature(tuple(right_word))
    relative_matrix = python_matrix_multiply(
        inverse_sl2(left_matrix),
        right_matrix,
    )
    return relative_matrix, right_exponent - left_exponent


def p_adic_valuation(value: int, prime: int) -> int | None:
    """Return ``v_p(value)``; use ``None`` for the valuation of zero."""

    p = require_prime(prime)
    remaining = abs(int(value))
    if remaining == 0:
        return None
    valuation = 0
    while remaining % p == 0:
        remaining //= p
        valuation += 1
    return valuation


def congruence_depth(
    left_word: Iterable[int],
    right_word: Iterable[int],
    *,
    prime: int,
) -> int | None:
    """Return the largest congruence level at which two B3 words agree.

    ``None`` means the faithful integer signatures agree and hence the two
    words represent the same B3 element.
    """

    p = require_prime(prime)
    matrix, exponent = relative_signature(left_word, right_word)
    differences = (
        matrix[0][0] - 1,
        matrix[0][1],
        matrix[1][0],
        matrix[1][1] - 1,
        exponent,
    )
    valuations = [
        valuation
        for value in differences
        if (valuation := p_adic_valuation(value, p)) is not None
    ]
    return min(valuations) if valuations else None


def ultrametric_distance(
    left_word: Iterable[int],
    right_word: Iterable[int],
    *,
    prime: int,
) -> Fraction:
    """Return the exact congruence ultrametric distance on B3."""

    depth = congruence_depth(left_word, right_word, prime=prime)
    if depth is None:
        return Fraction(0, 1)
    return Fraction(1, require_prime(prime) ** depth)


def same_congruence_class(
    left_word: Iterable[int],
    right_word: Iterable[int],
    *,
    prime: int,
    level: int,
) -> bool:
    """Test equality in the level-``level`` finite signature quotient."""

    return finite_signature_mod(
        left_word,
        prime=prime,
        level=level,
    ) == finite_signature_mod(
        right_word,
        prime=prime,
        level=level,
    )


def ambient_codomain_size(prime: int, level: int) -> int:
    """Return ``|SL(2,Z/p^r Z) x Z/p^r Z|``.

    This is an upper bound for the image quotient ``B3/K_r``; compatibility
    between the two signature coordinates can make the image smaller.
    """

    p = require_prime(prime)
    if level < 1:
        raise ValueError("level must be positive")
    r = int(level)
    return p ** (4 * r - 2) * (p * p - 1)
