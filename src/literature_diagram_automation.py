"""Image-first fixtures for mining orthogonal knot diagrams from papers.

The raster detector is deliberately narrow.  It recognizes crossings drawn as
orthogonal black strands with a visible gap in the under-strand.  It does not
trace components or recover a Gauss/PD code.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
from typing import Iterable


def parse_gauss_code_from_tex(tex: str, figure_file: str) -> list[int]:
    """Extract the paper-supplied Gauss code following one figure include."""
    include_pattern = re.compile(
        rf"\\includegraphics(?:\[[^\]]*\])?\{{{re.escape(figure_file)}\}}"
    )
    include = include_pattern.search(tex)
    if include is None:
        raise ValueError(f"figure include not found: {figure_file}")

    marker = "Gauss code:"
    start = tex.find(marker, include.end())
    if start < 0:
        raise ValueError(f"Gauss-code marker not found after {figure_file}")
    start += len(marker)
    while start < len(tex) and tex[start].isspace():
        start += 1
    if tex.startswith(r"\texttt{", start):
        start += len(r"\texttt{")
        end = tex.find("}", start)
    else:
        endings = [
            position
            for position in (tex.find(r"\label", start), tex.find("}", start))
            if position >= 0
        ]
        end = min(endings) if endings else -1
    if end < 0:
        raise ValueError(f"unterminated Gauss code after {figure_file}")

    tokens = tex[start:end].split()
    try:
        return [int(token) for token in tokens]
    except ValueError as exc:
        raise ValueError(f"non-integer Gauss token after {figure_file}") from exc


def validate_gauss_code(code: Iterable[int], expected_crossings: int) -> dict:
    """Check the signed-Gauss fixture convention used by Burton et al."""
    values = list(code)
    absolute_counts = Counter(abs(value) for value in values)
    signs_by_label: dict[int, set[int]] = {}
    for value in values:
        signs_by_label.setdefault(abs(value), set()).add(1 if value > 0 else -1)

    expected_labels = set(range(1, expected_crossings + 1))
    observed_labels = set(absolute_counts)
    count_ok = len(values) == 2 * expected_crossings
    labels_ok = observed_labels == expected_labels
    twice_ok = all(count == 2 for count in absolute_counts.values())
    opposite_signs_ok = all(
        signs_by_label.get(label) == {-1, 1} for label in expected_labels
    )
    valid = count_ok and labels_ok and twice_ok and opposite_signs_ok

    return {
        "valid": valid,
        "token_count": len(values),
        "expected_token_count": 2 * expected_crossings,
        "count_ok": count_ok,
        "labels_ok": labels_ok,
        "twice_ok": twice_ok,
        "opposite_signs_ok": opposite_signs_ok,
        "missing_labels": sorted(expected_labels - observed_labels),
        "extra_labels": sorted(observed_labels - expected_labels),
        "bad_multiplicities": {
            str(label): count
            for label, count in sorted(absolute_counts.items())
            if count != 2
        },
    }


def _arm_fraction(ink, x: int, y: int, direction: str, r0: int, r1: int, width: int):
    import numpy as np

    height, image_width = ink.shape
    occupied = []
    for distance in range(r0, r1):
        if direction == "left":
            column = max(0, x - distance)
            sample = ink[max(0, y - width) : y + width + 1, column]
        elif direction == "right":
            column = min(image_width - 1, x + distance)
            sample = ink[max(0, y - width) : y + width + 1, column]
        elif direction == "up":
            row = max(0, y - distance)
            sample = ink[row, max(0, x - width) : x + width + 1]
        else:
            row = min(height - 1, y + distance)
            sample = ink[row, max(0, x - width) : x + width + 1]
        occupied.append(bool(sample.max()))
    return float(np.mean(occupied))


def _central_support(ink, x: int, y: int, orientation: str, radius: int, width: int):
    import numpy as np

    height, image_width = ink.shape
    occupied = []
    for offset in range(-radius, radius + 1):
        if orientation == "horizontal":
            column = min(image_width - 1, max(0, x + offset))
            sample = ink[max(0, y - width) : y + width + 1, column]
        else:
            row = min(height - 1, max(0, y + offset))
            sample = ink[row, max(0, x - width) : x + width + 1]
        occupied.append(bool(sample.max()))
    return float(np.mean(occupied))


def detect_orthogonal_crossings(
    image_path: str | Path,
    *,
    dpi: int = 300,
    overlay_path: str | Path | None = None,
) -> dict:
    """Locate gapped orthogonal crossings in a rendered projection.

    The constants scale from a 300-DPI calibration.  A candidate must have
    ink-supported arms in all four cardinal directions, which rejects rounded
    corners that survive the horizontal/vertical morphology.
    """
    try:
        import cv2
        import numpy as np
    except ImportError as exc:
        raise RuntimeError(
            "diagram extraction requires numpy and opencv-python-headless"
        ) from exc

    image_path = Path(image_path)
    grayscale = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
    if grayscale is None:
        raise ValueError(f"could not read image: {image_path}")

    _, ink = cv2.threshold(
        grayscale, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )
    scale = dpi / 300.0
    line_kernel = max(5, int(round(13 * scale)))
    bridge_kernel = max(line_kernel + 2, int(round(31 * scale)))
    intersection_dilation = max(3, int(round(7 * scale)))
    arm_start = max(3, int(round(10 * scale)))
    arm_stop = max(arm_start + 3, int(round(28 * scale)))
    arm_width = max(2, int(round(4 * scale)))

    horizontal = cv2.morphologyEx(
        ink,
        cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (line_kernel, 1)),
    )
    vertical = cv2.morphologyEx(
        ink,
        cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (1, line_kernel)),
    )
    horizontal_bridged = cv2.morphologyEx(
        horizontal,
        cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_RECT, (bridge_kernel, 1)),
    )
    vertical_bridged = cv2.morphologyEx(
        vertical,
        cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_RECT, (1, bridge_kernel)),
    )
    dilation = np.ones(
        (intersection_dilation, intersection_dilation), dtype=np.uint8
    )
    intersections = cv2.bitwise_and(
        cv2.dilate(horizontal_bridged, dilation),
        cv2.dilate(vertical_bridged, dilation),
    )

    component_count, _, stats, centroids = cv2.connectedComponentsWithStats(
        (intersections > 0).astype(np.uint8), 8
    )
    candidates = []
    minimum_component_area = max(4, int(round(10 * scale * scale)))
    for component in range(1, component_count):
        if int(stats[component, cv2.CC_STAT_AREA]) < minimum_component_area:
            continue
        x_float, y_float = centroids[component]
        x, y = int(round(x_float)), int(round(y_float))
        arms = {
            direction: _arm_fraction(
                ink, x, y, direction, arm_start, arm_stop, arm_width
            )
            for direction in ("left", "right", "up", "down")
        }
        if min(arms.values()) <= 0.72:
            continue

        support_radius = max(3, int(round(8 * scale)))
        horizontal_support = _central_support(
            ink, x, y, "horizontal", support_radius, arm_width
        )
        vertical_support = _central_support(
            ink, x, y, "vertical", support_radius, arm_width
        )
        over_orientation = (
            "horizontal" if horizontal_support >= vertical_support else "vertical"
        )
        candidates.append(
            {
                "x": x,
                "y": y,
                "over_orientation": over_orientation,
                "horizontal_support": horizontal_support,
                "vertical_support": vertical_support,
                "arm_support": arms,
            }
        )

    candidates.sort(key=lambda candidate: (candidate["y"], candidate["x"]))
    if overlay_path is not None:
        overlay_path = Path(overlay_path)
        overlay_path.parent.mkdir(parents=True, exist_ok=True)
        overlay = cv2.cvtColor(grayscale, cv2.COLOR_GRAY2BGR)
        radius = max(5, int(round(10 * scale)))
        for candidate in candidates:
            cv2.circle(
                overlay,
                (candidate["x"], candidate["y"]),
                radius,
                (0, 0, 255),
                max(1, int(round(2 * scale))),
            )
        if not cv2.imwrite(str(overlay_path), overlay):
            raise RuntimeError(f"could not write overlay: {overlay_path}")

    return {
        "image_path": str(image_path),
        "width": int(grayscale.shape[1]),
        "height": int(grayscale.shape[0]),
        "dpi": dpi,
        "raw_intersection_components": component_count - 1,
        "crossing_count": len(candidates),
        "candidates": candidates,
        "method": "orthogonal_gap_morphology_v1",
        "scope": (
            "orthogonal black-line projections with explicit under-strand gaps"
        ),
    }
