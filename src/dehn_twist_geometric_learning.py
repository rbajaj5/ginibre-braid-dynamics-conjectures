"""Exact Dehn-twist features for geometric-learning and holonomy fixtures.

The standard B3 homology action uses

    A = [[1,1],[0,1]], B = [[1,0],[-1,1]].

This module keeps the learning interface exact.  It supplies the commutant
form of linear equivariant layers, an injective anchored-trace encoding of a
2x2 matrix, and the exponent coordinate needed to repair the known kernel of
the B3-to-SL(2,Z) shadow.
"""

from __future__ import annotations

from numbers import Number
from typing import Iterable, Sequence

from src.dehn_twist_actors import (
    python_braid_word_matrix,
    python_matrix_multiply,
)


Matrix2 = tuple[tuple[int, int], tuple[int, int]]
TraceFeatures = tuple[int, int, int, int]

IDENTITY: Matrix2 = ((1, 0), (0, 1))
A_MATRIX: Matrix2 = ((1, 1), (0, 1))
B_MATRIX: Matrix2 = ((1, 0), (-1, 1))
AB_MATRIX: Matrix2 = python_matrix_multiply(A_MATRIX, B_MATRIX)


def matrix_trace(matrix: Sequence[Sequence[int]]) -> int:
    """Return the trace of a 2x2 integer matrix."""

    if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
        raise ValueError("matrix must be 2x2")
    return int(matrix[0][0]) + int(matrix[1][1])


def anchored_trace_features(matrix: Sequence[Sequence[int]]) -> TraceFeatures:
    """Encode a matrix by traces against ``I,A,B,AB`` on the right.

    These are anchored coordinates, not conjugacy invariants.  Their purpose
    is lossless representation of this fixed matrix ledger.
    """

    value: Matrix2 = (
        (int(matrix[0][0]), int(matrix[0][1])),
        (int(matrix[1][0]), int(matrix[1][1])),
    )
    return tuple(
        matrix_trace(python_matrix_multiply(value, anchor))
        for anchor in (IDENTITY, A_MATRIX, B_MATRIX, AB_MATRIX)
    )  # type: ignore[return-value]


def recover_matrix_from_anchored_traces(
    features: Sequence[int],
) -> Matrix2:
    """Invert :func:`anchored_trace_features` exactly."""

    if len(features) != 4:
        raise ValueError("exactly four anchored traces are required")
    trace_i, trace_a, trace_b, trace_ab = map(int, features)
    c = trace_a - trace_i
    b = trace_i - trace_b
    d = trace_ab + b - c
    a = trace_i - d
    return ((a, b), (c, d))


def generator_exponent_sums(word: Iterable[int]) -> tuple[int, int]:
    """Return separate signed exponent sums for ``sigma_1`` and ``sigma_2``."""

    first = 0
    second = 0
    for letter in word:
        value = int(letter)
        if abs(value) == 1:
            first += 1 if value > 0 else -1
        elif abs(value) == 2:
            second += 1 if value > 0 else -1
        else:
            raise ValueError("B3 words may contain only -2, -1, 1, 2")
    return first, second


def total_exponent_sum(word: Iterable[int]) -> int:
    """Return the B3 abelianization coordinate."""

    first, second = generator_exponent_sums(word)
    return first + second


def additive_gain(
    word: Iterable[int],
    *,
    first_weight: Number = 1,
    second_weight: Number = 1,
) -> Number:
    """Evaluate an additive signed-letter ledger.

    Different generator weights define a word statistic, not a B3 invariant:
    the braid relation forces equal weights.  With equal weights this reduces
    to the B3 abelianization.
    """

    first, second = generator_exponent_sums(word)
    return first_weight * first + second_weight * second


def faithful_b3_signature(
    word: Iterable[int],
) -> tuple[Matrix2, int]:
    """Return the matrix shadow together with the exponent coordinate.

    Faithfulness uses the standard kernel theorem
    ``ker(rho)=<(sigma_1 sigma_2)^6>``.  The function computes the two
    coordinates; the theorem proving injectivity is documented separately.
    """

    values = tuple(int(letter) for letter in word)
    return python_braid_word_matrix(values), total_exponent_sum(values)


def faithful_b3_trace_signature(
    word: Iterable[int],
) -> tuple[int, int, int, int, int]:
    """Return four lossless matrix traces plus total exponent sum."""

    matrix, exponent = faithful_b3_signature(word)
    return (*anchored_trace_features(matrix), exponent)


def channel_mixing_intertwiner(
    weights: Sequence[Sequence[Number]],
) -> tuple[tuple[Number, ...], ...]:
    """Return ``K tensor I_2`` in channel-major coordinates."""

    if not weights or not weights[0]:
        raise ValueError("weights must be a nonempty rectangular matrix")
    input_channels = len(weights[0])
    if any(len(row) != input_channels for row in weights):
        raise ValueError("weights must be rectangular")
    output_channels = len(weights)
    rows = [
        [0 for _ in range(2 * input_channels)]
        for _ in range(2 * output_channels)
    ]
    for output_channel, weight_row in enumerate(weights):
        for input_channel, weight in enumerate(weight_row):
            rows[2 * output_channel][2 * input_channel] = weight
            rows[2 * output_channel + 1][2 * input_channel + 1] = weight
    return tuple(tuple(row) for row in rows)


def extract_channel_mixing_weights(
    layer: Sequence[Sequence[Number]],
    *,
    input_channels: int,
    output_channels: int,
) -> tuple[tuple[Number, ...], ...]:
    """Invert ``K tensor I_2`` or reject a non-equivariant block pattern."""

    if input_channels < 1 or output_channels < 1:
        raise ValueError("channel counts must be positive")
    if len(layer) != 2 * output_channels:
        raise ValueError("layer has the wrong row count")
    if any(len(row) != 2 * input_channels for row in layer):
        raise ValueError("layer has the wrong column count")
    weights: list[list[Number]] = []
    for output_channel in range(output_channels):
        weight_row: list[Number] = []
        for input_channel in range(input_channels):
            block = (
                (
                    layer[2 * output_channel][2 * input_channel],
                    layer[2 * output_channel][2 * input_channel + 1],
                ),
                (
                    layer[2 * output_channel + 1][2 * input_channel],
                    layer[2 * output_channel + 1][2 * input_channel + 1],
                ),
            )
            if block[0][1] != 0 or block[1][0] != 0:
                raise ValueError("off-diagonal block entries violate equivariance")
            if block[0][0] != block[1][1]:
                raise ValueError("block diagonal entries must agree")
            weight_row.append(block[0][0])
        weights.append(weight_row)
    return tuple(tuple(row) for row in weights)


def commutator_word() -> tuple[int, int, int, int]:
    """Return ``[sigma_1,sigma_2]`` in the repository convention."""

    return 1, 2, -1, -2
