# Brownian Winding Bridge Results

Generated: `2026-07-25T02:19:31.429894+00:00`

These are deterministic evaluations of exact formulas. No stochastic
simulation, Ginibre run, braid generation, or knot validation was run.

## Planar Puncture: Cotler/Edwards Law

For coincident endpoint angles,

```text
P(N=k) = exp(-a) I_|k|(a),  a=r0*r1/T,
```

which is symmetric Skellam with each Poisson parameter `a/2`.

| r0 | r1 | T | bounded mass | MGF absolute error |
| ---: | ---: | ---: | ---: | ---: |
| 1.00 | 1.00 | 1.00 | 1.000000000000000 | 0.000e+00 |
| 2.00 | 1.50 | 3.00 | 1.000000000000000 | 0.000e+00 |

## Circle Cover: Discrete-Gaussian Bridge Law

For `dTheta=v dt+sqrt(2D)dW`, conditioned to return modulo
`2*pi`, sector `m` has weight

```text
exp(-(2*pi*m-v*T)^2/(4*D*T)).
```

This is not the planar puncture law.

| D | T | bounded mass | P(0) | P(1) | P(-1) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1.00 | 1.00 | 1.000000000000000 | 0.99989656 | 0.00005172 | 0.00005172 |
| 1.00 | 5.00 | 1.000000000000000 | 0.78212561 | 0.10864596 | 0.10864596 |
| 0.50 | 8.00 | 1.000000000000000 | 0.85491028 | 0.07250064 | 0.07250064 |

## Constant-Rate Slip No-Go

Matching one Cotler marginal by symmetric independent Poisson slips
requires the following horizon-dependent rates for fixed radii
`r0=2`, `r1=3`:

| T | required rate |
| ---: | ---: |
| 0.50 | 12.00000000 |
| 1.00 | 3.00000000 |
| 2.00 | 0.75000000 |
| 4.00 | 0.18750000 |

The required rate is proportional to `T^-2`. Therefore the exact
Skellam form of a single planar bridge marginal does not identify
a time-homogeneous Poisson phase-slip mechanism.

## Twisted Periodic Generator

For `L=D*d2+b*d`, winding tilt `s`, circumference `ell`, and
`q=s/ell`, conjugation gives

```text
L_s = D*d2 + (b+2Dq)*d + (Dq^2+bq).
```

The checked pointwise fixture has:

- diffusion coefficient: `0.75000000`
- first-derivative coefficient: `-0.10450703`
- zeroth-order coefficient: `-0.00969276`
- gauge rate: `0.06366198`

For a periodic nonlinear drift, the bridge winding MGF is the
diagonal twisted heat kernel divided by the untwisted diagonal
kernel. Computing that kernel is the correct nonlinear problem.

## Scope

- Cotler's Skellam law concerns planar winding around a puncture.
- Circle confinement changes the exact bridge law to a
  discrete Gaussian.
- Deep periodic wells may have an asymptotic Poisson-slip/Skellam
  regime, but that remains C37 rather than an exact consequence
  of the Cotler formula.
- These scalar laws determine only an abelian winding shadow.
  They do not determine a nonabelian B3 law.
