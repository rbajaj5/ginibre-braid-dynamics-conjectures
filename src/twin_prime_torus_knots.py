"""Exact arithmetic fixtures for the T(2,n) torus-knot family."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from math import isqrt


def is_prime(value: int) -> bool:
    """Return whether ``value`` is an arithmetic prime."""
    if value < 2:
        return False
    if value == 2:
        return True
    if value % 2 == 0:
        return False
    return all(value % divisor for divisor in range(3, isqrt(value) + 1, 2))


def t2n_alexander_coefficients(n: int) -> tuple[int, ...]:
    """Return coefficients of (t^n+1)/(t+1) in ascending degree.

    The formula applies to the positive T(2,n) torus knot for odd n >= 3.
    """
    if n < 3 or n % 2 == 0:
        raise ValueError("T(2,n) knot fixtures require odd n >= 3")
    return tuple(1 if degree % 2 == 0 else -1 for degree in range(n))


def evaluate_polynomial(coefficients: Sequence[int], value: int) -> int:
    """Evaluate ascending integer coefficients by Horner's method."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def t2n_determinant(n: int) -> int:
    """Return |Delta_T(2,n)(-1)|, exactly n."""
    coefficients = t2n_alexander_coefficients(n)
    return abs(evaluate_polynomial(coefficients, -1))


def t2n_crossing_number(n: int) -> int:
    """Return the minimal crossing number of positive T(2,n)."""
    t2n_alexander_coefficients(n)
    return n


def twin_prime_pairs(limit: int) -> Iterator[tuple[int, int]]:
    """Yield all arithmetic twin-prime pairs with lower member <= limit."""
    if limit < 0:
        raise ValueError("limit must be nonnegative")
    for lower in range(3, limit + 1, 2):
        if is_prime(lower) and is_prime(lower + 2):
            yield lower, lower + 2


def twin_prime_torus_rows(limit: int) -> tuple[dict[str, object], ...]:
    """Return exact T(2,p), T(2,p+2) records through ``limit``."""
    return tuple(
        {
            "lower_prime": lower,
            "upper_prime": upper,
            "lower_knot": f"T(2,{lower})",
            "upper_knot": f"T(2,{upper})",
            "lower_determinant": t2n_determinant(lower),
            "upper_determinant": t2n_determinant(upper),
            "determinant_gap": upper - lower,
            "lower_crossing_number": t2n_crossing_number(lower),
            "upper_crossing_number": t2n_crossing_number(upper),
            "both_topologically_prime": True,
            "arithmetic_twin_pair": True,
        }
        for lower, upper in twin_prime_pairs(limit)
    )
