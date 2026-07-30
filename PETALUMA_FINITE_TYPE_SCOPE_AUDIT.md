# Petaluma Finite-Type Scope Audit

## Question

What part of the Petaluma finite-type limiting-law program is still a genuine
research target, rather than a repetition of known low-order moment formulas?

## Primary-Source Findings

Even-Zohar's review, [Models of Random
Knots](https://arxiv.org/abs/1711.10470), states the general conjecture that
for every order-`m` finite-type invariant `v_m`,

```text
v_m(K_(2n+1)) / n^m
```

converges weakly to a limiting distribution.

However, the review also records that the low-order moment work was already
done. The earlier paper by Even-Zohar, Hass, Linial, and Nowik,
[Invariants of Random Knots and
Links](https://arxiv.org/abs/1411.3308), gives formulas for expectations and
higher moments of the Casson invariant `c2` and the order-three invariant
`v3`. The review states, in particular:

- `E[c2] = n(n-1)/24`;
- `Var(c2) = (7/960)n^4 + O(n^3)`;
- moments of `c2` have order `n^(2k)`;
- even moments of `v3` have the expected order, including a displayed
  variance of order `n^6`.

The Petaluma distribution paper, [The Distribution of Knots in the Petaluma
Model](https://arxiv.org/abs/1706.06571), addresses knot-type probabilities
and petal complexity rather than closing the general finite-type limiting-law
conjecture.

## Correction To The Repository Protocol

The previous first protocol, "derive low-order arrow-diagram moments," was too
broad. Re-deriving `c2` and `v3` moments would be a calibration exercise, not
new progress.

A nonduplicative protocol begins at one of these boundaries:

1. choose an explicit basis of primitive order-four finite-type invariants and
   derive its leading Petaluma permutation moments;
2. prove tightness and convergence of all moments for a specified invariant,
   with a moment-determinacy argument; or
3. prove a joint limiting law beyond the already investigated `c2,v3`
   numerical fish plot.

The first option is the smallest symbolic next step. It requires frozen Gauss
diagram formulas and normalization conventions before any enumeration.

## Literature Boundary

A targeted title/abstract and citation-neighborhood search found the 2014
moment paper, the 2017 Petaluma distribution paper, and the 2017 review. It did
not locate a later arXiv paper proving the general every-order limiting-law
conjecture. This is not an exhaustive proof of novelty. The queue therefore
uses `general_limit_open_low_order_moments_known`, not "untouched."

## Decision

- General Petaluma finite-type limiting-law conjecture: `open_as_located`.
- `c2` and `v3` moment derivation as a new target: `rejected_as_duplicative`.
- Next symbolic target: `order_four_basis_or_moment_convergence`.
- New theorem from this audit: `false`.

