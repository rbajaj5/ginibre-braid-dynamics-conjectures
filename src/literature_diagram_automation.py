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


# ---------------------------------------------------------------------------
# Phase 4 additions: independent corridor/tangency branching, canonical
# deduplication, and Dehn-transform realizability certificates.
# The Phase 1 functions above are unmodified; reconstruct_orthogonal_gauss_code
# is retained for provenance compatibility.
# ---------------------------------------------------------------------------


def canonical_gauss_form(code: Iterable[int]) -> tuple:
    """Canonical form under crossing relabeling, cyclic shift, and reversal.

    Global sign handling (documented): a global sign flip exchanges every
    over-passage for an under-passage and therefore denotes a *different*
    diagram (all crossings switched).  Sign-flipped candidates are NOT merged;
    use ``canonical_gauss_form([-v for v in code])`` to obtain the flip class
    and record the relation separately.
    """
    values = list(code)
    if not values:
        return ()
    best = None
    for oriented in (values, list(reversed(values))):
        for rotation in range(len(oriented)):
            shifted = oriented[rotation:] + oriented[:rotation]
            candidate = tuple(normalize_gauss_code(shifted))
            if best is None or candidate < best:
                best = candidate
    return best


def resolve_corridor_pairings(
    junction_arms: list[dict],
    corridor_assignment: tuple[int, ...],
) -> dict:
    """Pair matched three-arm junction corridors with per-corridor choices.

    Corridors are discovered in deterministic (first-junction-index) order.
    ``corridor_assignment[c]`` selects the pairing for corridor ``c``:
    index 0 is the tangent-continuity-preferred pairing (lowest score),
    index 1 the alternative.  Missing entries default to 0.  Each corridor
    has exactly two pairings, so independent enumeration over
    ``{0,1}**k`` is complete for ``k`` corridors.
    """
    logical_jump: dict[tuple, tuple] = {}
    ignored_overlap_components: set[int] = set()
    handled_junctions: set[int] = set()
    corridor_records = []
    errors: list[str] = []

    corridor_number = 0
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
            errors.append(f"could not resolve three-arm junction {first_index}")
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
        choice = (
            corridor_assignment[corridor_number]
            if corridor_number < len(corridor_assignment)
            else 0
        )
        if not 0 <= choice < len(scored_matchings):
            errors.append(
                f"corridor {corridor_number} choice {choice} unavailable"
            )
            continue
        matching = scored_matchings[choice][1]
        for first_component, second_component in matching:
            first_endpoint = ("junction", first_index, first_component)
            second_endpoint = ("junction", second_index, second_component)
            logical_jump[first_endpoint] = second_endpoint
            logical_jump[second_endpoint] = first_endpoint
        ignored_overlap_components.add(shared_component)
        handled_junctions.update((first_index, second_index))
        corridor_records.append(
            {
                "corridor_index": corridor_number,
                "junction_pair": [first_index, second_index],
                "shared_component": shared_component,
                "choice": choice,
                "pairing_scores": [score for score, _ in scored_matchings],
                "chosen_pairing": [list(pair) for pair in matching],
            }
        )
        corridor_number += 1

    return {
        "logical_jump": logical_jump,
        "ignored_overlap_components": ignored_overlap_components,
        "handled_junctions": handled_junctions,
        "corridor_records": corridor_records,
        "corridor_count": corridor_number,
        "errors": errors,
    }


def resolve_tangency_pairings(
    junction_arms: list[dict],
    handled_junctions: set[int],
    tangency_assignment: tuple[int, ...],
) -> dict:
    """Pair four-arm tangency junctions with explicit per-junction choices.

    Each four-arm junction admits three perfect matchings of its arms,
    presented in ascending tangent-continuity score order, so index 0
    reproduces the Phase 1 deterministic heuristic.  Missing entries
    default to 0.  Independent enumeration over ``{0,1,2}**m`` is complete
    for ``m`` tangency junctions.
    """
    logical_jump: dict[tuple, tuple] = {}
    tangency_records = []
    errors: list[str] = []

    tangency_number = 0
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
        scored = sorted(
            ((_matching_score(matching, arms), matching) for matching in matchings),
            key=lambda item: item[0],
        )
        choice = (
            tangency_assignment[tangency_number]
            if tangency_number < len(tangency_assignment)
            else 0
        )
        if not 0 <= choice < len(scored):
            errors.append(
                f"tangency {tangency_number} choice {choice} unavailable"
            )
            continue
        matching = scored[choice][1]
        for first_component, second_component in matching:
            first_endpoint = ("junction", junction_index, first_component)
            second_endpoint = ("junction", junction_index, second_component)
            logical_jump[first_endpoint] = second_endpoint
            logical_jump[second_endpoint] = first_endpoint
        tangency_records.append(
            {
                "tangency_index": tangency_number,
                "junction": junction_index,
                "choice": choice,
                "matching_scores": [score for score, _ in scored],
                "chosen_pairing": [list(pair) for pair in scored[choice][1]],
            }
        )
        tangency_number += 1

    return {
        "logical_jump": logical_jump,
        "tangency_records": tangency_records,
        "tangency_count": tangency_number,
        "errors": errors,
    }


def reconstruct_orthogonal_gauss_code_branched(
    image_path: str | Path,
    crossings: list[dict],
    *,
    dpi: int = 300,
    corridor_assignment: tuple[int, ...] = (),
    tangency_assignment: tuple[int, ...] = (),
) -> dict:
    """Branch-explicit variant of :func:`reconstruct_orthogonal_gauss_code`.

    Identical raster analysis; corridor pairings and four-arm tangency
    pairings are selected independently per site from the supplied
    assignments instead of one global index / deterministic heuristic.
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

    branch_pixels = ((cut > 0) & (_transition_count(cut) >= 3)).astype(np.uint8)
    cluster_kernel = np.ones(
        (max(3, int(round(7 * scale))),) * 2, dtype=np.uint8
    )
    dilated_branches = cv2.dilate(branch_pixels, cluster_kernel)
    junction_component_count, junction_labels, _, _ = (
        cv2.connectedComponentsWithStats(dilated_branches, 8)
    )
    junctions = []
    for component in range(1, junction_component_count):
        ys, xs = np.where((junction_labels == component) & (branch_pixels > 0))
        if len(xs):
            junctions.append({"x": float(xs.mean()), "y": float(ys.mean())})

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

    corridors = resolve_corridor_pairings(junction_arms, corridor_assignment)
    errors.extend(corridors["errors"])
    tangencies = resolve_tangency_pairings(
        junction_arms, corridors["handled_junctions"], tangency_assignment
    )
    errors.extend(tangencies["errors"])
    logical_jump = dict(corridors["logical_jump"])
    logical_jump.update(tangencies["logical_jump"])
    ignored_overlap_components = corridors["ignored_overlap_components"]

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
            state = (destination[0], _opposite_direction(destination[1]))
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
        "canonical_gauss_form": list(canonical_gauss_form(code)),
        "gauss_validation": validation,
        "thinning_iterations": thinning_iterations,
        "skeleton_component_count": component_count - 1,
        "junction_count": len(junctions),
        "junction_arm_counts": [len(arms) for arms in junction_arms],
        "corridor_count": corridors["corridor_count"],
        "corridor_records": corridors["corridor_records"],
        "tangency_count": tangencies["tangency_count"],
        "tangency_records": tangencies["tangency_records"],
        "corridor_assignment": list(corridor_assignment),
        "tangency_assignment": list(tangency_assignment),
        "method": "orthogonal_skeleton_traversal_v2_branched",
    }


def enumerate_branched_reconstructions(
    image_path: str | Path,
    crossings: list[dict],
    *,
    dpi: int = 300,
    assignment_cap: int = 2**12,
) -> dict:
    """Enumerate all independent corridor/tangency assignments up to a cap.

    A probe run with all-default assignments discovers the corridor count
    ``k`` and tangency count ``m``; enumeration then covers the full
    ``2**k * 3**m`` product in lexicographic order, truncated at
    ``assignment_cap`` with ``enumeration_complete=False`` if exceeded.
    """
    from itertools import islice, product

    probe = reconstruct_orthogonal_gauss_code_branched(
        image_path, crossings, dpi=dpi
    )
    k = probe["corridor_count"]
    m = probe["tangency_count"]
    total = (2**k) * (3**m)
    space = product(
        product(range(2), repeat=k), product(range(3), repeat=m)
    )
    results = []
    for corridor_assignment, tangency_assignment in islice(
        space, assignment_cap
    ):
        if corridor_assignment == (0,) * k and tangency_assignment == (0,) * m:
            reconstruction = probe
        else:
            reconstruction = reconstruct_orthogonal_gauss_code_branched(
                image_path,
                crossings,
                dpi=dpi,
                corridor_assignment=corridor_assignment,
                tangency_assignment=tangency_assignment,
            )
        results.append(reconstruction)
    return {
        "corridor_count": k,
        "tangency_count": m,
        "assignment_space_size": total,
        "assignments_evaluated": len(results),
        "enumeration_complete": len(results) == total,
        "assignment_cap": assignment_cap,
        "reconstructions": results,
    }


# ---------------------------------------------------------------------------
# Dehn-transform realizability certificates (matches Regina 7.4.1
# engine/link/gauss-impl.h, the fromGauss() classical-realizability test).
# ---------------------------------------------------------------------------


def dehn_transform(code: Iterable[int]) -> dict:
    """Apply Regina's fromGauss subsequence-reversal transform.

    For each crossing label 1..n in ascending order, the subsequence
    strictly between that label's two occurrences is reversed (Dehn's
    classical procedure).  Returns the transformed unsigned word and the
    reversal transcript so the transform is human-repeatable.
    """
    values = [abs(value) for value in code]
    labels = sorted(set(values))
    if labels != list(range(1, len(labels) + 1)):
        raise ValueError("labels must be 1..n")
    transcript = []
    word = list(values)
    for label in range(1, len(labels) + 1):
        first = word.index(label)
        second = word.index(label, first + 1)
        word[first + 1 : second] = reversed(word[first + 1 : second])
        transcript.append(
            {"label": label, "positions": [first, second]}
        )
    return {"transformed_word": word, "reversal_transcript": transcript}


def transformed_interlacement_graph(code: Iterable[int]) -> dict:
    """Interlacement graph of the Dehn-transformed word.

    Vertices are crossing labels; labels i and j are adjacent when their
    occurrences interleave (i .. j .. i .. j) in the transformed word.
    Non-bipartiteness matches one explicit rejection path in Regina's
    ``Link.fromGauss()`` implementation. Bipartiteness alone does not prove
    that a signed input passes Regina's other Gauss-code preconditions.
    """
    transform = dehn_transform(code)
    word = transform["transformed_word"]
    positions: dict[int, list[int]] = defaultdict(list)
    for index, label in enumerate(word):
        positions[label].append(index)
    labels = sorted(positions)
    edges = set()
    for i in labels:
        ai, bi = positions[i]
        for j in labels:
            if j <= i:
                continue
            aj, bj = positions[j]
            if (ai < aj < bi < bj) or (aj < ai < bj < bi):
                edges.add((i, j))
    adjacency: dict[int, set[int]] = {label: set() for label in labels}
    for i, j in edges:
        adjacency[i].add(j)
        adjacency[j].add(i)
    return {
        "transformed_word": word,
        "reversal_transcript": transform["reversal_transcript"],
        "positions": {str(k): v for k, v in positions.items()},
        "edges": sorted(edges),
        "adjacency": adjacency,
    }


def shortest_odd_cycle(adjacency: dict[int, set[int]]) -> list[int] | None:
    """Shortest odd cycle via parity-layered BFS from every vertex.

    Returns the vertex sequence of a minimum-length odd cycle, or None if
    the graph is bipartite.
    """
    from collections import deque

    best: list[int] | None = None
    vertices = sorted(adjacency)
    for source in vertices:
        # BFS on (vertex, parity) layers.
        parent: dict[tuple[int, int], tuple[int, int] | None] = {
            (source, 0): None
        }
        distance = {(source, 0): 0}
        queue = deque([(source, 0)])
        while queue:
            vertex, parity = queue.popleft()
            for neighbor in sorted(adjacency[vertex]):
                state = (neighbor, 1 - parity)
                if state not in distance:
                    distance[state] = distance[(vertex, parity)] + 1
                    parent[state] = (vertex, parity)
                    queue.append(state)
        odd_state = (source, 1)
        if odd_state in distance:
            walk = []
            state: tuple[int, int] | None = odd_state
            while state is not None:
                walk.append(state[0])
                state = parent[state]
            walk.reverse()  # closed odd walk source .. source
            if best is None or len(walk) < len(best):
                best = walk
    if best is None:
        return None
    # A minimum-length closed odd walk contains a minimum odd cycle; for the
    # minimum it is already vertex-simple apart from the repeated source.
    return best[:-1]


def realizability_certificate(code: Iterable[int]) -> dict:
    """Search for a human-checkable transformed-graph obstruction.

    A shortest odd cycle certifies the non-bipartite rejection used by
    Regina's ``Link.fromGauss()``. If the graph is bipartite, this function
    returns a two-coloring but makes no positive realizability claim:
    Regina can still reject a signed sequence at an earlier input check.
    """
    graph = transformed_interlacement_graph(code)
    adjacency = graph["adjacency"]
    cycle = shortest_odd_cycle(adjacency)
    if cycle is None:
        side: dict[int, int] = {}
        for start in sorted(adjacency):
            if start in side:
                continue
            side[start] = 1
            stack = [start]
            while stack:
                vertex = stack.pop()
                for neighbor in adjacency[vertex]:
                    if neighbor not in side:
                        side[neighbor] = -side[vertex]
                        stack.append(neighbor)
        return {
            "obstruction_found": False,
            "dehn_graph_bipartite": True,
            "classical_nonrealizability_certified": False,
            "transformed_word": graph["transformed_word"],
            "two_coloring": {str(k): v for k, v in sorted(side.items())},
        }
    edge_witnesses = []
    for index, label in enumerate(cycle):
        other = cycle[(index + 1) % len(cycle)]
        edge_witnesses.append(
            {
                "edge": [label, other],
                "positions_in_transformed_word": {
                    str(label): graph["positions"][str(label)],
                    str(other): graph["positions"][str(other)],
                },
            }
        )
    return {
        "obstruction_found": True,
        "dehn_graph_bipartite": False,
        "classical_nonrealizability_certified": True,
        "obstruction_kind": "transformed_interlacement_odd_cycle",
        "transformed_word": graph["transformed_word"],
        "reversal_transcript": graph["reversal_transcript"],
        "odd_cycle": cycle,
        "odd_cycle_length": len(cycle),
        "edge_witnesses": edge_witnesses,
        "verification_instructions": (
            "1) Take abs() of the candidate code. 2) For labels 1..n in "
            "ascending order, reverse the subsequence strictly between the "
            "two occurrences of the label (transcript provided). 3) Check "
            "the result equals transformed_word. 4) For each consecutive "
            "pair in odd_cycle, confirm their occurrence positions "
            "interleave (a<c<b<d). 5) Confirm odd_cycle has odd length. "
            "An odd cycle in the interlacement graph of the transformed "
            "word forbids the bipartition Regina's fromGauss() requires "
            "(engine/link/gauss-impl.h), certifying classical "
            "non-realizability of the code."
        ),
    }
