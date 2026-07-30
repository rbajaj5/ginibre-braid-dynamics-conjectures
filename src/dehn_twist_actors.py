"""Exact Dehn-twist messages and batched mapping-class actors.

The implementation adapts one useful idea from the ActorGPU prototype:
each actor owns persistent state, consumes an ordered mailbox, and reacts in
synchronous rounds.  It does not depend on ActorGPU's unfinished C++ classes.

We use column homology coordinates and the symplectic form

    J = [[0, 1], [-1, 0]].

For a primitive curve ``v = (p, q)`` and integer power ``k``, our positive
twist convention is

    T_v^k(x) = x + k (v^T J x) v,

so

    T_v^k = I + k v (v^T J).

In particular, twists about ``a=(1,0)`` and ``b=(0,1)`` are

    A = [[1, 1], [0, 1]],  B = [[1, 0], [-1, 1]],

and satisfy ``ABA = BAB``.  These matrices give the standard homological
shadow of the one-holed-torus mapping class group / three-strand braid group.
They are not a complete braid or knot invariant.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd
from typing import Iterable, Sequence

import torch


BRAID_ALPHABET = (-2, -1, 1, 2)
CURVE_A = (1, 0)
CURVE_B = (0, 1)


def _require_integer_tensor(value: torch.Tensor, name: str) -> None:
    if value.dtype not in (
        torch.int8,
        torch.int16,
        torch.int32,
        torch.int64,
        torch.uint8,
    ):
        raise TypeError(f"{name} must have an integer dtype")


def validate_primitive_curves(curves: torch.Tensor) -> None:
    """Reject zero or nonprimitive homology vectors.

    A simple essential closed curve on a torus has a primitive homology
    class.  Accepting a nonprimitive vector would silently turn the matrix
    formula into something that is not the action of a Dehn twist about a
    simple curve.
    """

    if curves.shape[-1] != 2:
        raise ValueError("curves must end in shape [2]")
    _require_integer_tensor(curves, "curves")
    primitive = torch.gcd(curves[..., 0].abs(), curves[..., 1].abs()) == 1
    if not bool(primitive.all().item()):
        raise ValueError("every Dehn-twist curve must be primitive")


def matrix_multiply_2x2(
    left: torch.Tensor,
    right: torch.Tensor,
    *,
    modulus: int | None = None,
) -> torch.Tensor:
    """Multiply batched 2x2 integer matrices with CUDA-safe scalar kernels."""

    if left.shape[-2:] != (2, 2) or right.shape[-2:] != (2, 2):
        raise ValueError("matrices must end in shape [2,2]")
    if left.shape != right.shape:
        raise ValueError("left and right matrix batches must have equal shape")
    _require_integer_tensor(left, "left")
    _require_integer_tensor(right, "right")
    a, b = left[..., 0, 0], left[..., 0, 1]
    c, d = left[..., 1, 0], left[..., 1, 1]
    e, f = right[..., 0, 0], right[..., 0, 1]
    g, h = right[..., 1, 0], right[..., 1, 1]
    product = torch.stack(
        (
            a * e + b * g,
            a * f + b * h,
            c * e + d * g,
            c * f + d * h,
        ),
        dim=-1,
    ).reshape(left.shape)
    if modulus is not None:
        if modulus < 2:
            raise ValueError("modulus must be at least two")
        product = torch.remainder(product, modulus)
    return product


def dehn_twist_matrices(
    curves: torch.Tensor,
    powers: torch.Tensor,
    *,
    validate: bool = True,
    modulus: int | None = None,
) -> torch.Tensor:
    """Return ``I + k v(v^T J)`` for a batch of primitive curves."""

    if curves.shape[:-1] != powers.shape:
        raise ValueError("powers must match curves without the final axis")
    _require_integer_tensor(powers, "powers")
    if validate:
        validate_primitive_curves(curves)
    curves = curves.to(torch.int64)
    powers = powers.to(torch.int64)
    p, q = curves[..., 0], curves[..., 1]
    entries = torch.stack(
        (
            1 - powers * p * q,
            powers * p * p,
            -powers * q * q,
            1 + powers * p * q,
        ),
        dim=-1,
    ).reshape(curves.shape[:-1] + (2, 2))
    if modulus is not None:
        if modulus < 2:
            raise ValueError("modulus must be at least two")
        entries = torch.remainder(entries, modulus)
    return entries


def braid_words_to_mailboxes(
    words: torch.Tensor,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Translate signed B3 generators to primitive-curve twist messages."""

    if words.ndim != 2:
        raise ValueError("words must have shape [actors,rounds]")
    _require_integer_tensor(words, "words")
    valid = (words.abs() == 1) | (words.abs() == 2)
    if not bool(valid.all().item()):
        raise ValueError("B3 words may contain only -2, -1, 1, 2")
    curves = torch.zeros(
        words.shape + (2,), device=words.device, dtype=torch.int64
    )
    curves[..., 0] = words.abs() == 1
    curves[..., 1] = words.abs() == 2
    powers = words.sign().to(torch.int64)
    return curves, powers


@dataclass
class BatchedDehnTwistActorSystem:
    """A bulk-synchronous mailbox evaluator for ordered twist stacks.

    Each batch row is one actor.  Its persistent state is a 2x2 mapping-class
    matrix, and mailbox column ``r`` is the message consumed in reaction round
    ``r``.  State is multiplied on the right, preserving algebraic word order.
    """

    mailbox_curves: torch.Tensor
    mailbox_powers: torch.Tensor
    modulus: int | None = None
    overflow_limit: int | None = None

    def __post_init__(self) -> None:
        if self.mailbox_curves.ndim != 3:
            raise ValueError("mailbox_curves must have shape [actors,rounds,2]")
        if self.mailbox_powers.shape != self.mailbox_curves.shape[:-1]:
            raise ValueError("mailbox powers do not match mailbox curves")
        validate_primitive_curves(self.mailbox_curves)
        if self.overflow_limit is not None and self.overflow_limit < 1:
            raise ValueError("overflow_limit must be positive")
        identity = torch.eye(
            2, device=self.mailbox_curves.device, dtype=torch.int64
        )
        self.state = identity.expand(
            self.mailbox_curves.shape[0], -1, -1
        ).clone()
        self.round_index = 0

    @classmethod
    def from_braid_words(
        cls,
        words: torch.Tensor,
        *,
        modulus: int | None = None,
        overflow_limit: int | None = None,
    ) -> "BatchedDehnTwistActorSystem":
        curves, powers = braid_words_to_mailboxes(words)
        return cls(
            curves,
            powers,
            modulus=modulus,
            overflow_limit=overflow_limit,
        )

    @property
    def actor_count(self) -> int:
        return int(self.mailbox_curves.shape[0])

    @property
    def round_count(self) -> int:
        return int(self.mailbox_curves.shape[1])

    def react_round(self) -> torch.Tensor:
        """Consume one message per actor and update persistent state."""

        if self.round_index >= self.round_count:
            raise IndexError("all mailbox rounds have already been consumed")
        matrices = dehn_twist_matrices(
            self.mailbox_curves[:, self.round_index],
            self.mailbox_powers[:, self.round_index],
            validate=False,
            modulus=self.modulus,
        )
        if self.overflow_limit is not None:
            state_bound = int(self.state.abs().max().item())
            message_bound = int(matrices.abs().max().item())
            product_bound = 2 * state_bound * message_bound
            if product_bound > self.overflow_limit:
                raise OverflowError(
                    "the conservative pre-multiplication bound "
                    f"{product_bound} exceeds {self.overflow_limit}"
                )
        self.state = matrix_multiply_2x2(
            self.state, matrices, modulus=self.modulus
        )
        self.round_index += 1
        if self.overflow_limit is not None:
            largest = int(self.state.abs().max().item())
            if largest > self.overflow_limit:
                raise OverflowError(
                    f"actor state exceeded declared limit {self.overflow_limit}"
                )
        return self.state

    def run(self) -> torch.Tensor:
        while self.round_index < self.round_count:
            self.react_round()
        return self.state


def python_dehn_twist_matrix(
    curve: Sequence[int],
    power: int = 1,
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Arbitrary-precision CPU oracle for one twist power."""

    if len(curve) != 2:
        raise ValueError("curve must have two coordinates")
    p, q = int(curve[0]), int(curve[1])
    if gcd(abs(p), abs(q)) != 1:
        raise ValueError("Dehn-twist curve must be primitive")
    k = int(power)
    return (
        (1 - k * p * q, k * p * p),
        (-k * q * q, 1 + k * p * q),
    )


def python_matrix_multiply(
    left: Sequence[Sequence[int]],
    right: Sequence[Sequence[int]],
) -> tuple[tuple[int, int], tuple[int, int]]:
    return (
        (
            int(left[0][0]) * int(right[0][0])
            + int(left[0][1]) * int(right[1][0]),
            int(left[0][0]) * int(right[0][1])
            + int(left[0][1]) * int(right[1][1]),
        ),
        (
            int(left[1][0]) * int(right[0][0])
            + int(left[1][1]) * int(right[1][0]),
            int(left[1][0]) * int(right[0][1])
            + int(left[1][1]) * int(right[1][1]),
        ),
    )


def python_braid_word_matrix(
    word: Iterable[int],
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Evaluate a signed B3 word with arbitrary-precision integers."""

    current = ((1, 0), (0, 1))
    for letter in word:
        value = int(letter)
        if abs(value) == 1:
            curve = CURVE_A
        elif abs(value) == 2:
            curve = CURVE_B
        else:
            raise ValueError("B3 words may contain only -2, -1, 1, 2")
        current = python_matrix_multiply(
            current,
            python_dehn_twist_matrix(curve, 1 if value > 0 else -1),
        )
    return current


def torus_mapping_class_type(matrix: Sequence[Sequence[int]]) -> str:
    """Classify the torus homology action by its trace.

    This is the genus-one Nielsen-Thurston shadow.  The identity and minus
    identity are separated because both are central finite-order actions.
    """

    value = (
        (int(matrix[0][0]), int(matrix[0][1])),
        (int(matrix[1][0]), int(matrix[1][1])),
    )
    if value == ((1, 0), (0, 1)):
        return "identity_homology_shadow"
    if value == ((-1, 0), (0, -1)):
        return "central_minus_identity"
    trace = value[0][0] + value[1][1]
    if abs(trace) < 2:
        return "elliptic_periodic_shadow"
    if abs(trace) == 2:
        return "parabolic_reducible_shadow"
    return "hyperbolic_pseudo_anosov_shadow"
