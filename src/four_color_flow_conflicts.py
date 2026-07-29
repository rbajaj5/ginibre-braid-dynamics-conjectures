"""Exact finite checks for four-color conflict-selection certificates."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Hashable, Mapping, Sequence


Vertex = Hashable
Edge = tuple[Vertex, Vertex]


@dataclass(frozen=True)
class WeightedIndependentSet:
    vertices: tuple[Vertex, ...]
    weight: Fraction


@dataclass(frozen=True)
class FourColorCertificate:
    chromatic_number: int
    coloring: Mapping[Vertex, int]
    color_classes: tuple[tuple[Vertex, ...], ...]
    color_class_weights: tuple[Fraction, ...]
    best_color_class_weight: Fraction
    total_weight: Fraction
    four_color_lower_bound: Fraction
    maximum_independent_set: WeightedIndependentSet


def adjacency_map(
    vertices: Sequence[Vertex],
    edges: Sequence[Edge],
) -> dict[Vertex, set[Vertex]]:
    """Validate a finite simple graph and return its adjacency map."""

    ordered_vertices = tuple(vertices)
    if len(ordered_vertices) != len(set(ordered_vertices)):
        raise ValueError("vertices must be distinct")
    adjacency = {vertex: set() for vertex in ordered_vertices}
    seen_edges: set[frozenset[Vertex]] = set()
    for left, right in edges:
        if left not in adjacency or right not in adjacency:
            raise ValueError("every edge endpoint must be a declared vertex")
        if left == right:
            raise ValueError("loop edges are outside the conflict model")
        key = frozenset((left, right))
        if key in seen_edges:
            raise ValueError("parallel edges are outside the conflict model")
        seen_edges.add(key)
        adjacency[left].add(right)
        adjacency[right].add(left)
    return adjacency


def verify_coloring(
    adjacency: Mapping[Vertex, set[Vertex]],
    coloring: Mapping[Vertex, int],
) -> bool:
    """Return whether ``coloring`` is proper and covers every vertex."""

    if set(coloring) != set(adjacency):
        return False
    if any(color < 0 for color in coloring.values()):
        return False
    return all(
        coloring[left] != coloring[right]
        for left, neighbors in adjacency.items()
        for right in neighbors
    )


def minimum_coloring(
    vertices: Sequence[Vertex],
    edges: Sequence[Edge],
) -> tuple[int, dict[Vertex, int]]:
    """Compute an exact minimum coloring by deterministic backtracking."""

    adjacency = adjacency_map(vertices, edges)
    if not adjacency:
        return 0, {}
    ordered = tuple(
        sorted(
            adjacency,
            key=lambda vertex: (-len(adjacency[vertex]), repr(vertex)),
        )
    )

    def search_with_limit(limit: int) -> dict[Vertex, int] | None:
        coloring: dict[Vertex, int] = {}

        def choose_vertex() -> Vertex:
            uncolored = [vertex for vertex in ordered if vertex not in coloring]
            return max(
                uncolored,
                key=lambda vertex: (
                    len(
                        {
                            coloring[neighbor]
                            for neighbor in adjacency[vertex]
                            if neighbor in coloring
                        }
                    ),
                    len(adjacency[vertex]),
                    -ordered.index(vertex),
                ),
            )

        def visit() -> bool:
            if len(coloring) == len(ordered):
                return True
            vertex = choose_vertex()
            forbidden = {
                coloring[neighbor]
                for neighbor in adjacency[vertex]
                if neighbor in coloring
            }
            for color in range(limit):
                if color in forbidden:
                    continue
                coloring[vertex] = color
                if visit():
                    return True
                del coloring[vertex]
            return False

        return dict(coloring) if visit() else None

    for limit in range(1, len(ordered) + 1):
        coloring = search_with_limit(limit)
        if coloring is not None:
            return limit, coloring
    raise AssertionError("finite graph coloring search did not terminate")


def maximum_weight_independent_set(
    vertices: Sequence[Vertex],
    edges: Sequence[Edge],
    weights: Mapping[Vertex, int | Fraction],
) -> WeightedIndependentSet:
    """Compute an exact maximum-weight independent set for a small graph."""

    adjacency = adjacency_map(vertices, edges)
    if set(weights) != set(adjacency):
        raise ValueError("weights must cover every vertex exactly")
    exact_weights = {
        vertex: Fraction(weights[vertex])
        for vertex in adjacency
    }
    if any(weight < 0 for weight in exact_weights.values()):
        raise ValueError("the four-color averaging bound needs nonnegative weights")

    ordered = tuple(
        sorted(
            adjacency,
            key=lambda vertex: (
                -len(adjacency[vertex]),
                -exact_weights[vertex],
                repr(vertex),
            ),
        )
    )
    best_vertices: tuple[Vertex, ...] = ()
    best_weight = Fraction(0)

    def visit(
        candidates: tuple[Vertex, ...],
        chosen: tuple[Vertex, ...],
        chosen_weight: Fraction,
    ) -> None:
        nonlocal best_vertices, best_weight
        upper_bound = chosen_weight + sum(
            (exact_weights[vertex] for vertex in candidates),
            start=Fraction(0),
        )
        if upper_bound < best_weight:
            return
        if not candidates:
            canonical = tuple(sorted(chosen, key=repr))
            if (
                chosen_weight > best_weight
                or (
                    chosen_weight == best_weight
                    and tuple(map(repr, canonical))
                    < tuple(map(repr, best_vertices))
                )
            ):
                best_vertices = canonical
                best_weight = chosen_weight
            return

        vertex = candidates[0]
        remaining = candidates[1:]
        include_candidates = tuple(
            candidate
            for candidate in remaining
            if candidate not in adjacency[vertex]
        )
        visit(
            include_candidates,
            chosen + (vertex,),
            chosen_weight + exact_weights[vertex],
        )
        visit(remaining, chosen, chosen_weight)

    visit(ordered, (), Fraction(0))
    return WeightedIndependentSet(best_vertices, best_weight)


def build_four_color_certificate(
    vertices: Sequence[Vertex],
    edges: Sequence[Edge],
    weights: Mapping[Vertex, int | Fraction],
) -> FourColorCertificate:
    """Build exact coloring and weighted-selection data for a small graph.

    The caller must separately certify planarity before interpreting
    ``total_weight / 4`` as a Four Color Theorem guarantee.
    """

    adjacency = adjacency_map(vertices, edges)
    chromatic_number, coloring = minimum_coloring(vertices, edges)
    if not verify_coloring(adjacency, coloring):
        raise AssertionError("internal coloring search returned an invalid coloring")
    exact_weights = {
        vertex: Fraction(weights[vertex])
        for vertex in adjacency
    }
    if set(exact_weights) != set(adjacency):
        raise ValueError("weights must cover every vertex exactly")
    if any(weight < 0 for weight in exact_weights.values()):
        raise ValueError("weights must be nonnegative")

    class_count = max(4, chromatic_number)
    classes = tuple(
        tuple(
            sorted(
                (
                    vertex
                    for vertex, color in coloring.items()
                    if color == class_index
                ),
                key=repr,
            )
        )
        for class_index in range(class_count)
    )
    class_weights = tuple(
        sum(
            (exact_weights[vertex] for vertex in color_class),
            start=Fraction(0),
        )
        for color_class in classes
    )
    total_weight = sum(exact_weights.values(), start=Fraction(0))
    maximum = maximum_weight_independent_set(vertices, edges, exact_weights)
    return FourColorCertificate(
        chromatic_number=chromatic_number,
        coloring=coloring,
        color_classes=classes,
        color_class_weights=class_weights,
        best_color_class_weight=max(class_weights, default=Fraction(0)),
        total_weight=total_weight,
        four_color_lower_bound=total_weight / 4,
        maximum_independent_set=maximum,
    )
