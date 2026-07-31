# Braid Zero-Shot Coordination GPU Report

Generated: `2026-07-31T00:25:25.587433+00:00`

## Motivation

The experiment applies the diagnostic distinction in Gessler et al.,
*OvercookedV2* (ICLR 2025): missing state coverage is not the same failure as
incompatible conventions requiring test-time adaptation.

Source: <https://arxiv.org/abs/2503.17821>

Kong, Ram, and Yu show that strong aggregate play need not preserve exact
oracle-optimal trajectories. We therefore count exact signed-generator
agreement and report a worst-case mistake bound, rather than using a looser
task reward.

Exactness source: <https://arxiv.org/abs/2607.08984>

## Exact Results

- action alphabet: `sigma_1, sigma_1^-1, sigma_2, sigma_2^-1`
- exact convention pairs enumerated: **576**
- exact mean fixed cross-play success: **0.250000**
- fully state-augmented grounded success: **1.000000**
- state-augmented private-convention success: **0.250000**
- sharp online elimination failure bound per partner:
  **6**

Complete state coverage therefore repairs the grounded lookup fixture but does
not repair incompatible private semantics.

## CUDA Experiment

- pairs: **131072**
- episodes: **64**
- observed mean fixed cross-play success: **0.249202**
- adaptive final-episode oracle consistency: **1.000000**
- adaptive cumulative oracle consistency: **0.906250**
- maximum adaptive failures for any pair: **6**

Device: `cuda:0`

GPU: `NVIDIA GeForce RTX 5070 Ti Laptop GPU`

CUDA available: `True`

Torch CUDA: `12.8`

Main tensors on CUDA: `True`

Elapsed seconds: `0.387`

## Interpretation

This finite experiment reproduces the paper's conceptual boundary in a local
braid-action alphabet. A benchmark that only varies state coverage can mistake
generalization failure for coordination failure. Conversely, exposing every
signal does not solve a private-convention mismatch. Grounding or online
adaptation is required.

This is not an OvercookedV2 replication, a trained MARL result, a braid-group
invariant, or evidence of topological quantum computation.
