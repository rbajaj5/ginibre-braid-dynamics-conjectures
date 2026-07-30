import unittest

from src.hjb_shock_boundary import (
    classical_gradient,
    classical_hjb_residual,
    distributional_flux_jump,
    is_lax_entropy_shock,
    rankine_hugoniot_speed,
    value_function,
)


class HJBShockBoundaryTests(unittest.TestCase):
    def test_value_and_classical_residual_away_from_shock(self) -> None:
        self.assertEqual(value_function(2.0, -3.0), -4.0)
        self.assertEqual(classical_hjb_residual(-1.0), 0.0)
        self.assertEqual(classical_hjb_residual(1.0), 0.0)
        with self.assertRaises(ValueError):
            classical_gradient(0.0)

    def test_stationary_entropy_shock(self) -> None:
        self.assertEqual(rankine_hugoniot_speed(1.0, -1.0), 0.0)
        self.assertTrue(is_lax_entropy_shock(1.0, -1.0))
        self.assertEqual(distributional_flux_jump(1.0, -1.0), 0.0)

    def test_negative_time_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            value_function(-1.0, 0.0)


if __name__ == "__main__":
    unittest.main()
