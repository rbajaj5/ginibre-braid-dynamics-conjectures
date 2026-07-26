"""Image-first fixtures for mining orthogonal knot diagrams from papers.

The raster detector is deliberately narrow.  It recognizes crossings drawn as
orthogonal black strands with a visible gap in the under-strand.  It does not
trace components or recover a Gauss/PD code.
"""

from __future__ import annotations

from collections import Counter
from collections import defaultdict
import math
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


def parse_caption_texttt_code_from_tex(tex: str, figure_file: str) -> list[int]:
    """Extract the first integer ``texttt`` block in one figure environment."""
    include_pattern = re.compile(
        rf"\\includegraphics(?:\[[^\]]*\])?\{{{re.escape(figure_file)}\}}"
    )
    include = include_pattern.search(tex)
    if include is None:
        raise ValueError(f"figure include not found: {figure_file}")
    figure_end = tex.find(r"\end{figure}", include.end())
    if figure_end < 0:
        raise ValueError(f"figure environment not terminated: {figure_file}")
    marker = r"\texttt{"
    start = tex.find(marker, include.end(), figure_end)
    if start < 0:
        return parse_gauss_code_from_tex(tex, figure_file)
    start += len(marker)
    end = tex.find("}", start, figure_end)
    if end < 0:
        raise ValueError(f"unterminated texttt code after {figure_file}")
    try:
        return [int(token) for token in tex[start:end].split()]
    except ValueError as exc:
        raise ValueError(f"non-integer caption token after {figure_file}") from exc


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
        orientation_confidence = abs(horizontal_support - vertical_support)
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
                "over_orientation_confidence": orientation_confidence,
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


def normalize_gauss_code(code: Iterable[int]) -> list[int]:
    """Relabel crossings by order of first appearance."""
    labels: dict[int, int] = {}
    normalized = []
    for value in code:
        label = abs(value)
        if label not in labels:
            labels[label] = len(labels) + 1
        normalized.append((1 if value > 0 else -1) * labels[label])
    return normalized


def compare_gauss_codes(candidate: Iterable[int], reference: Iterable[int]) -> dict:
    """Compare signed Gauss codes up to basepoint, orientation, and relabeling."""
    candidate_normalized = normalize_gauss_code(candidate)
    reference_values = list(reference)
    for reversed_orientation in (False, True):
        oriented = (
            list(reversed(reference_values))
            if reversed_orientation
            else reference_values
        )
        for rotation in range(len(oriented)):
            shifted = oriented[rotation:] + oriented[:rotation]
            if normalize_gauss_code(shifted) == candidate_normalized:
                return {
                    "equivalent": True,
                    "orientation_reversed": reversed_orientation,
                    "rotation": rotation,
                    "global_sign_flip": False,
                }
    sign_flipped = [-value for value in reference_values]
    for reversed_orientation in (False, True):
        oriented = (
            list(reversed(sign_flipped))
            if reversed_orientation
            else sign_flipped
        )
        for rotation in range(len(oriented)):
            shifted = oriented[rotation:] + oriented[:rotation]
            if normalize_gauss_code(shifted) == candidate_normalized:
                return {
                    "equivalent": False,
                    "orientation_reversed": reversed_orientation,
                    "rotation": rotation,
                    "global_sign_flip": True,
                }
    return {
        "equivalent": False,
        "orientation_reversed": None,
        "rotation": None,
        "global_sign_flip": False,
    }


def _zhang_suen_thinning(binary):
    import numpy as np

    skeleton = (binary > 0).astype(np.uint8)
    iterations = 0
    while True:
        removed = 0
        for subiteration in (0, 1):
            padded = np.pad(skeleton, 1)
            neighbors = [
                padded[:-2, 1:-1],
                padded[:-2, 2:],
                padded[1:-1, 2:],
                padded[2:, 2:],
                padded[2:, 1:-1],
                padded[2:, :-2],
                padded[1:-1, :-2],
                padded[:-2, :-2],
            ]
            neighbor_count = sum(neighbors)
            transitions = sum(
                (
                    (neighbors[index] == 0)
                    & (neighbors[(index + 1) % 8] == 1)
                ).astype(np.uint8)
                for index in range(8)
            )
            p2, _, p4, _, p6, _, p8, _ = neighbors
            marker = (
                (skeleton == 1)
                & (neighbor_count >= 2)
                & (neighbor_count <= 6)
                & (transitions == 1)
            )
            if subiteration == 0:
                marker &= (p2 * p4 * p6 == 0) & (p4 * p6 * p8 == 0)
            else:
                marker &= (p2 * p4 * p8 == 0) & (p2 * p6 * p8 == 0)
            count = int(marker.sum())
            skeleton[marker] = 0
            removed += count
        iterations += 1
        if removed == 0:
            return skeleton, iterations
        if iterations > 256:
            raise RuntimeError("skeleton thinning did not converge")


def _transition_count(skeleton):
    import numpy as np

    padded = np.pad(skeleton, 1)
    neighbors = [
        padded[:-2, 1:-1],
        padded[:-2, 2:],
        padded[1:-1, 2:],
        padded[2:, 2:],
        padded[2:, 1:-1],
        padded[2:, :-2],
        padded[1:-1, :-2],
        padded[:-2, :-2],
    ]
    return sum(
        (
            (neighbors[index] == 0)
            & (neighbors[(index + 1) % 8] == 1)
        ).astype(np.uint8)
        for index in range(8)
    )


def _nearest_component_label(mask, labels, target_x: int, target_y: int):
    import numpy as np

    best = None
    for radius in (5, 8, 12):
        y0 = max(0, target_y - radius)
        y1 = min(mask.shape[0], target_y + radius + 1)
        x0 = max(0, target_x - radius)
        x1 = min(mask.shape[1], target_x + radius + 1)
        ys, xs = np.where(mask[y0:y1, x0:x1] > 0)
        for y, x in zip(ys + y0, xs + x0):
            label = int(labels[y, x])
            distance = (x - target_x) ** 2 + (y - target_y) ** 2
            if label and (best is None or distance < best[0]):
                best = (distance, label)
        if best is not None:
            return best[1]
    return None


def _opposite_direction(direction: str) -> str:
    return {
        "left": "right",
        "right": "left",
        "up": "down",
        "down": "up",
    }[direction]


def _matching_score(matching, arms: dict[int, tuple[float, float]]) -> float:
    return sum(
        (
            1.0
            + arms[first][0] * arms[second][0]
            + arms[first][1] * arms[second][1]
        )
        ** 2
        for first, second in matching
    )


def reconstruct_orthogonal_gauss_code(
    image_path: str | Path,
    crossings: list[dict],
    *,
    dpi: int = 300,
    overlap_pairing_index: int = 0,
) -> dict:
    """Trace a one-component orthogonal projection into a signed Gauss code.

    Crossings are removed and replaced with straight-through port pairings.
    Non-crossing tangencies are resolved by tangent continuity.  A special
    two-junction corridor handles a raster overlap where two distinct strands
    share the same pixels for a short interval.
    """
    try:
        import cv2
        import numpy as np
    except ImportError as exc:
        raise RuntimeError(
            "diagram reconstruction requires numpy and opencv-python-headless"
        ) from exc

    image_path = Path(image_path)
    grayscale = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
    if grayscale is None:
        raise ValueError(f"could not read image: {image_path}")
    _, ink = cv2.threshold(
        grayscale, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )
    skeleton, thinning_iterations = _zhang_suen_thinning(ink)
    scale = dpi / 300.0
    crossing_radius = max(7, int(round(13 * scale)))
    junction_radius = max(3, int(round(5 * scale)))
    arm_lookahead = max(15, int(round(30 * scale)))

    cut = skeleton.copy()
    for crossing in crossings:
        x, y = crossing["x"], crossing["y"]
        cut[
            max(0, y - crossing_radius) : y + crossing_radius + 1,
            max(0, x - crossing_radius) : x + crossing_radius + 1,
        ] = 0

    branch_pixels = ((cut > 0) & (_transition_count(cut) >= 3)).astype(
        np.uint8
    )
    cluster_kernel = np.ones(
        (max(3, int(round(7 * scale))),) * 2,
        dtype=np.uint8,
    )
    dilated_branches = cv2.dilate(branch_pixels, cluster_kernel)
    junction_component_count, junction_labels, _, _ = (
        cv2.connectedComponentsWithStats(dilated_branches, 8)
    )
    junctions = []
    for component in range(1, junction_component_count):
        ys, xs = np.where(
            (junction_labels == component) & (branch_pixels > 0)
        )
        if len(xs):
            junctions.append(
                {
                    "x": float(xs.mean()),
                    "y": float(ys.mean()),
                }
            )

    for junction in junctions:
        x, y = int(round(junction["x"])), int(round(junction["y"]))
        cut[
            max(0, y - junction_radius) : y + junction_radius + 1,
            max(0, x - junction_radius) : x + junction_radius + 1,
        ] = 0

    component_count, component_labels, _, _ = cv2.connectedComponentsWithStats(
        cut.astype(np.uint8), 8
    )
    component_endpoints: dict[int, list[tuple]] = defaultdict(list)
    crossing_endpoint: dict[tuple[int, str], tuple] = {}
    vectors = {
        "left": (-1, 0),
        "right": (1, 0),
        "up": (0, -1),
        "down": (0, 1),
    }
    errors = []
    for crossing_index, crossing in enumerate(crossings):
        for direction, (dx, dy) in vectors.items():
            target_x = crossing["x"] + dx * (crossing_radius + 4)
            target_y = crossing["y"] + dy * (crossing_radius + 4)
            label = _nearest_component_label(
                cut, component_labels, target_x, target_y
            )
            if label is None:
                errors.append(
                    f"missing component at crossing {crossing_index} {direction}"
                )
                continue
            endpoint = ("crossing", crossing_index, direction)
            crossing_endpoint[(crossing_index, direction)] = endpoint
            component_endpoints[label].append(endpoint)

    junction_arms: list[dict[int, tuple[float, float]]] = []
    for junction in junctions:
        x, y = int(round(junction["x"])), int(round(junction["y"]))
        search_radius = junction_radius + 4
        y0 = max(0, y - search_radius)
        y1 = min(cut.shape[0], y + search_radius + 1)
        x0 = max(0, x - search_radius)
        x1 = min(cut.shape[1], x + search_radius + 1)
        nearby_labels = {
            int(value)
            for value in component_labels[y0:y1, x0:x1].ravel()
            if value
        }
        arms = {}
        for label in nearby_labels:
            ys, xs = np.where(component_labels == label)
            squared_distances = (xs - x) ** 2 + (ys - y) ** 2
            if squared_distances.min() > (junction_radius + 3) ** 2:
                continue
            near = squared_distances <= arm_lookahead**2
            near_xs, near_ys = xs[near], ys[near]
            near_distances = squared_distances[near]
            farthest = int(np.argmax(near_distances))
            vx = float(near_xs[farthest] - x)
            vy = float(near_ys[farthest] - y)
            norm = math.hypot(vx, vy)
            if norm:
                arms[label] = (vx / norm, vy / norm)
        junction_arms.append(arms)

    logical_jump: dict[tuple, tuple] = {}
    ignored_overlap_components = set()
    handled_junctions = set()
    overlap_pairing_scores = []

    for first_index, first_arms in enumerate(junction_arms):
        if first_index in handled_junctions or len(first_arms) != 3:
            continue
        matches = []
        for second_index in range(first_index + 1, len(junction_arms)):
            if second_index in handled_junctions:
                continue
            shared = set(first_arms) & set(junction_arms[second_index])
            if len(junction_arms[second_index]) == 3 and len(shared) == 1:
                matches.append((second_index, shared.pop()))
        if len(matches) != 1:
            errors.append(
                f"could not resolve three-arm junction {first_index}"
            )
            continue
        second_index, shared_component = matches[0]
        second_arms = junction_arms[second_index]
        first_external = sorted(set(first_arms) - {shared_component})
        second_external = sorted(set(second_arms) - {shared_component})
        possible = [
            list(zip(first_external, second_external)),
            list(zip(first_external, reversed(second_external))),
        ]
        scored_matchings = sorted(
            (
                (
                    sum(
                        (
                            1.0
                            + first_arms[first][0] * second_arms[second][0]
                            + first_arms[first][1] * second_arms[second][1]
                        )
                        ** 2
                        for first, second in pairs
                    ),
                    pairs,
                )
                for pairs in possible
            ),
            key=lambda item: item[0],
        )
        overlap_pairing_scores.append(
            [score for score, _ in scored_matchings]
        )
        if not 0 <= overlap_pairing_index < len(scored_matchings):
            errors.append(
                f"overlap_pairing_index {overlap_pairing_index} is unavailable"
            )
            continue
        matching = scored_matchings[overlap_pairing_index][1]
        for first_component, second_component in matching:
            first_endpoint = (
                "junction",
                first_index,
                first_component,
            )
            second_endpoint = (
                "junction",
                second_index,
                second_component,
            )
            logical_jump[first_endpoint] = second_endpoint
            logical_jump[second_endpoint] = first_endpoint
        ignored_overlap_components.add(shared_component)
        handled_junctions.update((first_index, second_index))

    for junction_index, arms in enumerate(junction_arms):
        if junction_index in handled_junctions:
            continue
        labels = sorted(arms)
        if len(labels) != 4:
            if labels:
                errors.append(
                    f"junction {junction_index} has {len(labels)} arms"
                )
            continue
        matchings = [
            ((labels[0], labels[1]), (labels[2], labels[3])),
            ((labels[0], labels[2]), (labels[1], labels[3])),
            ((labels[0], labels[3]), (labels[1], labels[2])),
        ]
        matching = min(matchings, key=lambda item: _matching_score(item, arms))
        for first_component, second_component in matching:
            first_endpoint = (
                "junction",
                junction_index,
                first_component,
            )
            second_endpoint = (
                "junction",
                junction_index,
                second_component,
            )
            logical_jump[first_endpoint] = second_endpoint
            logical_jump[second_endpoint] = first_endpoint

    for junction_index, arms in enumerate(junction_arms):
        for label in arms:
            if label in ignored_overlap_components:
                continue
            endpoint = ("junction", junction_index, label)
            component_endpoints[label].append(endpoint)

    bad_components = {
        str(label): endpoints
        for label, endpoints in component_endpoints.items()
        if len(endpoints) != 2
    }
    if bad_components:
        errors.append(f"component endpoint defects: {bad_components}")

    physical_edge = {}
    if not errors:
        for endpoints in component_endpoints.values():
            first, second = endpoints
            physical_edge[first] = second
            physical_edge[second] = first

    crossing_edges = {}
    if not errors:
        for port, endpoint in crossing_endpoint.items():
            current = physical_edge[endpoint]
            seen = set()
            while current[0] == "junction":
                if current in seen or current not in logical_jump:
                    errors.append(f"unresolved junction path from {port}")
                    break
                seen.add(current)
                current = physical_edge[logical_jump[current]]
            if errors:
                break
            crossing_edges[port] = (current[1], current[2])

    code = []
    if not errors and crossings:
        start = (0, "left")
        state = start
        for _ in range(2 * len(crossings) + 1):
            crossing_index, outgoing_direction = state
            traversal_orientation = (
                "horizontal"
                if outgoing_direction in ("left", "right")
                else "vertical"
            )
            sign = (
                1
                if crossings[crossing_index]["over_orientation"]
                == traversal_orientation
                else -1
            )
            code.append(sign * (crossing_index + 1))
            destination = crossing_edges[state]
            state = (
                destination[0],
                _opposite_direction(destination[1]),
            )
            if state == start:
                break
        if state != start:
            errors.append("traversal did not close")

    validation = validate_gauss_code(code, len(crossings)) if code else {}
    if code and not validation["valid"]:
        errors.append("reconstructed signed Gauss code failed validation")

    return {
        "status": "success" if not errors else "error",
        "errors": errors,
        "gauss_code": code,
        "normalized_gauss_code": normalize_gauss_code(code),
        "gauss_validation": validation,
        "thinning_iterations": thinning_iterations,
        "skeleton_component_count": component_count - 1,
        "junction_count": len(junctions),
        "junction_coordinates": [
            [round(junction["x"], 3), round(junction["y"], 3)]
            for junction in junctions
        ],
        "junction_arm_counts": [len(arms) for arms in junction_arms],
        "junction_arms": [
            {
                str(label): [round(vector[0], 6), round(vector[1], 6)]
                for label, vector in arms.items()
            }
            for arms in junction_arms
        ],
        "tangential_overlap_corridors": len(ignored_overlap_components),
        "overlap_pairing_index": overlap_pairing_index,
        "overlap_pairing_scores": overlap_pairing_scores,
        "method": "orthogonal_skeleton_traversal_v1",
    }
