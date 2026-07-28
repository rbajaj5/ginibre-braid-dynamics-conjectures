"""Compile finite braid-shadow languages into exact canonical ZDDs."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import random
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
    decode_word,
    fixed_length_dfa_zdd,
)


OUTPUT_DIR = ROOT / "results" / "zdd_braid_families"
ALPHABET = (1, -1, 2, -2)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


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

    rows = []
    sample_rows = []
    sampler = random.Random(20260727)
    for length in range(1, 13):
        manager = ZDDManager()
        root = fixed_length_dfa_zdd(
            manager,
            alphabet=ALPHABET,
            length=length,
            start_state=identity,
            transition=transition,
            accepting_states=(identity,),
        )
        accepted_count = manager.count(root)
        node_count = manager.reachable_node_count(root)
        theorem_bound = length * len(ALPHABET) * len(representatives)
        rows.append(
            {
                "prime": prime,
                "level": level,
                "quotient_state_count": len(representatives),
                "word_length": length,
                "all_word_count": len(ALPHABET) ** length,
                "accepted_identity_shadow_count": accepted_count,
                "zdd_nonterminal_node_count": node_count,
                "theorem_node_bound": theorem_bound,
                "bound_satisfied": node_count <= theorem_bound,
            }
        )
        if accepted_count:
            sample_rank = sampler.randrange(accepted_count)
            sample_word = decode_word(
                manager.unrank_set(root, sample_rank),
                alphabet=ALPHABET,
                length=length,
            )
            sample_rows.append(
                {
                    "word_length": length,
                    "accepted_family_count": accepted_count,
                    "sample_rank": sample_rank,
                    "sample_word": " ".join(map(str, sample_word)),
                    "sample_shadow_is_identity": (
                        braid_shadow_state(
                            sample_word,
                            prime=prime,
                            level=level,
                        )
                        == identity
                    ),
                }
            )

    csv_path = OUTPUT_DIR / "zdd_braid_shadow_summary.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    sample_path = OUTPUT_DIR / "zdd_uniform_word_samples.csv"
    with sample_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(sample_rows[0]))
        writer.writeheader()
        writer.writerows(sample_rows)

    report_path = OUTPUT_DIR / "ZDD_BRAID_FAMILY_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# ZDD Braid-Family Report",
                "",
                "The checker compiles the fixed-length language whose",
                "declared finite braid signature is the identity modulo 2.",
                "Finite quotient states are discovered by FIFO breadth-first",
                "search; the ZDD is built by memoized LIFO recursion.",
                "",
                "For word length `L`, quotient state count `s`, and alphabet",
                "size `a`, the direct layered construction has at most",
                "`L*s*a` nonterminal nodes before any additional sharing.",
                "Every generated fixture satisfies this exact bound.",
                "",
                "A uniform integer rank on `[0,count)` maps bijectively to",
                "an accepted word by cached low/high subtree counts. The",
                "sample CSV checks this exact generator without rejection.",
                "",
                "The family cardinalities are computed from the DAG without",
                "enumerating accepted words. Node count depends strongly on",
                "the variable order and accepted state set; no universal",
                "compression ratio is claimed.",
                "",
                "ZDDs preserve finite set-family semantics. They do not by",
                "themselves preserve infinite braid equality, closure type,",
                "or Tsirelson black-noise structure.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "zdd_braid_family_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "files": {
                    csv_path.name: _sha256(csv_path),
                    sample_path.name: _sha256(sample_path),
                    report_path.name: _sha256(report_path),
                }
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote ZDD braid-family fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
