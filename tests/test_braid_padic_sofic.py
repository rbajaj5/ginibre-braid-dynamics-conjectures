from __future__ import annotations

from fractions import Fraction
import itertools
import unittest

from src.braid_padic_sofic import (
    ambient_codomain_size,
    congruence_depth,
    finite_signature_mod,
    inverse_sl2,
    same_congruence_class,
    ultrametric_distance,
)
from src.dehn_twist_geometric_learning import faithful_b3_signature


def inverse_word(word: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(word))


class BraidPadicSoficTests(unittest.TestCase):
    def test_finite_signature_respects_braid_relation(self) -> None:
        for prime, level in itertools.product((2, 3, 5), (1, 2, 3)):
            self.assertEqual(
                finite_signature_mod((1, 2, 1), prime=prime, level=level),
                finite_signature_mod((2, 1, 2), prime=prime, level=level),
            )

    def test_central_kernel_word_depth_comes_from_exponent(self) -> None:
        central = (1, 2) * 6
        self.assertEqual(faithful_b3_signature(central)[0], ((1, 0), (0, 1)))
        self.assertEqual(congruence_depth((), central, prime=2), 2)
        self.assertEqual(congruence_depth((), central, prime=3), 1)
        self.assertEqual(congruence_depth((), central, prime=5), 0)
        self.assertEqual(ultrametric_distance((), central, prime=2), Fraction(1, 4))

    def test_strong_triangle_inequality(self) -> None:
        words = (
            (),
            (1,),
            (2,),
            (1, 2),
            (1, 2, 1),
            (2, 1, 2),
            (1, 2, -1, -2),
            (1, 2) * 6,
        )
        for prime in (2, 3, 5):
            for left, middle, right in itertools.product(words, repeat=3):
                direct = ultrametric_distance(left, right, prime=prime)
                via = max(
                    ultrametric_distance(left, middle, prime=prime),
                    ultrametric_distance(middle, right, prime=prime),
                )
                self.assertLessEqual(direct, via)

    def test_bi_invariance(self) -> None:
        fixtures = (
            ((), (1,)),
            ((1,), (2,)),
            ((1, 2, -1, -2), (1, 1, -2, -2)),
            ((), (1, 2) * 6),
        )
        translators = ((1,), (2, -1), (1, 2, 1))
        for prime in (2, 3, 5):
            for (left, right), translator in itertools.product(
                fixtures,
                translators,
            ):
                base = ultrametric_distance(left, right, prime=prime)
                self.assertEqual(
                    ultrametric_distance(
                        translator + left,
                        translator + right,
                        prime=prime,
                    ),
                    base,
                )
                self.assertEqual(
                    ultrametric_distance(
                        left + translator,
                        right + translator,
                        prime=prime,
                    ),
                    base,
                )

    def test_zero_distance_is_braid_equality(self) -> None:
        left = (1, 2, 1)
        right = (2, 1, 2)
        for prime in (2, 3, 5):
            self.assertEqual(ultrametric_distance(left, right, prime=prime), 0)

    def test_level_agreement_matches_depth(self) -> None:
        central = (1, 2) * 6
        self.assertTrue(same_congruence_class((), central, prime=2, level=2))
        self.assertFalse(same_congruence_class((), central, prime=2, level=3))

    def test_inverse_sl2_and_ambient_sizes(self) -> None:
        matrix, _ = faithful_b3_signature((1, 2, -1, -2))
        inverse = inverse_sl2(matrix)
        inverse_from_word, _ = faithful_b3_signature(
            inverse_word((1, 2, -1, -2))
        )
        self.assertEqual(inverse, inverse_from_word)
        self.assertEqual(ambient_codomain_size(2, 1), 12)
        self.assertEqual(ambient_codomain_size(3, 1), 72)

    def test_invalid_prime_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            ultrametric_distance((), (1,), prime=4)


if __name__ == "__main__":
    unittest.main()
