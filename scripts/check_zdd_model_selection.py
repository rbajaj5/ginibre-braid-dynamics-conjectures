"""Select ZDD variable orders on calibration lengths and test holdout length."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.braid_language_learning import (  # noqa: E402
    braid_shadow_state,
    enumerate_shadow_image,
)
from src.zdd_braid_families import (  # noqa: E402
    ZDDManager,
    fixed_length_dfa_zdd,
)


ALPHABET = (1, -1, 2, -2)
CALIBRATION_LENGTHS = (2, 4, 6)
HOLDOUT_LENGTHS = (8,)
OUTPUT_DIR = ROOT / "results" / "zdd_braid_families"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def variable_order(
    strategy: str,
    *,
    length: int,
    width: int,
) -> tuple[int, ...]:
    tokens = [
        (position, symbol)
        for position in range(length)
        for symbol in range(width)
    ]
    if strategy == "position_major_fifo":
        ordered = tokens
    elif strategy == "reverse_position_major_lifo":
        ordered = [
            (position, symbol)
            for position in reversed(range(length))
            for symbol in range(width)
        ]
    elif strategy == "symbol_major":
        ordered = [
            (position, symbol)
            for symbol in range(width)
            for position in range(length)
        ]
    else:
        raise ValueError(f"unknown variable-order strategy: {strategy}")
    return tuple(
        position * width + symbol + 1
        for position, symbol in ordered
    )


def relabel_family(
    family: tuple[frozenset[int], ...],
    order: tuple[int, ...],
) -> tuple[frozenset[int], ...]:
    rank = {
        original_variable: ordered_variable
        for ordered_variable, original_variable in enumerate(order, start=1)
    }
    return tuple(
        frozenset(rank[variable] for variable in member)
        for member in family
    )


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    prime = 2
    level = 1
    representatives = enumerate_shadow_image(prime=prime, level=level)
    identity = braid_shadow_state((), prime=prime, level=level)

    def transition(state, letter):
        return braid_shadow_state(
            representatives[state] + (letter,),
            prime=prime,
            level=level,
        )

    strategies = (
        "position_major_fifo",
        "reverse_position_major_lifo",
        "symbol_major",
    )
    rows = []
    lengths = CALIBRATION_LENGTHS + HOLDOUT_LENGTHS
    for length in lengths:
        source_manager = ZDDManager()
        source_root = fixed_length_dfa_zdd(
            source_manager,
            alphabet=ALPHABET,
            length=length,
            start_state=identity,
            transition=transition,
            accepting_states=(identity,),
        )
        family = tuple(source_manager.enumerate_sets(source_root))
        for strategy in strategies:
            order = variable_order(
                strategy,
                length=length,
                width=len(ALPHABET),
            )
            manager = ZDDManager()
            root = manager.from_family(relabel_family(family, order))
            rows.append(
                {
                    "partition": (
                        "calibration"
                        if length in CALIBRATION_LENGTHS
                        else "holdout"
                    ),
                    "word_length": length,
                    "strategy": strategy,
                    "accepted_family_count": manager.count(root),
                    "zdd_nonterminal_node_count": (
                        manager.reachable_node_count(root)
                    ),
                }
            )

    calibration_scores = {
        strategy: sum(
            row["zdd_nonterminal_node_count"]
            for row in rows
            if row["partition"] == "calibration"
            and row["strategy"] == strategy
        )
        for strategy in strategies
    }
    minimum_score = min(calibration_scores.values())
    selected = tuple(
        strategy
        for strategy, score in calibration_scores.items()
        if score == minimum_score
    )
    for row in rows:
        row["calibration_total_nodes"] = calibration_scores[row["strategy"]]
        row["selected_on_calibration"] = row["strategy"] in selected

    csv_path = OUTPUT_DIR / "zdd_variable_order_model_selection.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    holdout_rows = [row for row in rows if row["partition"] == "holdout"]
    holdout_minimum = min(
        row["zdd_nonterminal_node_count"]
        for row in holdout_rows
    )
    holdout_lines = [
        (
            f"- `{row['strategy']}`: "
            f"{row['zdd_nonterminal_node_count']} nodes"
        )
        for row in holdout_rows
    ]
    report_path = OUTPUT_DIR / "ZDD_MODEL_SELECTION_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# ZDD Variable-Order Model Selection",
                "",
                "Candidate variable orders were selected using exact",
                "nonterminal-node counts at lengths 2, 4, and 6. Length 8",
                "was held out until the selection rule was frozen.",
                "",
                "Calibration scores:",
                *[
                    f"- `{strategy}`: {calibration_scores[strategy]} nodes"
                    for strategy in strategies
                ],
                "",
                "Selected calibration strategy or tie set:",
                *[f"- `{strategy}`" for strategy in selected],
                "",
                "Holdout scores:",
                *holdout_lines,
                "",
                f"Minimum holdout node count: {holdout_minimum}.",
                "Forward and reverse position-major orders tie. The",
                "identity-shadow language is reversal symmetric enough that",
                "direction is erased in this fixture, while grouping all",
                "choices for each position remains strongly preferable to",
                "grouping by symbol.",
                "",
                "This is structural representation selection, not a",
                "psycholinguistic fit and not statistical evidence about",
                "human working memory. The linguistic paper motivates",
                "testing locality instead of treating crossings themselves",
                "as the resource cost.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    manifest_path = OUTPUT_DIR / "zdd_model_selection_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "files": {
                    csv_path.name: sha256(csv_path),
                    report_path.name: sha256(report_path),
                }
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote ZDD model-selection fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
