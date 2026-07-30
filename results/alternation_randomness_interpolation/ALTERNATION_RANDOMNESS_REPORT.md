# Canonical Alternation-to-Randomness Report

## Archived question

The 2014 MathOverflow question proposed

```text
P(X_(n+1) != X_n) = 1/2 + 1/(2n).
```

This package treats that formula as a nonhomogeneous symmetric Markov chain.

## T71 exact result

For a general schedule `q_n=(1+alpha_n)/2`,

```text
E[(-1)^X_i (-1)^X_j]
  = (-1)^(j-i) product_(k=i)^(j-1) alpha_k.
```

For `alpha_n=1/n`, this becomes

```text
E[(-1)^X_1 (-1)^X_(m+1)] = (-1)^m/m!.
```

The path law is invariant under `0 <-> 1`. It is also the unique
maximum-entropy path law among complement-symmetric laws with the same
nearest-neighbor anticorrelations.

At step 64 the exact endpoint correlation is

```text
1/126886932185884164103433389335161480802865516174545192198801894375214704230400000000000000.
```

The cumulative entropy deficit from 65 fair bits is
**1.46489356 bits**. Local transitions approach
fairness, but finite-prefix nonuniformity remains measurable.

## Pseudorandomness boundary

The construction is not a cryptographic generator. Its schedule is public,
its correlations are explicit, and no computational indistinguishability
claim is made. It is a canonical maximum-entropy interpolation under local
constraints, not a source of secret randomness.

## Braid boundary

A binary transition can schedule two local actions, but it does not encode
generator signs, noncommuting order, collision avoidance, or closure
topology. No knot probability follows from T71.

## Scope

- All path probabilities and correlations are exact rational values.
- Entropies are floating-point evaluations of closed formulas.
- No random simulation, GPU run, or topology validation was used.
- T71 is standard-derived, not claimed as a literature-new theorem.
