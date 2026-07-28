#!/usr/bin/env python3
"""Check the nullspace parameterization for an orthogonal latent effect.

This is a deterministic linear-algebra fixture, not an MCMC experiment.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def matrix_rank_from_singular_values(
    singular_values: np.ndarray,
    shape: tuple[int, int],
    relative_tolerance: float | None = None,
) -> int:
    if singular_values.size == 0:
        return 0
    if relative_tolerance is None:
        relative_tolerance = (
            max(shape) * np.finfo(singular_values.dtype).eps
        )
    threshold = relative_tolerance * singular_values[0]
    return int(np.count_nonzero(singular_values > threshold))


def left_nullspace_basis(
    design: np.ndarray,
    relative_tolerance: float | None = None,
) -> tuple[np.ndarray, int]:
    """Return an orthonormal basis for ker(design.T) and the design rank."""
    design = np.asarray(design, dtype=float)
    if design.ndim != 2:
        raise ValueError("design must be a two-dimensional matrix")
    left_vectors, singular_values, _ = np.linalg.svd(
        design, full_matrices=True
    )
    rank = matrix_rank_from_singular_values(
        singular_values,
        design.shape,
        relative_tolerance,
    )
    return left_vectors[:, rank:], rank


def orthogonal_projection(
    design: np.ndarray,
    values: np.ndarray,
) -> np.ndarray:
    """Project one or more n-vectors onto ker(design.T)."""
    design = np.asarray(design, dtype=float)
    values = np.asarray(values, dtype=float)
    coefficients = np.linalg.lstsq(design, values, rcond=None)[0]
    return values - design @ coefficients


def gaussian_gibbs_moments(
    design: np.ndarray,
    response: np.ndarray,
    beta: np.ndarray,
    sigma: float,
    tau: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return Z, posterior mean, and covariance for gamma in alpha=Z gamma."""
    if sigma <= 0 or tau <= 0:
        raise ValueError("sigma and tau must be positive")
    basis, _ = left_nullspace_basis(design)
    latent_dimension = basis.shape[1]
    precision = (
        basis.T @ basis / sigma**2
        + np.eye(latent_dimension) / tau**2
    )
    covariance = np.linalg.inv(precision)
    residual = np.asarray(response, dtype=float) - design @ beta
    mean = covariance @ basis.T @ residual / sigma**2
    return basis, mean, covariance


def run_checks(seed: int = 20260728) -> dict[str, object]:
    rng = np.random.default_rng(seed)
    sample_count = 12
    predictor_count = 4
    design = np.column_stack(
        (
            np.ones(sample_count),
            np.linspace(-1.0, 1.0, sample_count),
            rng.normal(size=sample_count),
            rng.normal(size=sample_count),
        )
    )

    basis, rank = left_nullspace_basis(design)
    expected_latent_dimension = sample_count - rank
    projector = basis @ basis.T
    gamma = rng.normal(size=expected_latent_dimension)
    alpha = basis @ gamma

    beta = np.array([1.5, -0.25, 0.75, 0.4])
    response = design @ beta + alpha
    recovered_beta = np.linalg.lstsq(design, response, rcond=None)[0]

    raw = rng.normal(size=sample_count)
    projected = orthogonal_projection(design, raw)
    basis_projection = projector @ raw

    sigma = 0.7
    tau = 1.3
    gibbs_basis, posterior_mean, posterior_covariance = gaussian_gibbs_moments(
        design,
        response,
        beta,
        sigma,
        tau,
    )
    expected_variance = 1.0 / (sigma**-2 + tau**-2)

    _, singular_values, right_vectors_transposed = np.linalg.svd(
        design,
        full_matrices=True,
    )
    right_rank = matrix_rank_from_singular_values(
        singular_values,
        design.shape,
    )
    right_nullspace = right_vectors_transposed[right_rank:].T

    tolerances = {
        "orthogonality": float(np.linalg.norm(design.T @ alpha)),
        "basis_orthonormality": float(
            np.linalg.norm(
                basis.T @ basis - np.eye(expected_latent_dimension)
            )
        ),
        "projector_idempotence": float(
            np.linalg.norm(projector @ projector - projector)
        ),
        "projector_symmetry": float(np.linalg.norm(projector.T - projector)),
        "projection_formula_agreement": float(
            np.linalg.norm(projected - basis_projection)
        ),
        "fixed_effect_recovery": float(np.linalg.norm(recovered_beta - beta)),
        "gibbs_basis_agreement": float(np.linalg.norm(gibbs_basis - basis)),
        "gibbs_covariance_closed_form": float(
            np.linalg.norm(
                posterior_covariance
                - expected_variance * np.eye(expected_latent_dimension)
            )
        ),
    }
    threshold = 1e-10
    status = "pass" if max(tolerances.values()) < threshold else "fail"

    return {
        "status": status,
        "seed": seed,
        "design_shape": list(design.shape),
        "design_rank": rank,
        "left_nullspace_shape": list(basis.shape),
        "right_nullspace_shape": list(right_nullspace.shape),
        "right_nullspace_is_wrong_for_alpha": (
            right_nullspace.shape[0] != sample_count
        ),
        "posterior_mean_norm": float(np.linalg.norm(posterior_mean)),
        "expected_scalar_posterior_variance": expected_variance,
        "numerical_errors": tolerances,
        "claim_scope": (
            "deterministic linear-algebra fixture; no posterior braid analysis"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "results/orthogonal_latent_regression/verification.json"
        ),
    )
    parser.add_argument("--seed", type=int, default=20260728)
    args = parser.parse_args()

    result = run_checks(args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))
    if result["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
