"""Exact finite-horizon fixtures for Yablo-style tail dependencies."""

from __future__ import annotations

from itertools import product
from typing import Iterable, Sequence


BooleanState = tuple[bool, ...]


def finite_tail_operator(state: Sequence[bool]) -> BooleanState:
    """Apply F_N(x)_n = AND_{k>n} NOT x_k."""

    values = tuple(bool(value) for value in state)
    return tuple(not any(values[index + 1 :]) for index in range(len(values)))


def finite_fixed_point(length: int) -> BooleanState:
    """Return the unique fixed point ``(0,...,0,1)``."""

    if length < 1:
        raise ValueError("length must be positive")
    return (False,) * (length - 1) + (True,)


def is_finite_fixed_point(state: Sequence[bool]) -> bool:
    values = tuple(bool(value) for value in state)
    return finite_tail_operator(values) == values


def exhaustive_fixed_points(length: int) -> tuple[BooleanState, ...]:
    """Enumerate finite fixed points for small verification fixtures."""

    if length < 1:
        raise ValueError("length must be positive")
    return tuple(
        state
        for state in product((False, True), repeat=length)
        if is_finite_fixed_point(state)
    )


def restrictions_are_compatible(short_length: int, long_length: int) -> bool:
    if short_length < 1 or long_length <= short_length:
        raise ValueError("require 1 <= short_length < long_length")
    short = finite_fixed_point(short_length)
    long = finite_fixed_point(long_length)
    return long[:short_length] == short


def coordinate_values(index: int, horizons: Iterable[int]) -> BooleanState:
    """Return one zero-based coordinate across valid finite horizons."""

    if index < 0:
        raise ValueError("index must be nonnegative")
    values: list[bool] = []
    for horizon in horizons:
        if horizon <= index:
            raise ValueError("each horizon must include the requested index")
        values.append(finite_fixed_point(horizon)[index])
    return tuple(values)


def all_false_limit_constraint(index: int) -> tuple[bool, bool]:
    """Return the two sides of one infinite equation at the all-false limit."""

    if index < 0:
        raise ValueError("index must be nonnegative")
    return False, True
