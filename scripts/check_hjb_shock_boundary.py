"""Write the exact HJB-to-shock boundary fixture."""

from __future__ import annotations

import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.hjb_shock_boundary import (  # noqa: E402
    classical_hjb_residual,
    distributional_flux_jump,
    is_lax_entropy_shock,
    rankine_hugoniot_speed,
    value_function,
)


OUTPUT_DIR = ROOT / "results" / "hjb_shock_boundary"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for time in (0.0, 0.5, 1.0, 2.0):
        for position in (-2.0, -1.0, 1.0, 2.0):
            rows.append(
                {
                    "time": time,
                    "position": position,
                    "value": value_function(time, position),
                    "classical_hjb_residual": (
                        classical_hjb_residual(position)
                    ),
                }
            )
    csv_path = OUTPUT_DIR / "hjb_classical_region.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    report_path = OUTPUT_DIR / "HJB_SHOCK_BOUNDARY_REPORT.md"
    report_path.write_text(
        "\n".join(
            [
                "# HJB Shock Boundary",
                "",
                "For initial value `V(0,x)=-|x|`, the Hopf-Lax viscosity",
                "solution is `V(t,x)=-|x|-t/2`. The classical HJB",
                "residual vanishes for `x!=0`, while the gradient is",
                "undefined at `x=0`.",
                "",
                "The gradient has Burgers states `u_L=1` and `u_R=-1`.",
                f"Rankine-Hugoniot speed: {rankine_hugoniot_speed(1, -1)}.",
                (
                    "Lax entropy condition: "
                    f"{is_lax_entropy_shock(1, -1)}."
                ),
                (
                    "Distributional flux-jump coefficient: "
                    f"{distributional_flux_jump(1, -1)}."
                ),
                "",
                "Thus classical differentiability fails, viscosity HJB",
                "continues, and the differentiated conservation law holds",
                "distributionally. This standard fixture is a presentation",
                "boundary, not a new shock theorem.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(f"wrote HJB shock fixtures to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
