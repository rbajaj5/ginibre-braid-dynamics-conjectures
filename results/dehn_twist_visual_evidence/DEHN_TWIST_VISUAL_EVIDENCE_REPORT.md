# Dehn-Twist Visual Evidence Report

## Hypothesis

For the two-block word `sigma_1^a sigma_2^b`, the exponent product controls
the genus-one mapping-class shadow through

```text
trace(A^a B^b) = 2 - ab.
```

Repeated action of the repository motif `1122` is parabolic and has linear
homology growth. Repeated action of `11 -2 -2` is hyperbolic and has
exponential homology growth. The figures test presentation consistency with
these exact statements; they do not classify braid closures as knots.

## Data generation

- Exponent grid: all nonzero `a,b` in
  `[-12,12]`.
- Grid rows: **576**.
- Iterate range: `k=0,...,8`.
- Initial homology vector: `(1,0)`.
- Torus embedding radii: `R=2.2`, `r=0.7`.
- Samples per displayed torus curve: **4096**.
- Randomness: **none**.

The CSV files are generated directly from the exact integer functions in
`src/dehn_twist_dwell.py` and `src/dehn_twist_visual_evidence.py`.

## Declared thresholds

For an `SL(2,Z)` matrix with trace `t`:

- `|t| < 2`: elliptic/periodic shadow;
- `|t| = 2`: parabolic/reducible shadow;
- `|t| > 2`: hyperbolic/pseudo-Anosov shadow.

These are exact algebraic thresholds, not fitted plotting cutoffs.

## Two-dimensional phase diagram

![Exact two-block phase diagram](dehn_twist_phase_diagram_2d.png)

Counts in the bounded display:

- elliptic: **10**;
- parabolic: **6**;
- hyperbolic: **560**.

The figure supports the sign-organization claim: same-sign target motifs can
be elliptic or parabolic, whereas every nonzero opposite-sign two-block word
is hyperbolic in this shadow.

## Three-dimensional torus illustration

![Repeated torus homology curves](dehn_twist_torus_iterates_3d.png)

Let `P=A^2B^2` and `H=A^2B^-2`. Direct nilpotent expansion gives

```text
P^k (1,0) = (-1)^k (2k+1, 2k),
||P^k (1,0)||_1 = 4k+1.
```

The matrix `H` has characteristic polynomial `x^2-6x+1`. Positivity of its
iterates gives

```text
s_0=1, s_1=7, s_(k+2)=6s_(k+1)-s_k,
lim s_(k+1)/s_k = 3+2 sqrt(2).
```

At `k=8`, the exact L1 norms are
**33** for `P` and
**1607521** for `H`.

The 3D curves illustrate these changing primitive homology classes on one
chosen standard torus. Euclidean curve length depends on that embedding and
is descriptive only. The figure does not prove ambient-isotopy, clearance,
minimal length, or closure knot type.

## Angular boundedness

Every sampled principal turn is in `[0,pi]`. The recorded maximum and total
sampled turns are discretization diagnostics, not smooth-curvature
certificates. Homology coordinates and continuously lifted winding can grow
without bound even though each principal angular coordinate is bounded.

## Reproducibility gate

`visual_evidence_manifest.json` records:

- script and library versions;
- all generation parameters;
- the exact classification thresholds;
- the claim supported by each figure;
- limitations; and
- SHA-256 hashes of every generated artifact.

No figure is used as standalone proof. Exact formulas and CSV checks carry the
claim; the figures expose their geometric meaning and possible interpretive
limits.
