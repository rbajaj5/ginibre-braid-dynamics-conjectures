import unittest

from src.circular_dyson_path_boundary import (
    FULL_TWIST_B3,
    IDENTITY_B3,
    delaunay_flip_erasure_witnesses,
    endpoint_erasure_witnesses,
    endpoint_rank_signature,
    rank_observation_collides,
    total_exponent_sum,
)


class CircularDysonPathBoundaryTests(unittest.TestCase):
    def test_full_twist_is_pure(self) -> None:
        self.assertEqual(endpoint_rank_signature(FULL_TWIST_B3), (0, 1, 2))

    def test_endpoint_rank_erases_full_twist(self) -> None:
        self.assertTrue(rank_observation_collides(IDENTITY_B3, FULL_TWIST_B3))

    def test_abelianization_retains_full_twist(self) -> None:
        self.assertEqual(total_exponent_sum(IDENTITY_B3), 0)
        self.assertEqual(total_exponent_sum(FULL_TWIST_B3), 6)

    def test_pair_winding_retains_full_twist(self) -> None:
        rows = {row["word_name"]: row for row in endpoint_erasure_witnesses()}
        identity = rows["identity"]
        twist = rows["positive_full_twist"]
        self.assertEqual(
            (
                identity["pair_winding_01"],
                identity["pair_winding_02"],
                identity["pair_winding_12"],
            ),
            (0, 0, 0),
        )
        self.assertEqual(
            (
                twist["pair_winding_01"],
                twist["pair_winding_02"],
                twist["pair_winding_12"],
            ),
            (1, 1, 1),
        )

    def test_nonpure_word_changes_endpoint_rank(self) -> None:
        self.assertNotEqual(endpoint_rank_signature((1,)), (0, 1, 2))

    def test_delaunay_flip_history_erases_rigid_full_twist(self) -> None:
        rows = {
            row["path_name"]: row for row in delaunay_flip_erasure_witnesses()
        }
        stationary = rows["stationary_triangle"]
        rotating = rows["rigid_2pi_rotation"]
        self.assertEqual(stationary["delaunay_edges"], rotating["delaunay_edges"])
        self.assertEqual(stationary["delaunay_flip_count"], 0)
        self.assertEqual(rotating["delaunay_flip_count"], 0)
        self.assertNotEqual(
            stationary["total_exponent_sum"],
            rotating["total_exponent_sum"],
        )


if __name__ == "__main__":
    unittest.main()
