# Imaginary-Geometry Multiscale Discretization Audit

## Scope

This branch tests a deliberately naive visualization construction:

1. draw one periodic Gaussian field realization on a `128 x 128` grid;
2. reveal the same Fourier realization through nested spectral cutoffs;
3. form the smooth vector field
   `exp(i(h_cutoff / chi + theta))`;
4. integrate three ordinary midpoint-ODE trajectories; and
5. measure pair-angle change and stability under refinement.

This is **not** a construction of Miller--Sheffield imaginary-geometry flow
lines.  The continuum GFF is a random distribution rather than a pointwise
function.  Imaginary-geometry flow lines are defined by a GFF--SLE coupling,
not by taking an undocumented pixel limit of these ODE paths.

The periodic spectral field is itself a controlled proxy: each realization is
scaled once so that its finest truncation has unit spatial standard deviation.
That normalization is useful for a bounded refinement audit, but it is not a
canonical continuum-GFF normalization or the boundary-value problem in the
imaginary-geometry papers.

## GPU Audit

- CUDA used: `True`
- GPU: `NVIDIA GeForce RTX 5070 Ti Laptop GPU`
- GFF backend: `torch.fft.rfft2/irfft2 on CUDA`
- Flow backend: `batched midpoint ODE integration on CUDA`
- Seeds: `64`
- Cutoffs: `[8, 16, 32, 48]`
- Steps per path: `384`
- Total recorded CUDA-stage time: `1.961` seconds
- Visualization: `written`

## Scale Diagnostics

| Cutoff | Mean field std | Mean total absolute pair winding | Mean minimum pair clearance |
|---:|---:|---:|---:|
| 8 | 0.7572 | 0.6234 | 0.0530 |
| 16 | 0.8601 | 0.6257 | 0.0502 |
| 32 | 0.9509 | 0.6273 | 0.0453 |
| 48 | 1.0000 | 0.6246 | 0.0437 |

The pair-winding values above are open-trajectory angle changes.  They are not
integer braid coordinates because the trajectories were not conditioned to
return to their initial configuration.

## Adjacent-Scale Stability

The descriptive gate `discrete_scale_stable_probe` requires both:

- maximum pair-winding change at most `0.25` turn; and
- trajectory RMS change at most `0.10` unit-square length.

These thresholds are diagnostics, not convergence criteria from the
imaginary-geometry literature.

| Refinement | Mean max winding delta | Mean trajectory RMS delta | Stable probes |
|---|---:|---:|---:|
| 8->16 | 0.1016 | 0.0554 | 57/64 (0.891) |
| 16->32 | 0.0877 | 0.0474 | 59/64 (0.922) |
| 32->48 | 0.1083 | 0.0270 | 58/64 (0.906) |

At the finest `32->48` refinement,
`58/64` realizations
(`0.906`) pass this descriptive gate.  The median and
90th percentile maximum pair-winding changes are
`0.0295` and
`0.1238`.
Across the complete refinement ladder, `50/64`
realizations pass at every adjacent scale.

## Exact Clearance Certificate

For relative paths `z` and `z_tilde`, let

```text
rho   = inf_t |z(t)|,
delta = sup_t |z_tilde(t)-z(t)|.
```

If `delta < rho`, the straight-line homotopy between the paths avoids the
origin.  Closed relative paths therefore have the same integer winding.
For open relative paths, compatible continuous arguments obey

```text
|Delta arg(z_tilde)-Delta arg(z)| / (2 pi)
    <= asin(delta/rho) / pi.
```

The implementation applies the strongest common `delta` and weakest `rho`
across all three pairs.  It certifies `14/192`
adjacent-scale comparisons.  Failure to certify is inconclusive; it says only
that this sufficient tube is too large relative to clearance.

The arbitrary stability gate also exposes the expected near-collision
sensitivity.  Mean coarse clearance is `0.0507` for
passing comparisons and `0.0375` for failing
comparisons.  This is descriptive finite-sample evidence, not a limit law.

## Interpretation

The useful multiscale object is the **stability profile**, not any one
rendered path.  A feature seen at one cutoff but lost at the next is a
discretization artifact for purposes of this branch.  Even a feature that
passes every finite gate remains only a `discrete_regularization_stable_probe`.

There is also a categorical obstruction to identifying this ODE with
imaginary geometry.  For a smooth vector field, same-angle integral curves
obey ordinary ODE uniqueness.  In Miller--Sheffield imaginary geometry,
same-angle flow lines started at different points merge upon intersection,
while different-angle paths have specific crossing and bouncing rules.
Finite smoothing changes the interaction law itself.

Accordingly:

- the pictures are instructive discrete probability visualizations;
- pairwise winding is a useful multiscale descriptor;
- no row is a continuum SLE claim;
- no row is a braid-group or knot classification;
- no apparent stability result is promoted to a theorem.

## Literature Boundary

- Miller and Sheffield, *Imaginary Geometry I: Interacting SLEs*,
  <https://arxiv.org/abs/1201.1496>.
- Miller and Sheffield, *Imaginary Geometry IV: Interior Rays,
  Whole-Plane Reversibility, and Space-Filling Trees*,
  <https://arxiv.org/abs/1302.4738>.
- Sheffield, *Gaussian Free Fields for Mathematicians*,
  <https://arxiv.org/abs/math/0312099>.
- Schramm and Sheffield, *Contour Lines of the Two-Dimensional Discrete
  Gaussian Free Field*, <https://arxiv.org/abs/math/0605337>.
- Schramm and Sheffield, *A Contour Line of the Continuum Gaussian Free
  Field*, <https://arxiv.org/abs/1008.2447>.

I did not locate a primary source connecting a specific Geoffrey Grimmett
endorsement directly to imaginary geometry.  His work and texts strongly
support discrete probability as a serious mathematical laboratory, but this
report does not turn that general methodological affinity into a quotation or
an attribution that was not verified.

## Decision

Keep the layer as a multiscale visualization and falsification tool.  A future
continuum-facing branch should compare an observable whose discrete-to-SLE
convergence is actually established, rather than treating smoothed-field ODE
trajectories as imaginary-geometry paths.
