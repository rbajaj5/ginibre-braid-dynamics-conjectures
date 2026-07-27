# Positive B3 Coefficient-Positivity Check

## Scope

This is an exact bounded enumeration of positive three-braid words,
using the polynomial reduced Burau representation. It tests
Dunfield--Tiozzo Conjecture 7.10 for every word in the declared
bound whose standard closure has one component.

- Maximum word length: `20`
- Positive words enumerated: `1398100`
- One-component words tested: `932060`
- Individual `h` coefficients checked: `5343830`
- Status: `no_counterexample_within_bound`

No-counterexample evidence within a finite word bound is not a proof
of the published conjecture.

## Results By Length

| Length | Positive words | Knot words | Coefficients | Minimum b | Counterexamples | Seconds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 4 | 2 | 2 | 1 | 0 | 0.000103 |
| 4 | 16 | 10 | 20 | 1 | 0 | 0.000395 |
| 6 | 64 | 42 | 84 | 1 | 0 | 0.001436 |
| 8 | 256 | 170 | 510 | 1 | 0 | 0.009204 |
| 10 | 1024 | 682 | 2046 | 1 | 0 | 0.053831 |
| 12 | 4096 | 2730 | 10920 | 1 | 0 | 0.199586 |
| 14 | 16384 | 10922 | 43688 | 1 | 0 | 0.990427 |
| 16 | 65536 | 43690 | 218450 | 1 | 0 | 5.253891 |
| 18 | 262144 | 174762 | 873810 | 1 | 0 | 20.309639 |
| 20 | 1048576 | 699050 | 4194300 | 1 | 0 | 92.766191 |

## Provenance

The target is Conjecture 7.10 in:

Nathan M. Dunfield and Giulio Tiozzo, *Roots of Alexander
polynomials of random positive 3-braids*, Advances in Mathematics
471 (2025), 110254. https://doi.org/10.1016/j.aim.2025.110254

The repository does not claim authorship of the conjecture.
