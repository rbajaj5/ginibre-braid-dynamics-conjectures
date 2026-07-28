import unittest

from src.braid_language_learning import (
    braid_shadow_state,
    enumerate_shadow_image,
    finite_class_failure_upper_bound,
    finite_shadow_membership,
    positive_text_stabilization_index,
    realizable_pac_sample_bound,
    shadow_hypothesis_count,
)


class BraidLanguageLearningTests(unittest.TestCase):
    def test_braid_relation_has_one_shadow_state(self) -> None:
        for prime in (2, 3, 5):
            self.assertEqual(
                braid_shadow_state((1, 2, 1), prime=prime, level=2),
                braid_shadow_state((2, 1, 2), prime=prime, level=2),
            )

    def test_small_shadow_images_are_finite_and_closed(self) -> None:
        for prime, level in ((2, 1), (3, 1), (2, 2)):
            image = enumerate_shadow_image(prime=prime, level=level)
            self.assertGreater(len(image), 1)
            for representative in image.values():
                for letter in (1, -1, 2, -2):
                    self.assertIn(
                        braid_shadow_state(
                            representative + (letter,),
                            prime=prime,
                            level=level,
                        ),
                        image,
                    )

    def test_positive_text_stabilizes_when_all_states_appear(self) -> None:
        states = tuple(
            enumerate_shadow_image(prime=2, level=1).keys()
        )
        text = (states[0], states[0]) + states[1:]
        self.assertEqual(
            positive_text_stabilization_index(states, text),
            len(states) + 1,
        )
        self.assertIsNone(
            positive_text_stabilization_index(states, text[:-1])
        )

    def test_shadow_language_membership(self) -> None:
        accepted = {
            braid_shadow_state((1,), prime=3, level=1),
            braid_shadow_state((2,), prime=3, level=1),
        }
        self.assertTrue(
            finite_shadow_membership(
                (1,),
                accepted,
                prime=3,
                level=1,
            )
        )
        self.assertFalse(
            finite_shadow_membership(
                (),
                accepted,
                prime=3,
                level=1,
            )
        )

    def test_finite_class_pac_bound_meets_union_bound(self) -> None:
        for state_count in (1, 6, 12, 24):
            sample_count = realizable_pac_sample_bound(
                state_count,
                epsilon=0.05,
                delta=0.01,
            )
            self.assertLessEqual(
                finite_class_failure_upper_bound(
                    state_count,
                    sample_count,
                    epsilon=0.05,
                ),
                0.01,
            )

    def test_hypothesis_count(self) -> None:
        self.assertEqual(shadow_hypothesis_count(6), 64)

    def test_invalid_inputs_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            positive_text_stabilization_index(("a",), ("b",))
        with self.assertRaises(ValueError):
            realizable_pac_sample_bound(2, epsilon=0.0, delta=0.1)


if __name__ == "__main__":
    unittest.main()
