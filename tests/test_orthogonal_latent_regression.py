import importlib.util
import sys
import unittest
from pathlib import Path

import numpy as np


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "check_orthogonal_latent_regression.py"
)
SPEC = importlib.util.spec_from_file_location(
    "orthogonal_latent_regression",
    MODULE_PATH,
)
checker = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = checker
SPEC.loader.exec_module(checker)


class OrthogonalLatentRegressionTests(unittest.TestCase):
    def test_left_nullspace_handles_rank_deficiency(self):
        column = np.arange(1.0, 7.0)
        design = np.column_stack((column, 2.0 * column))
        basis, rank = checker.left_nullspace_basis(design)
        self.assertEqual(rank, 1)
        self.assertEqual(basis.shape, (6, 5))
        self.assertLess(np.linalg.norm(design.T @ basis), 1e-10)

    def test_projection_matches_nullspace_basis(self):
        design = np.column_stack(
            (np.ones(8), np.linspace(-1.0, 1.0, 8))
        )
        values = np.arange(8.0)
        projected = checker.orthogonal_projection(design, values)
        basis, _ = checker.left_nullspace_basis(design)
        self.assertTrue(np.allclose(projected, basis @ basis.T @ values))
        self.assertLess(np.linalg.norm(design.T @ projected), 1e-10)

    def test_gibbs_covariance_is_nonsingular_in_gamma_coordinates(self):
        design = np.column_stack(
            (np.ones(7), np.linspace(-1.0, 1.0, 7))
        )
        beta = np.array([1.0, -0.5])
        response = design @ beta
        basis, mean, covariance = checker.gaussian_gibbs_moments(
            design,
            response,
            beta,
            sigma=0.5,
            tau=2.0,
        )
        self.assertEqual(mean.shape, (basis.shape[1],))
        self.assertTrue(np.all(np.linalg.eigvalsh(covariance) > 0))
        self.assertTrue(np.allclose(mean, 0.0))

    def test_full_fixture(self):
        result = checker.run_checks(seed=31)
        self.assertEqual(result["status"], "pass")
        self.assertTrue(result["right_nullspace_is_wrong_for_alpha"])


if __name__ == "__main__":
    unittest.main()
