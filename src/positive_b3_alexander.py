"""Exact polynomial Burau calculations for positive three-braid words.

The conventions match Dunfield--Tiozzo, *Roots of Alexander polynomials of
random positive 3-braids*:

    sigma_1 -> [[-t, 1], [0, 1]]
    sigma_2 -> [[1, 0], [t, -t]]

Polynomials are tuples of integer coefficients in ascending degree order.
"""

from __future__ import annotations

from collections.abc import Sequence

Polynomial = tuple[int, ...]
PolynomialMatrix2 = tuple[
    tuple[Polynomial, Polynomial],
    tuple[Polynomial, Polynomial],
]

ZERO: Polynomial = (0,)
ONE: Polynomial = (1,)
T: Polynomial = (0, 1)
IDENTITY: PolynomialMatrix2 = ((ONE, ZERO), (ZERO, ONE))


def polynomial_trim(polynomial: Sequence[int]) -> Polynomial:
    coefficients = list(polynomial)
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return tuple(coefficients) if coefficients else ZERO


def polynomial_add(left: Polynomial, right: Polynomial) -> Polynomial:
    width = max(len(left), len(right))
    return polynomial_trim(
        tuple(
            (left[index] if index < len(left) else 0)
            + (right[index] if index < len(right) else 0)
            for index in range(width)
        )
    )


def polynomial_negate(polynomial: Polynomial) -> Polynomial:
    return tuple(-coefficient for coefficient in polynomial)


def polynomial_subtract(left: Polynomial, right: Polynomial) -> Polynomial:
    return polynomial_add(left, polynomial_negate(right))


def polynomial_scale(polynomial: Polynomial, scalar: int) -> Polynomial:
    return polynomial_trim(tuple(scalar * value for value in polynomial))


def polynomial_shift(polynomial: Polynomial, amount: int = 1) -> Polynomial:
    if amount < 0:
        raise ValueError("polynomial shift must be nonnegative")
    if polynomial == ZERO:
        return ZERO
    return (0,) * amount + polynomial


def polynomial_multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    if left == ZERO or right == ZERO:
        return ZERO
    result = [0] * (len(left) + len(right) - 1)
    for left_degree, left_coefficient in enumerate(left):
        for right_degree, right_coefficient in enumerate(right):
            result[left_degree + right_degree] += (
                left_coefficient * right_coefficient
            )
    return polynomial_trim(result)


def _validate_positive_word(word: Sequence[int]) -> None:
    invalid = [letter for letter in word if letter not in (1, 2)]
    if invalid:
        raise ValueError(f"positive B3 words may contain only 1 and 2; got {invalid}")


def positive_burau_matrix(word: Sequence[int]) -> PolynomialMatrix2:
    """Return the reduced polynomial Burau matrix of a positive B3 word."""
    _validate_positive_word(word)
    (a, b), (c, d) = IDENTITY
    for letter in word:
        if letter == 1:
            # [[a,b],[c,d]] [[-t,1],[0,1]]
            a, b, c, d = (
                polynomial_negate(polynomial_shift(a)),
                polynomial_add(a, b),
                polynomial_negate(polynomial_shift(c)),
                polynomial_add(c, d),
            )
        else:
            # [[a,b],[c,d]] [[1,0],[t,-t]]
            a, b, c, d = (
                polynomial_add(a, polynomial_shift(b)),
                polynomial_negate(polynomial_shift(b)),
                polynomial_add(c, polynomial_shift(d)),
                polynomial_negate(polynomial_shift(d)),
            )
    return ((a, b), (c, d))


def positive_burau_determinant_minus_identity(
    word: Sequence[int],
) -> Polynomial:
    """Return det(B_t(word)-I) exactly.

    Positive knot closures have even word length. In that case the determinant
    identity is ``t^length - trace(B_t(word)) + 1``.
    """
    _validate_positive_word(word)
    matrix = positive_burau_matrix(word)
    trace = polynomial_add(matrix[0][0], matrix[1][1])
    determinant_term = (0,) * len(word) + ((-1) ** len(word),)
    return polynomial_add(
        polynomial_subtract(determinant_term, trace),
        ONE,
    )


def symmetric_trace_coordinate_polynomial(
    determinant_polynomial: Polynomial,
    word_length: int,
) -> Polynomial:
    """Return f(x) where t^(-m) g(t) = f(t+t^(-1)), for length 2m."""
    if word_length < 0 or word_length % 2:
        raise ValueError("word length must be a nonnegative even integer")
    expected_width = word_length + 1
    coefficients = list(determinant_polynomial)
    coefficients.extend([0] * (expected_width - len(coefficients)))
    if len(coefficients) != expected_width:
        raise ValueError("determinant polynomial degree exceeds word length")
    if coefficients != list(reversed(coefficients)):
        raise ValueError("determinant polynomial is not symmetric")

    m = word_length // 2
    # S_j(x) = t^j + t^-j with x=t+t^-1:
    # S_0=2, S_1=x, S_j=x*S_(j-1)-S_(j-2).
    symmetric_powers: list[Polynomial] = [(2,)]
    if m >= 1:
        symmetric_powers.append((0, 1))
    for degree in range(2, m + 1):
        symmetric_powers.append(
            polynomial_subtract(
                polynomial_shift(symmetric_powers[degree - 1]),
                symmetric_powers[degree - 2],
            )
        )

    result: Polynomial = (coefficients[m],)
    for degree in range(1, m + 1):
        result = polynomial_add(
            result,
            polynomial_scale(
                symmetric_powers[degree],
                coefficients[m + degree],
            ),
        )
    return result


def dunfield_tiozzo_h_coefficients(
    word: Sequence[int],
) -> tuple[int, ...]:
    """Return the coefficients b_k in Dunfield--Tiozzo Conjecture 7.10.

    If the positive word has length 2m and

        h(y) = Re(i^-m f(iy)) = sum_k b_k y^(m-2k),

    this function returns ``(b_0, b_1, ...)``.
    """
    _validate_positive_word(word)
    if len(word) % 2:
        raise ValueError("the positive word must have even length")
    determinant = positive_burau_determinant_minus_identity(word)
    trace_polynomial = symmetric_trace_coordinate_polynomial(
        determinant,
        len(word),
    )
    m = len(word) // 2

    return tuple(
        ((-1) ** index)
        * (
            trace_polynomial[m - 2 * index]
            if m - 2 * index < len(trace_polynomial)
            else 0
        )
        for index in range(m // 2 + 1)
    )
