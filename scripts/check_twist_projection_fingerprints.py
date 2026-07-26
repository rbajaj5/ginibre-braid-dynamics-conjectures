"""Generate bounded twist-block winding fingerprint checks.

The experiment uses rational-tangle continued fractions as an exact fixture
class.  Stochastic scores are compared against exact projection equivalence;
they are never used to certify knot equivalence.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.twist_block_fingerprints import (  # noqa: E402
    canonicalize_twist_blocks,
    continued_fraction_value,
    empirical_tail_probability,
    independent_twist_log_score,
    refine_terminal_twist_block,
    refinement_log_defect,
    sample_symmetric_skellam_proxy,
    sample_yor_lace_winding,
    symmetric_skellam_proxy_pmf,
    yor_lace_winding_pmf,
)


EQUIVALENT_FIXTURES = {
    "trefoil_tangle_terminal_refinement": (3,),
    "figure_eight_tangle_terminal_refinement": (2, 2),
    "seven_over_three_terminal_refinement": (2, 3),
    "nested_terminal_refinement": (3, 2, 2),
}

CONTROL_FIXTURES = {
    "five_over_two": (2, 2),
    "seven_over_three": (2, 3),
    "ten_over_three": (3, 3),
    "seventeen_over_seven": (2, 2, 3),
}


def analytic_tail(weight, threshold: int) -> float:
    return max(
        0.0,
        1.0
        - sum(
            weight(winding)
            for winding in range(-threshold + 1, threshold)
        ),
    )


def central_histogram(samples: list[int], radius: int = 12) -> dict[str, float]:
    counts = Counter(samples)
    total = len(samples)
    result = {
        str(value): counts[value] / total
        for value in range(-radius, radius + 1)
    }
    result[f"<-{radius}"] = sum(
        count for value, count in counts.items() if value < -radius
    ) / total
    result[f">{radius}"] = sum(
        count for value, count in counts.items() if value > radius
    ) / total
    return result


def score_fixture(
    fixture_id: str,
    blocks: tuple[int, ...],
    weights: dict[str, object],
) -> dict[str, object]:
    refined = refine_terminal_twist_block(blocks)
    rational = continued_fraction_value(blocks)
    row: dict[str, object] = {
        "fixture_id": fixture_id,
        "original_blocks": list(blocks),
        "refined_blocks": list(refined),
        "fraction": f"{rational.numerator}/{rational.denominator}",
        "exact_same_rational_tangle": (
            continued_fraction_value(refined) == rational
        ),
        "canonical_original": list(canonicalize_twist_blocks(blocks)),
        "canonical_refined": list(canonicalize_twist_blocks(refined)),
        "law_scores": {},
    }
    for law_name, weight in weights.items():
        raw_original = independent_twist_log_score(blocks, weight)
        raw_refined = independent_twist_log_score(refined, weight)
        canonical_original = independent_twist_log_score(
            blocks,
            weight,
            canonicalize=True,
        )
        canonical_refined = independent_twist_log_score(
            refined,
            weight,
            canonicalize=True,
        )
        row["law_scores"][law_name] = {
            "raw_original_log_score": raw_original,
            "raw_refined_log_score": raw_refined,
            "raw_score_difference": raw_refined - raw_original,
            "canonical_original_log_score": canonical_original,
            "canonical_refined_log_score": canonical_refined,
            "canonical_score_difference": (
                canonical_refined - canonical_original
            ),
            "terminal_refinement_defect": refinement_log_defect(
                blocks[-1],
                weight,
            ),
        }
    return row


def render_report(payload: dict[str, object]) -> str:
    lines = [
        "# Twist-Projection Stochastic Fingerprint Results",
        "",
        "## Scope",
        "",
        "This bounded experiment cuts positive rational-tangle projections into",
        "integer two-braid twist blocks. Exact continued-fraction equality is the",
        "ground-truth certificate. Probability scores are descriptive priors,",
        "not knot-equivalence proofs.",
        "",
        "Cotler's normalized Bessel coefficients are used only as a declared",
        "symmetric Skellam angular-mode/phase-slip proxy. Yor's Brownian-lace",
        "law supplies the point-puncture winding model and its inverse-square",
        "tail. The laws are not interchanged.",
        "",
        "## Exact Refinement Fixtures",
        "",
        "| fixture | original | refined | fraction | exact equality | "
        "Skellam raw defect | Yor raw defect | canonical defects |",
        "| --- | --- | --- | --- | --- | ---: | ---: | ---: |",
    ]
    for row in payload["equivalent_projection_fixtures"]:
        skellam = row["law_scores"]["skellam_proxy_rate_8"]
        yor = row["law_scores"]["yor_lace_r_0_5"]
        lines.append(
            "| {fixture_id} | `{original}` | `{refined}` | `{fraction}` | "
            "{equal} | {skellam:.6g} | {yor:.6g} | {canonical:.1f} |".format(
                fixture_id=row["fixture_id"],
                original=row["original_blocks"],
                refined=row["refined_blocks"],
                fraction=row["fraction"],
                equal=row["exact_same_rational_tangle"],
                skellam=skellam["raw_score_difference"],
                yor=yor["raw_score_difference"],
                canonical=max(
                    abs(skellam["canonical_score_difference"]),
                    abs(yor["canonical_score_difference"]),
                ),
            )
        )

    lines.extend(
        [
            "",
            "Every pair in this table is exactly the same rational tangle before",
            "closure, yet both raw independent-block probability products change.",
            "Canonical continued-fraction reduction removes this artificial",
            "difference.",
            "",
            "## Tail Comparison",
            "",
            "| law | threshold | analytic/quad tail | empirical tail |",
            "| --- | ---: | ---: | ---: |",
        ]
    )
    for row in payload["tail_comparison"]:
        lines.append(
            f"| {row['law']} | {row['threshold']} | "
            f"{row['analytic_tail']:.8g} | {row['empirical_tail']:.8g} |"
        )

    lines.extend(
        [
            "",
            "Increasing the Skellam rate broadens its finite-scale distribution,",
            "but no finite rate changes its exponential tail class. Yor's law",
            "retains inverse-square point masses and produces far-winding samples",
            "that are effectively absent from the tested Skellam proxies.",
            "",
            "## Exact Product-Weight Obstruction",
            "",
            "For a raw independent score",
            "",
            "```text",
            "S([a_1,...,a_m]) = product_j w(a_j),",
            "```",
            "",
            "invariance under the exact terminal identity",
            "`[...,a]=[...,a-1,1]` requires",
            "",
            "```text",
            "w(a)=w(a-1)w(1),  a>=2.",
            "```",
            "",
            "Induction forces `w(a)=w(1)^a` on positive integers. The tested",
            "Skellam and Yor masses do not have this form. Therefore a naive",
            "independent product of either family is not invariant even under",
            "this elementary projection refinement.",
            "",
            "## Interpretation",
            "",
            "The experiment supports a disciplined workflow:",
            "",
            "1. Reduce a diagram to canonical maximal twist blocks when the knot",
            "   class provides such a reduction.",
            "2. Use stochastic laws to rank block complexity or propose candidate",
            "   correspondences.",
            "3. Preserve attachment order and graph data; block marginals alone",
            "   lose topology.",
            "4. Certify equality with exact continued fractions, flypes,",
            "   Reidemeister/Markov moves, or a complete recognition backend.",
            "",
            "No new same-knot pair is certified by simulation. The useful result",
            "is negative but exact: uncorrected local winding likelihoods are",
            "diagram scores, not knot invariants.",
            "",
            "## Next Conjectures",
            "",
            "- **C47:** A flype-quotiented maximal-twist graph equipped with",
            "  move-covariant winding kernels yields a useful projection",
            "  fingerprint beyond classical scalar invariants.",
            "- **C48:** Nontrivial transfer-matrix weights derived from a winding",
            "  semigroup can satisfy the Reidemeister/Yang-Baxter normalization",
            "  conditions, turning a stochastic construction into an actual",
            "  link invariant.",
            "",
            "Both remain open. Simulations can search parameter families, but",
            "symbolic move identities are required for proof.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=50000)
    parser.add_argument("--seed", type=int, default=20260726)
    parser.add_argument("--write-results", action="store_true")
    args = parser.parse_args()
    if args.samples < 1000:
        raise ValueError("--samples must be at least 1000")

    yor_cache: dict[int, float] = {}

    def yor_weight(winding: int) -> float:
        if winding not in yor_cache:
            yor_cache[winding] = yor_lace_winding_pmf(
                winding,
                0.5,
                quadrature_steps=4096,
            )
        return yor_cache[winding]

    weights = {
        "skellam_proxy_rate_8": (
            lambda winding: symmetric_skellam_proxy_pmf(winding, 8.0)
        ),
        "yor_lace_r_0_5": yor_weight,
    }

    rng = random.Random(args.seed)
    sample_sets: dict[str, list[int]] = {}
    for rate in (0.5, 2.0, 8.0):
        sample_sets[f"skellam_proxy_rate_{rate:g}"] = [
            sample_symmetric_skellam_proxy(rate, rng)
            for _ in range(args.samples)
        ]
    sample_sets["yor_lace_r_0_5"] = [
        sample_yor_lace_winding(0.5, rng)
        for _ in range(args.samples)
    ]

    analytic_weights = {
        "skellam_proxy_rate_0.5": (
            lambda winding: symmetric_skellam_proxy_pmf(winding, 0.5)
        ),
        "skellam_proxy_rate_2": (
            lambda winding: symmetric_skellam_proxy_pmf(winding, 2.0)
        ),
        "skellam_proxy_rate_8": (
            lambda winding: symmetric_skellam_proxy_pmf(winding, 8.0)
        ),
        "yor_lace_r_0_5": yor_weight,
    }

    tail_rows = []
    for law_name, weight in analytic_weights.items():
        for threshold in (3, 5, 10, 20):
            tail_rows.append(
                {
                    "law": law_name,
                    "threshold": threshold,
                    "analytic_tail": analytic_tail(weight, threshold),
                    "empirical_tail": empirical_tail_probability(
                        sample_sets[law_name],
                        threshold,
                    ),
                }
            )

    equivalent_rows = [
        score_fixture(fixture_id, blocks, weights)
        for fixture_id, blocks in EQUIVALENT_FIXTURES.items()
    ]
    controls = []
    for fixture_id, blocks in CONTROL_FIXTURES.items():
        value = continued_fraction_value(blocks)
        controls.append(
            {
                "fixture_id": fixture_id,
                "blocks": list(blocks),
                "canonical_blocks": list(canonicalize_twist_blocks(blocks)),
                "fraction": f"{value.numerator}/{value.denominator}",
                "skellam_proxy_rate_8_log_score": independent_twist_log_score(
                    blocks,
                    weights["skellam_proxy_rate_8"],
                    canonicalize=True,
                ),
                "yor_lace_r_0_5_log_score": independent_twist_log_score(
                    blocks,
                    weights["yor_lace_r_0_5"],
                    canonicalize=True,
                ),
            }
        )

    payload = {
        "scope": "bounded rational-tangle twist-block fixture experiment",
        "seed": args.seed,
        "samples_per_law": args.samples,
        "law_boundary": {
            "skellam": (
                "Cotler angular-mode or declared phase-slip proxy; "
                "not planar Brownian-loop winding"
            ),
            "yor": (
                "point-puncture Brownian-lace winding with inverse-square tail"
            ),
        },
        "equivalent_projection_fixtures": equivalent_rows,
        "non_equivalent_controls": controls,
        "tail_comparison": tail_rows,
        "central_histograms": {
            law_name: central_histogram(samples)
            for law_name, samples in sample_sets.items()
        },
        "maximum_absolute_sample": {
            law_name: max(abs(value) for value in samples)
            for law_name, samples in sample_sets.items()
        },
        "conclusion": (
            "raw independent winding likelihoods are projection scores, "
            "not knot invariants; canonical reduction or move-covariant "
            "weights are required before equivalence testing"
        ),
    }

    report = render_report(payload)
    print(report)
    if args.write_results:
        results_dir = ROOT / "results"
        results_dir.mkdir(exist_ok=True)
        (results_dir / "twist_projection_fingerprint_results.json").write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        (results_dir / "TWIST_PROJECTION_FINGERPRINT_RESULTS.md").write_text(
            report,
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
