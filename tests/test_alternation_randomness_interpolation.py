from __future__ import annotations

from fractions import Fraction
import itertools
import math
import unittest

from src.alternation_randomness_interpolation import (
    endpoint_spin_correlation,
    kl_from_fair_bits,
    path_entropy_bits,
    path_probability,
    ravi_schedule,
)


class AlternationRandomnessInterpolationTests(unittest.TestCase):
    def test_ravi_schedule_has_factorial_correlation(self) -> None:
        for steps in range(0, 10):
            expected = Fraction((-1) ** steps, math.factorial(steps))
            self.assertEqual(
                endpoint_spin_correlation(ravi_schedule(steps)),
                expected,
            )

    def test_path_law_is_normalized_and_complement_symmetric(self) -> None:
        alphas = ravi_schedule(5)
        paths = tuple(itertools.product((0, 1), repeat=6))
        probabilities = {
            path: path_probability(path, alphas) for path in paths
        }
        self.assertEqual(sum(probabilities.values()), 1)
        for path, probability in probabilities.items():
            complement = tuple(1 - bit for bit in path)
            self.assertEqual(probability, probabilities[complement])

    def test_entropy_formula_matches_exact_path_distribution(self) -> None:
        alphas = (Fraction(3, 4), Fraction(1, 2), Fraction(1, 4))
        probabilities = tuple(
            path_probability(path, alphas)
            for path in itertools.product((0, 1), repeat=4)
        )
        enumerated = -sum(
            float(probability) * math.log2(float(probability))
            for probability in probabilities
            if probability
        )
        self.assertAlmostEqual(path_entropy_bits(alphas), enumerated, places=14)

    def test_endpoints_are_alternation_and_uniform_randomness(self) -> None:
        alternating = (Fraction(1),) * 4
        random = (Fraction(0),) * 4
        self.assertEqual(path_probability((0, 1, 0, 1, 0), alternating), Fraction(1, 2))
        self.assertEqual(path_probability((0, 0, 0, 0, 0), alternating), 0)
        for path in itertools.product((0, 1), repeat=5):
            self.assertEqual(path_probability(path, random), Fraction(1, 32))

    def test_kl_identity(self) -> None:
        alphas = ravi_schedule(8)
        self.assertAlmostEqual(
            kl_from_fair_bits(alphas),
            9.0 - path_entropy_bits(alphas),
            places=14,
        )


if __name__ == "__main__":
    unittest.main()
