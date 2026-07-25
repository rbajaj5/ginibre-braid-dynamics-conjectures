"""Exact finite-group checks for Ising parity and marked encounters."""

from __future__ import annotations

import math
from itertools import product
from typing import Iterable, Mapping, Sequence


BitVector = tuple[int, ...]


def bit_vectors(dimension: int) -> Iterable[BitVector]:
    """Enumerate (Z/2Z)^dimension in lexicographic order."""
    if dimension < 0:
        raise ValueError("dimension must be nonnegative")
    return product((0, 1), repeat=dimension)


def parity_character(character: Sequence[int], winding: Sequence[int]) -> int:
    """Return (-1)^(character dot winding)."""
    if len(character) != len(winding):
        raise ValueError("character and winding dimensions differ")
    exponent = sum((int(s) & 1) * (int(w) & 1) for s, w in zip(character, winding))
    return -1 if exponent & 1 else 1


def parity_character_transform(
    probabilities: Mapping[BitVector, float],
) -> dict[BitVector, float]:
    """Compute all Walsh characters of a probability law on a bit cube."""
    if not probabilities:
        raise ValueError("probabilities must be nonempty")
    dimension = len(next(iter(probabilities)))
    states = list(bit_vectors(dimension))
    if any(len(state) != dimension for state in probabilities):
        raise ValueError("inconsistent state dimensions")
    return {
        character: sum(
            float(probabilities.get(state, 0.0))
            * parity_character(character, state)
            for state in states
        )
        for character in states
    }


def invert_parity_character_transform(
    transform: Mapping[BitVector, float],
) -> dict[BitVector, float]:
    """Invert the Walsh transform using character orthogonality."""
    if not transform:
        raise ValueError("transform must be nonempty")
    dimension = len(next(iter(transform)))
    characters = list(bit_vectors(dimension))
    scale = 2.0 ** (-dimension)
    return {
        state: scale
        * sum(
            float(transform.get(character, 0.0))
            * parity_character(character, state)
            for character in characters
        )
        for state in characters
    }


def compound_poisson_character(
    character: Sequence[int],
    rates_by_mark: Mapping[BitVector, float],
    time: float,
) -> float:
    """Character expectation for independent marked Poisson encounters."""
    if time < 0:
        raise ValueError("time must be nonnegative")
    exponent = 0.0
    for mark, rate in rates_by_mark.items():
        if rate < 0:
            raise ValueError("rates must be nonnegative")
        exponent += float(rate) * (parity_character(character, mark) - 1)
    return math.exp(time * exponent)


def one_pair_parity_probabilities(rate: float, time: float) -> tuple[float, float]:
    """Return exact even and odd probabilities for one Poisson toggle."""
    if rate < 0 or time < 0:
        raise ValueError("rate and time must be nonnegative")
    bias = math.exp(-2.0 * rate * time)
    return (0.5 * (1.0 + bias), 0.5 * (1.0 - bias))

