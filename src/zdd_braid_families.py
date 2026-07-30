"""Canonical zero-suppressed decision diagrams for finite braid languages."""

from __future__ import annotations

from collections.abc import Callable, Hashable, Iterable, Iterator, Sequence
from dataclasses import dataclass
from functools import lru_cache


FALSE = 0
TRUE = 1


@dataclass(frozen=True)
class ZDDNode:
    variable: int
    low: int
    high: int


class ZDDManager:
    """A minimal reduced ordered ZDD manager.

    Node 0 is the empty family and node 1 is the unit family containing only
    the empty set. Nonterminal nodes obey the zero-suppression rule:
    ``high == FALSE`` is replaced by ``low``.
    """

    def __init__(self) -> None:
        self.nodes: dict[int, ZDDNode] = {}
        self._unique: dict[ZDDNode, int] = {}

    def make_node(self, variable: int, low: int, high: int) -> int:
        if variable < 1:
            raise ValueError("ZDD variables must be positive integers")
        if high == FALSE:
            return low
        for child in (low, high):
            if child not in (FALSE, TRUE):
                child_variable = self.nodes[child].variable
                if child_variable <= variable:
                    raise ValueError("ZDD variable order must increase")
        node = ZDDNode(variable, low, high)
        existing = self._unique.get(node)
        if existing is not None:
            return existing
        identifier = len(self.nodes) + 2
        self.nodes[identifier] = node
        self._unique[node] = identifier
        return identifier

    def from_family(self, family: Iterable[Iterable[int]]) -> int:
        normalized = frozenset(frozenset(map(int, member)) for member in family)

        @lru_cache(maxsize=None)
        def build(current: frozenset[frozenset[int]]) -> int:
            if not current:
                return FALSE
            if current == frozenset((frozenset(),)):
                return TRUE
            nonempty = [member for member in current if member]
            if not nonempty:
                return TRUE
            variable = min(min(member) for member in nonempty)
            low_family = frozenset(
                member for member in current if variable not in member
            )
            high_family = frozenset(
                member - {variable}
                for member in current
                if variable in member
            )
            return self.make_node(
                variable,
                build(low_family),
                build(high_family),
            )

        return build(normalized)

    def count(self, root: int) -> int:
        @lru_cache(maxsize=None)
        def visit(node_id: int) -> int:
            if node_id == FALSE:
                return 0
            if node_id == TRUE:
                return 1
            node = self.nodes[node_id]
            return visit(node.low) + visit(node.high)

        return visit(root)

    def _top_variable(self, node_id: int) -> int | None:
        if node_id in (FALSE, TRUE):
            return None
        return self.nodes[node_id].variable

    def _split_at(self, node_id: int, variable: int) -> tuple[int, int]:
        if self._top_variable(node_id) == variable:
            node = self.nodes[node_id]
            return node.low, node.high
        return node_id, FALSE

    def _apply(self, operation: str, left: int, right: int) -> int:
        @lru_cache(maxsize=None)
        def visit(left_id: int, right_id: int) -> int:
            if operation == "union":
                if left_id == FALSE:
                    return right_id
                if right_id == FALSE or left_id == right_id:
                    return left_id
            elif operation == "intersection":
                if left_id == FALSE or right_id == FALSE:
                    return FALSE
                if left_id == right_id:
                    return left_id
            elif operation == "difference":
                if left_id == FALSE or left_id == right_id:
                    return FALSE
                if right_id == FALSE:
                    return left_id
            else:
                raise ValueError(f"unknown ZDD operation: {operation}")

            left_variable = self._top_variable(left_id)
            right_variable = self._top_variable(right_id)
            variables = [
                variable
                for variable in (left_variable, right_variable)
                if variable is not None
            ]
            if not variables:
                if operation in ("union", "intersection"):
                    return TRUE
                return FALSE
            variable = min(variables)
            left_low, left_high = self._split_at(left_id, variable)
            right_low, right_high = self._split_at(right_id, variable)
            return self.make_node(
                variable,
                visit(left_low, right_low),
                visit(left_high, right_high),
            )

        return visit(left, right)

    def union(self, left: int, right: int) -> int:
        """Return the union of two set families in this manager."""

        return self._apply("union", left, right)

    def intersection(self, left: int, right: int) -> int:
        """Return the intersection of two set families in this manager."""

        return self._apply("intersection", left, right)

    def difference(self, left: int, right: int) -> int:
        """Return members of ``left`` that are absent from ``right``."""

        return self._apply("difference", left, right)

    def unrank_set(self, root: int, rank: int) -> frozenset[int]:
        """Return one family member in low-before-high ZDD order."""

        family_count = self.count(root)
        if rank < 0 or rank >= family_count:
            raise IndexError("ZDD family rank is out of range")
        selected: set[int] = set()
        node_id = root
        while node_id not in (FALSE, TRUE):
            node = self.nodes[node_id]
            low_count = self.count(node.low)
            if rank < low_count:
                node_id = node.low
            else:
                rank -= low_count
                selected.add(node.variable)
                node_id = node.high
        if node_id != TRUE:
            raise RuntimeError("valid ZDD rank terminated at the false node")
        return frozenset(selected)

    def enumerate_sets(self, root: int) -> Iterator[frozenset[int]]:
        def visit(node_id: int) -> Iterator[frozenset[int]]:
            if node_id == FALSE:
                return
            if node_id == TRUE:
                yield frozenset()
                return
            node = self.nodes[node_id]
            yield from visit(node.low)
            for suffix in visit(node.high):
                yield suffix | {node.variable}

        yield from visit(root)

    def reachable_node_count(self, root: int) -> int:
        seen: set[int] = set()
        stack = [root]
        while stack:
            node_id = stack.pop()
            if node_id in (FALSE, TRUE) or node_id in seen:
                continue
            seen.add(node_id)
            node = self.nodes[node_id]
            stack.extend((node.low, node.high))
        return len(seen)


def fixed_length_dfa_zdd(
    manager: ZDDManager,
    *,
    alphabet: Sequence[int],
    length: int,
    start_state: Hashable,
    transition: Callable[[Hashable, int], Hashable],
    accepting_states: Iterable[Hashable],
) -> int:
    """Compile a fixed-length DFA language into a position-major ZDD.

    A word selects exactly one variable from each position block. If the
    alphabet has size ``a``, the token for alphabet index ``j`` at position
    ``i`` is ``i*a+j+1``.
    """
    symbols = tuple(alphabet)
    if not symbols:
        raise ValueError("alphabet must be nonempty")
    if len(set(symbols)) != len(symbols):
        raise ValueError("alphabet symbols must be distinct")
    if length < 0:
        raise ValueError("length must be nonnegative")
    accepted = frozenset(accepting_states)
    width = len(symbols)

    @lru_cache(maxsize=None)
    def state_root(position: int, state: Hashable) -> int:
        if position == length:
            return TRUE if state in accepted else FALSE
        return choose_symbol(position, state, 0)

    @lru_cache(maxsize=None)
    def choose_symbol(
        position: int,
        state: Hashable,
        alphabet_index: int,
    ) -> int:
        if alphabet_index == width:
            return FALSE
        variable = position * width + alphabet_index + 1
        low = choose_symbol(position, state, alphabet_index + 1)
        next_state = transition(state, symbols[alphabet_index])
        high = state_root(position + 1, next_state)
        return manager.make_node(variable, low, high)

    return state_root(0, start_state)


def encode_word(
    word: Sequence[int],
    alphabet: Sequence[int],
) -> frozenset[int]:
    symbols = tuple(alphabet)
    index = {symbol: offset for offset, symbol in enumerate(symbols)}
    if len(index) != len(symbols):
        raise ValueError("alphabet symbols must be distinct")
    try:
        return frozenset(
            position * len(symbols) + index[letter] + 1
            for position, letter in enumerate(word)
        )
    except KeyError as error:
        raise ValueError(
            f"word contains symbol outside alphabet: {error.args[0]}"
        ) from error


def decode_word(
    encoded: Iterable[int],
    *,
    alphabet: Sequence[int],
    length: int,
) -> tuple[int, ...]:
    symbols = tuple(alphabet)
    width = len(symbols)
    members = set(map(int, encoded))
    word = []
    for position in range(length):
        choices = [
            index
            for index in range(width)
            if position * width + index + 1 in members
        ]
        if len(choices) != 1:
            raise ValueError("encoded word must select exactly one token per position")
        word.append(symbols[choices[0]])
    if len(members) != length:
        raise ValueError("encoded word contains a token outside its position blocks")
    return tuple(word)
