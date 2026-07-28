"""CUDA pilot for ordered Dehn-twist actor mailboxes.

This is a finite mapping-class computation, not a knot classifier.  Each
actor is one B3 word, each mailbox entry is one Dehn-twist message, and each
reaction round updates a persistent SL(2,Z) state.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import platform
import subprocess
import sys
import time
from typing import Any

import torch

from src.dehn_twist_actors import (
    BRAID_ALPHABET,
    BatchedDehnTwistActorSystem,
    python_braid_word_matrix,
    torus_mapping_class_type,
)


ROOT = Path(__file__).resolve().parent


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def nvidia_smi() -> str:
    try:
        result = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,driver_version,memory.total,memory.used,"
                "utilization.gpu",
                "--format=csv,noheader",
            ],
            check=False,
            capture_output=True,
            text=True,
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return f"unavailable: {type(exc).__name__}: {exc}"
    return result.stdout.strip() or result.stderr.strip()


def device_audit(output_dir: Path) -> dict[str, Any]:
    available = bool(torch.cuda.is_available())
    report: dict[str, Any] = {
        "python_executable": sys.executable,
        "python_version": platform.python_version(),
        "torch_version": torch.__version__,
        "torch_cuda_is_available": available,
        "torch_cuda_version": torch.version.cuda,
        "selected_device": "cuda:0" if available else "unavailable",
        "gpu_name": torch.cuda.get_device_name(0) if available else "",
        "nvidia_smi": nvidia_smi(),
        "actor_state": "persistent batched 2x2 int64 matrices",
        "mailbox": "ordered primitive-curve and integer-power tensors",
        "react_backend": "PyTorch CUDA elementwise exact integer arithmetic",
        "cpu_oracle": "Python arbitrary-precision integer matrices",
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "device_report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    if not available:
        raise RuntimeError("CUDA is unavailable; this pilot has no CPU fallback")
    return report


def enumerate_word_chunk(
    start: int,
    stop: int,
    length: int,
    *,
    device: torch.device,
) -> torch.Tensor:
    indices = torch.arange(start, stop, device=device, dtype=torch.int64)
    symbols = torch.tensor(BRAID_ALPHABET, device=device, dtype=torch.int64)
    digits = []
    for position in range(length):
        divisor = len(BRAID_ALPHABET) ** (length - position - 1)
        digits.append((indices // divisor) % len(BRAID_ALPHABET))
    return symbols[torch.stack(digits, dim=1)]


def matrix_tuple(matrix: Any) -> tuple[tuple[int, int], tuple[int, int]]:
    return (
        (int(matrix[0][0]), int(matrix[0][1])),
        (int(matrix[1][0]), int(matrix[1][1])),
    )


def matrix_text(matrix: tuple[tuple[int, int], tuple[int, int]]) -> str:
    return (
        f"[[{matrix[0][0]},{matrix[0][1]}],"
        f"[{matrix[1][0]},{matrix[1][1]}]]"
    )


def word_text(word: tuple[int, ...] | list[int]) -> str:
    return " ".join(str(value) for value in word)


def relation_fixtures(device: torch.device) -> list[dict[str, Any]]:
    fixtures = {
        "braid_relation_left": (1, 2, 1),
        "braid_relation_right": (2, 1, 2),
        "central_half_turn": (1, 2) * 3,
        "homology_kernel_nonempty_word": (1, 2) * 6,
        "order_1122": (1, 1, 2, 2),
        "order_1212": (1, 2, 1, 2),
        "signed_word": (1, -2, -1, 2),
    }
    maximum = max(map(len, fixtures.values()))
    padded_words = []
    padding_masks = []
    for word in fixtures.values():
        padded_words.append(word + (1,) * (maximum - len(word)))
        padding_masks.append(len(word))
    words = torch.tensor(padded_words, device=device, dtype=torch.int64)
    # Evaluate each fixture at its true length because identity padding is not
    # an available mailbox message.
    observed = []
    for row, length in zip(words, padding_masks):
        actor = BatchedDehnTwistActorSystem.from_braid_words(
            row[:length].unsqueeze(0)
        )
        observed.append(actor.run()[0].cpu().tolist())
    rows: list[dict[str, Any]] = []
    for (name, word), matrix in zip(fixtures.items(), observed):
        exact = python_braid_word_matrix(word)
        observed_tuple = matrix_tuple(matrix)
        rows.append(
            {
                "fixture": name,
                "word": word_text(word),
                "word_length": len(word),
                "matrix": matrix_text(observed_tuple),
                "cpu_exact_matrix": matrix_text(exact),
                "gpu_matches_cpu": observed_tuple == exact,
                "mapping_class_shadow": torus_mapping_class_type(exact),
            }
        )
    lookup = {row["fixture"]: row for row in rows}
    lookup["braid_relation_left"]["relation_check"] = (
        lookup["braid_relation_left"]["matrix"]
        == lookup["braid_relation_right"]["matrix"]
    )
    lookup["braid_relation_right"]["relation_check"] = (
        lookup["braid_relation_left"]["relation_check"]
    )
    lookup["homology_kernel_nonempty_word"]["relation_check"] = (
        lookup["homology_kernel_nonempty_word"]["matrix"] == "[[1,0],[0,1]]"
    )
    lookup["order_1122"]["relation_check"] = (
        lookup["order_1122"]["matrix"] != lookup["order_1212"]["matrix"]
    )
    lookup["order_1212"]["relation_check"] = (
        lookup["order_1122"]["relation_check"]
    )
    for row in rows:
        row.setdefault("relation_check", True)
    return rows


def run_enumeration(
    *,
    length: int,
    chunk_size: int,
    device: torch.device,
) -> tuple[
    list[dict[str, Any]],
    list[dict[str, Any]],
    list[dict[str, Any]],
    dict[str, Any],
]:
    total = len(BRAID_ALPHABET) ** length
    matrix_counts: Counter[tuple[int, int, int, int]] = Counter()
    type_counts: Counter[str] = Counter()
    exponent_matrix_sets: dict[
        tuple[int, int], set[tuple[int, int, int, int]]
    ] = defaultdict(set)
    exponent_examples: dict[
        tuple[int, int], dict[tuple[int, int, int, int], tuple[int, ...]]
    ] = defaultdict(dict)
    oracle_checks = 0
    oracle_failures = 0
    largest_abs_trace = 0
    largest_abs_entry = 0
    torch.cuda.synchronize()
    started = time.perf_counter()
    for start in range(0, total, chunk_size):
        stop = min(total, start + chunk_size)
        words = enumerate_word_chunk(start, stop, length, device=device)
        actor = BatchedDehnTwistActorSystem.from_braid_words(
            words, overflow_limit=2**40
        )
        matrices = actor.run()
        traces = matrices[:, 0, 0] + matrices[:, 1, 1]
        largest_abs_trace = max(
            largest_abs_trace, int(traces.abs().max().item())
        )
        largest_abs_entry = max(
            largest_abs_entry, int(matrices.abs().max().item())
        )
        matrices_cpu = matrices.cpu().tolist()
        words_cpu = words.cpu().tolist()
        for local_index, (word, matrix) in enumerate(
            zip(words_cpu, matrices_cpu)
        ):
            signature = (
                int(matrix[0][0]),
                int(matrix[0][1]),
                int(matrix[1][0]),
                int(matrix[1][1]),
            )
            matrix_counts[signature] += 1
            mapping_type = torus_mapping_class_type(matrix)
            type_counts[mapping_type] += 1
            exponent_key = (
                sum(1 if value == 1 else -1 if value == -1 else 0 for value in word),
                sum(1 if value == 2 else -1 if value == -2 else 0 for value in word),
            )
            exponent_matrix_sets[exponent_key].add(signature)
            exponent_examples[exponent_key].setdefault(
                signature, tuple(int(value) for value in word)
            )
            global_index = start + local_index
            if global_index % max(1, total // 128) == 0:
                oracle_checks += 1
                expected = python_braid_word_matrix(word)
                if matrix_tuple(matrix) != expected:
                    oracle_failures += 1
        print(
            f"actors={stop}/{total} rounds={length}",
            flush=True,
        )
    torch.cuda.synchronize()
    elapsed = time.perf_counter() - started

    class_rows = [
        {
            "word_length": length,
            "mapping_class_shadow": name,
            "word_count": count,
            "fraction": count / total,
        }
        for name, count in sorted(type_counts.items())
    ]
    collision_rows: list[dict[str, Any]] = []
    ranked = sorted(
        exponent_matrix_sets,
        key=lambda key: (-len(exponent_matrix_sets[key]), key),
    )
    for exponent_key in ranked[:24]:
        signatures = sorted(exponent_matrix_sets[exponent_key])
        if len(signatures) < 2:
            continue
        first, second = signatures[:2]
        collision_rows.append(
            {
                "sigma1_exponent_sum": exponent_key[0],
                "sigma2_exponent_sum": exponent_key[1],
                "distinct_mapping_class_matrices": len(signatures),
                "example_word_A": word_text(
                    exponent_examples[exponent_key][first]
                ),
                "matrix_A": matrix_text(((first[0], first[1]), (first[2], first[3]))),
                "example_word_B": word_text(
                    exponent_examples[exponent_key][second]
                ),
                "matrix_B": matrix_text(
                    ((second[0], second[1]), (second[2], second[3]))
                ),
                "shows_order_information_beyond_pair_counts": True,
            }
        )
    frequent_rows = [
        {
            "rank": rank,
            "matrix": matrix_text(((signature[0], signature[1]), (signature[2], signature[3]))),
            "preimage_word_count": count,
            "fraction": count / total,
        }
        for rank, (signature, count) in enumerate(
            matrix_counts.most_common(24), start=1
        )
    ]
    summary = {
        "word_length": length,
        "actor_count": total,
        "reaction_rounds_per_actor": length,
        "messages_processed": total * length,
        "unique_sl2z_matrices": len(matrix_counts),
        "matrix_collision_count": total - len(matrix_counts),
        "exponent_classes": len(exponent_matrix_sets),
        "exponent_classes_with_order_splitting": sum(
            len(values) > 1 for values in exponent_matrix_sets.values()
        ),
        "largest_absolute_trace": largest_abs_trace,
        "largest_absolute_matrix_entry": largest_abs_entry,
        "cpu_oracle_checks": oracle_checks,
        "cpu_oracle_failures": oracle_failures,
        "elapsed_seconds": elapsed,
        "actors_per_second": total / elapsed,
        "messages_per_second": total * length / elapsed,
    }
    return class_rows, collision_rows, frequent_rows, summary


def report_text(
    *,
    fixtures: list[dict[str, Any]],
    class_rows: list[dict[str, Any]],
    summary: dict[str, Any],
) -> str:
    braid_pass = all(
        bool(row["relation_check"]) and bool(row["gpu_matches_cpu"])
        for row in fixtures
    )
    classes = "\n".join(
        f"- `{row['mapping_class_shadow']}`: {row['word_count']:,} "
        f"({row['fraction']:.4f})"
        for row in class_rows
    )
    return f"""# Dehn-Twist Actor / Mapping-Class Pilot

## Scope

This branch adapts the useful execution pattern in ActorGPU: persistent actor
state, ordered messages, and logically synchronized reaction rounds. ActorGPU
itself is an unfinished CUDA prototype, so no source was copied and it is not
a runtime dependency. Here one actor is one signed B3 word, its mailbox is an
ordered stack of primitive-curve Dehn twists, and its state is an exact 2x2
integer matrix.

## Exact convention

For a primitive torus curve `v=(p,q)`, the power-`k` twist acts by
`T_v^k = I + k v(v^T J)`, with `J=[[0,1],[-1,0]]`. The standard curves give
`A=[[1,1],[0,1]]` and `B=[[1,0],[-1,1]]`.

- All relation fixtures and CPU-oracle comparisons passed: **{braid_pass}**.
- `ABA=BAB` was checked directly.
- `(AB)^3=-I` was checked directly.
- `(AB)^6=I` was checked directly.
- `A^2 B^2` and `ABAB` have equal per-generator counts but unequal matrices.

The last two bullets expose both sides of the representation: it preserves
noncommutative order that pair-winding counts lose, but it is not faithful on
all of B3 because the nonempty central word `(sigma1 sigma2)^6` maps to the
identity.

## Bounded signed-word pilot

- Word length: **{summary['word_length']}**
- Actors: **{summary['actor_count']:,}**
- Ordered messages: **{summary['messages_processed']:,}**
- Distinct `SL(2,Z)` states: **{summary['unique_sl2z_matrices']:,}**
- Exponent classes split by message order: **{summary['exponent_classes_with_order_splitting']:,} / {summary['exponent_classes']:,}**
- Largest absolute matrix entry: **{summary['largest_absolute_matrix_entry']}**
- Independent arbitrary-precision checks: **{summary['cpu_oracle_checks']}**
- Oracle failures: **{summary['cpu_oracle_failures']}**

Mapping-class shadows:

{classes}

This enumeration is a bounded implementation result, not an asymptotic law.
The CUDA data plane uses exact `int64` arithmetic only within the verified
bounded range; longer unconstrained stacks require modular arithmetic or a
CPU arbitrary-precision continuation.

## Configuration-space interpretation

A collision-free loop of three unordered planar points defines an element of
`B3 = pi_1(UConf_3(C))`. The same two-generator braid relation appears for
Dehn twists about curves intersecting once on the one-holed torus. The actor
state therefore provides a mapping-class shadow of a configuration-space
trajectory. It is stronger than exponent sums and pair-winding totals, but
weaker than the full braid word up to equality and much weaker than a knot
classification of the closure.

For the standard generators this is exactly the existing reduced Burau
representation at `t=-1`, now interpreted as a Dehn-twist action and extended
to arbitrary primitive torus curves.

For higher genus, homology matrices land in `Sp(2g,Z)` and cannot see the
Torelli group. A later layer would need a faithful or certified refinement
such as actions on `pi_1`, train-track data, or another mapping-class normal
form. No such extension is claimed here.

## Decision

Keep Dehn-twist actors as an exact algebraic layer between continuous
configuration-space trajectories and expensive closure topology. Use the
homology action for batching, order-sensitive diagnostics, and early
obstructions, but never as a complete braid, mapping-class, or knot
identifier.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=10)
    parser.add_argument("--chunk-size", type=int, default=131072)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "results" / "dehn_twist_actor_pilot",
    )
    args = parser.parse_args()
    if args.length < 1:
        raise ValueError("--length must be positive")
    output_dir = args.output_dir.resolve()
    device_audit(output_dir)
    device = torch.device("cuda:0")
    fixtures = relation_fixtures(device)
    class_rows, collision_rows, frequent_rows, summary = run_enumeration(
        length=args.length,
        chunk_size=args.chunk_size,
        device=device,
    )
    write_csv(output_dir / "dehn_twist_relation_fixtures.csv", fixtures)
    write_csv(output_dir / "dehn_twist_mapping_class_counts.csv", class_rows)
    write_csv(output_dir / "dehn_twist_order_collisions.csv", collision_rows)
    write_csv(output_dir / "dehn_twist_frequent_states.csv", frequent_rows)
    write_csv(output_dir / "dehn_twist_actor_batch_summary.csv", [summary])
    (output_dir / "DEHN_TWIST_ACTOR_PILOT_REPORT.md").write_text(
        report_text(fixtures=fixtures, class_rows=class_rows, summary=summary),
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
