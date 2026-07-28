"""Generate analytic stochastic-resonance response fixtures."""

from __future__ import annotations

import csv
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.stochastic_resonance_almost_periodic import (
    ForcingMode,
    input_mean_square,
    mode_gain_and_lag,
    response_mean_square,
    single_mode_critical_balance,
    single_mode_optimal_noise,
)


OUTPUT_DIR = ROOT / "results" / "stochastic_resonance_almost_periodic"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def optimum_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for frequency in (0.1, 0.3, 1.0, 3.0):
        optimum = single_mode_optimal_noise(
            frequency=frequency,
            prefactor=1.0,
            barrier=1.0,
        )
        mode = (ForcingMode(1.0, frequency),)
        rows.append(
            {
                "frequency": frequency,
                "prefactor": 1.0,
                "barrier": 1.0,
                "forcing_scale": 0.1,
                "optimal_noise": f"{optimum:.15g}",
                "critical_balance_residual": f"{single_mode_critical_balance(optimum, frequency=frequency, prefactor=1.0, barrier=1.0):.6g}",
                "response_power_at_optimum": f"{response_mean_square(mode, noise=optimum, forcing_scale=0.1, prefactor=1.0, barrier=1.0):.15g}",
                "unique_optimum_proved": True,
                "optimal_noise_below_barrier": optimum < 1.0,
            }
        )
    return rows


def spectrum_rows() -> list[dict[str, Any]]:
    modes = (
        ForcingMode(1.0, 1.0, 0.0),
        ForcingMode(0.5, math.sqrt(2.0), 0.3),
        ForcingMode(0.25, math.sqrt(3.0), -0.4),
    )
    rows: list[dict[str, Any]] = []
    for noise in (0.05, 0.1, 0.2, 0.4, 0.7, 1.0, 2.0, 5.0):
        for index, mode in enumerate(modes):
            amplitude, lag = mode_gain_and_lag(
                mode,
                noise=noise,
                forcing_scale=0.1,
                prefactor=1.0,
                barrier=1.0,
            )
            rows.append(
                {
                    "noise": noise,
                    "mode_index": index,
                    "input_amplitude": mode.amplitude,
                    "frequency": f"{mode.frequency:.15g}",
                    "phase": mode.phase,
                    "output_amplitude": f"{amplitude:.15g}",
                    "phase_lag": f"{lag:.15g}",
                    "total_input_mean_square": f"{input_mean_square(modes):.15g}",
                    "total_output_mean_square": f"{response_mean_square(modes, noise=noise, forcing_scale=0.1, prefactor=1.0, barrier=1.0):.15g}",
                }
            )
    return rows


def report_text(optima: list[dict[str, Any]]) -> str:
    return f"""# Stochastic Resonance and Bohr Almost-Periodic Response

## T72 exact reduced-model result

For a finite trigonometric forcing, the linearized symmetric two-state
equation preserves every input frequency. With

```text
r(D)=r_0 exp(-Delta/D),
```

the response power vanishes as `D->0` and `D->infinity`, so every nonzero
finite-frequency input with nonzero forcing scale has an interior noise
optimum.

For one frequency the optimum is unique and solves

```text
D (4 r(D)^2 + omega^2) = Delta omega^2.
```

The generated calibrations cover {len(optima)} frequencies. Every numerical
root has residual below
**{max(abs(float(row["critical_balance_residual"])) for row in optima):.3g}**
and lies strictly below the declared barrier.

## Two notions of almost periodicity

This is Bohr almost periodicity in time. It is not Wigderson's
finite-group convolution almost periodicity. The shared phrase does not
create a theorem connecting them.

## Infinite-dimensional update

The 2015 MathOverflow question asked whether stochastic resonance has an SPDE
formulation. Berglund and Nader later proved such a result for periodically
forced SPDEs on the one-dimensional torus:

https://arxiv.org/abs/2107.07292

They establish a critical noise intensity separating exponentially unlikely
from overwhelmingly likely transitions between stable branches, with
Sobolev-norm concentration estimates. Their result is stronger and genuinely
infinite-dimensional; this package does not reprove it.

## Braid and Boltzmann boundary

A braid application would need multiple metastable channels whose ordered
transitions implement noncommuting generators. The scalar response here
cannot establish that. A Boltzmann or master-equation description would
additionally require a justified kinetic limit and collision-history
closure. Those remain open in C44-C46 and C55.

## Scope

- The response formulas are analytic; no stochastic simulation was run.
- The Kramers rate is an assumed metastable ansatz.
- No SPDE, Ginibre, braid, knot, or quantum-computing theorem follows.
- T72 is standard linear-response mathematics, not a literature breakthrough.
"""


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    optima = optimum_rows()
    spectra = spectrum_rows()
    optimum_path = OUTPUT_DIR / "single_mode_noise_optima.csv"
    spectrum_path = OUTPUT_DIR / "bohr_mode_response.csv"
    report_path = OUTPUT_DIR / "STOCHASTIC_RESONANCE_BOHR_REPORT.md"
    write_csv(optimum_path, optima)
    write_csv(spectrum_path, spectra)
    report_path.write_text(report_text(optima), encoding="utf-8")
    artifacts = (optimum_path, spectrum_path, report_path)
    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "generator": "scripts/check_stochastic_resonance_almost_periodic.py",
        "artifacts": {
            path.name: {
                "sha256": sha256(path),
                "bytes": path.stat().st_size,
            }
            for path in artifacts
        },
    }
    (OUTPUT_DIR / "stochastic_resonance_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"wrote stochastic-resonance fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
