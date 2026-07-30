# C50 GPU Ambient-Isotopy Search

## Scope

This is a GPU search for low sampled distortion in explicit
ambient-isotopy families of `T(3,q)`. It is not a proof or
disproof of C50. Vertex-pair sampled distortion can underestimate
the continuous-curve supremum.

## GPU Audit

- CUDA used: `True`
- GPU: `NVIDIA GeForce RTX 5070 Ti Laptop GPU`
- Torch: `2.12.0.dev20260408+cu128`
- CUDA runtime: `12.8`
- Dtype: `torch.float32`
- Total optimization time: `353.280` seconds

## Topology Control

Every candidate is obtained from the standard torus knot by
positive diagonal scaling followed by triangular smooth shears.
Each shear changes one coordinate by a function of the other two
and has an explicit reverse shear. Scaling coefficients from zero
to their learned values gives an ambient isotopy. Thus topology is
controlled analytically, not inferred from sampled clearance.
The script asserts that standard and transformed curve tensors
remain CUDA tensors.

## Results

| q | best standard delta 4096 -> 16384 (R/r) | best deformed delta 4096 -> 16384 (R/r) | improvement at 16384 | axis action: standard -> best | axis winding | min chord |
|---:|---:|---:|---:|---:|---:|---:|
| 37 | 590.088745 -> 590.165588 (1.1931) | 368.174011 -> 368.530029 (1.1078) | 1.6014x | 277.362305 -> 88.908188 | 22.999998 | 0.057156 |
| 43 | 779.095154 -> 779.233704 (1.1730) | 523.614990 -> 530.235779 (1.0923) | 1.4696x | 316.922882 -> 126.777344 | 43.000000 | 0.057781 |
| 49 | 993.165100 -> 993.641357 (1.1551) | 760.244385 -> 798.471558 (1.0848) | 1.2444x | 355.612732 -> 154.133179 | 40.999996 | 0.059539 |

## Interpretation

A lower sampled value is evidence that the standard embedding
is not optimal inside this finite diffeomorphism family. It is
not a certified upper bound until all point pairs are bounded.
Failure to find a lower value is not a lower-bound theorem.
The baseline is the best of a 64-point logarithmic scan over
`(R-r)/r` from `0.01` through `10`, rather than a fixed 2:1
torus alone.

The fixed-axis action is recorded to test T63's limitation.
It may change because the angular one-form is not closed and
the learned ambient diffeomorphism need not preserve the
original axis. This is diagnostic evidence about the method,
not about the knot invariant.

Across these 3 pilot values only, the
descriptive log-log slope is `1.8545` for the aspect-scanned standard
controls and `2.7442` for the deformed
candidates. This finite optimizer does not establish an
asymptotic exponent.

## Configuration

```json
{
  "mode": "extended_q",
  "q_values": [
    37,
    43,
    49
  ],
  "restarts": 16,
  "samples": 4096,
  "iterations": 400,
  "layers": 6,
  "learning_rate": 0.02,
  "output_dir": "results\\c50_gpu_isotopy_ultra_q_refinement"
}
```

## Decision Rule

- Use promising candidates to design symbolic or certified
  geometric constructions.
- Do not change C50's status from this search.
- Do not describe sampled minima as minimal distortion.
