"""Exhaustively verify bounded instances of elementary B3 word claims."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.braid_stats import (  # noqa: E402
    ALPHABET,
    BURAU_MINUS_ONE,
    IDENTITY_MATRIX_2,
    all_words,
    artin_word_point_path,
    braid_inverse,
    closure_component_count,
    discriminant_winding,
    dominant_generator_fraction,
    exponent_sums,
    free_reduce,
    generated_burau_subgroup_mod,
    generator_balance,
    induced_permutation,
    labeled_pair_crossing_sums,
    matrix2_determinant,
    matrix2_multiply,
    matrix2_multiply_mod,
    matrix2_power,
    matrix2_trace,
    mirror,
    motif_count,
    pair_switch_count,
    pure_pair_winding_vector,
    reduced_burau_minus_one,
    reduced_burau_mod,
    signature_level_two_distance,
    sl2_trace_power_sequence,
    sl2_matrices_mod_prime,
    swap_generators,
    three_braid_determinant_shadow,
    truncated_pair_log_signature,
)

TARGET_MOTIFS = (
    (1, 2, 2, 2),
    (-1, -2, -2, -2),
    (1, 1, 2, 2),
    (-1, -1, -1, -2),
)


def check_reduction_and_symmetry(max_length: int) -> dict[str, object]:
    checked = 0
    for length in range(max_length + 1):
        for word in all_words(length):
            checked += 1
            reduced = free_reduce(word)
            assert free_reduce(reduced) == reduced
            assert exponent_sums(word) == exponent_sums(reduced)
            assert induced_permutation(word) == induced_permutation(reduced)

            mirrored = mirror(word)
            assert free_reduce(mirrored) == mirror(reduced)
            assert len(mirrored) == len(word)
            assert pair_switch_count(mirrored) == pair_switch_count(word)
            assert dominant_generator_fraction(mirrored) == dominant_generator_fraction(word)
            assert generator_balance(mirrored) == generator_balance(word)

            swapped = swap_generators(word)
            assert free_reduce(swapped) == swap_generators(reduced)
            assert len(swapped) == len(word)
            assert pair_switch_count(swapped) == pair_switch_count(word)
            assert dominant_generator_fraction(swapped) == dominant_generator_fraction(word)
            assert generator_balance(swapped) == generator_balance(word)

    return {
        "claim_id": "L1-L4",
        "status": "proved_bounded",
        "max_word_length": max_length,
        "checked_words": checked,
        "statement": (
            "Reduction idempotence, exponent/permutation preservation, and "
            "mirror/generator-swap grammar symmetries."
        ),
    }


def check_switch_distribution(max_length: int) -> dict[str, object]:
    checked_sequences = 0
    for length in range(1, max_length + 1):
        observed = Counter()
        for word in product((1, 2), repeat=length):
            checked_sequences += 1
            switches = sum(a != b for a, b in zip(word, word[1:]))
            observed[switches] += 1
        expected = {
            switches: 2 * math.comb(length - 1, switches)
            for switches in range(length)
        }
        assert dict(observed) == expected
    return {
        "claim_id": "L5",
        "status": "proved_bounded",
        "max_sequence_length": max_length,
        "checked_sequences": checked_sequences,
        "statement": "The IID two-index switch count has its exact binomial null law.",
    }


def check_motif_expectations(max_length: int) -> dict[str, object]:
    checked_words = 0
    comparisons = 0
    for length in range(max_length + 1):
        totals = Counter({motif: 0 for motif in TARGET_MOTIFS})
        word_count = len(ALPHABET) ** length
        for word in all_words(length):
            checked_words += 1
            for motif in TARGET_MOTIFS:
                totals[motif] += motif_count(word, motif)
        for motif in TARGET_MOTIFS:
            width = len(motif)
            expected_mean = (
                Fraction(length - width + 1, len(ALPHABET) ** width)
                if length >= width
                else Fraction(0, 1)
            )
            observed_mean = Fraction(totals[motif], word_count)
            assert observed_mean == expected_mean
            comparisons += 1
    return {
        "claim_id": "L6",
        "status": "proved_bounded",
        "max_word_length": max_length,
        "checked_words": checked_words,
        "motif_mean_comparisons": comparisons,
        "statement": "Uniform IID signed-motif means equal (n-k+1)/4^k.",
    }


def check_discriminant_winding(max_length: int) -> dict[str, object]:
    checked = 0
    for length in range(max_length + 1):
        for word in all_words(length):
            checked += 1
            path = artin_word_point_path(word, steps_per_letter=8)
            observed = discriminant_winding(path)
            expected = sum(1 if letter > 0 else -1 for letter in word)
            assert math.isclose(observed, expected, abs_tol=1e-9)
    return {
        "claim_id": "T1-regression",
        "status": "verified_bounded_numeric",
        "max_word_length": max_length,
        "checked_words": checked,
        "statement": (
            "For canonical half-twist fixtures, discriminant winding equals "
            "the B3 exponent sum."
        ),
    }


def check_pair_log_order_fixture() -> dict[str, object]:
    first_word = (1, 1, 2, 2)
    second_word = (2, 2, 1, 1)
    first_signature = truncated_pair_log_signature(
        artin_word_point_path(first_word, steps_per_letter=32)
    )
    second_signature = truncated_pair_log_signature(
        artin_word_point_path(second_word, steps_per_letter=32)
    )

    first_level_one, first_level_two = first_signature
    second_level_one, second_level_two = second_signature
    for first, second in zip(first_level_one, second_level_one):
        assert math.isclose(first.real, second.real, abs_tol=1e-10)
        assert math.isclose(first.imag, second.imag, abs_tol=1e-10)

    level_two_distance = signature_level_two_distance(
        first_level_two,
        second_level_two,
    )
    assert level_two_distance > 0.1
    return {
        "claim_id": "T3-regression",
        "status": "verified_bounded_numeric",
        "max_word_length": 4,
        "checked_words": 2,
        "level_two_distance": level_two_distance,
        "statement": (
            "The pure-braid packets 1122 and 2211 have matching first-level "
            "pair-log data but distinct second-level iterated-integral data."
        ),
    }


def check_pure_pair_winding(max_length: int) -> dict[str, object]:
    checked_words = 0
    pure_words_checked = 0
    for length in range(max_length + 1):
        for word in all_words(length):
            checked_words += 1
            if induced_permutation(word) != (0, 1, 2):
                continue
            pure_words_checked += 1
            crossing_sums = labeled_pair_crossing_sums(word)
            winding = pure_pair_winding_vector(word)
            assert crossing_sums == tuple(2 * value for value in winding)
            assert 2 * sum(winding) == sum(1 if x > 0 else -1 for x in word)
            assert pure_pair_winding_vector(mirror(word)) == tuple(
                -value for value in winding
            )
            assert pure_pair_winding_vector(braid_inverse(word)) == tuple(
                -value for value in winding
            )

    short_pure_words = [
        word
        for length in range(min(max_length, 4) + 1)
        for word in all_words(length)
        if induced_permutation(word) == (0, 1, 2)
    ]
    additivity_comparisons = 0
    for left in short_pure_words:
        for right in short_pure_words:
            expected = tuple(
                x + y
                for x, y in zip(
                    pure_pair_winding_vector(left),
                    pure_pair_winding_vector(right),
                )
            )
            assert pure_pair_winding_vector(left + right) == expected
            additivity_comparisons += 1

    first = (1, 1)
    second = (2, 2)
    assert pure_pair_winding_vector(first + second) == (1, 0, 1)
    assert pure_pair_winding_vector(second + first) == (1, 0, 1)
    assert reduced_burau_minus_one(first + second) != reduced_burau_minus_one(
        second + first
    )

    return {
        "claim_id": "T10-T11",
        "status": "proved_bounded",
        "max_word_length": max_length,
        "checked_words": checked_words,
        "pure_words_checked": pure_words_checked,
        "additivity_comparisons": additivity_comparisons,
        "order_blind_fixture": {
            "first_word": list(first + second),
            "second_word": list(second + first),
            "shared_pair_winding": [1, 0, 1],
        },
        "statement": (
            "Pure labelled-pair crossing sums are even; pair winding is "
            "additive and mirror/inverse antisymmetric; and the exact 1122 "
            "versus 2211 fixture proves that first-level winding is order blind."
        ),
    }


def check_burau_arithmetic(max_length: int) -> dict[str, object]:
    sigma1 = BURAU_MINUS_ONE[1]
    sigma2 = BURAU_MINUS_ONE[2]
    assert matrix2_determinant(sigma1) == 1
    assert matrix2_determinant(sigma2) == 1
    assert reduced_burau_minus_one((1, 2, 1)) == reduced_burau_minus_one((2, 1, 2))
    assert matrix2_multiply(sigma1, BURAU_MINUS_ONE[-1]) == IDENTITY_MATRIX_2
    assert matrix2_multiply(sigma2, BURAU_MINUS_ONE[-2]) == IDENTITY_MATRIX_2
    assert reduced_burau_minus_one((1, 2) * 3) == ((-1, 0), (0, -1))

    checked_words = 0
    knot_closures = 0
    recurrence_comparisons = 0
    for length in range(max_length + 1):
        for word in all_words(length):
            checked_words += 1
            matrix = reduced_burau_minus_one(word)
            assert matrix2_determinant(matrix) == 1
            if closure_component_count(word) == 1:
                knot_closures += 1
                assert three_braid_determinant_shadow(word) % 2 == 1

            recurrence = sl2_trace_power_sequence(matrix2_trace(matrix), 6)
            for exponent, expected_trace in enumerate(recurrence):
                assert matrix2_trace(matrix2_power(matrix, exponent)) == expected_trace
                recurrence_comparisons += 1

    fixtures = {
        "unknot": ((1, 2), 1),
        "trefoil_T_3_2": ((1, 2, 1, 2), 3),
        "figure_eight": ((1, -2, 1, -2), 5),
        "torus_8_19_T_3_4": ((1, 2) * 4, 3),
    }
    for word, expected in fixtures.values():
        assert closure_component_count(word) == 1
        assert three_braid_determinant_shadow(word) == expected

    return {
        "claim_id": "T4-T7",
        "status": "proved_bounded",
        "max_word_length": max_length,
        "checked_words": checked_words,
        "knot_closures_checked": knot_closures,
        "trace_recurrence_comparisons": recurrence_comparisons,
        "known_knot_fixtures": {
            name: expected for name, (_, expected) in fixtures.items()
        },
        "statement": (
            "The t=-1 reduced Burau matrices lie in SL(2,Z), obey the B3 "
            "relation, send the full twist to -I, give odd determinant shadows "
            "for knot closures, and obey the Cayley-Hamilton trace recurrence."
        ),
    }


def check_finite_burau_quotients() -> dict[str, object]:
    primes = (2, 3, 5, 7, 11)
    group_orders: dict[str, int] = {}
    transition_checks = 0
    for prime in primes:
        generated = generated_burau_subgroup_mod(prime)
        expected = sl2_matrices_mod_prime(prime)
        expected_order = prime * (prime * prime - 1)
        assert generated == expected
        assert len(generated) == expected_order
        group_orders[str(prime)] = expected_order

        moves = (
            ((1, 0), (0, 1)),
            *(reduced_burau_mod((letter,), prime) for letter in ALPHABET),
        )
        incoming = Counter()
        for state in generated:
            for move in moves:
                target = matrix2_multiply_mod(state, move, prime)
                assert target in generated
                incoming[target] += 1
                transition_checks += 1
        assert set(incoming) == set(generated)
        assert all(count == len(moves) for count in incoming.values())

    return {
        "claim_id": "T15-T16",
        "status": "proved_bounded",
        "primes": list(primes),
        "group_orders": group_orders,
        "transition_checks": transition_checks,
        "statement": (
            "The signed t=-1 Burau generators produce every element of "
            "SL(2,F_p) for the checked primes, and the lazy right-multiplication "
            "transition matrix is doubly stochastic."
        ),
    }


def render_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Finite Check Results",
        "",
        f"Generated: `{payload['generated_utc']}`",
        "",
        "All requested bounded checks passed.",
        "",
        "| Claim | Status | Bound | Instances |",
        "| --- | --- | ---: | ---: |",
    ]
    for claim in payload["claims"]:
        bound = claim.get("max_word_length", claim.get("max_sequence_length", ""))
        instances = claim.get("checked_words", claim.get("checked_sequences", ""))
        lines.append(
            f"| {claim['claim_id']} | `{claim['status']}` | {bound} | {instances} |"
        )
    arithmetic = next(
        claim for claim in payload["claims"] if claim["claim_id"] == "T4-T7"
    )
    pair_winding = next(
        claim for claim in payload["claims"] if claim["claim_id"] == "T10-T11"
    )
    finite_quotients = next(
        claim for claim in payload["claims"] if claim["claim_id"] == "T15-T16"
    )
    lines.extend(
        [
            "",
            "## Modular-Arithmetic Regression",
            "",
            (
                f"- One-component closures checked for odd determinant shadow: "
                f"`{arithmetic['knot_closures_checked']}`."
            ),
            (
                f"- Exact trace-recurrence comparisons: "
                f"`{arithmetic['trace_recurrence_comparisons']}`."
            ),
            (
                "- Known determinant fixtures: "
                + ", ".join(
                    f"`{name}={value}`"
                    for name, value in arithmetic["known_knot_fixtures"].items()
                )
                + "."
            ),
            "",
            "## Pure Pair-Winding Regression",
            "",
            (
                f"- Pure words checked for parity and symmetry: "
                f"`{pair_winding['pure_words_checked']}`."
            ),
            (
                f"- Exact additivity comparisons: "
                f"`{pair_winding['additivity_comparisons']}`."
            ),
            (
                "- Order-blindness fixture: `1122` and `2211` share pair "
                "winding `(1,0,1)` but have unequal Burau matrices."
            ),
            "",
            "## Finite-Quotient Regression",
            "",
            (
                "- Exact generated group orders: "
                + ", ".join(
                    f"`p={prime}: {order}`"
                    for prime, order in finite_quotients["group_orders"].items()
                )
                + "."
            ),
            (
                f"- Lazy transition incidences checked: "
                f"`{finite_quotients['transition_checks']}`."
            ),
            "",
            "## Interpretation",
            "",
            "These exhaustive checks establish the listed statements only over the",
            "reported finite domains. General elementary proofs are recorded in",
            "`proofs/README.md`. No asymptotic Ginibre-braid conjecture was proved.",
            "",
            "A failure would terminate the script with a nonzero exit status.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-word-length", type=int, default=8)
    parser.add_argument("--write-results", action="store_true")
    args = parser.parse_args()
    if args.max_word_length < 0:
        parser.error("--max-word-length must be nonnegative")

    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "exact exhaustive checks over explicitly bounded signed words",
        "claims": [
            check_reduction_and_symmetry(args.max_word_length),
            check_switch_distribution(max(args.max_word_length, 12)),
            check_motif_expectations(args.max_word_length),
            check_discriminant_winding(min(args.max_word_length, 6)),
            check_pair_log_order_fixture(),
            check_burau_arithmetic(args.max_word_length),
            check_pure_pair_winding(args.max_word_length),
            check_finite_burau_quotients(),
        ],
        "asymptotic_conjectures_proved": [],
    }

    if args.write_results:
        results_dir = ROOT / "results"
        results_dir.mkdir(exist_ok=True)
        (results_dir / "finite_check_results.json").write_text(
            json.dumps(payload, indent=2) + "\n",
            encoding="utf-8",
        )
        (results_dir / "README.md").write_text(
            render_markdown(payload),
            encoding="utf-8",
        )

    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
