import importlib.util
import itertools
import math
import sys
import unittest
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "sequential_depletion_experiment_audit.py"
)
SPEC = importlib.util.spec_from_file_location("sequential_depletion_audit", MODULE_PATH)
audit = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = audit
SPEC.loader.exec_module(audit)


class SequentialDepletionAuditTests(unittest.TestCase):
    def test_small_first_and_large_first_extrema(self):
        loads = [8.0, 2.0, 5.0, 1.0]
        orders = list(itertools.permutations(range(len(loads))))
        costs = [audit.depletion_cost(loads, order, 3.0) for order in orders]
        increasing = tuple(sorted(range(len(loads)), key=loads.__getitem__))
        decreasing = tuple(reversed(increasing))
        self.assertAlmostEqual(
            audit.depletion_cost(loads, increasing, 3.0), min(costs)
        )
        self.assertAlmostEqual(
            audit.depletion_cost(loads, decreasing, 3.0), max(costs)
        )

    def test_majorization_direction(self):
        loads = [1.0, 2.0, 5.0]
        increasing = (0, 1, 2)
        decreasing = (2, 1, 0)
        middle = (1, 0, 2)
        lower = audit.log_depletion_vector(loads, decreasing, 1.0)
        candidate = audit.log_depletion_vector(loads, middle, 1.0)
        upper = audit.log_depletion_vector(loads, increasing, 1.0)
        self.assertTrue(audit.is_majorized_by(lower, candidate))
        self.assertTrue(audit.is_majorized_by(candidate, upper))

    def test_log_cost_is_order_invariant(self):
        loads = [1.0, 3.0, 9.0]
        values = [
            audit.nonlinear_cost(loads, order, 2.0, 0.0)
            for order in itertools.permutations(range(3))
        ]
        self.assertLess(max(values) - min(values), 1e-12)

    def test_network_context_reversal(self):
        first = (4.0, 1.0)
        second = (1.0, 3.0)
        self.assertGreater(
            audit.network_swap_delta(first, second, (1.0, 1.0)), 0.0
        )
        self.assertLess(
            audit.network_swap_delta(first, second, (10.0, 1.0)), 0.0
        )

    def test_theorem_suite(self):
        results = audit.run_theorem_checks(seed=17)
        self.assertTrue(results)
        self.assertTrue(all(result["status"] == "pass" for result in results))
        self.assertTrue(all(math.isfinite(float(result["trials"])) for result in results))


if __name__ == "__main__":
    unittest.main()
