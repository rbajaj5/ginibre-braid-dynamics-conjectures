"""Check two matched three-braids and compare invariants on short signed words."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.alexander import three_braid_alexander  # noqa: E402
from src.braid_stats import (  # noqa: E402
    ALPHABET,
    all_words,
    artin_word_point_path,
    closure_component_count,
    discriminant_winding,
    induced_permutation,
    labeled_pair_crossing_sums,
    pair_switch_count,
    three_braid_determinant_shadow,
)
from src.controlled_braids import extract_artin_word_from_point_path  # noqa: E402

WORDS = {
    "A": (1, -2, -2, -2, 1, -2, -1, 2, 2, 2, -1, 2),
    "B": (-1, 2, 1, -2, -1, 2, 2, 2, 1, -2, -2, -2),
}


def check_pair() -> dict:
    """Reconstruct both words from controlled paths, then compare their closures."""
    shared = None
    examples = {}
    for name, word in WORDS.items():
        path = artin_word_point_path(word, steps_per_letter=31)
        recovered = extract_artin_word_from_point_path(path)
        if recovered != word:
            raise AssertionError(f"failed to recover word {name}")
        writhe = sum(1 if x > 0 else -1 for x in word)
        if not math.isclose(discriminant_winding(path), writhe, abs_tol=1e-9):
            raise AssertionError(f"discriminant winding mismatch for {name}")
        stats = {
            "signed_letter_counts": {str(x): word.count(x) for x in ALPHABET},
            "writhe": writhe,
            "endpoint_labels": induced_permutation(word),
            "pair_crossing_sums_01_02_12": labeled_pair_crossing_sums(word),
            "generator_switches": pair_switch_count(word),
            "determinant": three_braid_determinant_shadow(word),
        }
        if shared is not None and stats != shared:
            raise AssertionError("the two sets of matched statistics differ")
        shared = stats
        coefficients = three_braid_alexander(word)
        examples[name] = {
            "word": word,
            "coefficients_low_to_high": coefficients,
            "span": len(coefficients) - 1,
        }
    if examples["A"]["span"] == examples["B"]["span"]:
        raise AssertionError("the Alexander spans must separate these knots")
    return {"shared": shared, "examples": examples}


def audit(max_length: int) -> dict:
    """Count raw words, including cancellations and repetitions of knot types."""
    if max_length < 0:
        raise ValueError("max_length must be nonnegative")
    checked = knots = 0
    by_determinant = defaultdict(set)
    for length in range(max_length + 1):
        for word in all_words(length):
            checked += 1
            if closure_component_count(word) != 1:
                continue
            knots += 1
            coefficients = three_braid_alexander(word)
            # Shifting the exponents to start at zero only affects the sign at -1.
            at_minus_one = sum(coefficients[::2]) - sum(coefficients[1::2])
            determinant = three_braid_determinant_shadow(word)
            if abs(at_minus_one) != determinant:
                raise AssertionError(f"determinant mismatch for {word}")
            by_determinant[determinant].add(coefficients)
    return {
        "max_word_length": max_length,
        "signed_words": checked,
        "words_with_knot_closure": knots,
        "distinct_determinants": len(by_determinant),
        "distinct_polynomials": sum(map(len, by_determinant.values())),
        "polynomials_per_determinant": {
            str(d): len(group) for d, group in sorted(by_determinant.items())
        },
    }


def diagram() -> str:
    """Draw the words from left to right, keeping each initial strand's color."""
    colors = ("#2359ad", "#af421b", "#007568")
    paper = "#fafaf7"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 390">',
        '<title>Two orders of the same twelve signed crossings</title>',
        '<desc>Read each braid left to right. The signed numbers give the generator '
        'at each step. Colors follow the strands. Join each right endpoint to the '
        'left endpoint on the same row to close the braid.</desc>',
        f'<rect width="1000" height="390" rx="12" fill="{paper}"/>',
        '<g font-family="DejaVu Sans, sans-serif" text-anchor="middle" fill="#172c42">',
        '<path stroke="#d4dbdf" d="M24 195H976"/>',
    ]
    for row, (name, word) in enumerate(WORDS.items()):
        top = 42 + 195 * row
        svg.append(
            f'<text x="43" y="{top + 48}" font-size="26" font-weight="bold">{name}</text>'
        )
        order = [0, 1, 2]
        for step, letter in enumerate(word):
            x = 80 + 74 * step
            svg.append(
                f'<text x="{x + 37}" y="{top + 121}" font-size="20">{letter:+}</text>'
            )
            slot = abs(letter) - 1
            over = slot if letter > 0 else slot + 1
            under = 2 * slot + 1 - over
            idle = 2 - 2 * slot
            for start, end in ((idle, idle), (under, over), (over, under)):
                y, z = top + 40 * start, top + 40 * end
                curve = f'M{x} {y}c34 0 40 {z-y} 74 {z-y}'
                if start == over:
                    svg.append(
                        f'<path d="{curve}" stroke="{paper}" stroke-width="17" fill="none"/>'
                    )
                color = colors[order[start]]
                svg.append(
                    f'<path d="{curve}" stroke="{color}" stroke-width="8" '
                    'stroke-linecap="round" fill="none"/>'
                )
            order[slot], order[slot + 1] = order[slot + 1], order[slot]
    return "\n".join([*svg, "</g>", "</svg>", ""])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-word-length", type=int, default=8,
        help="enumerate through L (4^L words at length L)",
    )
    parser.add_argument("--write-results", action="store_true")
    args = parser.parse_args()
    if args.max_word_length < 0:
        parser.error("--max-word-length must be nonnegative")
    payload = {
        "matched_pair": check_pair(),
        "short_word_audit": audit(args.max_word_length),
    }
    output = json.dumps(payload, indent=2)
    if args.write_results:
        results = ROOT / "results"
        results.mkdir(exist_ok=True)
        (results / "alexander_closures.json").write_text(output + "\n", encoding="utf-8")
        (results / "alexander_braids.svg").write_text(diagram(), encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
