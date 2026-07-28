from __future__ import annotations

from fractions import Fraction
import unittest

from src.braid_stats import pure_pair_winding_vector
from src.projective_character_shadows import (
    character_tv_lower_bound,
    exact_b3_total_variation,
    normalized_projective_character,
    projective_action,
    projective_character_expectation,
    projective_fixed_count,
    projective_line,
)


IDENTITY_RELATION_WORD = (-2, -1, -2, 1, 2, 1)
PAIR_WINDING_BLIND_WORD = (-2, 1, -2, 1, -2, 1)


class ProjectiveCharacterShadowTests(unittest.TestCase):
    def test_projective_line_has_p_plus_one_points(self) -> None:
        self.assertEqual(projective_line(5), (0, 1, 2, 3, 4, None))

    def test_braid_relation_word_acts_as_identity(self) -> None:
        for prime in (3, 5, 7):
            self.assertEqual(
                projective_fixed_count(IDENTITY_RELATION_WORD, prime=prime),
                prime + 1,
            )
            self.assertEqual(
                normalized_projective_character(
                    IDENTITY_RELATION_WORD,
                    prime=prime,
                ),
                1,
            )

    def test_equal_pair_winding_can_have_distinct_characters(self) -> None:
        self.assertEqual(
            pure_pair_winding_vector(IDENTITY_RELATION_WORD),
            pure_pair_winding_vector(PAIR_WINDING_BLIND_WORD),
        )
        self.assertEqual(
            pure_pair_winding_vector(IDENTITY_RELATION_WORD),
            (0, 0, 0),
        )
        self.assertEqual(
            normalized_projective_character(
                PAIR_WINDING_BLIND_WORD,
                prime=3,
            ),
            0,
        )

    def test_character_bound_is_below_exact_total_variation(self) -> None:
        left = {IDENTITY_RELATION_WORD: Fraction(1)}
        right = {PAIR_WINDING_BLIND_WORD: Fraction(1)}
        self.assertEqual(exact_b3_total_variation(left, right), 1)
        self.assertEqual(character_tv_lower_bound(left, right, prime=3), 1)
        self.assertLessEqual(
            character_tv_lower_bound(left, right, prime=5),
            exact_b3_total_variation(left, right),
        )

    def test_expectation_is_exact_for_mixtures(self) -> None:
        law = {
            IDENTITY_RELATION_WORD: Fraction(1, 3),
            PAIR_WINDING_BLIND_WORD: Fraction(2, 3),
        }
        expected = (
            Fraction(1, 3)
            + Fraction(2, 3)
            * normalized_projective_character(
                PAIR_WINDING_BLIND_WORD,
                prime=5,
            )
        )
        self.assertEqual(
            projective_character_expectation(law, prime=5),
            expected,
        )

    def test_invalid_projective_matrix_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            projective_action(((1, 0), (0, 0)), 0, prime=5)


if __name__ == "__main__":
    unittest.main()
