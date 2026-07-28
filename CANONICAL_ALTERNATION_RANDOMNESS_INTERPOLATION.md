# Canonical Interpolation Between Alternation and Randomness

## Construction

Let `X_1` be a fair bit. For each step choose an independent transition bit
with

```text
P(X_(n+1) != X_n) = q_n = (1+alpha_n)/2,
0 <= alpha_n <= 1.
```

The endpoint `alpha_n=1` forces alternation; `alpha_n=0` gives a fair
transition. Because the rule depends only on equality or inequality of
successive bits, the full path law is invariant under global complementation
`0 <-> 1`.

Writing `S_n=(-1)^(X_n)` gives

```text
E[S_(n+1) | S_n] = -alpha_n S_n
```

and therefore

```text
E[S_i S_j] = (-1)^(j-i) product_(k=i)^(j-1) alpha_k.
```

## The schedule in the 2014 question

The proposed probability was

```text
q_n = 1/2 + 1/(2n),
```

so `alpha_n=1/n`. Hence

```text
E[S_1 S_(m+1)] = (-1)^m / m!.
```

Alternating memory decays factorially even though the first transition is
deterministic.

The path entropy and its divergence from a fair bit string are

```text
H(X_1,...,X_(m+1)) = 1 + sum_(n=1)^m h_2(q_n),
D(P_path || Uniform) = sum_(n=1)^m (1-h_2(q_n)) bits.
```

Thus fair local transitions do not imply that every finite prefix is
uniform. They give an exact, quantifiable progression toward locally random
behavior.

## Maximum-entropy characterization

Consider all complement-symmetric binary path laws having prescribed nearest
neighbor spin correlations

```text
E[S_n S_(n+1)] = -alpha_n.
```

Complement symmetry and the correlation fix the adjacent pair distribution:

```text
P(01)=P(10)=(1+alpha_n)/4,
P(00)=P(11)=(1-alpha_n)/4.
```

By the entropy chain rule,

```text
H(X_1,...,X_(m+1))
  <= H(X_1) + sum_n H(X_(n+1) | X_n)
  = 1 + sum_n h_2(q_n).
```

Equality holds exactly when the process is Markov with the displayed
transition probabilities. Therefore this construction is the unique
maximum-entropy interpolation subject to the declared local
anticorrelations.

This is a standard entropy/Markov-chain deduction applied to the archived
question. It is not claimed as a new theorem in probability.

## Relation to the braid project

The construction can schedule two competing local actions, but a binary
channel alone cannot encode a general B3 word. A braid process needs at least
generator identity, sign, ordering, and collision-avoidance information.
Consequently this interpolation is a control primitive or null model, not a
probabilistic-knot model by itself.
