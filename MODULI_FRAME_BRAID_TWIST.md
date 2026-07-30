# Moving the Geometry: Frame Loops and Central Braid Twists

## Motivation and scope

Rational polygonal billiards can be unfolded into straight-line flows on
translation surfaces. A central modern step is then to study the
\(SL(2,\mathbb R)\) action on strata of translation surfaces rather than only
one orbit in one fixed polygon. Eskin, Mirzakhani, and Mohammadi proved deep
measure-rigidity and orbit-closure results in this setting.

The result below borrows only that change of viewpoint: move the ambient
geometry and ask what it does to a configuration-space path. It is an
elementary corollary of standard topology. It is not a consequence,
generalization, or reproduction of the Eskin-Mirzakhani-Mohammadi
classification.

## T91. Closed orientation-preserving frame loops add full twists

Let

\[
\operatorname{UConf}_n(\mathbb R^2)
=\{(z_1,\ldots,z_n):z_i\ne z_j\}/S_n
\]

be the unordered configuration space, whose fundamental group is \(B_n\).
Let \(z(t)\) be a loop in this space representing a braid \(\beta\), and let

\[
A:[0,1]\longrightarrow GL^+(2,\mathbb R),
\qquad A(0)=A(1)=I,
\]

be a closed orientation-preserving linear-frame loop. Apply the same frame
to every point:

\[
\widetilde z(t)=A(t)z(t).
\]

If \(m\in\mathbb Z\) is the winding class of \(A\) under

\[
\pi_1(GL^+(2,\mathbb R))\cong
\pi_1(SO(2))\cong\mathbb Z,
\]

then

\[
[\widetilde z]=\Delta^{2m}\beta
=\beta\Delta^{2m}.
\]

Here \(\Delta^2\) is the positive full twist, the standard generator of the
center of \(B_n\).

**Status:** `proved_exact_from_standard_results`.

### Proof

Polar decomposition gives a deformation retraction

\[
GL^+(2,\mathbb R)\simeq SO(2).
\]

Consequently \(A\), through based loops, is homotopic to

\[
t\longmapsto R_{2\pi mt}.
\]

Every matrix in the homotopy is invertible, so applying it simultaneously to
distinct points never creates a collision. The corresponding configuration
loops are therefore homotopic.

The action map

\[
GL^+(2,\mathbb R)\times\operatorname{UConf}_n(\mathbb R^2)
\longrightarrow\operatorname{UConf}_n(\mathbb R^2)
\]

induces a homomorphism on fundamental groups. Its two factor images commute.
The configuration-space image of one positive \(2\pi\) rotation is the full
twist \(\Delta^2\); the image of the original configuration loop is
\(\beta\). Thus the image of \((A,z)\) is
\(\Delta^{2m}\beta\). The factor-image argument also explains geometrically
why the frame contribution is central.

For the ordered configuration space, the same statement lies in the pure
braid group. Its pair-winding abelianization assigns \(m\) to every unordered
pair.

## Consequences for driver design

1. A global loop of shears, stretches, and rotations cannot create an
   arbitrary noncentral braid. After contracting the positive-definite part,
   only the rotation index remains.
2. A globally applied \(SL(2,\mathbb R)\) protocol can therefore inject only
   a central full-twist channel into an existing braid.
3. Noncentral computation requires local or strand-dependent deformation,
   motion around a discriminant, or a changing identification of the active
   configuration. Merely making the whole table move is insufficient.
4. A braid statistic intended to measure local interaction should either
   report the global frame winding separately or quotient the central
   full-twist channel explicitly.

This gives a useful negative design theorem for the moving-well experiments:
global affine modulation alone cannot supply the missing noncommutative
grammar.

## What remains open

A family of matrices or potentials \(H(\lambda)\) has a discriminant locus
\(\mathcal D\) where eigenvalues collide. A loop in parameter space
\(\Lambda\setminus\mathcal D\) can induce eigenvalue monodromy and hence a
braid representation

\[
\pi_1(\Lambda\setminus\mathcal D)\longrightarrow B_n.
\]

Determining the image for a declared nonnormal local-block family is a
different and potentially noncentral problem. T91 removes only the globally
linear frame channel.

## Verification

Run:

```text
python scripts/check_moduli_frame_braid_twist.py
python -m unittest tests.test_moduli_frame_braid_twist
```

The checker:

- evaluates determinant-one rotation-plus-stretch loops;
- verifies that every pair acquires the frame winding;
- checks the word length and exponent sum of
  \((\sigma_1\cdots\sigma_{n-1})^n\);
- checks centrality for \(B_3\) in the faithful reduced Burau representation.

These are regression fixtures for the proof, not its logical basis.

## References

- A. Eskin and M. Mirzakhani, *Invariant and stationary measures for the
  \(SL(2,\mathbb R)\) action on Moduli space*:
  <https://arxiv.org/abs/1302.3320>
- A. Eskin, M. Mirzakhani, and A. Mohammadi, *Isolation, equidistribution,
  and orbit closures for the \(SL(2,\mathbb R)\) action on Moduli space*:
  <https://arxiv.org/abs/1305.3015>
- A. Wright, *From rational billiards to dynamics on moduli spaces*,
  *Bulletin of the AMS* 53 (2016), 41-56:
  <https://doi.org/10.1090/bull/1513>
