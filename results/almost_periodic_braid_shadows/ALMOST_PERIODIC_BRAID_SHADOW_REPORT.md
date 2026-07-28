# Almost-Periodic Braid-Shadow Report

## Source theorem

Yuval Wigderson's *An exposition of almost periodicity* proves the following
finite-field statement. If `A1,A2,S` are subsets of `F^n` and
`mu(A1),mu(A2)>=alpha`, then for every `epsilon>0` there is a subspace `V`
with

```text
codim(V) <= C epsilon^-2 log(2/alpha)^4
```

such that averaging `mu_A1 * mu_A2` over shifts in `V` changes its
correlation with `1_S` by at most `epsilon`.

Source: https://ywigderson.math.ethz.ch/math/static/AlmostPeriodicity.pdf

## T69: pair-winding corollary

The abelianization of the pure three-braid group is its three labelled
pair-winding coordinates:

```text
P3 -> Z^3.
```

For `m` local pure-braid blocks, reduction modulo a prime gives

```text
P3^m -> F_p^(3m).
```

Applying Wigderson's theorem in this target space immediately gives a
low-codimension almost-period subspace for every dense convolution event
defined only through the reduced pair-winding shadows. This is a direct
corollary, not a new almost-periodicity theorem.

The result becomes potentially informative when `m` is large enough that the
codimension bound is below `3m`. For one local B3 block the ambient dimension
is only three, so the guaranteed subspace can be trivial.

## Exact calibration

The generated finite fixture uses:

- field: `F_3`;
- pure-braid blocks: **2**;
- shadow dimension: **6**;
- group size: **729**;
- declared subspace dimension: **2**;
- set densities: **243/729** and
  **486/729**.

The selected cylinder sets are exactly invariant along the declared
subspace. The original and subspace-averaged correlations are both
**1/3**, with exact difference
**0**.

This fixture checks normalization and implementation only. Wigderson's
theorem is what supplies the general existence result.

## Nonabelian boundary

Pair-winding almost-periodicity cannot control the full braid. The pure
commutator

```text
[sigma1^2,sigma2^2]
  = 1 1 2 2 -1 -1 -2 -2
```

has pair-winding vector

```text
(0,
 0,
 0)
```

but Dehn-twist matrix

```text
[[13,8],
 [8,5]],
```

with trace **18**. Thus the abelian shadow reports
zero while the nonabelian mapping-class shadow is hyperbolic.

## Use as a randomness diagnostic

For a braid-derived random-number construction, concatenate pair-winding
residues from several local blocks and estimate convolution-event stability
under candidate subspace shifts. A large almost-period subspace indicates
compressible additive structure in that projection. It does not by itself
prove predictability, low entropy, or cryptographic weakness.

The recommended representation is two-channel:

1. an abelian pair-winding channel, where almost-periodicity and Fourier
   methods apply; and
2. a nonabelian Dehn-holonomy residual, which detects commutator structure.

## C53 research question

Do Ginibre, GOE/GUE-pocket, or controlled-bridge packet sources produce
mod-prime block pair-winding supports whose density stays bounded below, or
whose small-doubling/high-energy structure yields nontrivial almost-periods?
If so, do those almost-period directions remain stable under time refinement,
and what nonabelian information remains in the Dehn-holonomy residual?

The original Croot--Sisask technique has nonabelian group versions, but using
them here requires proving small-doubling or multiplicative-energy hypotheses
for the actual packet sets:

https://arxiv.org/abs/1003.2978

## Scope

- No spectral or GPU experiment was run.
- No random-number-generator security claim is made.
- The finite-field theorem does not directly apply to `SL(2,Z/mZ)`.
- The calibration does not prove the C53 source hypotheses.
- Existing knot counts and topology statuses are unchanged.
