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
- Total optimization time: `0.444` seconds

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

| q | best standard delta 256 -> 1024 (R/r) | best deformed delta 256 -> 1024 (R/r) | improvement at 1024 | axis action: standard -> best | axis winding | min chord |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 12.932589 -> 12.938758 (1.8962) | 12.603581 -> 12.612411 (1.8798) | 1.0259x | 47.655457 -> 40.658867 | 4.000000 | 0.524887 |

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

A scaling fit is omitted because this mode contains one
`q` value.

## Configuration

```json
{
  "mode": "smoke",
  "q_values": [
    4
  ],
  "restarts": 6,
  "samples": 256,
  "iterations": 25,
  "layers": 2,
  "learning_rate": 0.035,
  "output_dir": "C:\\Users\\anaxe\\Documents\\Codex\\2026-05-16\\revise-the-brownian-braid-prototype-to\\ginibre-braid-dynamics-conjectures\\results\\c50_gpu_isotopy_smoke"
}
```

## Decision Rule

- Use promising candidates to design symbolic or certified
  geometric constructions.
- Do not change C50's status from this search.
- Do not describe sampled minima as minimal distortion.
