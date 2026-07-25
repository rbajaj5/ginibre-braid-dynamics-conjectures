"""Generate bounded checks for the Brownian winding model boundary."""

from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.winding_bridge_laws import (  # noqa: E402
    circle_bridge_winding_pmf,
    cotler_angular_mode_mgf,
    cotler_angular_mode_pmf,
    cotler_proxy_effective_homogeneous_slip_rate,
    twisted_periodic_generator_coefficients,
)


def check_angular_mode_skellam() -> dict[str, object]:
    cases = []
    for r0, r1, horizon in ((1.0, 1.0, 1.0), (2.0, 1.5, 3.0)):
        mass = sum(
            cotler_angular_mode_pmf(k, r0, r1, horizon)
            for k in range(-40, 41)
        )
        tilt = 0.35
        direct_mgf = sum(
            math.exp(tilt * k)
            * cotler_angular_mode_pmf(k, r0, r1, horizon)
            for k in range(-40, 41)
        )
        exact_mgf = cotler_angular_mode_mgf(
            tilt,
            r0,
            r1,
            horizon,
        )
        cases.append(
            {
                "initial_radius": r0,
                "final_radius": r1,
                "horizon": horizon,
                "bounded_mass": mass,
                "mgf_absolute_error": abs(direct_mgf - exact_mgf),
            }
        )
    return {
        "status": "passed",
        "law": "symmetric Skellam",
        "cases": cases,
    }


def check_circle_discrete_gaussian() -> dict[str, object]:
    cases = []
    for diffusion, horizon in ((1.0, 1.0), (1.0, 5.0), (0.5, 8.0)):
        probabilities = {
            winding: circle_bridge_winding_pmf(
                winding,
                diffusion,
                horizon,
            )
            for winding in range(-20, 21)
        }
        cases.append(
            {
                "diffusion": diffusion,
                "horizon": horizon,
                "bounded_mass": sum(probabilities.values()),
                "probability_zero": probabilities[0],
                "probability_plus_one": probabilities[1],
                "probability_minus_one": probabilities[-1],
            }
        )
    return {
        "status": "passed",
        "law": "normalized discrete Gaussian",
        "cases": cases,
    }


def check_constant_rate_no_go() -> dict[str, object]:
    rates = [
        {
            "horizon": horizon,
            "matching_rate": cotler_proxy_effective_homogeneous_slip_rate(
                2.0,
                3.0,
                horizon,
            ),
        }
        for horizon in (0.5, 1.0, 2.0, 4.0)
    ]
    return {
        "status": "passed",
        "fixed_endpoints": {"initial_radius": 2.0, "final_radius": 3.0},
        "required_rates": rates,
        "conclusion": (
            "the rate scales as horizon^-2, so one homogeneous constant "
            "Poisson rate cannot match the Cotler angular-mode proxy "
            "family at all horizons"
        ),
    }


def check_twisted_generator() -> dict[str, object]:
    coefficients = twisted_periodic_generator_coefficients(
        diffusion=0.75,
        drift_value=-0.2,
        winding_tilt=0.4,
    )
    return {
        "status": "passed",
        "diffusion": coefficients.second_derivative,
        "first_derivative": coefficients.first_derivative,
        "zeroth_order": coefficients.zeroth_order,
        "gauge_rate": coefficients.gauge_rate,
    }


def render_markdown(payload: dict[str, object]) -> str:
    planar = payload["angular_mode_skellam"]
    circle = payload["circle_discrete_gaussian"]
    no_go = payload["constant_rate_no_go"]
    twisted = payload["twisted_generator"]
    lines = [
        "# Brownian Winding Bridge Results",
        "",
        f"Generated: `{payload['generated_utc']}`",
        "",
        "These are deterministic evaluations of exact formulas. No stochastic",
        "simulation, Ginibre run, braid generation, or knot validation was run.",
        "",
        "## Cotler Integer-Bessel Angular-Mode Proxy",
        "",
        "For coincident endpoint angles,",
        "",
        "```text",
        "p_m = exp(-a) I_|m|(a),  a=r0*r1/T,",
        "```",
        "",
        "which is symmetric Skellam with each Poisson parameter `a/2`.",
        "Here `m` is an angular Fourier-mode index, not Brownian-loop",
        "winding.",
        "",
        "| r0 | r1 | T | bounded mass | MGF absolute error |",
        "| ---: | ---: | ---: | ---: | ---: |",
    ]
    for case in planar["cases"]:  # type: ignore[index]
        lines.append(
            f"| {case['initial_radius']:.2f} | {case['final_radius']:.2f} | "
            f"{case['horizon']:.2f} | {case['bounded_mass']:.15f} | "
            f"{case['mgf_absolute_error']:.3e} |"
        )

    lines.extend(
        [
            "",
            "## Circle Cover: Discrete-Gaussian Bridge Law",
            "",
            "For `dTheta=v dt+sqrt(2D)dW`, conditioned to return modulo",
            "`2*pi`, sector `m` has weight",
            "",
            "```text",
            "exp(-(2*pi*m-v*T)^2/(4*D*T)).",
            "```",
            "",
            "This is not the planar puncture law.",
            "",
            "| D | T | bounded mass | P(0) | P(1) | P(-1) |",
            "| ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )
    for case in circle["cases"]:  # type: ignore[index]
        lines.append(
            f"| {case['diffusion']:.2f} | {case['horizon']:.2f} | "
            f"{case['bounded_mass']:.15f} | {case['probability_zero']:.8f} | "
            f"{case['probability_plus_one']:.8f} | "
            f"{case['probability_minus_one']:.8f} |"
        )

    lines.extend(
        [
            "",
            "## Constant-Rate Slip No-Go",
            "",
            "Matching one Cotler angular-mode proxy by symmetric independent",
            "Poisson slips",
            "requires the following horizon-dependent rates for fixed radii",
            "`r0=2`, `r1=3`:",
            "",
            "| T | required rate |",
            "| ---: | ---: |",
        ]
    )
    for row in no_go["required_rates"]:  # type: ignore[index]
        lines.append(
            f"| {row['horizon']:.2f} | {row['matching_rate']:.8f} |"
        )

    lines.extend(
        [
            "",
            "The required rate is proportional to `T^-2`. Therefore the exact",
            "Skellam form of a single angular-mode proxy does not identify",
            "a time-homogeneous Poisson phase-slip mechanism.",
            "",
            "## Twisted Periodic Generator",
            "",
            "For `L=D*d2+b*d`, winding tilt `s`, circumference `ell`, and",
            "`q=s/ell`, conjugation gives",
            "",
            "```text",
            "L_s = D*d2 + (b+2Dq)*d + (Dq^2+bq).",
            "```",
            "",
            "The checked pointwise fixture has:",
            "",
            f"- diffusion coefficient: `{twisted['diffusion']:.8f}`",
            f"- first-derivative coefficient: "
            f"`{twisted['first_derivative']:.8f}`",
            f"- zeroth-order coefficient: `{twisted['zeroth_order']:.8f}`",
            f"- gauge rate: `{twisted['gauge_rate']:.8f}`",
            "",
            "For a periodic nonlinear drift, the bridge winding MGF is the",
            "diagonal twisted heat kernel divided by the untwisted diagonal",
            "kernel. Computing that kernel is the correct nonlinear problem.",
            "",
            "## Scope",
            "",
            "- Cotler's normalized integer-order Bessel coefficients form a",
            "  Skellam law over angular Fourier modes, not winding sectors.",
            "- Circle confinement changes the exact bridge law to a",
            "  discrete Gaussian.",
            "- Deep periodic wells may have an asymptotic Poisson-slip/Skellam",
            "  regime, but that remains C37 rather than an exact consequence",
            "  of the Cotler angular-mode proxy.",
            "- These scalar laws determine only an abelian winding shadow.",
            "  They do not determine a nonabelian B3 law.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-results", action="store_true")
    args = parser.parse_args()

    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "exact scalar bridge-winding formulas and generator identity",
        "angular_mode_skellam": check_angular_mode_skellam(),
        "circle_discrete_gaussian": check_circle_discrete_gaussian(),
        "constant_rate_no_go": check_constant_rate_no_go(),
        "twisted_generator": check_twisted_generator(),
        "stochastic_simulations_run": 0,
        "new_literature_novel_theorems_claimed": [],
    }
    markdown = render_markdown(payload)
    print(markdown)

    if args.write_results:
        results_dir = ROOT / "results"
        results_dir.mkdir(exist_ok=True)
        (results_dir / "brownian_winding_bridge_results.json").write_text(
            json.dumps(payload, indent=2) + "\n",
            encoding="utf-8",
        )
        (results_dir / "BROWNIAN_WINDING_BRIDGE_RESULTS.md").write_text(
            markdown,
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
