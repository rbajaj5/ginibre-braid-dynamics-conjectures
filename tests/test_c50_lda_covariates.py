from __future__ import annotations

import numpy as np
import pytest

from scripts.analyze_c50_lda_covariates import (
    clr_transform,
    helmert_ilr_basis,
    ilr_transform,
    quantile_edges,
    quantile_token,
    squared_mahalanobis,
)


def test_helmert_basis_spans_zero_sum_subspace() -> None:
    basis = helmert_ilr_basis(5)
    assert basis.shape == (4, 5)
    assert basis @ np.ones(5) == pytest.approx(np.zeros(4))
    assert basis @ basis.T == pytest.approx(np.eye(4))


def test_ilr_isometry_matches_clr_distance() -> None:
    proportions = np.asarray(
        [
            [0.1, 0.2, 0.3, 0.4],
            [0.4, 0.3, 0.2, 0.1],
        ]
    )
    ilr = ilr_transform(proportions)
    clr = clr_transform(proportions)
    assert np.linalg.norm(ilr[0] - ilr[1]) == pytest.approx(
        np.linalg.norm(clr[0] - clr[1])
    )


def test_raw_simplex_covariance_is_singular() -> None:
    proportions = np.asarray(
        [
            [0.1, 0.2, 0.7],
            [0.2, 0.3, 0.5],
            [0.5, 0.2, 0.3],
            [0.3, 0.4, 0.3],
        ]
    )
    covariance = np.cov(proportions, rowvar=False)
    assert covariance @ np.ones(3) == pytest.approx(np.zeros(3), abs=1e-12)
    assert np.linalg.matrix_rank(covariance, tol=1e-12) <= 2


def test_shrunk_mahalanobis_is_finite() -> None:
    values = np.asarray(
        [
            [-2.0, 0.2],
            [-1.0, -0.1],
            [0.0, 0.0],
            [1.0, 0.1],
            [2.0, -0.2],
        ]
    )
    distances, estimator = squared_mahalanobis(values)
    assert np.all(np.isfinite(distances))
    assert np.all(distances >= 0)
    assert 0 <= estimator.shrinkage_ <= 1


def test_quantile_tokens_are_stable() -> None:
    values = [0.0, 1.0, 2.0, 3.0, 4.0]
    edges = quantile_edges(values)
    tokens = [quantile_token("x", value, edges) for value in values]
    assert tokens[0] == "x_q1"
    assert tokens[-1] == "x_q5"
    assert tokens == sorted(tokens)

