"""Exact polynomial Burau calculations for positive three-braid words.

The conventions match Dunfield--Tiozzo, *Roots of Alexander polynomials of
random positive 3-braids*:

    sigma_1 -> [[-t, 1], [0, 1]]
    sigma_2 -> [[1, 0], [t, -t]]

Polynomials are tuples of integer coefficients in ascending degree order.
"""

from __future__ import annotations

from collections.abc import Sequence
from math import comb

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


def conway_u_polynomial_to_trace_coordinate(
    conway_coefficients: Sequence[int],
) -> Polynomial:
    """Convert Conway coefficients in ``u=z^2`` to the polynomial ``f``.

    For the transform relevant to a three-braid knot,

        f(x) = (x + 1) * Conway_K(z),  where z^2 = x - 2.

    The input lists coefficients in ascending powers of ``u=z^2``.
    """
    if not conway_coefficients:
        raise ValueError("the Conway coefficient sequence must be nonempty")
    result = ZERO
    power = ONE
    x_minus_two: Polynomial = (-2, 1)
    for coefficient in conway_coefficients:
        result = polynomial_add(
            result,
            polynomial_scale(power, int(coefficient)),
        )
        power = polynomial_multiply(power, x_minus_two)
    return polynomial_multiply((1, 1), result)


def h_coefficients_from_conway_u(
    conway_coefficients: Sequence[int],
) -> tuple[int, ...]:
    """Apply the Conjecture 7.10 transform to Conway coefficients."""
    trace_polynomial = conway_u_polynomial_to_trace_coordinate(
        conway_coefficients
    )
    m = len(conway_coefficients)
    return tuple(
        ((-1) ** index) * trace_polynomial[m - 2 * index]
        for index in range(m // 2 + 1)
    )


def trefoil_sum_h_coefficients(number_of_summands: int) -> tuple[int, ...]:
    """Return the transformed coefficients for ``(1+z^2)^q`` exactly."""
    if number_of_summands < 1:
        raise ValueError("number_of_summands must be positive")
    q = number_of_summands
    return tuple(
        ((-1) ** index)
        * (
            (comb(q, 2 * index) if 2 * index <= q else 0)
            - (comb(q, 2 * index - 1) if 2 * index - 1 >= 0 else 0)
        )
        for index in range((q + 1) // 2 + 1)
    )


def positive_fibonacci_polynomial(index: int) -> Polynomial:
    """Return ``V_n(y)=sum_k C(n-k,k)y^(n-2k)`` in ascending degree."""
    if index < 0:
        raise ValueError("index must be nonnegative")
    coefficients = [0] * (index + 1)
    for k in range(index // 2 + 1):
        coefficients[index - 2 * k] = comb(index - k, k)
    return polynomial_trim(coefficients)


def two_block_positive_b3_h_polynomial(a: int, b: int) -> Polynomial:
    """Return ``h`` for ``sigma_1^(2a+1) sigma_2^(2b+1)``.

    For ``b>=1`` the exact closed form is

        V_a V_(b+1) + V_(a-1) V_(b-2),

    where a term with a negative index is zero. For ``b=0`` it is
    ``V_(a+1)``.
    """
    if a < 0 or b < 0:
        raise ValueError("block parameters must be nonnegative")
    if b == 0:
        return positive_fibonacci_polynomial(a + 1)
    leading = polynomial_multiply(
        positive_fibonacci_polynomial(a),
        positive_fibonacci_polynomial(b + 1),
    )
    if a == 0 or b == 1:
        return leading
    correction = polynomial_multiply(
        positive_fibonacci_polynomial(a - 1),
        positive_fibonacci_polynomial(b - 2),
    )
    return polynomial_add(leading, correction)


def two_block_positive_b3_h_coefficients(a: int, b: int) -> tuple[int, ...]:
    """Return the ordered ``b_k`` coefficients for the two-block family."""
    polynomial = two_block_positive_b3_h_polynomial(a, b)
    m = a + b + 1
    return tuple(polynomial[m - 2 * k] for k in range(m // 2 + 1))


def cyclic_positive_syllables(
    word: Sequence[int],
) -> tuple[tuple[int, int], ...]:
    """Return cyclically merged ``(generator, exponent)`` syllables.

    The first and last linear syllables are merged when they use the same
    generator. This represents a cyclic conjugate of the input and therefore
    has the same closed braid.
    """
    _validate_positive_word(word)
    if not word:
        return ()
    syllables: list[tuple[int, int]] = []
    for letter in word:
        if syllables and syllables[-1][0] == letter:
            generator, exponent = syllables[-1]
            syllables[-1] = (generator, exponent + 1)
        else:
            syllables.append((letter, 1))
    if len(syllables) > 1 and syllables[0][0] == syllables[-1][0]:
        generator = syllables[0][0]
        merged = (generator, syllables[0][1] + syllables[-1][1])
        syllables = [merged, *syllables[1:-1]]
    return tuple(syllables)


def low_syllable_two_block_parameters(
    word: Sequence[int],
) -> tuple[int, int]:
    """Return two-block theorem parameters for a low-syllable knot word.

    A positive three-braid knot word with at most three linear syllables has
    exactly two cyclic syllables, both of odd exponent. Cyclic conjugation
    puts it in the two-block theorem family.
    """
    syllables = cyclic_positive_syllables(word)
    if len(syllables) != 2:
        raise ValueError("word does not have exactly two cyclic syllables")
    if syllables[0][0] == 2:
        syllables = (syllables[1], syllables[0])
    if tuple(generator for generator, _ in syllables) != (1, 2):
        raise ValueError("cyclic syllables do not alternate in B3")
    first, second = (exponent for _, exponent in syllables)
    if first % 2 == 0 or second % 2 == 0:
        raise ValueError("two-block closure is not a knot")
    return (first - 1) // 2, (second - 1) // 2


def four_odd_block_positive_b3_h_coefficients(
    a: int,
    b: int,
    c: int,
    d: int,
) -> tuple[int, ...]:
    """Return ``h`` coefficients for four alternating odd blocks."""
    if min(a, b, c, d) < 0:
        raise ValueError("block parameters must be nonnegative")
    word = (
        (1,) * (2 * a + 1)
        + (2,) * (2 * b + 1)
        + (1,) * (2 * c + 1)
        + (2,) * (2 * d + 1)
    )
    return dunfield_tiozzo_h_coefficients(word)


def four_odd_block_product_gap_coefficients(
    a: int,
    b: int,
    c: int,
    d: int,
) -> tuple[int, ...]:
    """Subtract the paired two-block product from the four-block ``h``.

    Coefficientwise nonnegativity of this gap is a repository conjecture, not
    a theorem. This helper performs exact arithmetic for bounded checks.
    """
    direct = four_odd_block_positive_b3_h_coefficients(a, b, c, d)
    product_polynomial = polynomial_multiply(
        two_block_positive_b3_h_polynomial(a, b),
        two_block_positive_b3_h_polynomial(c, d),
    )
    half_length = a + b + c + d + 2
    product_coefficients = tuple(
        product_polynomial[half_length - 2 * index]
        if half_length - 2 * index < len(product_polynomial)
        else 0
        for index in range(half_length // 2 + 1)
    )
    return tuple(
        left - right
        for left, right in zip(direct, product_coefficients, strict=True)
    )


def positive_lucas_polynomial(index: int) -> Polynomial:
    """Return ``L_n(y)`` with ``L_0=2``, ``L_1=y``, ``L_n=yL_(n-1)+L_(n-2)``."""
    if index < 0:
        raise ValueError("index must be nonnegative")
    if index == 0:
        return (2,)
    previous_previous: Polynomial = (2,)
    previous: Polynomial = (0, 1)
    for _ in range(2, index + 1):
        previous_previous, previous = (
            previous,
            polynomial_add(polynomial_shift(previous), previous_previous),
        )
    return previous


def torus_three_braid_h_polynomial(power: int) -> Polynomial:
    """Return ``h`` for the positive word ``(sigma_1 sigma_2)^power``."""
    if power < 1:
        raise ValueError("power must be positive")
    result = list(positive_lucas_polynomial(power))
    if power % 2 == 0:
        result[0] += (-1) ** (power // 2)
    return polynomial_trim(result)


def torus_three_braid_h_coefficients(power: int) -> tuple[int, ...]:
    """Return the ordered ``b_k`` coefficients for ``(sigma_1 sigma_2)^n``."""
    polynomial = torus_three_braid_h_polynomial(power)
    return tuple(
        polynomial[power - 2 * k]
        for k in range(power // 2 + 1)
    )
