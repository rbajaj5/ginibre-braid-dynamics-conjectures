from __future__ import annotations

import unittest

from src.almost_periodic_braid_shadows import (
    all_vectors,
    average_over_subspace,
    block_pair_winding_shadow,
    correlation_with_indicator,
    indicator_set,
    normalized_set_convolution,
    span,
)
from src.dehn_twist_actors import (
    python_braid_word_matrix,
    torus_mapping_class_type,
)


class AlmostPeriodicBraidShadowTests(unittest.TestCase):
    def test_block_pair_winding_shadow(self) -> None:
        self.assertEqual(
            block_pair_winding_shadow(((1, 1), (2, 2)), 5),
            (1, 0, 0, 0, 0, 1),
        )

    def test_exact_cylinder_almost_period(self) -> None:
        prime = 3
        group = all_vectors(prime, 4)
        subspace = span(((1, 0, 0, 0), (0, 1, 0, 0)), prime)
        first = indicator_set(group, lambda x: (x[2] + x[3]) % prime == 0)
        second = indicator_set(group, lambda x: x[2] in (0, 1))
        target = indicator_set(group, lambda x: (x[2] + 2 * x[3]) % prime == 0)
        convolution = normalized_set_convolution(
            first,
            second,
            group=group,
            prime=prime,
        )
        averaged = average_over_subspace(
            convolution,
            subspace,
            group=group,
            prime=prime,
        )
        self.assertEqual(averaged, convolution)
        self.assertEqual(
            correlation_with_indicator(
                averaged,
                target,
                group_size=len(group),
            ),
            correlation_with_indicator(
                convolution,
                target,
                group_size=len(group),
            ),
        )

    def test_pair_winding_shadow_misses_pure_commutator(self) -> None:
        word = (1, 1, 2, 2, -1, -1, -2, -2)
        self.assertEqual(block_pair_winding_shadow((word,), 5), (0, 0, 0))
        matrix = python_braid_word_matrix(word)
        self.assertEqual(matrix, ((13, 8), (8, 5)))
        self.assertEqual(
            torus_mapping_class_type(matrix),
            "hyperbolic_pseudo_anosov_shadow",
        )

    def test_composite_modulus_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            all_vectors(4, 2)


if __name__ == "__main__":
    unittest.main()
