# C50 GPU Ambient-Isotopy Pilot

## Question

C50 asks whether the infimal distortion of `T(3,q)` tends to infinity
through integers coprime to three. T62 and T63 prove linear growth only for
standard torus-of-revolution embeddings. This pilot asks a narrower
computational question:

```text
Can explicit nonstandard ambient-isotopic deformations substantially lower
sampled distortion relative to aspect-ratio-optimized standard tori?
```

This is a counterexample and construction search, not a lower-bound method.

## Topology-Preserving Search Family

Each candidate starts from a standard `T(3,q)` curve with positive
major/minor gap. The gap is learned. The curve is then transformed by:

1. positive diagonal scaling; and
2. a composition of triangular smooth shears.

An `x` shear has the form

```text
(x,y,z) -> (x+f(y,z),y,z),
```

with analogous `y` and `z` shears. Its inverse subtracts the same function.
Scaling all learned coefficients continuously from zero to their final
values gives an explicit ambient isotopy. Knot type is therefore controlled
analytically rather than inferred from sampled crossing data.

The finite shear network does not represent every ambient isotopy.

## GPU Audit

- GPU: NVIDIA GeForce RTX 5070 Ti Laptop GPU
- PyTorch: `2.12.0.dev20260408+cu128`
- CUDA runtime: `12.8`
- Optimization dtype: `float32`
- Optimization points per curve: `512`
- Dense reevaluation points per winner: `2048`
- Restarts per `q`: `24`
- Shear layers: `4`
- Iterations: `120`
- Main standard and transformed curve tensors were asserted to be CUDA
  tensors.

## Aspect-Ratio Control

For each `q`, the standard baseline is the best result in a 64-point
logarithmic scan over

```text
(R-r)/r in [0.01,10].
```

The optimizer also learns this positive gap for every deformed candidate.
Thus the comparison is not restricted to the initial `R:r=2:1` torus.

## Dense-Reevaluation Results

| `q` | Best standard sampled distortion | Best deformed sampled distortion | Standard/deformed ratio | Standard `R/r` | Deformed `R/r` |
|---:|---:|---:|---:|---:|---:|
| 4 | 12.939140 | 11.834304 | 1.0934 | 1.8962 | 1.9402 |
| 7 | 31.834209 | 23.681366 | 1.3443 | 1.6449 | 1.6917 |
| 10 | 57.853008 | 39.496635 | 1.4648 | 1.4642 | 1.4730 |
| 13 | 90.773148 | 58.465652 | 1.5526 | 1.4160 | 1.3563 |

The candidate distortion increased by only `0.1%` to `0.8%` when moving
from 512 to 2048 sample points. This supports numerical resolution stability
for these four candidates, but it is not an interval certificate for all
pairs of points.

All winning candidates:

- were finite;
- retained sampled winding `q` about the original axis;
- had minimum sampled nonlocal chord at least `0.2617`; and
- stayed below the declared parameter clamps.

## Arnold-Action Diagnostic

The sampled fixed-axis action changed as follows:

| `q` | Standard action | Deformed action | Deformed/standard |
|---:|---:|---:|---:|
| 4 | 47.655460 | 33.479053 | 0.7025 |
| 7 | 72.348526 | 40.467838 | 0.5593 |
| 10 | 91.995804 | 45.648643 | 0.4962 |
| 13 | 115.657288 | 50.768440 | 0.4390 |

The winding remains quantized while the weighted action falls. This
numerically demonstrates T63's stated limitation: `rho dtheta` is a useful
geometric observable but is not invariant under arbitrary ambient isotopy.

## Descriptive Scaling

Across only these four `q` values, a log-log fit gives:

```text
aspect-scanned standard controls: exponent 1.6507
deformed candidates:             exponent 1.3521
```

This is not an asymptotic estimate. The optimizer family, finite restarts,
and four data points can all bias the apparent exponent.

## Result

The GPU search found no bounded-distortion sequence and therefore no
counterexample to C50. It did find reproducible nonstandard embeddings with
substantially lower sampled distortion than the aspect-scanned standard
controls. The improvement grows over this small `q` range.

The correct status is:

```text
C50:
  open;
  no counterexample found;
  nonstandard finite-family upper candidates improved;
  fixed-axis action shown empirically deformable
```

## Next Mathematical Step

The learned candidates should be used to identify a low-dimensional
analytic shear family. A symbolic upper construction derived from that
family would be more valuable than a larger blind GPU sweep. Certifying the
continuous distortion of one such family would require bounding all
point-pair ratios, not only sampled vertices.

The subsequent bounded continuation is recorded in
`C50_GPU_ADAPTIVE_RESOLUTION_STUDY.md`. It extends the search through `q=49`
and supersedes any extrapolation of this four-point descriptive slope.

## Reproduction

```bash
py -3.12 gpu_c50_arnold_action_search.py --smoke --overwrite
py -3.12 gpu_c50_arnold_action_search.py --pilot --overwrite
py -3.12 -m unittest tests.test_c50_gpu_isotopy -v
```

Raw artifacts are in:

```text
results/c50_gpu_isotopy_smoke/
results/c50_gpu_isotopy_pilot/
```
