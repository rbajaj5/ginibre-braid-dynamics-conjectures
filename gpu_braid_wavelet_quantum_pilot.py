"""GPU pilot for Daubechies braid descriptors and Fibonacci compilation."""

from __future__ import annotations

import argparse
import cmath
from collections import Counter, defaultdict
import csv
import json
from math import log, pi
from pathlib import Path
import platform
import subprocess
import sys
import time
from typing import Any

import torch

from src.braid_stats import free_reduce
from src.braid_wavelets import (
    BRAID_ALPHABET,
    braid_one_hot,
    cycle_spun_wavelet_fingerprint,
    fibonacci_word_unitaries,
    projective_unitary_distance,
    wavelet_besov_multiwell_energy,
)


ROOT = Path(__file__).resolve().parent


def synchronize() -> None:
    torch.cuda.synchronize()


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
        "gpu_capability": (
            list(torch.cuda.get_device_capability(0)) if available else []
        ),
        "nvidia_smi": nvidia_smi(),
        "uses_gpu_acceleration": available,
        "wavelet_backend": "PyTorch CUDA matrix transform",
        "quantum_backend": "PyTorch CUDA batched 2x2 complex matrices",
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "device_report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    (output_dir / "device_report.md").write_text(
        "# Device Report\n\n"
        + "\n".join(f"- **{key}:** `{value}`" for key, value in report.items())
        + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report, indent=2), flush=True)
    if not available:
        raise RuntimeError("CUDA is unavailable; no CPU fallback is allowed")
    return report


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def enumerate_words(
    length: int,
    alphabet: tuple[int, ...],
    *,
    device: torch.device,
) -> torch.Tensor:
    count = len(alphabet) ** length
    indices = torch.arange(count, device=device, dtype=torch.int64)
    symbols = torch.tensor(alphabet, device=device, dtype=torch.int64)
    digits = []
    for position in range(length):
        divisor = len(alphabet) ** (length - position - 1)
        digits.append((indices // divisor) % len(alphabet))
    return symbols[torch.stack(digits, dim=1)]


def word_text(word: tuple[int, ...] | list[int]) -> str:
    return " ".join(str(letter) for letter in word)


def target_gates(device: torch.device) -> dict[str, torch.Tensor]:
    dtype = torch.complex64
    root_two = 2**0.5
    return {
        "identity": torch.eye(2, device=device, dtype=dtype),
        "pauli_x": torch.tensor(
            ((0, 1), (1, 0)), device=device, dtype=dtype
        ),
        "hadamard": torch.tensor(
            ((1 / root_two, 1 / root_two), (1 / root_two, -1 / root_two)),
            device=device,
            dtype=dtype,
        ),
        "phase_t": torch.diag(
            torch.tensor(
                (1, cmath.exp(1j * pi / 4)),
                device=device,
                dtype=dtype,
            )
        ),
    }


def rounded_signature(row: torch.Tensor, digits: int = 6) -> tuple[float, ...]:
    return tuple(round(float(value), digits) for value in row.tolist())


def analyze_corpus(
    *,
    name: str,
    words: torch.Tensor,
    chunk_size: int,
    search_targets: bool,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, float]]:
    fingerprints: list[torch.Tensor] = []
    abelianizations: list[torch.Tensor] = []
    best: dict[str, list[tuple[float, tuple[int, ...]]]] = defaultdict(list)
    targets = target_gates(words.device) if search_targets else {}
    synchronize()
    start = time.perf_counter()
    for start_index in range(0, words.shape[0], chunk_size):
        stop_index = min(words.shape[0], start_index + chunk_size)
        chunk = words[start_index:stop_index]
        fingerprint = cycle_spun_wavelet_fingerprint(
            chunk, dtype=torch.float32
        )
        fingerprints.append(fingerprint.cpu())
        abelianizations.append(torch.sign(chunk).sum(dim=1).cpu())
        if search_targets:
            unitaries = fibonacci_word_unitaries(chunk)
            for target_name, target in targets.items():
                distances = projective_unitary_distance(unitaries, target)
                count = min(24, distances.numel())
                values, indices = torch.topk(
                    distances, k=count, largest=False
                )
                selected_words = chunk[indices].cpu().tolist()
                best[target_name].extend(
                    (float(value), tuple(word))
                    for value, word in zip(values.cpu().tolist(), selected_words)
                )
                best[target_name] = sorted(best[target_name])[:64]
        print(
            f"corpus={name} chunk={stop_index}/{words.shape[0]}",
            flush=True,
        )
    synchronize()
    elapsed = time.perf_counter() - start

    fingerprint_tensor = torch.cat(fingerprints)
    abelianization_tensor = torch.cat(abelianizations)
    signatures = [
        rounded_signature(row) for row in fingerprint_tensor
    ]
    counts = Counter(signatures)
    by_abelianization: dict[int, set[tuple[float, ...]]] = defaultdict(set)
    for exponent, signature in zip(
        abelianization_tensor.tolist(), signatures
    ):
        by_abelianization[int(exponent)].add(signature)
    collision_rows = [
        {
            "corpus": name,
            "word_length": words.shape[1],
            "word_count": words.shape[0],
            "fingerprint_dimension": fingerprint_tensor.shape[1],
            "rounding_digits": 6,
            "unique_fingerprints": len(counts),
            "largest_collision_class": max(counts.values()),
            "abelianization_class_count": len(by_abelianization),
            "max_fingerprints_within_one_abelianization": max(
                len(values) for values in by_abelianization.values()
            ),
            "wavelet_fingerprint_is_braid_invariant": False,
            "elapsed_seconds": elapsed,
        }
    ]

    target_rows: list[dict[str, Any]] = []
    for target_name, candidates in best.items():
        seen_reduced: set[tuple[int, ...]] = set()
        rank = 0
        for distance, raw_word in sorted(candidates):
            reduced = free_reduce(raw_word)
            if reduced in seen_reduced:
                continue
            seen_reduced.add(reduced)
            rank += 1
            target_rows.append(
                {
                    "corpus": name,
                    "target_gate": target_name,
                    "rank": rank,
                    "projective_unitary_distance": distance,
                    "raw_word": word_text(raw_word),
                    "raw_word_length": len(raw_word),
                    "reduced_word": word_text(reduced),
                    "reduced_word_length": len(reduced),
                    "probe_only": True,
                }
            )
            if rank == 10:
                break
    timing = {
        "corpus": name,
        "word_count": float(words.shape[0]),
        "elapsed_seconds": elapsed,
        "words_per_second": words.shape[0] / elapsed,
    }
    return collision_rows, target_rows, timing


def motif_rows(device: torch.device) -> list[dict[str, Any]]:
    motifs: dict[str, tuple[int, ...]] = {
        "single_generator_power": (1,) * 16,
        "alternating_positive": (1, 2) * 8,
        "pair_hold_1122": (1, 1, 2, 2) * 4,
        "pair_hold_1222": (1, 2, 2, 2) * 4,
        "pair_hold_neg1112": (-1, -1, -1, -2) * 4,
        "pair_hold_neg1222": (-1, -2, -2, -2) * 4,
        "signed_alternating": (1, -2) * 8,
        "cancellation_packets": (1, -1, 2, -2) * 4,
    }
    words = torch.tensor(list(motifs.values()), device=device)
    fingerprints = cycle_spun_wavelet_fingerprint(
        words, dtype=torch.float32
    )
    one_hot = braid_one_hot(words, dtype=torch.float32)
    energies = wavelet_besov_multiwell_energy(
        one_hot, epsilon=0.1, cycle_spin=True
    )
    rows: list[dict[str, Any]] = []
    for index, (name, word) in enumerate(motifs.items()):
        fingerprint = fingerprints[index].cpu().tolist()
        entropy = -sum(
            value * log(value)
            for value in fingerprint
            if value > 0
        )
        rows.append(
            {
                "fixture": name,
                "word": word_text(word),
                "word_length": len(word),
                "free_reduced_length": len(free_reduce(word)),
                "d4_cycle_spun_fingerprint": json.dumps(fingerprint),
                "wavelet_entropy": entropy,
                "besov_term": float(energies["besov"][index].item()),
                "multiwell_term": float(
                    energies["multiwell"][index].item()
                ),
                "simplex_term": float(energies["simplex"][index].item()),
                "descriptor_not_invariant": True,
                "relation_pair_unitary_max_error": "",
            }
        )

    relation_words = torch.tensor(
        ((1, 2, 1, 1), (2, 1, 2, 1)), device=device
    )
    relation_fingerprints = cycle_spun_wavelet_fingerprint(
        relation_words, dtype=torch.float32
    )
    relation_unitaries = fibonacci_word_unitaries(relation_words.cpu())
    unitary_error = float(
        (relation_unitaries[0] - relation_unitaries[1]).abs().max().item()
    )
    for index, name in enumerate(("braid_relation_left", "braid_relation_right")):
        word = tuple(int(value) for value in relation_words[index].cpu())
        rows.append(
            {
                "fixture": name,
                "word": word_text(word),
                "word_length": len(word),
                "free_reduced_length": len(free_reduce(word)),
                "d4_cycle_spun_fingerprint": json.dumps(
                    relation_fingerprints[index].cpu().tolist()
                ),
                "wavelet_entropy": float("nan"),
                "besov_term": float("nan"),
                "multiwell_term": float("nan"),
                "simplex_term": float("nan"),
                "descriptor_not_invariant": True,
                "relation_pair_unitary_max_error": unitary_error,
            }
        )
    return rows


def write_report(
    path: Path,
    *,
    device_report: dict[str, Any],
    collision_rows: list[dict[str, Any]],
    target_rows: list[dict[str, Any]],
    motifs: list[dict[str, Any]],
    timings: list[dict[str, float]],
) -> None:
    best_targets = {
        target: min(
            (
                row
                for row in target_rows
                if row["target_gate"] == target
            ),
            key=lambda row: row["projective_unitary_distance"],
        )
        for target in sorted({row["target_gate"] for row in target_rows})
    }
    relation_rows = [
        row for row in motifs if row["fixture"].startswith("braid_relation_")
    ]
    relation_distinct = (
        relation_rows[0]["d4_cycle_spun_fingerprint"]
        != relation_rows[1]["d4_cycle_spun_fingerprint"]
    )
    lines = [
        "# Daubechies-Bertozzi Braid/Quantum GPU Pilot",
        "",
        "## Scope",
        "",
        "This pilot combines compactly supported Daubechies multiresolution",
        "descriptors with a finite wavelet-Ginzburg-Landau control energy",
        "inspired by Dobrosotskaya and Bertozzi. It evaluates B3 words in",
        "a conventional Fibonacci-anyon representation.",
        "",
        "Wavelet fingerprints are sequence descriptors. They are not braid",
        "or knot invariants and are not quantum error-correcting codes.",
        "",
        "## GPU Audit",
        "",
        f"- CUDA used: `{device_report['torch_cuda_is_available']}`",
        f"- GPU: `{device_report['gpu_name']}`",
        f"- PyTorch: `{device_report['torch_version']}`",
        f"- CUDA runtime: `{device_report['torch_cuda_version']}`",
        "",
        "## Corpus Results",
        "",
        "| corpus | words | length | fingerprint dimension | unique rounded fingerprints | largest collision | words/s |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    timing_by_corpus = {row["corpus"]: row for row in timings}
    for row in collision_rows:
        timing = timing_by_corpus[row["corpus"]]
        lines.append(
            f"| {row['corpus']} | {row['word_count']} "
            f"| {row['word_length']} | {row['fingerprint_dimension']} "
            f"| {row['unique_fingerprints']} "
            f"| {row['largest_collision_class']} "
            f"| {timing['words_per_second']:.1f} |"
        )
    lines.extend(
        [
            "",
            "## Algebraic Gate",
            "",
            "The Fibonacci matrices satisfy the Artin braid relation in the",
            "unit tests. The words `1 2 1 1` and `2 1 2 1` therefore have",
            "the same represented unitary. Their cycle-spun D4 fingerprints",
            f"are distinct: `{relation_distinct}`. This is a positive control",
            "showing that wavelet descriptors cannot replace braid reduction",
            "or representation-level equality.",
            "",
            "## Exhaustive Length-8 Compilation Probe",
            "",
            "| target | best projective distance | raw word | reduced word |",
            "|---|---:|---|---|",
        ]
    )
    for target, row in best_targets.items():
        lines.append(
            f"| {target} | {row['projective_unitary_distance']:.8f} "
            f"| `{row['raw_word']}` | `{row['reduced_word']}` |"
        )
    lines.extend(
        [
            "",
            "These are fixed-length exhaustive probe results in one chosen",
            "representation and convention. They are not optimal compilation",
            "theorems.",
            "",
            "## Bertozzi-Style Variational Interpretation",
            "",
            "For a relaxed generator schedule `p(t)` on the four signed B3",
            "letters, the implemented finite energy is",
            "",
            "```text",
            "E_epsilon(p) = (epsilon/2) Besov_D4(p)",
            "               + (1/(4 epsilon)) Multiwell(p)",
            "               + simplex penalty.",
            "```",
            "",
            "The multiwell term vanishes on discrete one-hot generator",
            "schedules. The wavelet term distinguishes long dwell blocks from",
            "fine alternation across dyadic scales. This imports Bertozzi's",
            "localized variational philosophy, but no Gamma-convergence",
            "theorem is claimed for braid compilation.",
            "",
            "## Decision",
            "",
            "Use the D4 layer as a multiscale search coordinate or regularizer",
            "for quantum braid compilation. Keep algebraic normal forms and",
            "anyon representation matrices authoritative for equivalence.",
            "The next experiment should optimize relaxed schedules against a",
            "target unitary, then project to discrete braid words and verify",
            "the result algebraically.",
            "",
            "## Sources",
            "",
            "- I. Daubechies, *Ten Lectures on Wavelets* and the 1990",
            "  time-frequency localization paper.",
            "- J. Dobrosotskaya and A. L. Bertozzi, *Wavelet analogue of",
            "  the Ginzburg-Landau energy and its Gamma-convergence*.",
            "- A. Kitaev, *Fault-tolerant quantum computation by anyons*.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--smoke", action="store_true")
    mode.add_argument("--pilot", action="store_true")
    parser.add_argument("--chunk-size", type=int, default=8192)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    default_name = (
        "braid_wavelet_quantum_smoke"
        if args.smoke
        else "braid_wavelet_quantum_pilot"
    )
    output_dir = args.output_dir or ROOT / "results" / default_name
    if output_dir.exists() and any(output_dir.iterdir()) and not args.overwrite:
        raise FileExistsError(f"{output_dir} is nonempty; pass --overwrite")
    output_dir.mkdir(parents=True, exist_ok=True)
    report = device_audit(output_dir)
    device = torch.device("cuda:0")
    torch.manual_seed(20260727)
    torch.cuda.manual_seed_all(20260727)
    torch.cuda.reset_peak_memory_stats()

    signed_length = 4 if args.smoke else 8
    positive_length = 8 if args.smoke else 16
    signed_words = enumerate_words(
        signed_length, BRAID_ALPHABET, device=device
    )
    positive_words = enumerate_words(
        positive_length, (1, 2), device=device
    )
    all_collision_rows: list[dict[str, Any]] = []
    all_target_rows: list[dict[str, Any]] = []
    timings: list[dict[str, float]] = []
    for name, words, search_targets in (
        ("signed_exhaustive", signed_words, True),
        ("positive_exhaustive", positive_words, False),
    ):
        collisions, targets, timing = analyze_corpus(
            name=name,
            words=words,
            chunk_size=args.chunk_size,
            search_targets=search_targets,
        )
        all_collision_rows.extend(collisions)
        all_target_rows.extend(targets)
        timings.append(timing)

    motifs = motif_rows(device)
    timing_rows = [
        {
            **row,
            "peak_cuda_memory_allocated_bytes": int(
                torch.cuda.max_memory_allocated()
            ),
        }
        for row in timings
    ]
    write_csv(output_dir / "wavelet_collision_summary.csv", all_collision_rows)
    write_csv(
        output_dir / "fibonacci_target_compilation.csv", all_target_rows
    )
    write_csv(output_dir / "braid_wavelet_motif_fixtures.csv", motifs)
    write_csv(output_dir / "gpu_timing.csv", timing_rows)
    write_report(
        output_dir / "DAUBECHIES_BERTOZZI_BRAID_PILOT_REPORT.md",
        device_report=report,
        collision_rows=all_collision_rows,
        target_rows=all_target_rows,
        motifs=motifs,
        timings=timings,
    )
    print(
        f"complete signed={signed_words.shape[0]} "
        f"positive={positive_words.shape[0]} "
        f"peak_cuda_bytes={torch.cuda.max_memory_allocated()}",
        flush=True,
    )


if __name__ == "__main__":
    main()
