"""Write exact endpoint-erasure fixtures and literature-scope boundaries."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.circular_dyson_path_boundary import (  # noqa: E402
    delaunay_flip_erasure_witnesses,
    endpoint_erasure_witnesses,
    rank_observation_collides,
)


OUTPUT_DIR = ROOT / "results" / "circular_dyson_path_boundary"


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    witness_rows = list(endpoint_erasure_witnesses())
    witness_path = OUTPUT_DIR / "endpoint_rank_witnesses.csv"
    _write_csv(witness_path, witness_rows)

    delaunay_rows = list(delaunay_flip_erasure_witnesses())
    delaunay_path = OUTPUT_DIR / "delaunay_flip_witnesses.csv"
    _write_csv(delaunay_path, delaunay_rows)

    scope_rows = [
        {
            "source": "Buijsman 2024",
            "object": "circular Dyson endpoint evolution at beta=2",
            "usable_here": "fast endpoint null baseline",
            "not_supplied": "intermediate path or braid history",
        },
        {
            "source": "Abuzaid-Olsiewski Healey-Peltola 2025",
            "object": "path-space LDP in the ordered circular chamber",
            "usable_here": "Dyson-Dirichlet control-energy template",
            "not_supplied": "crossing braid classes or a transverse lift",
        },
        {
            "source": "Hannay 2019",
            "object": "planar Brownian-loop winding around marked points",
            "usable_here": "finite distinct-point winding correlation",
            "not_supplied": "finite marginal second moment",
        },
    ]
    scope_path = OUTPUT_DIR / "literature_scope_boundaries.csv"
    _write_csv(scope_path, scope_rows)

    collision = rank_observation_collides((), (1, 2, 1, 2, 1, 2))
    report_path = OUTPUT_DIR / "CIRCULAR_DYSON_PATH_BOUNDARY_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# Circular Dyson Path and Winding Boundary",
                "",
                "## Exact endpoint witness",
                "",
                "The identity braid and the positive B3 full twist",
                "`(sigma_1 sigma_2)^3` have the same endpoint permutation.",
                f"The executable rank-collision check returns `{collision}`.",
                "Their exponent sums are 0 and 6, and their labelled-pair",
                "winding vectors are `(0,0,0)` and `(1,1,1)`.",
                "",
                "This is the concrete B3 instance of the standard exact",
                "sequence `1 -> P_n -> B_n -> S_n -> 1`. Any observation",
                "that keeps only endpoint ranks factors through `S_n` and",
                "cannot recover pure-braid history.",
                "",
                "## Exact kinetic-Delaunay witness",
                "",
                "A stationary labelled triangle and the same triangle",
                "rigidly rotated once through `2 pi` both retain the",
                "labelled Delaunay graph `K3` with zero edge flips. The",
                "stationary path is the identity braid; the rotating path",
                "is the B3 full twist. Therefore Delaunay flip history alone",
                "does not determine braid class.",
                "",
                "Simple cycles in each planar Delaunay triangulation are",
                "Jordan polygons, so they provide inside/outside and local",
                "patch certificates. General winding still requires signed",
                "degree, and braid reconstruction also requires temporal",
                "ordering.",
                "",
                "## Literature boundary",
                "",
                "Buijsman's circular-Dyson algorithm is useful when only",
                "the evolved endpoint is wanted. It is therefore a fast",
                "endpoint null baseline, not a trajectory or braid sampler.",
                "",
                "Abuzaid, Olsiewski Healey, and Peltola prove a finite-time",
                "large-deviation principle in an ordered cyclic chamber.",
                "Its Dyson-Dirichlet energy is a strong control template,",
                "but the ordered model does not itself permit Artin",
                "exchanges. A braid-valued use requires a separately",
                "defined transverse, weakly nonnormal lift.",
                "",
                "Hannay proves that raw planar Brownian-loop winding about",
                "one point has infinite mean square, while the correlation",
                "between windings about two distinct points is finite.",
                "Consequently T78 cannot be applied to raw point-puncture",
                "windings. It requires bounded, truncated, mollified,",
                "finite-core, or otherwise square-integrable observables.",
                "",
                "## Novelty status",
                "",
                "T80 and T82 are standard-derived observability",
                "consequences. T81 is an exact scope correction derived",
                "from Hannay's published result. C59-C60 are open. No new",
                "Dyson, winding, SLE, or last-passage-percolation theorem is",
                "claimed.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest_path = OUTPUT_DIR / "circular_dyson_path_boundary_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "files": {
                    path.name: _sha256(path)
                    for path in (
                        witness_path,
                        delaunay_path,
                        scope_path,
                        report_path,
                    )
                }
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote circular-Dyson path-boundary fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
