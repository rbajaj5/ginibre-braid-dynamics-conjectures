"""Exact signed-word operations used by the finite proof checks."""

from __future__ import annotations

import cmath
import math
from collections import deque
from collections.abc import Iterable, Iterator, Sequence
from itertools import product

ALPHABET = (-2, -1, 1, 2)
PAIR_CHANNELS = ((0, 1), (0, 2), (1, 2))
Matrix2 = tuple[tuple[int, int], tuple[int, int]]
IDENTITY_MATRIX_2: Matrix2 = ((1, 0), (0, 1))

# Reduced Burau representation of B3 specialized at t = -1.
BURAU_MINUS_ONE: dict[int, Matrix2] = {
    1: ((1, 1), (0, 1)),
    -1: ((1, -1), (0, 1)),
    2: ((1, 0), (-1, 1)),
    -2: ((1, 0), (1, 1)),
}


def validate_word(word: Sequence[int]) -> None:
    invalid = [letter for letter in word if letter not in ALPHABET]
    if invalid:
        raise ValueError(f"B3 words may only contain {ALPHABET}; got {invalid}")


def all_words(length: int) -> Iterator[tuple[int, ...]]:
    if length < 0:
        raise ValueError("length must be nonnegative")
    yield from product(ALPHABET, repeat=length)


def free_reduce(word: Iterable[int]) -> tuple[int, ...]:
    stack: list[int] = []
    for letter in word:
        if letter not in ALPHABET:
            raise ValueError(f"invalid B3 generator: {letter}")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def exponent_sums(word: Sequence[int]) -> tuple[int, int]:
    validate_word(word)
    return (
        sum(1 if x == 1 else -1 if x == -1 else 0 for x in word),
        sum(1 if x == 2 else -1 if x == -2 else 0 for x in word),
    )


def induced_permutation(word: Sequence[int], n_strands: int = 3) -> tuple[int, ...]:
    validate_word(word)
    positions = list(range(n_strands))
    for letter in word:
        index = abs(letter) - 1
        if index + 1 >= n_strands:
            raise ValueError(f"generator {letter} is invalid for {n_strands} strands")
        positions[index], positions[index + 1] = (
            positions[index + 1],
            positions[index],
        )
    return tuple(positions)


def labeled_pair_crossing_sums(
    word: Sequence[int],
    n_strands: int = 3,
) -> tuple[int, int, int]:
    """Return signed crossing sums for the fixed label pairs 01, 02, and 12.

    ``positions`` records which initial strand label occupies each horizontal
    slot. Every Artin letter contributes its sign to the two labels that cross,
    after which those labels exchange slots. The fixed-label bookkeeping is
    essential: generator exponent sums alone do not recover pairwise winding.
    """
    validate_word(word)
    if n_strands != 3:
        raise ValueError("pair crossing coordinates currently require B3")

    positions = list(range(n_strands))
    totals = {pair: 0 for pair in PAIR_CHANNELS}
    for letter in word:
        slot = abs(letter) - 1
        left_label = positions[slot]
        right_label = positions[slot + 1]
        pair = tuple(sorted((left_label, right_label)))
        totals[pair] += 1 if letter > 0 else -1
        positions[slot], positions[slot + 1] = right_label, left_label
    return tuple(totals[pair] for pair in PAIR_CHANNELS)


def pure_pair_winding_vector(
    word: Sequence[int],
    n_strands: int = 3,
) -> tuple[int, int, int]:
    """Return the integral pair-winding vector of a pure B3 word.

    A full winding of one labelled pair contributes two signed crossings.
    Purity forces every labelled-pair crossing sum to be even, so division by
    two gives the standard abelianization coordinates of the pure braid group.
    """
    permutation = induced_permutation(word, n_strands)
    if permutation != tuple(range(n_strands)):
        raise ValueError("pair winding coordinates require a pure braid")

    crossing_sums = labeled_pair_crossing_sums(word, n_strands)
    if any(value % 2 for value in crossing_sums):
        raise AssertionError("pure braid has an odd labelled-pair crossing sum")
    return tuple(value // 2 for value in crossing_sums)


def permutation_cycle_count(permutation: Sequence[int]) -> int:
    if sorted(permutation) != list(range(len(permutation))):
        raise ValueError("input is not a permutation of 0..n-1")
    seen: set[int] = set()
    cycles = 0
    for start in range(len(permutation)):
        if start in seen:
            continue
        cycles += 1
        current = start
        while current not in seen:
            seen.add(current)
            current = permutation[current]
    return cycles


def closure_component_count(word: Sequence[int], n_strands: int = 3) -> int:
    return permutation_cycle_count(induced_permutation(word, n_strands))


def pair_switch_count(word: Sequence[int]) -> int:
    validate_word(word)
    return sum(abs(a) != abs(b) for a, b in zip(word, word[1:]))


def sign_change_count(word: Sequence[int]) -> int:
    validate_word(word)
    return sum((a > 0) != (b > 0) for a, b in zip(word, word[1:]))


def dominant_generator_fraction(word: Sequence[int]) -> float:
    validate_word(word)
    if not word:
        return 0.0
    count1 = sum(abs(x) == 1 for x in word)
    count2 = len(word) - count1
    return max(count1, count2) / len(word)


def generator_balance(word: Sequence[int]) -> float:
    validate_word(word)
    if not word:
        return 0.0
    count1 = sum(abs(x) == 1 for x in word)
    count2 = len(word) - count1
    if max(count1, count2) == 0:
        return 0.0
    return min(count1, count2) / max(count1, count2)


def motif_count(word: Sequence[int], motif: Sequence[int]) -> int:
    validate_word(word)
    validate_word(motif)
    width = len(motif)
    if width == 0:
        raise ValueError("motif must be nonempty")
    target = tuple(motif)
    return sum(tuple(word[i : i + width]) == target for i in range(len(word) - width + 1))


def mirror(word: Sequence[int]) -> tuple[int, ...]:
    validate_word(word)
    return tuple(-x for x in word)


def braid_inverse(word: Sequence[int]) -> tuple[int, ...]:
    validate_word(word)
    return tuple(-x for x in reversed(word))


def swap_generators(word: Sequence[int]) -> tuple[int, ...]:
    validate_word(word)
    return tuple((1 if x > 0 else -1) * (3 - abs(x)) for x in word)


def matrix2_multiply(left: Matrix2, right: Matrix2) -> Matrix2:
    """Multiply two 2x2 integer matrices."""
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


def matrix2_power(matrix: Matrix2, exponent: int) -> Matrix2:
    """Raise a 2x2 integer matrix to a nonnegative integer power."""
    if exponent < 0:
        raise ValueError("exponent must be nonnegative")
    result = IDENTITY_MATRIX_2
    factor = matrix
    remaining = exponent
    while remaining:
        if remaining & 1:
            result = matrix2_multiply(result, factor)
        factor = matrix2_multiply(factor, factor)
        remaining >>= 1
    return result


def matrix2_trace(matrix: Matrix2) -> int:
    return matrix[0][0] + matrix[1][1]


def matrix2_determinant(matrix: Matrix2) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def reduced_burau_minus_one(word: Sequence[int]) -> Matrix2:
    """Evaluate the reduced B3 Burau representation at t = -1."""
    validate_word(word)
    result = IDENTITY_MATRIX_2
    for letter in word:
        result = matrix2_multiply(result, BURAU_MINUS_ONE[letter])
    return result


def matrix2_mod(matrix: Matrix2, modulus: int) -> Matrix2:
    """Reduce a 2x2 integer matrix entrywise modulo ``modulus``."""
    if modulus < 2:
        raise ValueError("modulus must be at least two")
    return tuple(
        tuple(value % modulus for value in row)
        for row in matrix
    )


def matrix2_multiply_mod(
    left: Matrix2,
    right: Matrix2,
    modulus: int,
) -> Matrix2:
    """Multiply two 2x2 matrices over Z/modulus Z."""
    return matrix2_mod(matrix2_multiply(left, right), modulus)


def reduced_burau_mod(word: Sequence[int], modulus: int) -> Matrix2:
    """Evaluate the t=-1 reduced Burau representation modulo an integer."""
    validate_word(word)
    result = matrix2_mod(IDENTITY_MATRIX_2, modulus)
    for letter in word:
        result = matrix2_multiply_mod(
            result,
            matrix2_mod(BURAU_MINUS_ONE[letter], modulus),
            modulus,
        )
    return result


def generated_burau_subgroup_mod(modulus: int) -> frozenset[Matrix2]:
    """Enumerate the subgroup generated by the four signed Burau letters."""
    if modulus < 2:
        raise ValueError("modulus must be at least two")
    identity = matrix2_mod(IDENTITY_MATRIX_2, modulus)
    generators = tuple(
        matrix2_mod(BURAU_MINUS_ONE[letter], modulus)
        for letter in ALPHABET
    )
    visited = {identity}
    frontier = deque([identity])
    while frontier:
        current = frontier.popleft()
        for generator in generators:
            candidate = matrix2_multiply_mod(current, generator, modulus)
            if candidate not in visited:
                visited.add(candidate)
                frontier.append(candidate)
    return frozenset(visited)


def sl2_matrices_mod_prime(prime: int) -> frozenset[Matrix2]:
    """Enumerate SL(2,F_p); the caller is responsible for supplying a prime."""
    if prime < 2:
        raise ValueError("prime must be at least two")
    return frozenset(
        ((a, b), (c, d))
        for a in range(prime)
        for b in range(prime)
        for c in range(prime)
        for d in range(prime)
        if (a * d - b * c) % prime == 1
    )


def three_braid_determinant_shadow(word: Sequence[int]) -> int:
    """Return |det(I-rho_-1(word))| = |2-tr(rho_-1(word))|.

    When the standard closure of the B3 word is a knot, the Burau-Alexander
    formula identifies this integer with the knot determinant. For a
    multi-component closure it remains an arithmetic shadow and is not labelled
    as a knot determinant.
    """
    matrix = reduced_burau_minus_one(word)
    return abs(2 - matrix2_trace(matrix))


def sl2_trace_power_sequence(trace: int, max_exponent: int) -> tuple[int, ...]:
    """Return tr(M^n), 0 <= n <= max_exponent, for det(M)=1."""
    if max_exponent < 0:
        raise ValueError("max_exponent must be nonnegative")
    if max_exponent == 0:
        return (2,)
    values = [2, trace]
    for _ in range(1, max_exponent):
        values.append(trace * values[-1] - values[-2])
    return tuple(values)


def point_discriminant(points: Sequence[complex]) -> complex:
    """Return the squared Vandermonde discriminant of distinct planar points."""
    value = 1.0 + 0.0j
    for i, left in enumerate(points):
        for right in points[i + 1 :]:
            difference = left - right
            if difference == 0:
                raise ValueError("the discriminant vanishes at a point collision")
            value *= difference * difference
    return value


def discriminant_winding(point_path: Sequence[Sequence[complex]]) -> float:
    """Compute the winding of the discriminant along a sampled closed path."""
    if not point_path:
        raise ValueError("point_path must contain at least one sample")
    values = [point_discriminant(points) for points in point_path]
    if len(values) == 1:
        return 0.0
    if not math.isclose(abs(values[0] - values[-1]), 0.0, abs_tol=1e-9):
        raise ValueError("the unordered point configuration must form a closed loop")
    phase_change = sum(
        cmath.phase(current / previous)
        for previous, current in zip(values, values[1:])
    )
    return phase_change / (2.0 * math.pi)


def artin_word_point_path(
    word: Sequence[int],
    n_strands: int = 3,
    steps_per_letter: int = 16,
) -> tuple[tuple[complex, ...], ...]:
    """Realize an Artin word as adjacent half-twists of a base configuration."""
    validate_word(word)
    if n_strands < 3:
        raise ValueError("this helper expects at least three strands")
    if steps_per_letter < 2:
        raise ValueError("steps_per_letter must be at least two")

    coordinates = [
        complex(index - (n_strands - 1) / 2.0, 0.0)
        for index in range(n_strands)
    ]
    path: list[tuple[complex, ...]] = [tuple(coordinates)]

    for letter in word:
        slot = abs(letter) - 1
        if slot + 1 >= n_strands:
            raise ValueError(f"generator {letter} is invalid for {n_strands} strands")

        order = sorted(
            range(n_strands),
            key=lambda label: (coordinates[label].real, coordinates[label].imag),
        )
        left_label, right_label = order[slot], order[slot + 1]
        left = coordinates[left_label]
        right = coordinates[right_label]
        center = (left + right) / 2.0
        left_offset = left - center
        right_offset = right - center
        orientation = 1.0 if letter > 0 else -1.0

        for step in range(1, steps_per_letter + 1):
            angle = orientation * math.pi * step / steps_per_letter
            rotation = cmath.exp(1j * angle)
            sample = list(coordinates)
            sample[left_label] = center + left_offset * rotation
            sample[right_label] = center + right_offset * rotation
            path.append(tuple(sample))

        coordinates = list(path[-1])

    return tuple(path)


def pair_log_increments(
    point_path: Sequence[Sequence[complex]],
) -> tuple[tuple[complex, ...], ...]:
    """Sample normalized dlog increments for every fixed-label point pair.

    The channels are (0,1), (0,2), and (1,2). Each increment approximates
    dlog(z_i-z_j)/(2*pi*i). Fine sampling keeps the principal logarithm on the
    local branch. The result is a path-level observable, not by itself a braid
    invariant.
    """
    if len(point_path) < 2:
        return ()
    if any(len(points) != 3 for points in point_path):
        raise ValueError("pair-log fixtures currently require exactly three points")

    increments: list[tuple[complex, ...]] = []
    normalizer = 2.0j * math.pi
    for previous, current in zip(point_path, point_path[1:]):
        sample: list[complex] = []
        for left, right in PAIR_CHANNELS:
            before = previous[left] - previous[right]
            after = current[left] - current[right]
            if before == 0 or after == 0:
                raise ValueError("pair-log increments are undefined at collisions")
            sample.append(cmath.log(after / before) / normalizer)
        increments.append(tuple(sample))
    return tuple(increments)


def truncated_pair_log_signature(
    point_path: Sequence[Sequence[complex]],
) -> tuple[tuple[complex, ...], tuple[tuple[complex, ...], ...]]:
    """Return levels one and two of the pair-log path signature.

    For piecewise-linear increments dx, Chen concatenation gives

        S1 <- S1 + dx
        S2 <- S2 + old_S1 tensor dx + 1/2 dx tensor dx.

    Level one records additive pair-log winding data. Level two is
    order-sensitive and is a lightweight pre-discrete braid observable.
    """
    width = len(PAIR_CHANNELS)
    level_one = [0.0j for _ in range(width)]
    level_two = [[0.0j for _ in range(width)] for _ in range(width)]

    for increment in pair_log_increments(point_path):
        previous_level_one = tuple(level_one)
        for left in range(width):
            for right in range(width):
                level_two[left][right] += (
                    previous_level_one[left] * increment[right]
                    + 0.5 * increment[left] * increment[right]
                )
        for channel in range(width):
            level_one[channel] += increment[channel]

    return (
        tuple(level_one),
        tuple(tuple(row) for row in level_two),
    )


def signature_level_two_distance(
    left: Sequence[Sequence[complex]],
    right: Sequence[Sequence[complex]],
) -> float:
    """Return the Euclidean distance between two level-two signatures."""
    if len(left) != len(right) or any(
        len(left_row) != len(right_row)
        for left_row, right_row in zip(left, right)
    ):
        raise ValueError("signature levels must have matching square shapes")
    return math.sqrt(
        sum(
            abs(left_value - right_value) ** 2
            for left_row, right_row in zip(left, right)
            for left_value, right_value in zip(left_row, right_row)
        )
    )
