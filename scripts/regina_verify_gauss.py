"""Verify signed Gauss-code fixtures with Regina.

This helper is intended to run inside the WSL topology environment.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time
import traceback

import regina


def verify_fixture(fixture: dict) -> dict:
    started = time.perf_counter()
    result = {
        "fixture_id": fixture["fixture_id"],
        "regina_version": regina.versionString(),
        "import_status": "error",
        "error": "",
    }
    try:
        print(f"{fixture['fixture_id']}: importing Gauss code", flush=True)
        link = regina.Link.fromGauss(fixture["gauss_code"])
        result.update(
            {
                "import_status": "success",
                "diagram_crossing_count": link.size(),
                "component_count": link.countComponents(),
                "is_classical": link.isClassical(),
            }
        )
        print(
            f"{fixture['fixture_id']}: building complement from "
            f"{link.size()} crossings",
            flush=True,
        )
        complement_started = time.perf_counter()
        complement = link.complement(True)
        print(
            f"{fixture['fixture_id']}: testing {complement.size()}-tetrahedron "
            "complement for solid torus",
            flush=True,
        )
        result.update(
            {
                "complement_tetrahedra": complement.size(),
                "complement_is_solid_torus": complement.isSolidTorus(),
                "complement_elapsed_seconds": (
                    time.perf_counter() - complement_started
                ),
            }
        )
        print(f"{fixture['fixture_id']}: verification complete", flush=True)
    except Exception:
        result["error"] = traceback.format_exc(limit=8)
    result["elapsed_seconds"] = time.perf_counter() - started
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    fixtures = json.loads(Path(args.input).read_text(encoding="utf-8"))
    output = [verify_fixture(fixture) for fixture in fixtures]
    Path(args.output).write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
