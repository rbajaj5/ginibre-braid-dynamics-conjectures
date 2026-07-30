"""Generate exact score-feedback stability and exposure-correction fixtures."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import sys

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.score_feedback_dynamics import (  # noqa: E402
    inverse_propensity_coordinate_variance,
    inverse_propensity_expected_centered_drift,
    symmetric_mode_is_locally_stable,
    symmetric_mode_multiplier,
)


OUTPUT_DIR = ROOT / "results" / "score_feedback_stability"


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def graph_laplacian(name: str, size: int) -> np.ndarray:
    adjacency = np.zeros((size, size), dtype=float)
    if name == "path":
        for index in range(size - 1):
            adjacency[index, index + 1] = adjacency[index + 1, index] = 1.0
    elif name == "cycle":
        for index in range(size):
            adjacency[index, (index + 1) % size] = 1.0
            adjacency[(index + 1) % size, index] = 1.0
    elif name == "complete":
        adjacency[:] = 1.0
        np.fill_diagonal(adjacency, 0.0)
    else:
        raise ValueError(f"unknown graph family: {name}")
    return np.diag(adjacency.sum(axis=1)) - adjacency


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    local_rows: list[dict[str, object]] = []
    for agent_count in (2, 3, 4, 8):
        for beta in (0.25, 0.5, 1.0, 2.0, 4.0):
            for decay in (0.1, 0.25, 0.5):
                parameters = {
                    "agent_count": agent_count,
                    "beta": beta,
                    "reward": 1.0,
                    "decay": decay,
                }
                multiplier = symmetric_mode_multiplier(**parameters)
                local_rows.append(
                    {
                        "agent_count": agent_count,
                        "beta": beta,
                        "reward": 1.0,
                        "decay": decay,
                        "reinforcement_gain": beta / agent_count,
                        "jacobian_multiplier": multiplier,
                        "locally_stable": symmetric_mode_is_locally_stable(
                            **parameters
                        ),
                        "closed_form_boundary": "decay > reward*beta/agent_count",
                    }
                )

    network_rows: list[dict[str, object]] = []
    size = 8
    for graph_name in ("path", "cycle", "complete"):
        eigenvalues = np.linalg.eigvalsh(graph_laplacian(graph_name, size))
        for mode_index, eigenvalue in enumerate(eigenvalues[1:], start=2):
            parameters = {
                "agent_count": size,
                "beta": 2.0,
                "reward": 1.0,
                "decay": 0.3,
                "diffusion": 0.1,
                "laplacian_eigenvalue": float(eigenvalue),
            }
            network_rows.append(
                {
                    "graph": graph_name,
                    "agent_count": size,
                    "mode_index": mode_index,
                    "laplacian_eigenvalue": float(eigenvalue),
                    "jacobian_multiplier": symmetric_mode_multiplier(**parameters),
                    "locally_stable": symmetric_mode_is_locally_stable(
                        **parameters
                    ),
                }
            )

    ips_rows: list[dict[str, object]] = []
    for probability in (0.5, 0.1, 0.01, 0.001):
        ips_rows.append(
            {
                "selection_probability": probability,
                "agent_count": 10,
                "reward": 1.0,
                "expected_centered_drift": max(
                    map(
                        abs,
                        inverse_propensity_expected_centered_drift(
                            (probability, 1.0 - probability),
                            reward=1.0,
                        ),
                    )
                ),
                "coordinate_variance": inverse_propensity_coordinate_variance(
                    probability,
                    agent_count=10,
                    reward=1.0,
                ),
            }
        )

    write_csv(OUTPUT_DIR / "local_stability_grid.csv", local_rows)
    write_csv(OUTPUT_DIR / "network_mode_stability.csv", network_rows)
    write_csv(OUTPUT_DIR / "inverse_propensity_tradeoff.csv", ips_rows)

    audit = {
        "simulation_used": False,
        "cuda_used": False,
        "reason_cuda_not_used": "closed-form Jacobian and small exact spectra",
        "theorem_status": "exact_elementary_corollary_of_softmax_jacobian",
        "novelty_status": "not_claimed; reinforcement and exposure feedback are established literatures",
        "social_credit_system_implemented": False,
        "person_level_scoring_recommended": False,
        "sources": [
            "https://proceedings.mlr.press/v81/ensign18a.html",
            "https://proceedings.mlr.press/v139/gupta21c.html",
            "https://proceedings.mlr.press/v202/taori23a.html",
            "https://proceedings.mlr.press/v124/tabibian20a.html",
        ],
    }
    (OUTPUT_DIR / "score_feedback_audit.json").write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )

    unstable = sum(not bool(row["locally_stable"]) for row in local_rows)
    report = f"""# Score Feedback Stability Boundary

## Why this belongs here

This is not a social-credit implementation and does not assign worth to
people. It audits a narrower mechanism already present in research queues:
historical scores influence future exposure, and future exposure generates
the evidence used to update those scores.

## Exact local result

For `n` equal-merit agents, let allocation be

```text
p_i(s) = exp(beta*s_i) / sum_j exp(beta*s_j)
```

and update centered scores in expectation by

```text
F(s) = (1-delta)s + r(p(s) - 1/n).
```

On every zero-sum perturbation at the symmetric state, the Jacobian
multiplier is

```text
1 - delta + r*beta/n.
```

For `0 <= delta <= 1`, local asymptotic stability therefore requires

```text
delta > r*beta/n.
```

Without sufficient forgetting, a small accidental lead is amplified despite
equal underlying merit. The finite parameter grid contains **{unstable}**
unstable settings out of **{len(local_rows)}**.

For two agents with score difference `d`, the exact expected map is

```text
d_next = (1-delta)d + r*tanh(beta*d/2).
```

## Graph-spectral extension

If scores also diffuse over an interaction graph with Laplacian `L` and
strength `gamma`, the Jacobian multiplier on a nonconstant eigenmode with
eigenvalue `lambda_k` is

```text
1 - delta - gamma*lambda_k + r*beta/n.
```

Every nonconstant mode must have absolute multiplier below one. This turns
the feedback audit into a spectral condition, but graph coloring itself has
no fairness implication. A proper coloring can schedule noninterfering
audits; it cannot validate the score.

## Exposure correction

An inverse-propensity update

```text
r * 1{{I=i}} / (n*p_i)
```

has zero expected centered drift for equal-merit agents. Its coordinate
variance is

```text
r^2 * (1/p_i - 1) / n^2,
```

so eliminating exposure bias creates a variance penalty for rarely selected
agents. Logged propensities, probability floors, decay, and independent
evaluation are therefore complementary controls.

## Research-queue consequence

Agent or conjecture rankings should route work, not become durable judgments.
When prior rank controls GPU time, an uncorrected allocator can manufacture
the evidence hierarchy it later cites. The safe design is to keep scores
task-specific, decay them, reserve exploration mass, log selection
probabilities, and evaluate discoveries independently of the allocator.

## Literature boundary

The local Jacobian calculation is elementary. No novelty claim is made for
the general feedback-loop phenomenon. The report is aligned with published
work on runaway allocation feedback, exposure correction, data feedback, and
consequential ranking:

- Ensign et al. (2018): https://proceedings.mlr.press/v81/ensign18a.html
- Gupta et al. (2021): https://proceedings.mlr.press/v139/gupta21c.html
- Taori and Hashimoto (2023):
  https://proceedings.mlr.press/v202/taori23a.html
- Tabibian et al. (2020):
  https://proceedings.mlr.press/v124/tabibian20a.html
"""
    (OUTPUT_DIR / "SCORE_FEEDBACK_STABILITY_REPORT.md").write_text(
        report,
        encoding="utf-8",
    )
    print(f"wrote score-feedback stability audit to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
