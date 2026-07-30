"""Generate a GQ2-inspired finite-verifier and proof-artifact audit for B3."""

from __future__ import annotations

import csv
import json
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.braid_padic_sofic import finite_signature_mod
from src.dehn_twist_geometric_learning import faithful_b3_signature


OUTPUT_DIR = ROOT / "results" / "gq2_style_braid_verifier"
SHADOWS = tuple(
    sorted(
        ((prime, level) for prime in (2, 3, 5) for level in range(1, 5)),
        key=lambda item: (item[0] ** item[1], item[0], item[1]),
    )
)

FIXTURES: tuple[dict[str, Any], ...] = (
    {
        "fixture": "braid_relation",
        "left": (1, 2, 1),
        "right": (2, 1, 2),
        "expected_equal": True,
        "purpose": "valid defining relation",
    },
    {
        "fixture": "inverse_cancellation",
        "left": (1, -1),
        "right": (),
        "expected_equal": True,
        "purpose": "valid group cancellation",
    },
    {
        "fixture": "false_commutation",
        "left": (1, 2),
        "right": (2, 1),
        "expected_equal": False,
        "purpose": "reject an invalid candidate relation",
    },
    {
        "fixture": "commutator_vs_identity",
        "left": (1, 2, -1, -2),
        "right": (),
        "expected_equal": False,
        "purpose": "detect nonabelian information at exponent sum zero",
    },
    {
        "fixture": "central_matrix_collision",
        "left": (1, 2) * 6,
        "right": (),
        "expected_equal": False,
        "purpose": "show why the exponent channel and deeper levels matter",
    },
    {
        "fixture": "same_exponent_order_change",
        "left": (1, 1, 2, 2),
        "right": (1, 2, 1, 2),
        "expected_equal": False,
        "purpose": "separate ordered words with the same abelianization",
    },
)


def word_text(word: tuple[int, ...]) -> str:
    return " ".join(map(str, word))


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def evaluate_fixtures() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    summary_rows: list[dict[str, Any]] = []
    shadow_rows: list[dict[str, Any]] = []

    for fixture in FIXTURES:
        left = tuple(fixture["left"])
        right = tuple(fixture["right"])
        left_exact = faithful_b3_signature(left)
        right_exact = faithful_b3_signature(right)
        exact_equal = left_exact == right_exact
        matrix_only_equal = left_exact[0] == right_exact[0]
        mismatches: list[tuple[int, int]] = []

        for prime, level in SHADOWS:
            left_shadow = finite_signature_mod(left, prime=prime, level=level)
            right_shadow = finite_signature_mod(
                right,
                prime=prime,
                level=level,
            )
            shadow_equal = left_shadow == right_shadow
            if not shadow_equal:
                mismatches.append((prime, level))
            shadow_rows.append(
                {
                    "fixture": fixture["fixture"],
                    "left_word": word_text(left),
                    "right_word": word_text(right),
                    "prime": prime,
                    "level": level,
                    "modulus": prime**level,
                    "finite_shadow_equal": shadow_equal,
                    "falsifies_braid_equality": not shadow_equal,
                    "exact_b3_equal": exact_equal,
                    "soundness_check": shadow_equal or not exact_equal,
                }
            )

        first = mismatches[0] if mismatches else None
        summary_rows.append(
            {
                "fixture": fixture["fixture"],
                "purpose": fixture["purpose"],
                "left_word": word_text(left),
                "right_word": word_text(right),
                "expected_equal": fixture["expected_equal"],
                "exact_b3_equal": exact_equal,
                "exact_expectation_passed": exact_equal
                == fixture["expected_equal"],
                "matrix_only_equal": matrix_only_equal,
                "finite_levels_tested": len(SHADOWS),
                "finite_mismatch_count": len(mismatches),
                "first_falsifying_prime": "" if first is None else first[0],
                "first_falsifying_level": "" if first is None else first[1],
                "first_falsifying_modulus": ""
                if first is None
                else first[0] ** first[1],
                "finite_suite_verdict": (
                    "falsified_equality"
                    if mismatches
                    else "inconclusive_pass"
                ),
                "exact_b3_verdict": (
                    "equal_b3_elements"
                    if exact_equal
                    else "unequal_b3_elements"
                ),
                "closure_conclusion": (
                    "same_standard_closure"
                    if exact_equal
                    else "no_conclusion_about_closure_equivalence"
                ),
            }
        )

    return summary_rows, shadow_rows


def proof_artifact_ledger() -> list[dict[str, Any]]:
    return [
        {
            "claim_id": "T56-T57",
            "claim_status": "candidate_novel_corollary",
            "statement_or_proof_note": (
                "DISCRIMINANT_ANGULAR_CLOCK_NOVELTY_AUDIT.md"
            ),
            "executable_checker": (
                "scripts/check_discriminant_angular_clock_claims.py"
            ),
            "literature_interfaces": (
                "eigenvalue-overlap covariance; Ito calculus; "
                "braid abelianization"
            ),
            "lean_formalization": "not_started",
            "independent_formalization": "none",
            "release_gate": "specialist_priority_review_required",
        },
        {
            "claim_id": "T58",
            "claim_status": "proved_exact_from_standard_results",
            "statement_or_proof_note": "POSITIVE_B3_TWO_BLOCK_THEOREM.md",
            "executable_checker": (
                "scripts/check_positive_b3_two_block_theorem.py"
            ),
            "literature_interfaces": (
                "Burau-Alexander formula; connected sums; Chebyshev identity"
            ),
            "lean_formalization": "not_started",
            "independent_formalization": "none",
            "release_gate": "specialist_novelty_confirmation_pending",
        },
        {
            "claim_id": "T59",
            "claim_status": "proved_exact_from_standard_results",
            "statement_or_proof_note": "POSITIVE_B3_TORUS_FAMILY_THEOREM.md",
            "executable_checker": (
                "scripts/check_positive_b3_torus_family.py"
            ),
            "literature_interfaces": (
                "torus-knot Alexander formula; Burau-Alexander formula"
            ),
            "lean_formalization": "not_started",
            "independent_formalization": "none",
            "release_gate": "specialist_novelty_confirmation_pending",
        },
        {
            "claim_id": "T68",
            "claim_status": "proved_exact_from_standard_results",
            "statement_or_proof_note": (
                "DEHN_TWIST_GEOMETRIC_LEARNING_THEOREM.md"
            ),
            "executable_checker": (
                "scripts/check_dehn_twist_geometric_learning.py"
            ),
            "literature_interfaces": (
                "classical B3 central extension; reduced Burau representation"
            ),
            "lean_formalization": "not_started",
            "independent_formalization": "none",
            "release_gate": "standard_derived_only",
        },
        {
            "claim_id": "T70",
            "claim_status": "proved_exact_from_standard_results",
            "statement_or_proof_note": "BRAID_PADIC_ULTRAMETRIC_AND_SOFIC.md",
            "executable_checker": "scripts/check_braid_padic_sofic.py",
            "literature_interfaces": (
                "T68 faithfulness; residual-finiteness-to-sofic construction"
            ),
            "lean_formalization": "not_started",
            "independent_formalization": "none",
            "release_gate": "standard_derived_only",
        },
        {
            "claim_id": "C50",
            "claim_status": "open",
            "statement_or_proof_note": (
                "C50_STANDARD_TORUS_NOVELTY_AUDIT.md"
            ),
            "executable_checker": (
                "scripts/analyze_c50_lda_covariates.py"
            ),
            "literature_interfaces": (
                "Pardon fixed-index distortion; positive-B3 subclasses"
            ),
            "lean_formalization": "not_started",
            "independent_formalization": "none",
            "release_gate": "no_theorem_claim",
        },
    ]


def report_text(
    summaries: list[dict[str, Any]],
    ledger: list[dict[str, Any]],
) -> str:
    unequal = [row for row in summaries if not row["exact_b3_equal"]]
    detected = [
        row for row in unequal if row["finite_suite_verdict"] == "falsified_equality"
    ]
    central = next(
        row for row in summaries
        if row["fixture"] == "central_matrix_collision"
    )
    return f"""# GQ2-Style B3 Verifier Report

## Result

The finite congruence suite tested **{len(summaries)}** proposed B3
equalities at **{len(SHADOWS)}** prime-power levels each.

- Exact equalities: **{sum(bool(row["exact_b3_equal"]) for row in summaries)}**
- Exact inequalities: **{len(unequal)}**
- Inequalities caught by at least one finite shadow: **{len(detected)}/{len(unequal)}**
- Unsound finite mismatches on exact equalities: **{sum(
    1
    for row in summaries
    if row["exact_b3_equal"] and row["finite_mismatch_count"]
)}**

The central fixture has identical matrix coordinates to the identity:
`{str(central["matrix_only_equal"]).lower()}`. Its first tested finite
falsifier is `p={central["first_falsifying_prime"]}`,
`r={central["first_falsifying_level"]}`. Low-level agreement therefore does
not certify equality.

## Interpretation

This adopts the verifier/proof separation illustrated by the Q2 absolute
Galois presentation project. A finite mismatch is a proof of braid
inequality. Agreement at every tested level is only a passed test.

For B3, the exact matrix-plus-exponent signature then supplies a separate
decision layer because T68 proves it faithful from standard results. This
does not identify closure knots: unequal braid elements can still have
isotopic closures.

## Formalization Gate

The artifact ledger contains **{len(ledger)}** selected claim entries.
Lean formalizations present: **{sum(
    row["lean_formalization"] != "not_started" for row in ledger
)}**.

Python checkers, exact arithmetic, and bounded experiments remain distinct
from proof-assistant verification. No claim status was promoted.

## Sources

- https://roed314.github.io/gq2/
- https://roed314.github.io/gq2/verifier/
- https://roed314.github.io/gq2/formalizations/
- https://github.com/roed-math/gq2-lean

## Scope

- No Galois-theoretic theorem is applied to B3.
- No finite quotient agreement is treated as equality.
- No braid inequality is treated as knot inequality.
- No knot count, C50 status, or candidate-novelty status changed.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    summaries, shadows = evaluate_fixtures()
    ledger = proof_artifact_ledger()

    summary_path = OUTPUT_DIR / "braid_verifier_fixture_summary.csv"
    shadow_path = OUTPUT_DIR / "braid_verifier_shadow_rows.csv"
    ledger_path = OUTPUT_DIR / "proof_artifact_ledger.csv"
    report_path = OUTPUT_DIR / "GQ2_STYLE_BRAID_VERIFIER_REPORT.md"
    audit_path = OUTPUT_DIR / "gq2_style_braid_verifier_audit.json"

    write_csv(summary_path, summaries)
    write_csv(shadow_path, shadows)
    write_csv(ledger_path, ledger)
    report_path.write_text(
        report_text(summaries, ledger),
        encoding="utf-8",
    )

    audit = {
        "fixtures": len(summaries),
        "finite_shadow_levels_per_fixture": len(SHADOWS),
        "all_exact_expectations_passed": all(
            bool(row["exact_expectation_passed"]) for row in summaries
        ),
        "all_finite_mismatches_sound": all(
            bool(row["soundness_check"]) for row in shadows
        ),
        "all_exact_inequalities_finitely_detected": all(
            row["finite_mismatch_count"] > 0
            for row in summaries
            if not row["exact_b3_equal"]
        ),
        "central_matrix_collision_present": any(
            row["fixture"] == "central_matrix_collision"
            and row["matrix_only_equal"]
            and not row["exact_b3_equal"]
            for row in summaries
        ),
        "formalization_status": "not_started",
        "claims_promoted": False,
        "closure_labels_changed": False,
        "methodological_source": "https://roed314.github.io/gq2/",
    }
    audit_path.write_text(
        json.dumps(audit, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"wrote {len(summaries)} fixtures and {len(shadows)} finite-shadow "
        f"rows to {OUTPUT_DIR}"
    )


if __name__ == "__main__":
    main()
