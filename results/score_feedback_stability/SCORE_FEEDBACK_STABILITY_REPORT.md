# Score Feedback Stability Boundary

## Why this belongs here

This is not a social-credit implementation and does not assign worth to
people. It audits a narrower mechanism already present in research queues:
historical scores influence future exposure, and future exposure generates
the evidence used to update those scores.

## Exact local result

For `n` equal-merit agents, let allocation be

```text
p_i(s) = exp(beta*s_i) / sum_j exp(beta*s_j)
```

and update centered scores in expectation by

```text
F(s) = (1-delta)s + r(p(s) - 1/n).
```

On every zero-sum perturbation at the symmetric state, the Jacobian
multiplier is

```text
1 - delta + r*beta/n.
```

For `0 <= delta <= 1`, local asymptotic stability therefore requires

```text
delta > r*beta/n.
```

Without sufficient forgetting, a small accidental lead is amplified despite
equal underlying merit. The finite parameter grid contains **36**
unstable settings out of **60**.

For two agents with score difference `d`, the exact expected map is

```text
d_next = (1-delta)d + r*tanh(beta*d/2).
```

## Graph-spectral extension

If scores also diffuse over an interaction graph with Laplacian `L` and
strength `gamma`, the Jacobian multiplier on a nonconstant eigenmode with
eigenvalue `lambda_k` is

```text
1 - delta - gamma*lambda_k + r*beta/n.
```

Every nonconstant mode must have absolute multiplier below one. This turns
the feedback audit into a spectral condition, but graph coloring itself has
no fairness implication. A proper coloring can schedule noninterfering
audits; it cannot validate the score.

## Exposure correction

An inverse-propensity update

```text
r * 1{I=i} / (n*p_i)
```

has zero expected centered drift for equal-merit agents. Its coordinate
variance is

```text
r^2 * (1/p_i - 1) / n^2,
```

so eliminating exposure bias creates a variance penalty for rarely selected
agents. Logged propensities, probability floors, decay, and independent
evaluation are therefore complementary controls.

## Research-queue consequence

Agent or conjecture rankings should route work, not become durable judgments.
When prior rank controls GPU time, an uncorrected allocator can manufacture
the evidence hierarchy it later cites. The safe design is to keep scores
task-specific, decay them, reserve exploration mass, log selection
probabilities, and evaluate discoveries independently of the allocator.

## Literature boundary

The local Jacobian calculation is elementary. No novelty claim is made for
the general feedback-loop phenomenon. The report is aligned with published
work on runaway allocation feedback, exposure correction, data feedback, and
consequential ranking:

- Ensign et al. (2018): https://proceedings.mlr.press/v81/ensign18a.html
- Gupta et al. (2021): https://proceedings.mlr.press/v139/gupta21c.html
- Taori and Hashimoto (2023):
  https://proceedings.mlr.press/v202/taori23a.html
- Tabibian et al. (2020):
  https://proceedings.mlr.press/v124/tabibian20a.html
