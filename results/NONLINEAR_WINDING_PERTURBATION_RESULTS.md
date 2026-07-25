# Nonlinear Winding Perturbation Checks

These are deterministic regression fixtures for proved formulas, not
simulations and not evidence for a new stochastic limit theorem.

## Bounded Gibbs Reweighting

- `epsilon=0.2`
- `osc(A)=3.0`
- winding-sector likelihood ratio interval: `[0.548811636094, 1.82211880039]`
- path KL upper bound: `0.045`
- winding TV upper bound: `0.15`
- first-order log-PMF remainder bound: `0.09`

## Yor Cauchy-Cell Tail

| k | cell probability | k^2 times probability | limit |
| ---: | ---: | ---: | ---: |
| 10 | 0.000862753260451 | 0.0862753260451 | 0.086123006096 |
| 50 | 3.4451638661e-05 | 0.0861290966525 | 0.086123006096 |
| 100 | 8.61245287176e-06 | 0.0861245287176 | 0.086123006096 |
| 500 | 3.44492268061e-07 | 0.0861230670153 | 0.086123006096 |
| 1000 | 8.6123021286e-08 | 0.086123021286 | 0.086123006096 |

The inverse-square cell tail is incompatible with a Skellam
winding law. It is the local analytic mechanism behind the
infinite variance of point-puncture Brownian-loop winding.

## Quartic OU Bridge Score

- fixture log weight: `1.04`
- formula: `epsilon*kappa*(2*I2-mass*I4)-epsilon^2*kappa^2*I6/2`
