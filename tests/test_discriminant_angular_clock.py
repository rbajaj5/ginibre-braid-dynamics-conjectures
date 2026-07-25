import math
import unittest

from src.discriminant_angular_clock import (
    braid_exponent_tail_bound,
    discriminant_angular_clock_rate,
    ou_log_discriminant_drift,
    overlap_quadratic_form,
    vandermonde_log_gradient,
    vandermonde_scaling_identity,
)


class DiscriminantAngularClockTests(unittest.TestCase):
    def setUp(self):
        self.eigenvalues = (0j, 1 + 1j, -2 + 0.5j)

    def test_vandermonde_scaling_identity(self):
        actual = vandermonde_scaling_identity(self.eigenvalues)
        expected = len(self.eigenvalues) * (len(self.eigenvalues) - 1) / 2
        self.assertAlmostEqual(actual.real, expected)
        self.assertAlmostEqual(actual.imag, 0.0)

    def test_gradient_rejects_collision(self):
        with self.assertRaises(ValueError):
            vandermonde_log_gradient((0j, 0j))

    def test_overlap_form_is_nonnegative(self):
        gradient = vandermonde_log_gradient(self.eigenvalues)
        identity = (
            (1, 0, 0),
            (0, 1, 0),
            (0, 0, 1),
        )
        actual = overlap_quadratic_form(gradient, identity)
        expected = sum(abs(value) ** 2 for value in gradient)
        self.assertAlmostEqual(actual, expected)

    def test_two_particle_discriminant_clock_is_four_pair_clocks(self):
        gap = 2 - 1j
        eigenvalues = (gap, 0j)
        identity = ((1, 0), (0, 1))
        discriminant_rate = discriminant_angular_clock_rate(
            matrix_size=2,
            eigenvalues=eigenvalues,
            overlap=identity,
        )
        pair_rate = 1.0 / (2.0 * abs(gap) ** 2)
        self.assertAlmostEqual(discriminant_rate, 4.0 * pair_rate)

    def test_ou_discriminant_drift_is_real_scaling_drift(self):
        self.assertAlmostEqual(
            ou_log_discriminant_drift(matrix_size=3, mass=0.7),
            -4.2,
        )

    def test_tail_bound_matches_formula_and_decreases(self):
        one = braid_exponent_tail_bound(
            exponent_threshold=1,
            clock_cap=4.0,
        )
        two = braid_exponent_tail_bound(
            exponent_threshold=2,
            clock_cap=4.0,
        )
        self.assertAlmostEqual(one, 2.0 * math.exp(-math.pi**2 / 2.0))
        self.assertLess(two, one)


if __name__ == "__main__":
    unittest.main()
