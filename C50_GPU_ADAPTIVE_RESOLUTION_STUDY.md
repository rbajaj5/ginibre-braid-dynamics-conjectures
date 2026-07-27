# C50 GPU Adaptive-Resolution Study

## Question

C50 asks whether the infimal distortion of `T(3,q)` tends to infinity as
`q` tends to infinity through integers coprime to three. The earlier CUDA
pilot found nonstandard ambient-isotopic embeddings with lower sampled
distortion than aspect-ratio-optimized standard tori for
`q=4,7,10,13`.

This follow-up asks:

```text
Does that finite-family improvement persist at larger q after increasingly
dense reevaluation closes obvious sampling loopholes?
```

This is an upper-construction search. It is not a lower-bound method and
does not prove or disprove C50.

## GPU Execution

All optimization used PyTorch CUDA autograd on an NVIDIA GeForce RTX 5070 Ti
Laptop GPU. The script fails when CUDA is unavailable and does not fall back
to CPU.

The bounded study used three new tiers:

| Tier | `q` | Restarts | Optimization points | Winner check | Iterations |
|---|---|---:|---:|---:|---:|
| extended | 16, 19, 25, 31, 37, 43, 49 | 128 | 1024 | 4096 | 300 |
| high-resolution | 31, 37, 43, 49 | 64 | 2048 | 8192 | 350 |
| ultra-resolution | 37, 43, 49 | 16 | 4096 | 16384 | 400 |

The new runs optimized 1,200 candidates. Together with the 96-candidate
pilot, the resolution study draws from 1,296 candidates. Observed GPU
utilization was generally 73% to 97%. The high-resolution tiers used up to
about 7.8 GB of PyTorch-allocated CUDA memory and about 9.8 GB at the driver
level.

The extended mode checkpoints after every completed `q` and supports
`--resume`.

## Topology Control

Every candidate begins as a standard `T(3,q)` embedding. Positive diagonal
scaling and compositions of triangular smooth shears then deform the
embedding. Each shear has an explicit inverse, and scaling its coefficient
continuously from zero to the learned value supplies an ambient isotopy.
The knot type is therefore controlled analytically rather than inferred
from a sampled diagram.

The fixed-axis winding diagnostic need not remain `q`: the ambient isotopy
may carry the curve across the original axis while preserving the knot
type. Several high-`q` winners approach that axis closely. This reinforces
the earlier conclusion that the fixed-axis action is not an isotopy
invariant.

## Adaptively Selected Results

For each `q`, the table uses the highest declared resolution selected before
the consolidated analysis.

| `q` | Optimization -> validation points | Standard sampled distortion | Candidate sampled distortion | Improvement | Winner resolution increase |
|---:|---:|---:|---:|---:|---:|
| 4 | 512 -> 2048 | 12.9391 | 11.8343 | 1.0934x | 0.13% |
| 7 | 512 -> 2048 | 31.8342 | 23.6814 | 1.3443x | 0.15% |
| 10 | 512 -> 2048 | 57.8530 | 39.4966 | 1.4648x | 0.43% |
| 13 | 512 -> 2048 | 90.7731 | 58.4657 | 1.5526x | 0.83% |
| 16 | 1024 -> 4096 | 130.2836 | 78.0210 | 1.6699x | 0.40% |
| 19 | 1024 -> 4096 | 176.4923 | 102.2968 | 1.7253x | 0.25% |
| 25 | 1024 -> 4096 | 288.5798 | 163.9276 | 1.7604x | 0.82% |
| 31 | 2048 -> 8192 | 426.5032 | 256.8153 | 1.6607x | 1.52% |
| 37 | 4096 -> 16384 | 590.1656 | 368.5300 | 1.6014x | 0.10% |
| 43 | 4096 -> 16384 | 779.2337 | 530.2358 | 1.4696x | 1.26% |
| 49 | 4096 -> 16384 | 993.6414 | 798.4716 | 1.2444x | 5.03% |

The improvement is real within the sampled finite family but is not
monotone. It peaks at `q=25` and then narrows. Every selected candidate
still has increasing sampled distortion, so the search found no
bounded-distortion sequence.

## Resolution Audit

The first 1024-point extended run looked stable through `q=25`, but its
winning candidates at `q=31,37,43,49` rose by roughly 14% to 34% under
4096-point reevaluation. Those coarse high-`q` values and their fitted slope
are superseded.

Increasing optimization density recovered stable candidates at `q=31`,
`q=37`, and `q=43`. The `q=49` winner still rises by 5.03% under the
four-times-denser check and remains resolution-sensitive. None of these
checks is an interval certificate for all pairs of points.

## Descriptive Scaling

Using the eleven adaptively selected rows:

```text
standard controls log-log slope: 1.7431
deformed candidates log-log slope: 1.6595
```

Restricting to `q>=16` reverses the comparison:

```text
standard controls log-log slope: 1.8154
deformed candidates log-log slope: 2.0381
```

These are descriptive finite fits, not asymptotic exponents. The changing
resolution, restart count, finite shear family, and winner selection all
preclude an asymptotic claim.

## Result

The GPU study strengthens one conclusion and weakens another:

1. Standard torus-of-revolution embeddings are not optimal inside this
   explicit ambient-isotopy family at any tested `q`.
2. The small-`q` suggestion that the improvement ratio might continue
   growing does not survive the larger-`q` study.
3. This shear family supplies useful finite upper candidates but no evidence
   for bounded distortion.
4. Coarse-grid optimization becomes unreliable as `q` grows unless
   optimization resolution also grows.

The status of C50 remains:

```text
open;
no proof or counterexample;
no bounded-distortion sequence found;
finite-family sampled upper candidates improved;
q=49 remains resolution-sensitive
```

## Next Mathematical Step

Further blind scaling of the same shear network has diminishing value. The
highest-value continuation is to extract a low-dimensional analytic
deformation from the stable `q=16` through `q=43` winners and bound its
continuous point-pair distortion. A second useful GPU branch would optimize
against phase-jittered or multiresolution samples so the objective itself,
not only the final audit, penalizes between-grid spikes.

## Reproduction

```bash
py -3.12 gpu_c50_arnold_action_search.py --extended-q --overwrite

py -3.12 gpu_c50_arnold_action_search.py \
  --extended-q --q 31 --q 37 --q 43 --q 49 \
  --restarts 64 --samples 2048 --iterations 350 --layers 6 \
  --output-dir results/c50_gpu_isotopy_high_q_refinement --overwrite

py -3.12 gpu_c50_arnold_action_search.py \
  --extended-q --q 37 --q 43 --q 49 \
  --restarts 16 --samples 4096 --iterations 400 --layers 6 \
  --output-dir results/c50_gpu_isotopy_ultra_q_refinement --overwrite

py -3.12 scripts/assemble_c50_gpu_resolution_study.py
```

The consolidated machine-readable outputs are:

```text
results/c50_gpu_resolution_study/c50_gpu_resolution_study.csv
results/c50_gpu_resolution_study/c50_gpu_resolution_scaling.json
```
