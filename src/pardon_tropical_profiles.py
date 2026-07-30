"""Exact complexity profiles linking positive B3 families, cables, and distortion."""

from __future__ import annotations

from fractions import Fraction
from math import gcd

Polynomial = tuple[int, ...]


def _trim(polynomial: list[int] | Polynomial) -> Polynomial:
    values = list(polynomial)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values)


def polynomial_multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for left_degree, left_coefficient in enumerate(left):
        for right_degree, right_coefficient in enumerate(right):
            result[left_degree + right_degree] += (
                left_coefficient * right_coefficient
            )
    return _trim(result)


def polynomial_substitute_power(polynomial: Polynomial, power: int) -> Polynomial:
    if power < 1:
        raise ValueError("power must be positive")
    result = [0] * (power * (len(polynomial) - 1) + 1)
    for degree, coefficient in enumerate(polynomial):
        result[power * degree] = coefficient
    return _trim(result)


def exact_polynomial_divide(
    numerator: Polynomial, denominator: Polynomial
) -> Polynomial:
    denominator = _trim(denominator)
    numerator = _trim(numerator)
    if denominator == (0,):
        raise ZeroDivisionError("zero polynomial")
    if len(numerator) < len(denominator):
        raise ValueError("division is not exact")

    work = list(numerator)
    quotient = [0] * (len(numerator) - len(denominator) + 1)
    denominator_degree = len(denominator) - 1
    denominator_lead = denominator[-1]

    for shift in range(len(quotient) - 1, -1, -1):
        coefficient = work[denominator_degree + shift]
        if coefficient % denominator_lead:
            raise ValueError("division leaves a nonintegral coefficient")
        factor = coefficient // denominator_lead
        quotient[shift] = factor
        for degree, value in enumerate(denominator):
            work[degree + shift] -= factor * value

    if any(work):
        raise ValueError("division leaves a nonzero remainder")
    return _trim(quotient)


def _t_power_minus_one(power: int) -> Polynomial:
    if power < 1:
        raise ValueError("power must be positive")
    result = [-1] + [0] * (power - 1) + [1]
    return tuple(result)


def torus_alexander_polynomial(p: int, q: int) -> Polynomial:
    """Return an unshifted Alexander polynomial of T(p,q) for coprime p,q."""

    if p < 1 or q < 1:
        raise ValueError("p and q must be positive")
    if gcd(p, q) != 1:
        raise ValueError("T(p,q) must be a knot")
    numerator = polynomial_multiply(
        _t_power_minus_one(p * q), _t_power_minus_one(1)
    )
    denominator = polynomial_multiply(
        _t_power_minus_one(p), _t_power_minus_one(q)
    )
    return exact_polynomial_divide(numerator, denominator)


def newton_interval(polynomial: Polynomial) -> tuple[int, int]:
    support = [
        degree
        for degree, coefficient in enumerate(polynomial)
        if coefficient != 0
    ]
    if not support:
        raise ValueError("zero polynomial has no Newton interval")
    return support[0], support[-1]


def polynomial_span(polynomial: Polynomial) -> int:
    low, high = newton_interval(polynomial)
    return high - low


def cable_alexander_polynomial(
    companion_alexander: Polynomial, winding: int, meridional: int
) -> Polynomial:
    """Return Delta_T(w,q)(t) Delta_K(t^w) in the canonical cable convention."""

    pattern = torus_alexander_polynomial(winding, meridional)
    companion = polynomial_substitute_power(companion_alexander, winding)
    return polynomial_multiply(pattern, companion)


def expected_cable_alexander_span(
    companion_span: int, winding: int, meridional: int
) -> int:
    if companion_span < 0:
        raise ValueError("companion_span must be nonnegative")
    if winding < 1 or meridional < 1:
        raise ValueError("cable parameters must be positive")
    if gcd(winding, meridional) != 1:
        raise ValueError("cable pattern must be a knot")
    return (
        winding * companion_span
        + (winding - 1) * (meridional - 1)
    )


def pardon_torus_parameter_bound(p: int, q: int) -> Fraction:
    if p < 1 or q < 1:
        raise ValueError("p and q must be positive")
    return Fraction(min(p, q), 160)


def pardon_cable_parameter_bound(winding: int) -> Fraction:
    if winding < 1:
        raise ValueError("winding must be positive")
    return Fraction(winding, 160)


def two_block_complexity_profile(a: int, b: int) -> dict[str, int | str]:
    if a < 0 or b < 0:
        raise ValueError("a and b must be nonnegative")
    word_length = 2 * (a + b + 1)
    rasmussen_s = 2 * (a + b)
    return {
        "family": "two_block_positive_B3",
        "parameters": f"a={a};b={b}",
        "braid_word_length": word_length,
        "alexander_span": rasmussen_s,
        "rasmussen_s": rasmussen_s,
        "lee_support_low": rasmussen_s - 1,
        "lee_support_high": rasmussen_s + 1,
        "word_length_minus_two": word_length - 2,
        "pardon_bound_scope": "no_family_specific_bound_used",
    }


def torus_b3_complexity_profile(n: int) -> dict[str, int | str | Fraction]:
    if n < 2:
        raise ValueError("n must be at least two")
    if gcd(3, n) != 1:
        raise ValueError("T(3,n) must be a knot")
    word_length = 2 * n
    rasmussen_s = 2 * (n - 1)
    bound = pardon_torus_parameter_bound(3, n)
    return {
        "family": "positive_B3_torus",
        "parameters": f"n={n}",
        "braid_word_length": word_length,
        "alexander_span": rasmussen_s,
        "rasmussen_s": rasmussen_s,
        "lee_support_low": rasmussen_s - 1,
        "lee_support_high": rasmussen_s + 1,
        "word_length_minus_two": word_length - 2,
        "pardon_bound_scope": "published_torus_parameter_bound",
        "pardon_parameter_bound": bound,
        "bound_to_alexander_span_ratio": bound / rasmussen_s,
    }
