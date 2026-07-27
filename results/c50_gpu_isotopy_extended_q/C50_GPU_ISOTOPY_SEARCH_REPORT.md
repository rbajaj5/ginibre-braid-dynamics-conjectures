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
- Total optimization time: `405.127` seconds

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

| q | best standard delta 1024 -> 4096 (R/r) | best deformed delta 1024 -> 4096 (R/r) | improvement at 4096 | axis action: standard -> best | axis winding | min chord |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 130.233215 -> 130.283554 (1.3340) | 77.711205 -> 78.021042 (1.2982) | 1.6699x | 134.113190 -> 54.150238 | 16.000000 | 0.139195 |
| 19 | 176.289429 -> 176.492310 (1.2994) | 102.038040 -> 102.296814 (1.2391) | 1.7253x | 155.118011 -> 58.609367 | 19.000000 | 0.145972 |
| 25 | 287.619446 -> 288.579773 (1.2404) | 162.589355 -> 163.927551 (1.1754) | 1.7604x | 194.843140 -> 69.032326 | 25.000000 | 0.155609 |
| 31 | 424.867096 -> 427.512024 (1.1931) | 247.590103 -> 283.524139 (1.1391) | 1.5079x | 232.384644 -> 64.208107 | 17.000000 | 0.130828 |
| 37 | 582.755188 -> 590.088867 (1.1931) | 377.517273 -> 433.670685 (1.1192) | 1.3607x | 277.362305 -> 101.602509 | 26.000000 | 0.111300 |
| 43 | 765.129639 -> 779.095276 (1.1730) | 481.651794 -> 633.135071 (1.1150) | 1.2305x | 316.922882 -> 100.646324 | 22.999998 | 0.094510 |
| 49 | 975.662415 -> 996.057922 (1.1389) | 599.716492 -> 801.921875 (1.1074) | 1.2421x | 350.655365 -> 145.973755 | 42.000000 | 0.091552 |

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

Across these 7 pilot values only, the
descriptive log-log slope is `1.8167` for the aspect-scanned standard
controls and `2.1472` for the deformed
candidates. This finite optimizer does not establish an
asymptotic exponent.

## Configuration

```json
{
  "mode": "extended_q",
  "q_values": [
    16,
    19,
    25,
    31,
    37,
    43,
    49
  ],
  "restarts": 128,
  "samples": 1024,
  "iterations": 300,
  "layers": 6,
  "learning_rate": 0.02,
  "output_dir": "C:\\Users\\anaxe\\Documents\\Codex\\2026-05-16\\revise-the-brownian-braid-prototype-to\\ginibre-braid-dynamics-conjectures\\results\\c50_gpu_isotopy_extended_q"
}
```

## Decision Rule

- Use promising candidates to design symbolic or certified
  geometric constructions.
- Do not change C50's status from this search.
- Do not describe sampled minima as minimal distortion.
