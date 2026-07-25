# Overlap Angular Clock Results

These are deterministic formula checks, not simulations and not
evidence for a Ginibre asymptotic law.

## Relative-Overlap Fixtures

| Fixture | Relative intensity |
| --- | ---: |
| `orthogonal_relative_noise` | 2 |
| `perfect_common_noise_semidefinite_boundary` | 0 |
| `complex_positive_definite_overlap` | 5 |

## Gap-Overlap Cap Fixture

- Angular clock cap: `2.4`
- One-turn bound: `0.000535921`
- Two-turn bound: `1.03113e-14`

The bounds are the exact formulas in T52-T53 evaluated at one
declared parameter fixture. They do not estimate the probability
that stationary Ginibre paths satisfy the required caps.
