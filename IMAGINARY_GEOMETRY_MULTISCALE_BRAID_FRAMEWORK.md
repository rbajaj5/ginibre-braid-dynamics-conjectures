# Imaginary Geometry and Multiscale Braid Probes

## Purpose

This branch asks how discrete multiscale pictures can inform braid and winding
questions without being mistaken for the continuum objects they depict.

The distinction is essential in imaginary geometry.  If `h` is a Gaussian
free field, the formal vector field

```text
exp(i(h/chi + theta))
```

is useful notation, but `h` is a random distribution rather than a
pointwise-defined function.  Miller--Sheffield flow lines are defined through
a coupling with SLE.  They are not obtained merely by drawing a fine grid,
smoothing `h`, and solving an ordinary differential equation.

## Four Different Objects

The following levels must remain separate.

1. **Continuum GFF:** a random generalized function.
2. **Imaginary-geometry flow line:** an SLE-type random curve coupled to the
   GFF, with proved interaction laws.
3. **Discrete or mollified visualization:** a lattice field, circle average,
   Fourier cutoff, or wavelet truncation that is pointwise defined.
4. **Extracted descriptor:** pair-angle change, clearance, crossing sequence,
   wavelet energy, or another finite observable computed from a visualization.

Only level 2 carries the imaginary-geometry theorem.  Level 3 can be
mathematically instructive, and level 4 can support a convergence question,
but neither inherits the theorem by appearance.

## Why Naive ODE Flow Is Not Imaginary Geometry

For every fixed smoothing scale, the field is smooth and its integral curves
obey ordinary ODE uniqueness.  Miller and Sheffield prove a different
interaction structure: equal-angle flow lines from different starting points
merge on intersection, and different-angle flow lines have angle-dependent
crossing and bouncing rules.  Thus smoothing changes not only visual
roughness but the category of admissible interactions.

This is why the GPU branch is called a **discretization audit**.  It measures
which descriptors survive refinement; it does not claim to simulate SLE.

## T64. Clearance-Certified Pair-Winding Stability

Let `z,z_tilde:[0,T]->C\{0}` be continuous relative paths.  Define

```text
rho   = inf_t |z(t)|,
delta = sup_t |z_tilde(t)-z(t)|.
```

If `delta < rho`, then the straight-line homotopy

```text
H(s,t) = (1-s)z(t) + s z_tilde(t)
```

avoids the origin.  Consequently:

- if both relative paths are closed, their integer winding numbers agree;
- for open paths with compatible continuous argument lifts,

```text
|Delta arg(z_tilde)-Delta arg(z)| / (2 pi)
    <= asin(delta/rho) / pi.
```

### Proof

The reverse triangle inequality gives

```text
|H(s,t)| >= |z(t)| - s |z_tilde(t)-z(t)| >= rho-delta > 0.
```

This proves the homotopy claim and hence equality of winding for closed
paths.  At either endpoint, the disk of radius `delta` centered at `z`
subtends angle at most `asin(delta/rho)` from the origin.  Subtracting the
two endpoint argument differences and dividing by `2 pi` yields the stated
open-path bound.

For three particle paths, apply the result to all three pair differences.
If individual paths move by at most `epsilon`, then every relative path moves
by at most `2 epsilon`; therefore `2 epsilon < rho` is a simpler sufficient
certificate.

**Status:** `proved_exact_elementary`.

**Novelty:** `standard_homotopy_fact_formulated_as_multiscale_gate`.

This is a useful theorem for the project, not a claim of a new result in
imaginary geometry.

## GPU Audit

The bounded CUDA audit uses:

- 64 shared Gaussian realizations;
- a `128 x 128` periodic grid;
- nested Fourier cutoffs `8,16,32,48`;
- three angle offsets;
- 384 midpoint steps per trajectory.

The same Fourier coefficients are retained at every scale.  The finest field
is normalized to unit spatial standard deviation once per realization, and
all coarser fields inherit that scale.  This is a controlled spectral proxy,
not a canonical continuum normalization.

Aggregate absolute pair winding is stable across the four cutoffs, remaining
near `0.62` turns.  Pathwise behavior is less uniform:

- `50/64` realizations pass the descriptive threshold at every refinement;
- only `14/192` adjacent comparisons satisfy the exact clearance certificate;
- the arbitrary-gate failures have lower mean coarse clearance;
- several refinements change a pair-angle descriptor by about one full turn
  despite modest trajectory RMS displacement.

The last phenomenon is topologically natural.  Winding is stable inside a
puncture-avoiding tube and sensitive when that tube collapses near a pair
collision.

## Wavelet Interpretation

A Daubechies decomposition can localize the field increment added between
scales:

```text
h_(j+1) = h_j + d_j.
```

The useful quantity is not merely the energy of `d_j`, but its energy near
the evolving pair-clearance bottleneck.  A future localized score could take
the form

```text
sum_j integral_0^T
    weight(clearance_j(t))
    |d_j(gamma_j(t))|^2 dt,
```

where the weight diverges as clearance approaches zero.  This would combine
Daubechies localization with the exact topological gate above.  It remains a
descriptor until a convergence theorem identifies its continuum meaning.

## CUDA Clearance-Sensitivity Follow-Up

A paired CUDA sweep evaluated whether the fine-scale velocity increment along
each coarse trajectory predicts adjacent-cutoff winding instability.  It used
512 shared Gaussian realizations across nine `chi`/angle-spread
configurations, producing 13,824 adjacent-scale comparisons.

The frozen-path score was

```text
S = integral max_(i<j)
      |Delta v_i(t)-Delta v_j(t)| / |x_i(t)-x_j(t)| dt.
```

When all parameter regimes were pooled, `S` had AUC `0.7125` for the
descriptive instability label.  That number is confounded: low `chi` raises
both `S` and the instability rate.  Restricting comparisons within each
`chi`/angle configuration lowers AUC to `0.5769`; restricting within both
configuration and refinement lowers it to `0.5428`.

Thus the scalar score mainly distinguishes rough regimes.  It is a weak
sample-level predictor after proper stratification and should not be promoted
to an adaptive-refinement rule.  A stronger design should preserve the time
location of fine-scale wavelet energy and combine it with the exact T64
clearance tube instead of collapsing the path to one number.

## C51. Continuum-Calibrated Winding Observable

Construct a discrete GFF interface or local-set observable with an established
scaling limit to an SLE/imaginary-geometry curve, and prove convergence of a
declared pairwise winding or braid-shadow observable away from collision
singularities.

**Status:** `research_question_novelty_uncertain`.

**Necessary calibration:** begin with a discrete GFF contour-line setting
whose convergence is already proved.  A naive mollified-field ODE is not an
acceptable calibration target.

**Current evidence:** T64 identifies a sufficient continuity domain.  The
first CUDA audit found only `14/192` exact adjacent-scale certificates.  The
13,824-row follow-up found pooled sensitivity AUC `0.7125` but only `0.5428`
after conditioning on configuration and refinement.  Both ODE experiments
are negative controls rather than Miller--Sheffield flow lines.

**Falsifier:** the observable is not tight under refinement, or every
nontrivial winding event is supported on vanishing-clearance configurations
for which no uniform topological certificate survives.

## Recommended Next Step

Use the Schramm--Sheffield discrete-GFF contour-line convergence to SLE4 as a
positive-control family.  Measure only observables that are continuous on a
declared clearance-separated subset of curve space.  The present spectral
ODE visualizations can remain as negative controls and intuition builders.

## Sources

- Jason Miller and Scott Sheffield,
  [*Imaginary Geometry I: Interacting SLEs*](https://arxiv.org/abs/1201.1496).
- Jason Miller and Scott Sheffield,
  [*Imaginary Geometry IV: Interior Rays, Whole-Plane Reversibility, and
  Space-Filling Trees*](https://arxiv.org/abs/1302.4738).
- Scott Sheffield,
  [*Gaussian Free Fields for Mathematicians*](https://arxiv.org/abs/math/0312099).
- Oded Schramm and Scott Sheffield,
  [*Contour Lines of the Two-Dimensional Discrete Gaussian Free
  Field*](https://arxiv.org/abs/math/0605337).
- Oded Schramm and Scott Sheffield,
  [*A Contour Line of the Continuum Gaussian Free
  Field*](https://arxiv.org/abs/1008.2447).

Geoffrey Grimmett's work is an important exemplar of discrete probability as
a source of rigorous structure and continuum questions.  I did not verify a
specific Grimmett endorsement of imaginary geometry itself, so none is
attributed here.
