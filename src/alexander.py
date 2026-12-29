"""Normalized Alexander polynomials for knots presented as closed 3-braids."""

from __future__ import annotations

from collections.abc import Sequence

from src.braid_stats import closure_component_count

# Sparse integer Laurent polynomials, keyed by exponent.
_Poly = dict[int, int]


def _add(a: _Poly, b: _Poly) -> _Poly:
    result = a.copy()
    for k, value in b.items():
        result[k] = result.get(k, 0) + value
        if result[k] == 0:
            del result[k]
    return result


def _shift(a: _Poly, power: int, sign: int = 1) -> _Poly:
    return {k + power: sign * value for k, value in a.items()}


def _burau_row(word: Sequence[int], x: _Poly, y: _Poly) -> tuple[_Poly, _Poly]:
    """Multiply a row by the two reduced Burau generators or their inverses.

    Use [[-t, 1], [0, 1]] and [[1, 0], [t, -t]]. At t = -1 these
    specialize to the matrices in braid_stats.BURAU_MINUS_ONE.
    """
    for letter in word:
        if letter == 1:
            x, y = _shift(x, 1, -1), _add(x, y)
        elif letter == -1:
            x, y = _shift(x, -1, -1), _add(_shift(x, -1), y)
        elif letter == 2:
            x, y = _add(x, _shift(y, 1)), _shift(y, 1, -1)
        elif letter == -2:
            x, y = _add(x, y), _shift(y, -1, -1)
        else:
            raise ValueError(f"invalid three-braid generator: {letter}")
    return x, y


def _divide_and_center(numerator: _Poly) -> tuple[int, ...]:
    """Divide by 1+t+t^2 after stripping the lowest monomial."""
    if not numerator:
        raise ArithmeticError("zero Alexander numerator for a knot")
    # At each degree the dividend coefficient is q[k] + q[k-1] + q[k-2].
    previous = older = 0
    coefficients = []
    for k in range(min(numerator), max(numerator) + 1):
        value = numerator.get(k, 0) - previous - older
        coefficients.append(value)
        older, previous = previous, value
    if coefficients[-2:] != [0, 0]:
        raise ArithmeticError("nonzero remainder in Burau-Alexander formula")
    quotient = coefficients[:-2]
    if len(quotient) % 2 != 1 or quotient != quotient[::-1]:
        raise ArithmeticError("expected a symmetric knot polynomial of even span")
    at_one = sum(quotient)
    if abs(at_one) != 1:
        raise ArithmeticError("expected a unit at t = 1")
    return tuple(at_one * c for c in quotient)


def three_braid_alexander(word: Sequence[int]) -> tuple[int, ...]:
    """Return coefficients of the symmetric knot polynomial with Delta(1) = 1.

    A tuple of length 2*d+1 lists coefficients from t**(-d) through t**d,
    including zeros. For example, (1, 2, 1, 2) gives (1, -1, 1).
    Multi-component closures are outside this normalization.
    """
    if closure_component_count(word) != 1:
        raise ValueError("Alexander calculation requires a one-component closure")
    a, _ = _burau_row(word, {0: 1}, {})
    _, d = _burau_row(word, {}, {0: 1})
    # det(I-B) = 1 - tr(B) + det(B). Each generator has determinant -t.
    # A three-cycle is even, so the writhe is even and (-t)**w = t**w.
    writhe = sum(1 if letter > 0 else -1 for letter in word)
    numerator = _add(_add({0: 1}, {writhe: 1}), _shift(_add(a, d), 0, -1))
    return _divide_and_center(numerator)
