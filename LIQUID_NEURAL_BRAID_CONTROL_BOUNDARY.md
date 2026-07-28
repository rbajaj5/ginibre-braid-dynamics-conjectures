# Liquid Neural Networks as Braid-Control Proposers

## Status

**Design boundary, not an experimental result.**

Liquid time-constant (LTC) and closed-form continuous-time (CfC) networks are
plausible adaptive proposal policies for continuous braid control. They do not
provide a topological certificate, collision guarantee, endpoint guarantee, or
runtime-assurance proof.

The linked third-party repository was inspected at commit
`2205c15fafdf9471c12be43e538c0335da9af7be`. It is not vendored here.

## Upstream implementation audit

The installable package in `src/liquid_neural_networks/core.py` is a compact
NumPy/SciPy forward model:

- its public `LiquidNetwork` has a sequential forward pass but no fitting API;
- the core backend is CPU NumPy, with no CUDA path;
- the implemented state update is a simplified gated leaky system;
- the included "CfC" update freezes the current nonlinear drive over one step
  and applies an exponential relaxation;
- the test suite checks shapes, finiteness, deterministic initialization, and
  agreement with the repository's own formulas, not control performance or
  equivalence to the full published LTC/CfC architectures.

The separate `src/python/lnn_research.py` contains JAX/Equinox training
scaffolding and imports PyTorch and TensorFlow. It is not the installed package
API and should be treated as unverified:

- its advertised multi-backend support is mostly imports rather than three
  parallel implementations;
- `train_step()` calls `optax.apply_updates` although `optax` is imported only
  inside `setup_optimizer()`;
- the sample batching code constructs lists of `(signal, target)` tuples as
  both inputs and targets rather than numeric input/target arrays;
- the `activation == "cfc"` branch selects `CfCNeuron` and then tries to look
  up `"cfc"` as an activation function;
- no topology-aware objective, collision constraint, or assurance monitor is
  present.

The minimal installed-core smoke test did pass: a seeded `8`-state network
produced a finite output array of shape `(16, 2)`. `pytest` was unavailable in
the review environment, so the upstream test suite was not executed.

## Mathematically appropriate role

Let `z(t)` denote the observed continuous state and let a learned policy propose
driver parameters

```text
u_LNN(t) = policy(z(t), gap(t), winding_clock(t), clearance(t)).
```

The proposal may adjust:

- angular speed or dwell duration;
- local well position and strength;
- pair-hold or pair-switch timing;
- time discretization or event-triggered sampling;
- a low-dimensional perturbation block.

It must not directly certify the resulting braid. A separate assurance layer
retains authority:

```text
learned proposal
    -> finite-state and finite-value check
    -> collision/clearance barrier
    -> outside-spectrum intrusion check
    -> endpoint/bridge-closure check
    -> deterministic braid extraction
    -> exact finite-quotient or topology probe
    -> accept, modify, or defer
```

This is the same separation used elsewhere in the repository: performance
logic proposes, while a simpler monitor enforces the declared boundary.

## Candidate research question

The defensible question is not whether an LNN "learns topology." It is:

> Can an LTC/CfC proposal policy increase the rate at which a controlled
> configuration path reaches a prescribed finite braid shadow, at fixed
> clearance, endpoint error, control energy, and deferral rate?

A first target should be a finite quotient or signed winding vector, not a
named knot. The report must include the full selection funnel:

`attempted -> finite -> barrier-safe -> endpoint-closed -> braid-extractable ->
target-shadow hit`.

This prevents target-hit claims from conditioning silently on only the paths
that survived the assurance checks.

## Go/no-go gate

Do not adopt the third-party package as a dependency. If this branch is tested,
implement the smallest auditable PyTorch controller locally and require:

1. a CPU deterministic fixture;
2. a CUDA device assertion for any GPU run;
3. an exact no-collision test on analytic paths;
4. an identity and inverse-braid fixture;
5. held-out initial conditions and driver parameters;
6. comparison with a parameter-matched linear/OU controller;
7. funnel counts including every rejection and deferral;
8. no claim that neural-state continuity implies topological correctness.

## Sources

- R. Hasani, M. Lechner, A. Amini, D. Rus, and R. Grosu, "Liquid
  Time-constant Networks," *AAAI* 35(9), 7657-7666 (2021).
  https://doi.org/10.1609/AAAI.V35I9.16936
- R. Hasani et al., "Closed-form continuous-time neural networks," *Nature
  Machine Intelligence* 4, 992-1003 (2022).
  https://doi.org/10.1038/s42256-022-00556-7
- Inspected implementation:
  https://github.com/aygp-dr/liquid-neural-networks

