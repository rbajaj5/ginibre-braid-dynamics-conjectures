"""Generate a bounded transfer audit for Bourgade-Huang loop equations."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.loop_equation_transfer_gate import (  # noqa: E402
    beta_two_scalar_monodromy_gate,
    branch_factor_requirement_rows,
    exact_loop_contraction_fixture,
    exact_resolvent_fixture,
    ensemble_loop_route_rows,
    transfer_requirement_rows,
)


OUTPUT_DIR = ROOT / "results" / "bourgade_huang_loop_equation_gate"


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fixture = exact_resolvent_fixture()
    contraction_fixture = exact_loop_contraction_fixture()
    requirements = transfer_requirement_rows()
    beta_two_gate = beta_two_scalar_monodromy_gate()
    branch_requirements = branch_factor_requirement_rows()
    ensemble_routes = ensemble_loop_route_rows()

    write_csv(
        OUTPUT_DIR / "exact_resolvent_identity_checks.csv",
        [fixture],
    )
    write_csv(
        OUTPUT_DIR / "exact_loop_contraction_checks.csv",
        [contraction_fixture],
    )
    write_csv(
        OUTPUT_DIR / "loop_equation_requirement_matrix.csv",
        requirements,
    )
    write_csv(
        OUTPUT_DIR / "beta_two_scalar_monodromy_gate.csv",
        [beta_two_gate],
    )
    write_csv(
        OUTPUT_DIR / "branch_factor_requirement_matrix.csv",
        branch_requirements,
    )
    write_csv(
        OUTPUT_DIR / "ensemble_loop_equation_routes.csv",
        ensemble_routes,
    )

    exact_checks = (
        "first_derivative_inverse_equation_zero",
        "second_derivative_inverse_equation_zero",
        "woodbury_matches_direct_inverse",
        "normalized_trace_derivative_matches",
    )
    exact_gate_passed = all(bool(fixture[key]) for key in exact_checks)
    contraction_checks = (
        "ordered_sum_matches_m2_plus_trace_g2",
        "all_normalized_trace_entry_derivatives_match",
        "divided_difference_identity_matches",
    )
    exact_contraction_gate_passed = all(
        bool(contraction_fixture[key])
        for key in contraction_checks
    )
    audit = {
        "source": {
            "title": "Loop Equations Characterize Random Matrix Statistics",
            "authors": ["Paul Bourgade", "Jiaoyang Huang"],
            "arxiv": "2607.07617",
            "version_reviewed": "v1",
            "submitted": "2026-07-08",
            "full_text_snapshot_sha256": (
                "7cc5c91f714a4ff575d5590163996fded8befd6ce968d154137148417f6ddf6e"
            ),
        },
        "exact_finite_matrix_gate_passed": exact_gate_passed,
        "exact_loop_contraction_gate_passed": (
            exact_contraction_gate_passed
        ),
        "beta_two_scalar_monodromy_gate": (
            beta_two_gate["scalar_collision_monodromy"]
        ),
        "transfer_status": "blocked_for_nonnormal_braid_law",
        "paper_theorem_reproved": False,
        "ginibre_universality_inferred": False,
        "braid_law_inferred": False,
        "branch_factor_interpreted_as_braid_generator": False,
        "four_color_connection_inferred": False,
        "simulation_used": False,
        "gpu_used": False,
        "artifact_role": (
            "transcription check and hypothesis inventory, not theorem verification"
        ),
    }
    (OUTPUT_DIR / "loop_equation_gate_audit.json").write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )

    missing_count = sum(
        row["nonnormal_ginibre_braid_status"]
        == "missing_or_requires_reformulation"
        for row in requirements
    )
    report = f"""# Bourgade-Huang Loop-Equation Transfer Gate

## Verdict

The exact finite-matrix gate **{"passes" if exact_gate_passed else "fails"}**.
The exact loop-contraction gate
**{"passes" if exact_contraction_gate_passed else "fails"}**.
The transfer to a nonnormal Ginibre braid law is
**blocked_for_nonnormal_braid_law**: all **{missing_count}** inventoried
requirements need reformulation or new estimates.

This distinction matters. In Bourgade and Huang, "loop equations" are
Schwinger-Dyson identities for resolvents and their moments. They are not
closed curves, braid closures, or planar diagram loops.

## What Was Checked

On a rational symmetric `3 x 3` fixture, exact `Fraction` arithmetic verifies

```text
G'  = -G Delta G
G'' = 2 G Delta G Delta G,
```

by substituting them into the first and second differentiated inverse
equations. A rank-two off-diagonal Woodbury update also agrees exactly with a
fresh inverse, and the normalized-trace derivative agrees with
`-Tr(G Delta G)/N`.

These checks cover the finite algebra used around the paper's
single-entry-resolvent stability argument. They do not check local laws,
cumulant error estimates, moment closure, or hierarchy uniqueness.

The ordered entry-derivative sum is also contracted exactly:

```text
N^-2 sum_(i,j) (1+delta_ij) partial_ij G_ij
  = -m_N^2 - N^-2 Tr(G^2).
```

For two rational spectral parameters, the checker verifies the accompanying
divided-difference identity

```text
partial_za ((m(z)-m(za))/(z-za))
  = N^-1 Tr(G(z) G(za)^2).
```

This is the finite cancellation that rewrites entrywise derivatives in terms
of Stieltjes-transform observables. The paper still needs cumulant remainder
control, Ward estimates, microscopic rescaling, and error absorption to turn
it into an approximate local loop equation.

## What The Paper Supplies

For rational `beta > 0`, Bourgade and Huang prove that the bulk loop-equation
hierarchy characterizes `Sine_beta` and the edge hierarchy characterizes
`Airy_beta`. Their universality template combines approximate loop equations
with local laws and integration by parts or cumulant expansion. The supplied
excerpt also shows:

- single-entry resolvent stability through a finite-rank Woodbury identity;
- derivative identities that generate the resolvent moment hierarchy;
- Ward estimates and good-event/bad-event control of cumulant remainders;
- an additional quantum-unique-ergodicity input for some variance profiles;
- an application to random regular graphs in a growing-degree regime.

The fixed-degree random-regular statement remains a conjecture in the paper;
it is not silently promoted here.

The rationality assumption enters the paper's construction of exponential
observables. Conjecture 1.13 proposes the same uniqueness and convergence
criteria for every real `beta > 0`. GOE (`beta=1`) and GUE (`beta=2`) already
lie in the proved rational regime, so rationality is not the obstruction for
our local Hermitian backgrounds.

## Ensemble-Specific Integration By Parts

The random-regular-graph calculation confirms that the characterization
theorem is modular while the derivation is ensemble-specific. Independent
Wigner entries use cumulant expansion. Random regular graphs instead use a
discrete switching identity, linearize the switching derivative, and control
the replacement error with local laws and Ward estimates. Both routes reach
the same microscopic loop hierarchy.

This matters for the local pocket program. Selecting triples by their
observed gaps and isolation ratios conditions the GOE/GUE background on a
spectral event. The unconditional Gaussian integration-by-parts identity
cannot simply be reused after this adaptive selection: a valid proof needs a
conditional identity or explicit selection-boundary terms. The paper does not
supply those terms.

Thus Hermitian loop equations remain relevant to the unconditioned
background, but the pocket-conditioned braid sample is a new ensemble for
proof purposes.

## Branch Factors And The Explicit Beta=2 Basis

The second supplied excerpt adds the analytic uniqueness mechanism. Sectorial
shifted rays stay away from collisions and branch cuts. Along each ray,
square-free derivatives form a radial block system whose nonempty block has
a uniform spectral gap. A Volterra contraction then constructs the normalized
holomorphic solution, and distinct exponential asymptotics prove linear
independence.

At `beta=2`, multiplication by the mixed Vandermonde product reduces the
deformed equations to a scalar A-type Calogero-Moser-Sutherland system. The
explicit bulk factors use only collision exponents `0` and `-1` before the
lift and `-1`, `0`, or `1` afterward. The checker enumerates all
**{beta_two_gate["sign_pattern_count"]}** sign patterns for a `2+2` fixture
and all **{beta_two_gate["collision_factor_count"]}** collision factors.
Every exponent is integral.

Thus the displayed scalar branch basis has **trivial scalar collision
monodromy**, exactly as the paper's single-valuedness statement predicts.
This does not exclude braid representations in other vector-valued systems,
but these branch factors themselves are not hidden nontrivial braid
generators.

## Why Ginibre Braids Do Not Follow

A nonnormal eigenvalue path lives in the complex plane and is coupled to
left/right eigenvector overlaps. The Hermitian resolvent hierarchy in the
paper does not close on winding numbers or braid words. A serious transfer
would need at least:

1. a hermitized or quaternionic resolvent representation;
2. local laws and single-entry stability at the braid observation scale;
3. overlap variables in the state space;
4. a closed hierarchy for time-dependent multipoint observables;
5. uniqueness for the resulting complex-plane path law.

The current local GOE/GUE experiments can use Hermitian local statistics as
background intuition. The paper does not characterize the driven finite-`N`
braid grammar extracted from those experiments.

## Productive Next Lemma

The first defensible target is not "Ginibre braids are Sine-like." It is:

> Derive an approximate loop equation for a hermitized, time-dependent
> two-point observable stopped before an eigenvalue collision, with explicit
> overlap-dependent remainder terms.

Only after bounding those remainder terms would it make sense to project the
observable to pair winding or a braid shadow. This keeps the Bourgade-Huang
method useful without erasing the nonnormal variables that make the problem
interesting.

## Scope

- No stochastic simulation or GPU run was performed.
- No theorem from the 143-page paper was re-proved.
- No Ginibre universality, braid law, knot invariant, or Four Color result is
  inferred.
- The `beta=2` scalar monodromy statement is an exact audit of the displayed
  exponent formula, not a new theorem.
- The result is a reproducible algebra gate and research-requirement map.

## Source

Paul Bourgade and Jiaoyang Huang, *Loop Equations Characterize Random Matrix
Statistics*, arXiv:2607.07617v1 (2026):
https://arxiv.org/abs/2607.07617
"""
    (OUTPUT_DIR / "BOURGADE_HUANG_LOOP_EQUATION_GATE_REPORT.md").write_text(
        report,
        encoding="utf-8",
    )
    print(
        f"wrote Bourgade-Huang transfer gate to {OUTPUT_DIR}; "
        f"exact_gate_passed={exact_gate_passed}; "
        f"nonnormal_missing={missing_count}"
    )


if __name__ == "__main__":
    main()
