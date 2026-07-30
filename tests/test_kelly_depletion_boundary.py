import importlib.util
import itertools
import math
import sys
import unittest
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "check_kelly_depletion_boundary.py"
)
SPEC = importlib.util.spec_from_file_location(
    "kelly_depletion_boundary",
    MODULE_PATH,
)
checker = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = checker
SPEC.loader.exec_module(checker)


class KellyDepletionBoundaryTests(unittest.TestCase):
    def test_even_money_optimum(self):
        self.assertAlmostEqual(checker.kelly_fraction(2.0 / 3.0), 1.0 / 3.0)
        optimum = checker.kelly_fraction(0.61)
        center = checker.expected_log_growth(0.61, optimum)
        self.assertGreater(center, checker.expected_log_growth(0.61, optimum - 0.01))
        self.assertGreater(center, checker.expected_log_growth(0.61, optimum + 0.01))

    def test_general_odds_optimum(self):
        p = 0.4
        net_odds = 2.0
        expected = (net_odds * p - (1.0 - p)) / net_odds
        self.assertAlmostEqual(checker.kelly_fraction(p, net_odds), expected)

    def test_log_depletion_telescopes_for_every_order(self):
        sizes = (1.0, 2.0, 4.0, 9.0)
        reserve = 1.5
        expected = math.log((reserve + sum(sizes)) / reserve)
        values = [
            checker.log_depletion_cost(order, reserve)
            for order in itertools.permutations(sizes)
        ]
        self.assertTrue(all(abs(value - expected) < 1e-12 for value in values))

    def test_raw_depletion_remains_order_sensitive(self):
        sizes = (1.0, 2.0, 4.0, 9.0)
        reserve = 1.5
        ascending = checker.raw_depletion_cost(sorted(sizes), reserve)
        descending = checker.raw_depletion_cost(
            sorted(sizes, reverse=True),
            reserve,
        )
        self.assertLess(ascending, descending)

    def test_estimated_edge_can_overbet(self):
        true_p = 0.51
        estimated_fraction = checker.kelly_fraction(0.55)
        self.assertLess(
            checker.expected_log_growth(true_p, estimated_fraction),
            0.0,
        )

    def test_full_fixture(self):
        checks, rows = checker.run_checks()
        self.assertEqual(checks["status"], "pass")
        self.assertTrue(rows)


if __name__ == "__main__":
    unittest.main()
