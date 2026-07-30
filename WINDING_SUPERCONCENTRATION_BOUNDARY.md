# Pair-Winding Superconcentration Boundary

## Motivation

Chatterjee proves an equivalence between superconcentration and subroughness
for a specified class of random surface-growth models. That theorem does not
automatically apply to Ginibre eigenvalues, Dyson Brownian motion, or winding
fields. The useful transfer is a proof architecture:

- represent local pair winding as a height field;
- distinguish single-site variance from relative spatial roughness;
- state the dynamical hypotheses needed before invoking a surface-growth
  theorem.

For an ordered local spectral window, define the unwrapped pair-angle field

```text
h_i(t) = Arg_unwrapped(lambda_(i+1)(t)-lambda_i(t)) / (2 pi).
```

This definition requires a collision-free interval and a declared branch
tracking convention.

## T78: exchangeable winding-variance identity

Let `W_1,...,W_m` be square-integrable, exchangeable real random variables.
Write

```text
v = Var(W_1)
d = E[(W_1-W_2)^2].
```

Then

```text
Var((W_1+...+W_m)/m) = v - ((m-1)/(2m)) d.
```

Indeed, exchangeability gives a common off-diagonal covariance `c`, while

```text
d = 2(v-c)
```

and direct expansion gives

```text
Var(mean W) = (v+(m-1)c)/m.
```

Substitution proves the identity. Positive semidefiniteness also forces

```text
-v/(m-1) <= c <= v
```

for `m>1`.

This identity separates three exact fixtures:

- perfect synchronization: `d=0`, so averaging does not reduce variance;
- uncorrelated coordinates: `d=2v`, so the mean variance is `v/m`;
- the zero-sum covariance boundary: `c=-v/(m-1)`, so the mean variance is
  zero.

The result is standard covariance algebra. It is a finite certificate, not a
new superconcentration theorem.

## C58: local pair-winding superconcentration

Consider a bulk-scaled, weakly nonnormal deformation of Dyson matrix
dynamics. After fixing collision avoidance, local spectral ordering, and
unwrapped-angle tracking, determine whether the neighboring-pair field
`h_i(t)` admits a stationary limit in which

```text
Var(h_i(t)) = o(t)
```

is equivalent to the existence of `i != j` with

```text
E[(h_i(t)-h_j(t))^2] = o(t).
```

This is deliberately modeled on Chatterjee's terminology, but it is open.
The following gaps prevent direct theorem transfer:

1. spectral-pair labels are not an obvious translation-invariant lattice;
2. eigenvalue interactions are long-range and singular near collisions;
3. weak nonnormality creates complex motion and possible branch exchanges;
4. Chatterjee's deposition-model hypotheses have not been verified;
5. integer winding extraction and unwrapped angle growth are different
   observables unless endpoint and branch conventions are controlled.

## Interpretation

If C58 holds, subroughness would mean synchronization of neighboring
pair-winding clocks, while failure of subroughness would identify localized
braid activity. Neither behavior alone proves nontrivial closure topology.

The next symbolic step is to derive the generator of a collision-stopped
pair-angle field under a concrete weakly nonnormal matrix SDE and compare its
covariance structure with the hypotheses in Chatterjee's theorem.
