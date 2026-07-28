# Stochastic Resonance Under Finite Bohr Forcing

## Two meanings of almost periodicity

Wigderson almost periodicity concerns translations of convolutions on finite
groups. Bohr almost periodicity concerns temporal functions approximated
uniformly by trigonometric polynomials. Stochastic resonance directly meets
the second notion. No implication between the two notions is assumed here.

## Reduced two-state response

Take a finite trigonometric forcing

```text
f(t) = sum_j A_j cos(omega_j t + phi_j),
```

with distinct positive frequencies, and the linearized two-state equation

```text
m'(t) + 2 r(D) m(t) = 2 r(D) (epsilon/D) f(t),
r(D) = r_0 exp(-Delta/D).
```

The unique bounded response has exactly the same Bohr frequencies. Mode `j`
has amplitude and phase lag

```text
B_j(D) = A_j (epsilon/D)
         2r(D)/sqrt(4r(D)^2+omega_j^2),
delta_j(D) = atan(omega_j/(2r(D))).
```

Therefore its Bohr mean-square power is

```text
P(D) = (epsilon^2/(2D^2))
       sum_j A_j^2 4r(D)^2/(4r(D)^2+omega_j^2).
```

For every nonzero finite-frequency input with `epsilon != 0`, `P(D)` tends to
zero as `D` tends to zero or infinity. Continuity gives at least one interior
maximum.

## Unique single-frequency optimum

For one frequency `omega`, logarithmic differentiation gives the critical
equation

```text
D (4 r(D)^2 + omega^2) = Delta omega^2.
```

The left side is strictly increasing from zero to infinity, so there is
exactly one solution `D_*`, and

```text
0 < D_* < Delta.
```

This is an exact statement inside the linear-response model with the declared
Kramers-rate ansatz. The ansatz itself is an asymptotic metastable reduction,
not an exact derivation from a particular diffusion or SPDE.

## Infinite-dimensional boundary

Berglund and Nader proved stochastic resonance for periodically forced SPDEs
on the one-dimensional torus, including a critical noise intensity separating
exponentially unlikely from overwhelmingly likely branch transitions. That
published result answers the existence part of the 2015 MathOverflow question
for a specific rigorous SPDE class.

The braid extension is still open. It would require:

1. several metastable sectors associated with collision-free local braid
   actions;
2. transition estimates uniform in spatial discretization;
3. an almost-periodic or controlled forcing protocol;
4. a proof that the reduced jump process retains ordered, noncommuting braid
   information; and
5. a kinetic or master-equation limit before making a Boltzmann analogy.

Scalar coherence or residence-time synchronization is not yet a knot or braid
theorem.
