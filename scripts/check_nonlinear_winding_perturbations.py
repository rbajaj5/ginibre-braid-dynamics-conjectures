"""Write deterministic fixtures for nonlinear winding-perturbation bounds."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.winding_perturbation_bounds import (  # noqa: E402
    bounded_gibbs_bounds,
    cauchy_winding_cell_probability,
    cauchy_winding_cell_tail_constant,
    first_order_sector_log_ratio,
    quartic_ou_bridge_log_weight,
)


def main() -> None:
    output_dir = ROOT / "results"
    output_dir.mkdir(exist_ok=True)

    epsilon = 0.2
    oscillation = 3.0
    bounds = bounded_gibbs_bounds(epsilon, oscillation)

    scale = 1.7
    tail_constant = cauchy_winding_cell_tail_constant(scale)
    tail_rows = []
    for winding in (10, 50, 100, 500, 1000):
        probability = cauchy_winding_cell_probability(winding, scale)
        tail_rows.append(
            {
                "winding": winding,
                "cell_probability": probability,
                "scaled_probability": winding * winding * probability,
                "tail_constant": tail_constant,
            }
        )

    quartic_weight = quartic_ou_bridge_log_weight(
        epsilon=0.1,
        mass=0.3,
        quartic_strength=2.0,
        integral_radius_squared=4.0,
        integral_radius_fourth=6.0,
        integral_radius_sixth=10.0,
    )

    payload = {
        "bounded_gibbs_fixture": {
            "epsilon": epsilon,
            "energy_oscillation": oscillation,
            **bounds.__dict__,
            "linear_log_ratio_example": first_order_sector_log_ratio(
                epsilon,
                conditional_energy_mean=5.0,
                unconditional_energy_mean=3.0,
            ),
        },
        "yor_cauchy_cell_tail_fixture": {
            "cauchy_scale": scale,
            "rows": tail_rows,
            "interpretation": (
                "the conditional Cauchy cell has inverse-square mass; "
                "mixing these cells in Yor's lace representation preserves "
                "the inverse-square winding tail"
            ),
        },
        "quartic_ou_girsanov_fixture": {
            "log_weight": quartic_weight,
            "formula": (
                "epsilon*kappa*(2*I2-mass*I4)"
                "-epsilon^2*kappa^2*I6/2"
            ),
        },
    }

    json_path = output_dir / "nonlinear_winding_perturbation_results.json"
    json_path.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Nonlinear Winding Perturbation Checks",
        "",
        "These are deterministic regression fixtures for proved formulas, not",
        "simulations and not evidence for a new stochastic limit theorem.",
        "",
        "## Bounded Gibbs Reweighting",
        "",
        f"- `epsilon={epsilon}`",
        f"- `osc(A)={oscillation}`",
        (
            "- winding-sector likelihood ratio interval: "
            f"`[{bounds.likelihood_ratio_lower:.12g}, "
            f"{bounds.likelihood_ratio_upper:.12g}]`"
        ),
        f"- path KL upper bound: `{bounds.path_kl_upper:.12g}`",
        f"- winding TV upper bound: `{bounds.winding_tv_upper:.12g}`",
        (
            "- first-order log-PMF remainder bound: "
            f"`{bounds.log_pmf_linearization_remainder:.12g}`"
        ),
        "",
        "## Yor Cauchy-Cell Tail",
        "",
        "| k | cell probability | k^2 times probability | limit |",
        "| ---: | ---: | ---: | ---: |",
    ]
    for row in tail_rows:
        lines.append(
            "| {winding} | {cell_probability:.12g} | "
            "{scaled_probability:.12g} | {tail_constant:.12g} |".format(
                **row
            )
        )
    lines.extend(
        [
            "",
            "The inverse-square cell tail is incompatible with a Skellam",
            "winding law. It is the local analytic mechanism behind the",
            "infinite variance of point-puncture Brownian-loop winding.",
            "",
            "## Quartic OU Bridge Score",
            "",
            f"- fixture log weight: `{quartic_weight:.12g}`",
            (
                "- formula: "
                "`epsilon*kappa*(2*I2-mass*I4)"
                "-epsilon^2*kappa^2*I6/2`"
            ),
            "",
        ]
    )
    markdown_path = (
        output_dir / "NONLINEAR_WINDING_PERTURBATION_RESULTS.md"
    )
    markdown_path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
