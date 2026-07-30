"""Exact endpoint-rank observability fixtures for B3 paths."""

from __future__ import annotations

from collections.abc import Sequence

from src.braid_stats import (
    exponent_sums,
    induced_permutation,
    pure_pair_winding_vector,
    validate_word,
)


IDENTITY_B3: tuple[int, ...] = ()
FULL_TWIST_B3: tuple[int, ...] = (1, 2, 1, 2, 1, 2)
TRIANGLE_DELAUNAY_EDGES: tuple[tuple[int, int], ...] = (
    (0, 1),
    (0, 2),
    (1, 2),
)


def endpoint_rank_signature(
    word: Sequence[int],
    n_strands: int = 3,
) -> tuple[int, ...]:
    """Return the endpoint permutation visible to a rank-only observer."""
    return induced_permutation(word, n_strands)


def rank_observation_collides(
    left: Sequence[int],
    right: Sequence[int],
    n_strands: int = 3,
) -> bool:
    """Return whether two braid words have the same endpoint rank data."""
    return endpoint_rank_signature(left, n_strands) == endpoint_rank_signature(
        right,
        n_strands,
    )


def total_exponent_sum(word: Sequence[int]) -> int:
    """Return the B3 abelianization, the sum of all signed Artin letters."""
    validate_word(word)
    return sum(exponent_sums(word))


def endpoint_erasure_witnesses() -> tuple[dict[str, object], ...]:
    """Return an exact identity/full-twist witness to endpoint information loss."""
    rows = []
    for name, word in (
        ("identity", IDENTITY_B3),
        ("positive_full_twist", FULL_TWIST_B3),
    ):
        permutation = endpoint_rank_signature(word)
        pair_winding = pure_pair_winding_vector(word)
        rows.append(
            {
                "word_name": name,
                "braid_word": " ".join(str(letter) for letter in word),
                "endpoint_permutation": " ".join(
                    str(position) for position in permutation
                ),
                "is_pure": permutation == tuple(range(3)),
                "total_exponent_sum": total_exponent_sum(word),
                "pair_winding_01": pair_winding[0],
                "pair_winding_02": pair_winding[1],
                "pair_winding_12": pair_winding[2],
            }
        )
    return tuple(rows)


def delaunay_flip_erasure_witnesses() -> tuple[dict[str, object], ...]:
    """Compare a stationary triangle with one rigidly rotated through 2 pi.

    Both paths keep the same labelled Delaunay graph and have no edge-flip
    events. The rotating path is the positive full twist.
    """
    rows = []
    for name, word in (
        ("stationary_triangle", IDENTITY_B3),
        ("rigid_2pi_rotation", FULL_TWIST_B3),
    ):
        rows.append(
            {
                "path_name": name,
                "delaunay_edges": " ".join(
                    f"{left}-{right}"
                    for left, right in TRIANGLE_DELAUNAY_EDGES
                ),
                "delaunay_flip_count": 0,
                "braid_word": " ".join(str(letter) for letter in word),
                "total_exponent_sum": total_exponent_sum(word),
                "pair_winding": " ".join(
                    str(value) for value in pure_pair_winding_vector(word)
                ),
            }
        )
    return tuple(rows)
