import math
import unittest

from src.ising_boltzmann import (
    compound_poisson_character,
    invert_parity_character_transform,
    one_pair_parity_probabilities,
    parity_character,
    parity_character_transform,
)


class IsingBoltzmannTests(unittest.TestCase):
    def test_character(self) -> None:
        self.assertEqual(parity_character((1, 0, 1), (3, 8, -1)), 1)
        self.assertEqual(parity_character((1, 1, 0), (3, 8, -1)), -1)

    def test_walsh_inversion(self) -> None:
        probabilities = {
            (0, 0): 0.1,
            (0, 1): 0.2,
            (1, 0): 0.3,
            (1, 1): 0.4,
        }
        transform = parity_character_transform(probabilities)
        recovered = invert_parity_character_transform(transform)
        for state, probability in probabilities.items():
            self.assertAlmostEqual(recovered[state], probability)

    def test_single_toggle_decay(self) -> None:
        rate = 0.7
        time = 1.3
        observed = compound_poisson_character(
            (1,),
            {(1,): rate},
            time,
        )
        self.assertAlmostEqual(observed, math.exp(-2.0 * rate * time))

    def test_single_toggle_probabilities(self) -> None:
        even, odd = one_pair_parity_probabilities(0.4, 2.0)
        self.assertAlmostEqual(even + odd, 1.0)
        self.assertAlmostEqual(even - odd, math.exp(-1.6))

    def test_invalid_dimensions(self) -> None:
        with self.assertRaises(ValueError):
            parity_character((1,), (1, 0))


if __name__ == "__main__":
    unittest.main()

