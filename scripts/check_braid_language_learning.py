"""Generate finite-shadow braid-language learning fixtures."""

from __future__ import annotations

import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.braid_language_learning import (
    enumerate_shadow_image,
    finite_class_failure_upper_bound,
    realizable_pac_sample_bound,
    shadow_hypothesis_count,
)


OUTPUT_DIR = ROOT / "results" / "braid_language_learning"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    epsilon = 0.05
    delta = 0.01
    rows: list[dict[str, object]] = []
    for prime, level in ((2, 1), (3, 1), (2, 2)):
        image = enumerate_shadow_image(prime=prime, level=level)
        state_count = len(image)
        sample_bound = realizable_pac_sample_bound(
            state_count,
            epsilon=epsilon,
            delta=delta,
        )
        rows.append(
            {
                "prime": prime,
                "level": level,
                "shadow_state_count": state_count,
                "subset_hypothesis_count": shadow_hypothesis_count(state_count),
                "epsilon": epsilon,
                "delta": delta,
                "realizable_pac_sample_bound": sample_bound,
                "union_bound_at_sample_bound": finite_class_failure_upper_bound(
                    state_count,
                    sample_bound,
                    epsilon=epsilon,
                ),
            }
        )

    csv_path = OUTPUT_DIR / "finite_shadow_learning_bounds.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    report_path = OUTPUT_DIR / "BRAID_LANGUAGE_LEARNING_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# Finite-Shadow Braid-Language Learning Report",
                "",
                "For a fixed finite quotient `phi:B3->Q`, every accepted-state",
                "language `phi^(-1)(S)` is identifiable from positive text.",
                "With labeled IID samples, the all-subsets concept class has",
                "`2^|Q|` hypotheses and the standard finite-class PAC bound.",
                "",
                "The fixtures enumerate the actual matrix-plus-exponent image,",
                "rather than substituting the ambient codomain size.",
                "",
                "These languages are regular finite shadows. The result does",
                "not learn the full braid group, closure topology, or a mildly",
                "context-sensitive gesture grammar.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "braid_language_learning_manifest.json"
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/check_braid_language_learning.py",
        "artifacts": {
            csv_path.name: {"sha256": _sha256(csv_path), "bytes": csv_path.stat().st_size},
            report_path.name: {
                "sha256": _sha256(report_path),
                "bytes": report_path.stat().st_size,
            },
        },
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote braid-language learning fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
