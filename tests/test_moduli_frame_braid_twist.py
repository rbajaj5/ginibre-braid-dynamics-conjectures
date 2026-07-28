import importlib.util
import sys
import unittest
from pathlib import Path


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "check_moduli_frame_braid_twist.py"
)
SPEC = importlib.util.spec_from_file_location(
    "moduli_frame_braid_twist",
    MODULE_PATH,
)
checker = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = checker
SPEC.loader.exec_module(checker)


class ModuliFrameBraidTwistTests(unittest.TestCase):
    def test_full_twist_word_statistics(self):
        for strand_count in range(2, 10):
            word = checker.full_twist_word(strand_count)
            self.assertEqual(len(word), strand_count * (strand_count - 1))
            self.assertEqual(
                set(word),
                set(range(1, strand_count)),
            )

    def test_b3_burau_full_twist_is_scalar_and_central(self):
        full_twist = checker.burau_b3_word(checker.full_twist_word(3))
        self.assertEqual(full_twist, ((8, 0), (0, 8)))
        for generator in (1, 2):
            matrix = checker.burau_b3_word((generator,))
            self.assertEqual(
                checker.matrix_multiply(full_twist, matrix),
                checker.matrix_multiply(matrix, full_twist),
            )

    def test_rotation_stretch_loop_adds_uniform_pair_winding(self):
        points = (
            complex(-1.0, -0.4),
            complex(0.8, -0.7),
            complex(1.2, 1.0),
            complex(-0.5, 1.4),
        )
        rows = checker.pair_winding_rows(
            points,
            winding=2,
            stretch_amplitude=0.8,
            steps=1024,
        )
        self.assertEqual(len(rows), 6)
        self.assertTrue(
            all(abs(row["measured_pair_winding"] - 2.0) < 1e-10 for row in rows)
        )
        self.assertTrue(all(row["minimum_pair_distance"] > 0 for row in rows))

    def test_full_fixture(self):
        summary, rows = checker.run_checks()
        self.assertEqual(summary["status"], "pass")
        self.assertTrue(rows)


if __name__ == "__main__":
    unittest.main()
