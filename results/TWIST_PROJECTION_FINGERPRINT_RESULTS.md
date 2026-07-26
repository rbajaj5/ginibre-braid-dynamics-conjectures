# Twist-Projection Stochastic Fingerprint Results

## Scope

This bounded experiment cuts positive rational-tangle projections into
integer two-braid twist blocks. Exact continued-fraction equality is the
ground-truth certificate. Probability scores are descriptive priors,
not knot-equivalence proofs.

Cotler's normalized Bessel coefficients are used only as a declared
symmetric Skellam angular-mode/phase-slip proxy. Yor's Brownian-lace
law supplies the point-puncture winding model and its inverse-square
tail. The laws are not interchanged.

## Exact Refinement Fixtures

| fixture | original | refined | fraction | exact equality | Skellam raw defect | Yor raw defect | canonical defects |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| trefoil_tangle_terminal_refinement | `[3]` | `[2, 1]` | `3/1` | True | -2.16874 | -2.59087 | 0.0 |
| figure_eight_tangle_terminal_refinement | `[2, 2]` | `[2, 1, 1]` | `5/2` | True | -2.23273 | -1.93633 | 0.0 |
| seven_over_three_terminal_refinement | `[2, 3]` | `[2, 2, 1]` | `7/3` | True | -2.16874 | -2.59087 | 0.0 |
| nested_terminal_refinement | `[3, 2, 2]` | `[3, 2, 1, 1]` | `17/5` | True | -2.23273 | -1.93633 | 0.0 |

Every pair in this table is exactly the same rational tangle before
closure, yet both raw independent-block probability products change.
Canonical continued-fraction reduction removes this artificial
difference.

## Tail Comparison

| law | threshold | analytic/quad tail | empirical tail |
| --- | ---: | ---: | ---: |
| skellam_proxy_rate_0.5 | 3 | 0.018542008 | 0.01882 |
| skellam_proxy_rate_0.5 | 5 | 0.00021753186 | 0.00024 |
| skellam_proxy_rate_0.5 | 10 | 2.1213764e-10 | 0 |
| skellam_proxy_rate_0.5 | 20 | 0 | 0 |
| skellam_proxy_rate_2 | 3 | 0.2002434 | 0.1969 |
| skellam_proxy_rate_2 | 5 | 0.026114732 | 0.02498 |
| skellam_proxy_rate_2 | 10 | 1.7902376e-05 | 2e-05 |
| skellam_proxy_rate_2 | 20 | 2.120526e-14 | 0 |
| skellam_proxy_rate_8 | 3 | 0.52800579 | 0.53032 |
| skellam_proxy_rate_8 | 5 | 0.25718524 | 0.25978 |
| skellam_proxy_rate_8 | 10 | 0.018032195 | 0.01844 |
| skellam_proxy_rate_8 | 20 | 2.8108547e-06 | 0 |
| yor_lace_r_0_5 | 3 | 0.022612474 | 0.02198 |
| yor_lace_r_0_5 | 5 | 0.012605061 | 0.01222 |
| yor_lace_r_0_5 | 10 | 0.005977881 | 0.00596 |
| yor_lace_r_0_5 | 20 | 0.0029130628 | 0.00266 |

Increasing the Skellam rate broadens its finite-scale distribution,
but no finite rate changes its exponential tail class. Yor's law
retains inverse-square point masses and produces far-winding samples
that are effectively absent from the tested Skellam proxies.

## Exact Product-Weight Obstruction

For a raw independent score

```text
S([a_1,...,a_m]) = product_j w(a_j),
```

invariance under the exact terminal identity
`[...,a]=[...,a-1,1]` requires

```text
w(a)=w(a-1)w(1),  a>=2.
```

Induction forces `w(a)=w(1)^a` on positive integers. The tested
Skellam and Yor masses do not have this form. Therefore a naive
independent product of either family is not invariant even under
this elementary projection refinement.

## Interpretation

The experiment supports a disciplined workflow:

1. Reduce a diagram to canonical maximal twist blocks when the knot
   class provides such a reduction.
2. Use stochastic laws to rank block complexity or propose candidate
   correspondences.
3. Preserve attachment order and graph data; block marginals alone
   lose topology.
4. Certify equality with exact continued fractions, flypes,
   Reidemeister/Markov moves, or a complete recognition backend.

No new same-knot pair is certified by simulation. The useful result
is negative but exact: uncorrected local winding likelihoods are
diagram scores, not knot invariants.

## Next Conjectures

- **C47:** A flype-quotiented maximal-twist graph equipped with
  move-covariant winding kernels yields a useful projection
  fingerprint beyond classical scalar invariants.
- **C48:** Nontrivial transfer-matrix weights derived from a winding
  semigroup can satisfy the Reidemeister/Yang-Baxter normalization
  conditions, turning a stochastic construction into an actual
  link invariant.

Both remain open. Simulations can search parameter families, but
symbolic move identities are required for proof.
