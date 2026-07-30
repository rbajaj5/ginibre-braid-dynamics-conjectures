# Weyl-Loop Linking / Braid-Shadow Audit

## Source Result

Belopolski et al. experimentally reconstruct three Weyl degeneracy loops in
the Brillouin-zone three-torus of `Co2MnGa`. Their link diagram assigns the
geometric pair-linking vector `(2,2,2)`: each pair requires two intercomponent
crossing changes to separate. The loops also wrap essentially through the
three periodic momentum directions, and the paper relates the bulk link to
Seifert boundary states.

Primary source:

- I. Belopolski et al., *Observation of a linked-loop quantum state in a
  topological magnet*, Nature 604, 647-652 (2022),
  https://doi.org/10.1038/s41586-022-04512-8
- Open preprint: https://arxiv.org/abs/2112.14722

## Exact B3 Calibration

Under an ordinary oriented `S^3` braid model, the central pure three-braid

```text
Delta^4 = (sigma1 sigma2)^6
```

has closure `T(3,6)`, three components, and signed pair-winding vector
`(2,2,2)`. The executable fixture records:

```text
word: 1 2 1 2 1 2 1 2 1 2 1 2
pair winding: [2, 2, 2]
SL(2,Z) shadow: [[1, 0], [0, 1]]
```

This is a calibration, not an identification of the material's link with
`T(3,6)`.

The word

```text
kappa = [sigma1^2, sigma2^2]
```

is a nontrivial pure braid with pair-winding vector `(0,0,0)`. Therefore
`Delta^4 kappa` has the same `(2,2,2)` pair shadow as `Delta^4`, while its
`SL(2,Z)` shadow is

```text
[[13, 8], [8, 5]].
```

The central representative has identity `SL(2,Z)` shadow, so the two braids
are distinct. This is an exact instance of T11: pair linking is an abelian
shadow and does not retain noncommuting packet order.

## Scope Boundary

The Nature paper's invariant is a geometric, unsigned separation number for
loops that are essential in `T^3`. The repository's B3 vector is a signed
pure-braid abelianization in an ordinary braid-closure model. Moving between
them requires declared choices of lift, projection, orientation, and ambient
space. In particular:

- `(2,2,2)` is compatible with the `T(3,6)` pairwise shadow.
- `(2,2,2)` does not determine the braid or the full link type.
- A link essential in `T^3` also carries component homology classes in
  `H_1(T^3)`, which an ordinary `S^3` pair-linking vector omits.
- The observed nodal link is a static momentum-space degeneracy set, not an
  anyon worldline computation or a time-dependent eigenvalue braid.

## Repository Consequence

This source strengthens C8 as a physically realized benchmark for structured
multi-component link data, but it does not settle C8's stronger demand for
information beyond component count and pairwise linking. A suitable future
record for periodic nodal links should include at least:

```text
component homology in H_1(T^3)
+ signed/geometric pair data with conventions
+ symmetry-plane labels
+ a non-Abelian or complement/Seifert-surface invariant
```

The exact fixtures reuse T10, T11, and T31. No new knot theorem or quantum
computing protocol is claimed.

## Audit Verdict

- Genuine knot/link-theoretic physical example: `yes`
- Direct Ginibre-dynamics result: `no`
- Direct topological-quantum-computing braid gate: `no`
- Useful calibration for pairwise winding shadows: `yes`
- Full link classification from `(2,2,2)`: `no`
- Exact regression checks: `passed`
