import itertools
import unittest

from src.dependency_ordering import (
    fifo_closure_order,
    lifo_closure_order,
    maximum_retention,
    quadratic_retention,
    retention_times,
    total_retention,
)


class DependencyOrderingTests(unittest.TestCase):
    def test_fifo_and_lifo_retention_vectors(self) -> None:
        self.assertEqual(retention_times(fifo_closure_order(4)), (4, 4, 4, 4))
        self.assertEqual(retention_times(lifo_closure_order(4)), (7, 5, 3, 1))

    def test_total_linear_retention_is_order_invariant(self) -> None:
        for item_count in range(1, 8):
            totals = {
                total_retention(order)
                for order in itertools.permutations(
                    range(1, item_count + 1)
                )
            }
            self.assertEqual(totals, {item_count * item_count})

    def test_fifo_uniquely_minimizes_peak_and_quadratic_cost(self) -> None:
        for item_count in range(1, 8):
            orders = tuple(
                itertools.permutations(range(1, item_count + 1))
            )
            peak_costs = {
                order: maximum_retention(order)
                for order in orders
            }
            quadratic_costs = {
                order: quadratic_retention(order)
                for order in orders
            }
            minimum_peak = min(peak_costs.values())
            minimum_quadratic = min(quadratic_costs.values())
            fifo = fifo_closure_order(item_count)
            self.assertEqual(minimum_peak, item_count)
            self.assertEqual(
                [order for order, cost in peak_costs.items() if cost == minimum_peak],
                [fifo],
            )
            self.assertEqual(minimum_quadratic, item_count**3)
            self.assertEqual(
                [
                    order
                    for order, cost in quadratic_costs.items()
                    if cost == minimum_quadratic
                ],
                [fifo],
            )

    def test_lifo_closed_forms(self) -> None:
        for item_count in range(1, 20):
            lifo = lifo_closure_order(item_count)
            self.assertEqual(maximum_retention(lifo), 2 * item_count - 1)
            self.assertEqual(
                quadratic_retention(lifo),
                item_count * (4 * item_count * item_count - 1) // 3,
            )


if __name__ == "__main__":
    unittest.main()
