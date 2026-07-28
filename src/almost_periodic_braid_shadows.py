"""Finite-field calibration tools for pair-winding almost-periodicity.

Wigderson's finite-field theorem applies to additive convolutions on
``F_p^n``.  For ``m`` pure B3 blocks, pair winding gives an additive shadow
in ``F_p^(3m)``.  This module implements exact finite calibrations of that
shadow; it does not extend the theorem to the nonabelian braid group.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Callable, Iterable, Sequence

from src.braid_stats import pure_pair_winding_vector


Vector = tuple[int, ...]
Density = dict[Vector, Fraction]


def require_prime(prime: int) -> int:
    """Validate the small prime field parameter."""

    value = int(prime)
    if value < 2:
        raise ValueError("prime must be at least two")
    for divisor in range(2, int(value**0.5) + 1):
        if value % divisor == 0:
            raise ValueError("modulus must be prime")
    return value


def all_vectors(prime: int, dimension: int) -> tuple[Vector, ...]:
    """Enumerate ``F_p^dimension`` in lexicographic order."""

    prime = require_prime(prime)
    if dimension < 1:
        raise ValueError("dimension must be positive")
    return tuple(product(range(prime), repeat=int(dimension)))


def add_vectors(left: Vector, right: Vector, prime: int) -> Vector:
    """Add two finite-field vectors."""

    prime = require_prime(prime)
    if len(left) != len(right):
        raise ValueError("vectors must have equal dimension")
    return tuple((a + b) % prime for a, b in zip(left, right))


def subtract_vectors(left: Vector, right: Vector, prime: int) -> Vector:
    """Subtract two finite-field vectors."""

    prime = require_prime(prime)
    if len(left) != len(right):
        raise ValueError("vectors must have equal dimension")
    return tuple((a - b) % prime for a, b in zip(left, right))


def span(basis: Sequence[Vector], prime: int) -> tuple[Vector, ...]:
    """Enumerate the span of a linearly independent calibration basis."""

    prime = require_prime(prime)
    if not basis:
        raise ValueError("basis must be nonempty")
    dimension = len(basis[0])
    if any(len(vector) != dimension for vector in basis):
        raise ValueError("basis vectors must have equal dimension")
    values = {
        tuple(
            sum(coefficient * basis[index][coordinate]
                for index, coefficient in enumerate(coefficients))
            % prime
            for coordinate in range(dimension)
        )
        for coefficients in product(range(prime), repeat=len(basis))
    }
    expected = prime ** len(basis)
    if len(values) != expected:
        raise ValueError("basis vectors must be linearly independent")
    return tuple(sorted(values))


def block_pair_winding_shadow(
    words: Sequence[Iterable[int]],
    prime: int,
) -> Vector:
    """Concatenate pure-B3 pair-winding vectors and reduce modulo ``p``."""

    prime = require_prime(prime)
    coordinates: list[int] = []
    for word in words:
        coordinates.extend(
            value % prime for value in pure_pair_winding_vector(tuple(word))
        )
    if not coordinates:
        raise ValueError("at least one pure braid block is required")
    return tuple(coordinates)


def indicator_set(
    group: Sequence[Vector],
    predicate: Callable[[Vector], bool],
) -> tuple[Vector, ...]:
    """Return a deterministic subset of a finite vector group."""

    values = tuple(vector for vector in group if predicate(vector))
    if not values:
        raise ValueError("predicate selected the empty set")
    return values


def normalized_set_convolution(
    first: Sequence[Vector],
    second: Sequence[Vector],
    *,
    group: Sequence[Vector],
    prime: int,
) -> Density:
    """Return ``mu_first * mu_second`` with normalized-counting conventions."""

    prime = require_prime(prime)
    group_size = len(group)
    if not first or not second:
        raise ValueError("sets must be nonempty")
    scale = Fraction(group_size, len(first) * len(second))
    result = {vector: Fraction(0) for vector in group}
    for left in first:
        for right in second:
            result[add_vectors(left, right, prime)] += scale
    return result


def average_over_subspace(
    function: Density,
    subspace: Sequence[Vector],
    *,
    group: Sequence[Vector],
    prime: int,
) -> Density:
    """Return ``mu_V * function`` exactly."""

    prime = require_prime(prime)
    if not subspace:
        raise ValueError("subspace must be nonempty")
    scale = Fraction(1, len(subspace))
    return {
        point: scale
        * sum(
            function[subtract_vectors(point, shift, prime)]
            for shift in subspace
        )
        for point in group
    }


def correlation_with_indicator(
    function: Density,
    subset: Sequence[Vector],
    *,
    group_size: int,
) -> Fraction:
    """Return the normalized inner product with a set indicator."""

    return Fraction(1, group_size) * sum(function[point] for point in subset)

