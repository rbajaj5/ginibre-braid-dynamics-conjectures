# Fourier Winding Certificate GPU Report

Generated: `2026-07-30T23:13:11.803179+00:00`

## Question

The 2015 *Technical insights* blog post proposed using Fourier
approximations to compute pairwise eigenvalue winding. This experiment
tests the finite-Fourier version of that idea. The blog is an idea
source, not evidence for the result.

Source: <https://rabajaj.wordpress.com/2015/05/26/technical-insights/comment-page-1/>

## Exact Gate

For a nonvanishing closed loop `z` and truncation `p`,

```text
||z-p||_infinity < inf_t |z(t)|  =>  wind(z) = wind(p).
```

The left side is bounded by the l1 norm of discarded Fourier
coefficients. The continuous minimum radius is bounded below by a
sampled minimum minus a derivative correction. The relevant geometric
quantity is the **minimum** distance to the origin, not the maximum.

## GPU Audit

- device: `cuda:0`
- GPU: `NVIDIA GeForce RTX 5070 Ti Laptop GPU`
- CUDA available: `True`
- torch CUDA: `12.8`
- coefficient tensors on CUDA: `True`
- elapsed seconds: `1.060`
- phase map: `fourier_winding_phase_map.png`

## Aggregate Findings

- evaluated comparisons: **36864**
- certified comparisons: **30977**
- certified winding mismatches: **0**
- uncertified mismatches: **2432**
- maximum-radius false-confidence mismatches: **2426**

| target | roughness | cutoff | cert rate | match rate | cert mismatches | max-radius false confidence |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.02 | 2 | 0.979 | 0.998 | 0 | 2 |
| 1 | 0.02 | 4 | 0.984 | 0.999 | 0 | 1 |
| 1 | 0.02 | 8 | 0.990 | 0.999 | 0 | 1 |
| 1 | 0.02 | 12 | 0.991 | 1.000 | 0 | 0 |
| 1 | 0.08 | 2 | 0.921 | 0.997 | 0 | 3 |
| 1 | 0.08 | 4 | 0.957 | 0.997 | 0 | 3 |
| 1 | 0.08 | 8 | 0.973 | 1.000 | 0 | 0 |
| 1 | 0.08 | 12 | 0.980 | 1.000 | 0 | 0 |
| 1 | 0.20 | 2 | 0.806 | 0.985 | 0 | 15 |
| 1 | 0.20 | 4 | 0.867 | 0.995 | 0 | 5 |
| 1 | 0.20 | 8 | 0.930 | 0.997 | 0 | 3 |
| 1 | 0.20 | 12 | 0.959 | 0.999 | 0 | 1 |
| 2 | 0.02 | 2 | 0.957 | 0.997 | 0 | 3 |
| 2 | 0.02 | 4 | 0.965 | 0.999 | 0 | 1 |
| 2 | 0.02 | 8 | 0.976 | 1.000 | 0 | 0 |
| 2 | 0.02 | 12 | 0.977 | 1.000 | 0 | 0 |
| 2 | 0.08 | 2 | 0.893 | 0.992 | 0 | 8 |
| 2 | 0.08 | 4 | 0.926 | 0.995 | 0 | 5 |
| 2 | 0.08 | 8 | 0.946 | 1.000 | 0 | 0 |
| 2 | 0.08 | 12 | 0.961 | 0.999 | 0 | 1 |
| 2 | 0.20 | 2 | 0.685 | 0.973 | 0 | 28 |
| 2 | 0.20 | 4 | 0.772 | 0.985 | 0 | 15 |
| 2 | 0.20 | 8 | 0.858 | 0.990 | 0 | 10 |
| 2 | 0.20 | 12 | 0.902 | 0.992 | 0 | 8 |
| 3 | 0.02 | 2 | 0.000 | 0.289 | 0 | 728 |
| 3 | 0.02 | 4 | 0.969 | 0.999 | 0 | 1 |
| 3 | 0.02 | 8 | 0.973 | 1.000 | 0 | 0 |
| 3 | 0.02 | 12 | 0.973 | 1.000 | 0 | 0 |
| 3 | 0.08 | 2 | 0.000 | 0.266 | 0 | 750 |
| 3 | 0.08 | 4 | 0.896 | 0.989 | 0 | 11 |
| 3 | 0.08 | 8 | 0.930 | 0.997 | 0 | 3 |
| 3 | 0.08 | 12 | 0.947 | 0.997 | 0 | 3 |
| 3 | 0.20 | 2 | 0.000 | 0.247 | 0 | 767 |
| 3 | 0.20 | 4 | 0.737 | 0.972 | 0 | 29 |
| 3 | 0.20 | 8 | 0.811 | 0.990 | 0 | 10 |
| 3 | 0.20 | 12 | 0.861 | 0.989 | 0 | 11 |

## Interpretation

The certified region is a one-sided guarantee: failure to certify
does not imply that winding changes. Mismatches outside the gate
show why a clearance condition is necessary. False-confidence
cases for the maximum-radius shortcut directly diagnose the
geometric error in the informal 2015 argument.

This is a finite Fourier-loop stress test. It is not a simulation of
Ginibre eigenvalue dynamics, not evidence for a temperature phase
transition, and not a new knot invariant. Its useful output is a
certified preprocessing rule that future Brownian/Ginibre path
simulations can apply before trusting spectrally smoothed winding.
