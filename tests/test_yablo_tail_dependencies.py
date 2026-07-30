import unittest

from src.yablo_tail_dependencies import (
    all_false_limit_constraint,
    coordinate_values,
    exhaustive_fixed_points,
    finite_fixed_point,
    finite_tail_operator,
    is_finite_fixed_point,
    restrictions_are_compatible,
)


class YabloTailDependencyTests(unittest.TestCase):
    def test_closed_form_fixed_point(self) -> None:
        for length in range(1, 9):
            state = finite_fixed_point(length)
            self.assertTrue(is_finite_fixed_point(state))
            self.assertEqual(finite_tail_operator(state), state)

    def test_fixed_point_is_unique_by_exhaustion(self) -> None:
        for length in range(1, 9):
            self.assertEqual(
                exhaustive_fixed_points(length),
                (finite_fixed_point(length),),
            )

    def test_adjacent_horizons_are_not_restriction_compatible(self) -> None:
        for length in range(1, 9):
            self.assertFalse(restrictions_are_compatible(length, length + 1))

    def test_each_coordinate_is_eventually_false(self) -> None:
        for index in range(6):
            values = coordinate_values(index, range(index + 1, index + 6))
            self.assertTrue(values[0])
            self.assertTrue(all(not value for value in values[1:]))

    def test_coordinatewise_limit_violates_every_equation(self) -> None:
        for index in range(10):
            left, right = all_false_limit_constraint(index)
            self.assertNotEqual(left, right)

    def test_invalid_horizons_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            finite_fixed_point(0)
        with self.assertRaises(ValueError):
            restrictions_are_compatible(2, 2)
        with self.assertRaises(ValueError):
            coordinate_values(2, [2])


if __name__ == "__main__":
    unittest.main()
