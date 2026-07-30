# CUDA Imaginary-Geometry Clearance Sensitivity

## Question

Does a fine-scale field increment, weighted by the pair clearance along a
coarse trajectory, predict when an open pair-winding descriptor changes under
the next spectral refinement?

This is a finite diagnostic for mollified periodic-GFF ODE paths.  It is not a
simulation of Miller--Sheffield flow lines and is not a continuum theorem.

## CUDA Computation

- Shared Gaussian samples: `512`
- Grid: `128 x 128`
- Spectral cutoffs: `8,16,32,48`
- `chi` values: `0.7,1.0,1.4`
- Angle spreads: `0.25,0.45,0.70`
- ODE steps: `384`
- Adjacent-scale rows: `13824`
- Peak allocated CUDA memory: `353.1 MiB`
- Recorded CUDA-stage time: `17.126` seconds
- Scatter plot: `written`

The Gaussian realizations are paired across every `chi` and angle-spread
configuration.  FFT synthesis, path integration, field sampling, and
fine-scale sensitivity evaluation all run on CUDA tensors.  Only CSV/report
assembly and plotting occur after transfer to CPU.

## Sensitivity Score

Along each coarse trajectory, both the coarse and fine vector fields are
evaluated at the same positions.  For each pair, the added relative velocity
is divided by current pair clearance and integrated in time.  This is a
frozen-path angular-rate bound:

```text
S = integral max_(i<j)
      |Delta v_i(t)-Delta v_j(t)| / |x_i(t)-x_j(t)| dt.
```

It is a local susceptibility score, not the exact T64 homotopy certificate.
It ignores the later divergence of the two trajectories.

## Aggregate Result

Across all configurations and refinements:

- descriptive instability fraction: `0.1578`;
- pooled score AUC for that label: `0.7125`;
- AUC restricted within each `chi`/angle configuration:
  `0.5769`;
- AUC restricted within each configuration and refinement:
  `0.5428`;
- score correlation with maximum winding change:
  `0.4041`.

An AUC of `0.5` is chance ranking and `1.0` is perfect ranking.  This audit
uses the same data to define and evaluate the diagnostic, so even a strong AUC
is exploratory rather than out-of-sample validation.

The stratified values are the scientifically relevant ones.  The larger
pooled AUC is confounded by parameter regime: low `chi` raises both the score
and the instability frequency.  Once comparisons are restricted to the same
configuration and refinement, the score has only weak ranking power.

## Configuration Summary

| chi | Angle spread | Instability fraction | Certificate fraction | Score AUC | Score/winding correlation |
|---:|---:|---:|---:|---:|---:|
| 0.7 | 0.25 | 0.368 | 0.008 | 0.564 | 0.240 |
| 0.7 | 0.45 | 0.295 | 0.007 | 0.590 | 0.296 |
| 0.7 | 0.7 | 0.252 | 0.009 | 0.574 | 0.303 |
| 1.0 | 0.25 | 0.173 | 0.054 | 0.583 | 0.289 |
| 1.0 | 0.45 | 0.117 | 0.052 | 0.588 | 0.234 |
| 1.0 | 0.7 | 0.107 | 0.065 | 0.594 | 0.173 |
| 1.4 | 0.25 | 0.045 | 0.206 | 0.517 | 0.211 |
| 1.4 | 0.45 | 0.031 | 0.208 | 0.538 | 0.240 |
| 1.4 | 0.7 | 0.033 | 0.210 | 0.607 | 0.181 |

The strongest refinement-level AUC is `0.6695` at `chi=1.4`, angle spread `0.25`, and cutoff `32->48`. The weakest finite AUC is `0.3082` at `chi=1.4`, angle spread `0.25`, and cutoff `8->16`.

## Interpretation

The exact T64 certificate remains the only topological guarantee in this
branch.  The new score asks where added fine-scale field structure is amplified
by small pair clearance.  The stratified result says the current scalar score
mostly separates rough parameter regimes and is only a weak within-regime
predictor.  It should not yet drive adaptive mesh allocation by itself.

No result here establishes:

- convergence to an imaginary-geometry flow line;
- a braid-group element for these open paths;
- a knot invariant;
- statistical universality; or
- predictive validity on independently generated configurations.

## Decision

Retain the score only as a negative-control CUDA observable.  A stronger
version should preserve time localization instead of collapsing the whole
path to one scalar, and should combine wavelet-band increments with the exact
clearance tube.  The next mathematically calibrated test should then apply
that continuity diagnostic to discrete-GFF contour lines in the
Schramm--Sheffield SLE4 convergence setting.
