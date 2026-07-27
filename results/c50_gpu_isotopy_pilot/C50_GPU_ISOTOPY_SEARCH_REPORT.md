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
- Total optimization time: `13.542` seconds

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

| q | best standard delta 512 -> 2048 (R/r) | best deformed delta 512 -> 2048 (R/r) | improvement at 2048 | axis action: standard -> best | axis winding | min chord |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 12.937528 -> 12.939140 (1.8962) | 11.818754 -> 11.834304 (1.9402) | 1.0934x | 47.655460 -> 33.479053 | 4.000000 | 0.261736 |
| 7 | 31.818695 -> 31.834209 (1.6449) | 23.644827 -> 23.681366 (1.6917) | 1.3443x | 72.348526 -> 40.467838 | 7.000000 | 0.294604 |
| 10 | 57.781818 -> 57.853008 (1.4642) | 39.326370 -> 39.496635 (1.4730) | 1.4648x | 91.995804 -> 45.648643 | 9.999999 | 0.288996 |
| 13 | 90.491844 -> 90.773148 (1.4160) | 57.982204 -> 58.465652 (1.3563) | 1.5526x | 115.657288 -> 50.768440 | 13.000000 | 0.288568 |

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
descriptive log-log slope is `1.6507` for the aspect-scanned standard
controls and `1.3521` for the deformed
candidates. This finite optimizer does not establish an
asymptotic exponent.

## Configuration

```json
{
  "mode": "pilot",
  "q_values": [
    4,
    7,
    10,
    13
  ],
  "restarts": 24,
  "samples": 512,
  "iterations": 120,
  "layers": 4,
  "learning_rate": 0.025,
  "output_dir": "C:\\Users\\anaxe\\Documents\\Codex\\2026-05-16\\revise-the-brownian-braid-prototype-to\\ginibre-braid-dynamics-conjectures\\results\\c50_gpu_isotopy_pilot"
}
```

## Decision Rule

- Use promising candidates to design symbolic or certified
  geometric constructions.
- Do not change C50's status from this search.
- Do not describe sampled minima as minimal distortion.
