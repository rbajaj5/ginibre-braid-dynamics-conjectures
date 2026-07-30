from __future__ import annotations

import itertools
import unittest

from src.dehn_twist_actors import python_braid_word_matrix
from src.dehn_twist_geometric_learning import (
    A_MATRIX,
    B_MATRIX,
    IDENTITY,
    additive_gain,
    anchored_trace_features,
    channel_mixing_intertwiner,
    commutator_word,
    extract_channel_mixing_weights,
    faithful_b3_signature,
    faithful_b3_trace_signature,
    generator_exponent_sums,
    recover_matrix_from_anchored_traces,
)


class DehnTwistGeometricLearningTests(unittest.TestCase):
    def test_four_anchored_traces_recover_arbitrary_integer_matrix(self) -> None:
        for entries in itertools.product(range(-3, 4), repeat=4):
            matrix = ((entries[0], entries[1]), (entries[2], entries[3]))
            recovered = recover_matrix_from_anchored_traces(
                anchored_trace_features(matrix)
            )
            self.assertEqual(recovered, matrix)

    def test_channel_mixing_intertwiner_round_trip(self) -> None:
        weights = ((2, -3, 5), (7, 11, -13))
        layer = channel_mixing_intertwiner(weights)
        self.assertEqual(
            extract_channel_mixing_weights(
                layer,
                input_channels=3,
                output_channels=2,
            ),
            weights,
        )

    def test_nonintertwiner_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            extract_channel_mixing_weights(
                ((1, 1), (0, 1)),
                input_channels=1,
                output_channels=1,
            )

    def test_commutator_is_additively_invisible_but_hyperbolic(self) -> None:
        word = commutator_word()
        self.assertEqual(generator_exponent_sums(word), (0, 0))
        self.assertEqual(additive_gain(word, first_weight=17, second_weight=-4), 0)
        matrix = python_braid_word_matrix(word)
        self.assertEqual(matrix, ((1, 1), (1, 2)))
        self.assertEqual(matrix[0][0] + matrix[1][1], 3)

    def test_exponent_coordinate_repairs_central_fixture(self) -> None:
        central_kernel_word = (1, 2) * 6
        self.assertEqual(python_braid_word_matrix(central_kernel_word), IDENTITY)
        self.assertNotEqual(
            faithful_b3_signature(central_kernel_word),
            faithful_b3_signature(()),
        )
        self.assertEqual(faithful_b3_signature(central_kernel_word)[1], 12)

    def test_trace_signature_respects_braid_relation(self) -> None:
        self.assertEqual(
            faithful_b3_trace_signature((1, 2, 1)),
            faithful_b3_trace_signature((2, 1, 2)),
        )

    def test_generator_features_recover_standard_matrices(self) -> None:
        self.assertEqual(
            recover_matrix_from_anchored_traces(
                anchored_trace_features(A_MATRIX)
            ),
            A_MATRIX,
        )
        self.assertEqual(
            recover_matrix_from_anchored_traces(
                anchored_trace_features(B_MATRIX)
            ),
            B_MATRIX,
        )


if __name__ == "__main__":
    unittest.main()
