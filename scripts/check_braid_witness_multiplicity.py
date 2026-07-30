#!/usr/bin/env python3
"""Enumerate the word-to-permutation multiplicity boundary for signed B3."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
from collections import Counter
from pathlib import Path
from typing import Iterable


ALPHABET = (1, -1, 2, -2)
IDENTITY = (0, 1, 2)


def compose(
    left: tuple[int, int, int],
    right: tuple[int, int, int],
) -> tuple[int, int, int]:
    """Return left after right."""
    return tuple(left[right[index]] for index in range(3))


def permutation_endpoint(word: Iterable[int]) -> tuple[int, int, int]:
    transpositions = {
        1: (1, 0, 2),
        -1: (1, 0, 2),
        2: (0, 2, 1),
        -2: (0, 2, 1),
    }
    endpoint = IDENTITY
    for letter in word:
        endpoint = compose(endpoint, transpositions[letter])
    return endpoint


def format_permutation(permutation: tuple[int, int, int]) -> str:
    return "".join(str(value + 1) for value in permutation)


def enumerate_rows(length: int) -> tuple[list[dict[str, object]], dict[str, object]]:
    words = list(itertools.product(ALPHABET, repeat=length))
    counts = Counter(permutation_endpoint(word) for word in words)
    rows = [
        {
            "word_length": length,
            "permutation_endpoint": format_permutation(permutation),
            "witness_count": count,
            "word_probability": count / len(words),
            "uniform_reachable_state_probability": 1.0 / len(counts),
            "uniform_on_reachable_states": (
                count * len(counts) == len(words)
            ),
        }
        for permutation, count in sorted(counts.items())
    ]
    probabilities = [row["word_probability"] for row in rows]
    uniform_probability = 1.0 / len(rows)
    total_variation = 0.5 * sum(
        abs(probability - uniform_probability)
        for probability in probabilities
    )
    summary = {
        "status": "pass",
        "alphabet": list(ALPHABET),
        "word_length": length,
        "word_count": len(words),
        "reachable_permutation_states": len(counts),
        "minimum_endpoint_multiplicity": min(counts.values()),
        "maximum_endpoint_multiplicity": max(counts.values()),
        "pushforward_total_variation_from_uniform_reachable_state": (
            total_variation
        ),
        "uniform_words_imply_uniform_endpoints": (
            len(set(counts.values())) == 1
        ),
        "claim_scope": (
            "finite word-to-S3 multiplicity fixture; no NP-oracle execution"
        ),
    }
    return rows, summary


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=2)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("results/braid_witness_multiplicity"),
    )
    args = parser.parse_args()
    if args.length < 0:
        raise ValueError("length must be nonnegative")

    rows, summary = enumerate_rows(args.length)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir / "endpoint_multiplicities.csv", rows)
    (args.output_dir / "verification.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
