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
- Total optimization time: `614.168` seconds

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

| q | best standard delta 2048 -> 8192 (R/r) | best deformed delta 2048 -> 8192 (R/r) | improvement at 8192 | axis action: standard -> best | axis winding | min chord |
|---:|---:|---:|---:|---:|---:|---:|
| 31 | 426.041809 -> 426.503204 (1.2154) | 252.978622 -> 256.815308 (1.1353) | 1.6607x | 236.742554 -> 75.448097 | 22.000000 | 0.098724 |
| 37 | 589.754578 -> 591.159424 (1.1730) | 371.841309 -> 414.506439 (1.1193) | 1.4262x | 272.701111 -> 104.688980 | 28.000000 | 0.096020 |
| 43 | 777.832092 -> 780.689087 (1.1551) | 525.287537 -> 601.743896 (1.0973) | 1.2974x | 312.068329 -> 120.126396 | 31.000000 | 0.090868 |
| 49 | 989.515015 -> 993.344055 (1.1551) | 713.403503 -> 827.033142 (1.0870) | 1.2011x | 355.612732 -> 135.054688 | 29.999998 | 0.079354 |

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

Across these 4 pilot values only, the
descriptive log-log slope is `1.8470` for the aspect-scanned standard
controls and `2.5514` for the deformed
candidates. This finite optimizer does not establish an
asymptotic exponent.

## Configuration

```json
{
  "mode": "extended_q",
  "q_values": [
    31,
    37,
    43,
    49
  ],
  "restarts": 64,
  "samples": 2048,
  "iterations": 350,
  "layers": 6,
  "learning_rate": 0.02,
  "output_dir": "results\\c50_gpu_isotopy_high_q_refinement"
}
```

## Decision Rule

- Use promising candidates to design symbolic or certified
  geometric constructions.
- Do not change C50's status from this search.
- Do not describe sampled minima as minimal distortion.
