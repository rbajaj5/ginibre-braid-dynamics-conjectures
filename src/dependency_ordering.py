"""Exact FIFO/LIFO retention costs for dependency-ordering fixtures."""

from __future__ import annotations

from collections.abc import Sequence


def fifo_closure_order(item_count: int) -> tuple[int, ...]:
    if item_count < 0:
        raise ValueError("item_count must be nonnegative")
    return tuple(range(1, item_count + 1))


def lifo_closure_order(item_count: int) -> tuple[int, ...]:
    if item_count < 0:
        raise ValueError("item_count must be nonnegative")
    return tuple(range(item_count, 0, -1))


def retention_times(closure_order: Sequence[int]) -> tuple[int, ...]:
    """Return item-indexed lifetimes after opening 1..k, then closing."""

    order = tuple(map(int, closure_order))
    item_count = len(order)
    expected = set(range(1, item_count + 1))
    if set(order) != expected:
        raise ValueError("closure_order must permute 1,...,k")
    close_slot = {
        item: item_count + close_offset
        for close_offset, item in enumerate(order, start=1)
    }
    return tuple(
        close_slot[item] - item
        for item in range(1, item_count + 1)
    )


def total_retention(closure_order: Sequence[int]) -> int:
    return sum(retention_times(closure_order))


def maximum_retention(closure_order: Sequence[int]) -> int:
    times = retention_times(closure_order)
    return max(times, default=0)


def quadratic_retention(closure_order: Sequence[int]) -> int:
    return sum(value * value for value in retention_times(closure_order))
