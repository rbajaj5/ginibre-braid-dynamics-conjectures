# Dehn-Twist Actor / Mapping-Class Pilot

## Scope

This branch adapts the useful execution pattern in ActorGPU: persistent actor
state, ordered messages, and logically synchronized reaction rounds. ActorGPU
itself is an unfinished CUDA prototype, so no source was copied and it is not
a runtime dependency. Here one actor is one signed B3 word, its mailbox is an
ordered stack of primitive-curve Dehn twists, and its state is an exact 2x2
integer matrix.

## Exact convention

For a primitive torus curve `v=(p,q)`, the power-`k` twist acts by
`T_v^k = I + k v(v^T J)`, with `J=[[0,1],[-1,0]]`. The standard curves give
`A=[[1,1],[0,1]]` and `B=[[1,0],[-1,1]]`.

- All relation fixtures and CPU-oracle comparisons passed: **True**.
- `ABA=BAB` was checked directly.
- `(AB)^3=-I` was checked directly.
- `(AB)^6=I` was checked directly.
- `A^2 B^2` and `ABAB` have equal per-generator counts but unequal matrices.

The last two bullets expose both sides of the representation: it preserves
noncommutative order that pair-winding counts lose, but it is not faithful on
all of B3 because the nonempty central word `(sigma1 sigma2)^6` maps to the
identity.

## Bounded signed-word pilot

- Word length: **10**
- Actors: **1,048,576**
- Ordered messages: **10,485,760**
- Distinct `SL(2,Z)` states: **6,134**
- Exponent classes split by message order: **117 / 121**
- Largest absolute matrix entry: **89**
- Independent arbitrary-precision checks: **128**
- Oracle failures: **0**

Mapping-class shadows:

- `central_minus_identity`: 7,560 (0.0072)
- `elliptic_periodic_shadow`: 255,684 (0.2438)
- `hyperbolic_pseudo_anosov_shadow`: 568,524 (0.5422)
- `identity_homology_shadow`: 25,804 (0.0246)
- `parabolic_reducible_shadow`: 191,004 (0.1822)

This enumeration is a bounded implementation result, not an asymptotic law.
The CUDA data plane uses exact `int64` arithmetic only within the verified
bounded range; longer unconstrained stacks require modular arithmetic or a
CPU arbitrary-precision continuation.

## Configuration-space interpretation

A collision-free loop of three unordered planar points defines an element of
`B3 = pi_1(UConf_3(C))`. The same two-generator braid relation appears for
Dehn twists about curves intersecting once on the one-holed torus. The actor
state therefore provides a mapping-class shadow of a configuration-space
trajectory. It is stronger than exponent sums and pair-winding totals, but
weaker than the full braid word up to equality and much weaker than a knot
classification of the closure.

For the standard generators this is exactly the existing reduced Burau
representation at `t=-1`, now interpreted as a Dehn-twist action and extended
to arbitrary primitive torus curves.

For higher genus, homology matrices land in `Sp(2g,Z)` and cannot see the
Torelli group. A later layer would need a faithful or certified refinement
such as actions on `pi_1`, train-track data, or another mapping-class normal
form. No such extension is claimed here.

## Decision

Keep Dehn-twist actors as an exact algebraic layer between continuous
configuration-space trajectories and expensive closure topology. Use the
homology action for batching, order-sensitive diagnostics, and early
obstructions, but never as a complete braid, mapping-class, or knot
identifier.
