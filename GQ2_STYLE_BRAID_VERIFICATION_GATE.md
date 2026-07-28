# GQ2-Style Braid Verification Gate

## Why this belongs in the repository

The presentation project for the absolute Galois group of `Q_2` separates
three objects that are too easy to conflate:

1. an executable verifier that can reject a proposed presentation;
2. a proof whose inputs from the literature are named explicitly; and
3. independent Lean formalizations with machine-readable metadata.

The mathematical content of that project is not imported here. Its
proof-engineering discipline is. In particular, a finite verifier can provide
decisive negative evidence without turning successful checks into a proof.

Primary project pages:

- https://roed314.github.io/gq2/
- https://roed314.github.io/gq2/verifier/
- https://roed314.github.io/gq2/formalizations/
- https://github.com/roed-math/gq2-lean

## The B3 specialization

For a signed three-braid word `w`, this repository uses

```text
Phi(w) = (rho(w), exp(w)) in SL(2,Z) x Z,
```

where `rho` is the `t=-1` reduced Burau/Dehn-twist matrix and `exp` is the
Artin exponent sum. T68 proves from the classical central-extension
description of `B3` that `Phi` is faithful.

Reducing both coordinates modulo `p^r` gives a finite shadow

```text
Phi_(p,r): B3 -> SL(2,Z/p^r Z) x Z/p^r Z.
```

This yields a layered gate.

### Layer 1: finite-shadow falsification

If

```text
Phi_(p,r)(u) != Phi_(p,r)(v)
```

for any tested prime and level, then `u != v` in `B3`. This is a sound,
cheap certificate of inequality.

If all tested shadows agree, the finite suite is inconclusive. A nontrivial
central word can collide with the identity at low levels.

### Layer 2: exact braid equality

Because `Phi` is faithful on `B3`,

```text
Phi(u) = Phi(v)  iff  u = v in B3.
```

This exact integer calculation decides equality of the represented
three-braid elements. It is stronger than the finite verifier, but its
faithfulness proof still depends on the cited classical description of the
kernel of `rho`.

### Layer 3: closure topology

Equality in `B3` implies isotopic standard closures. Inequality in `B3` does
not imply different knots or links: conjugation and Markov stabilization can
relate different braid representatives. The finite-shadow gate therefore
cannot identify a knot or validate a closure name.

## Axiom and interface census

The generated claim ledger records, for selected repository claims:

- the statement/proof note;
- executable checkers;
- substantive literature interfaces;
- whether a Lean formalization exists;
- whether an independent formalization exists; and
- the allowed release status.

At present, none of the selected claims has a repository Lean formalization.
The ledger must therefore say `not_started`, rather than allowing exact Python
arithmetic or passing tests to masquerade as formal proof.

T56-T57 remain candidate novel corollaries pending specialist confirmation.
T58-T59, T68, and T70 remain exact deductions from standard results. C50
remains open and computationally supported only.

## Reproducible gate

Run:

```text
python scripts/check_gq2_style_braid_verifier.py
python -m pytest tests/test_gq2_style_braid_verifier.py -q
```

The outputs are written under `results/gq2_style_braid_verifier/`.

## Scope

- No new theorem is claimed by this gate.
- No Galois-theoretic result is transferred to braid groups.
- Finite quotient agreement is never promoted to braid equality.
- Braid inequality is never promoted to closure-knot inequality.
- No knot count or validation status changes.
- The contribution is a stricter separation of falsification, exact proof,
  formalization, and topology.
