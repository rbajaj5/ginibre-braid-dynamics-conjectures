# Controlled Braid Sandbox

## Research Question

Can a continuous controller drive three planar agents through a prescribed
braid class, return the ordered or unordered configuration to its basepoint,
and retain a verifiable nontrivial topological state under disturbance?

This reverses the usual tethered-robot safety problem. Instead of rejecting
entangling braid patterns, the controller deliberately realizes a selected
finite pattern while preserving collision clearance.

The resulting machine is classical. A finite representation of the braid group
can serve as a discrete task state or finite-state computation. It is not a
topological quantum computer. Kitaev's construction additionally requires
non-Abelian anyons, a protected quantum state space, a unitary braid-group
representation, and fusion measurements.

## Endpoint Conventions

Let

```text
q(t) = (z_1(t),z_2(t),z_3(t)) in Conf_3(C).
```

There are two distinct closure requirements:

1. **Labelled return:** `q(T)=q(0)`. The path is a pure braid.
2. **Unlabelled return:** the set of endpoints equals the initial set, but
   labels may be permuted. The path is a general braid.

The word `1122` is a useful pure target. Every labelled point returns to its
starting position, while its Burau image modulo `3` is nonidentity. The word
`12` is an unlabelled closed target with a three-cycle endpoint permutation.

## Exact Control Results

### T20. Explicit collision-free realization

Place the three agents at `-1,0,1`. Realize each signed Artin generator by
rotating the corresponding adjacent pair through a half-circle about its
midpoint, holding the third point fixed. Concatenating these primitives realizes
any signed B3 word.

At every time:

- the active pair remains distance `1` apart;
- the active pair remains at least distance `1` from the fixed point; and
- every generator endpoint restores the unlabelled base configuration.

Thus the nominal path has clearance at least `1`. Its labelled endpoint
permutation is exactly the permutation induced by the Artin word.

### T21. Finite-quotient task controllability

For every prime `p`, the `t=-1` Burau generators map onto
`SL(2,F_p)` by T15. Therefore every finite state has a signed Artin control word.
A breadth-first search in the Cayley graph returns a shortest such word.

This is an exact controllability statement for the finite quotient. It does not
assert that a physical platform can execute every primitive under arbitrary
dynamics, obstacles, or actuator limits.

### T22. Braid-safe tracking tube

Let `r_i(t)` be a nominal labelled braid path with

```text
Delta = inf_t min_(i != j) |r_i(t)-r_j(t)| > 0.
```

Suppose an executed path has the same endpoints and satisfies

```text
sup_(i,t) |x_i(t)-r_i(t)| < Delta/2.
```

Then `x` and `r` represent the same braid.

Indeed, the straight-line homotopy

```text
H_i(s,t) = r_i(t) + s(x_i(t)-r_i(t))
```

has pair separation strictly greater than
`Delta-2 sup|x-r|`, so it never reaches the collision set. This proves full
braid preservation, not merely preservation of pair winding or a finite
quotient.

### T23. First-order feedback certificate

For first-order agents

```text
dot x_i = u_i + d_i,
u_i = dot r_i - k(x_i-r_i),
```

with `|d_i(t)| <= D` and zero initial tracking error, variation of constants
gives

```text
sup_t |x_i(t)-r_i(t)| <= D/k.
```

Hence `2D/k < Delta` certifies collision-free execution inside the braid-safe
tube. A bridge-compatible terminal controller or explicit terminal correction
is still required to make the endpoint error zero and invoke the fixed-endpoint
statement of T22.

### T24. Brownian-bridge fidelity bound

Let each real coordinate of each agent receive an independent standard Brownian
bridge of duration `T`, scaled by `sigma`. The standard bridge supremum bound,
followed by a union bound over two coordinates and `n` agents, gives

```text
P(executed braid = nominal braid)
    >= max(0, 1 - 4n exp(-Delta^2/(4 sigma^2 T))).
```

The sufficient event is that every coordinate bridge remains below
`Delta/(2 sqrt(2))` in absolute value. Brownian endpoint pinning therefore does
not by itself guarantee the target braid. The clearance-to-noise ratio is the
controlling quantity.

Because Gaussian disturbance is unbounded, an unconditional "always correct"
claim is impossible without an additional bounded-disturbance assumption,
barrier intervention, rejection rule, or active correction.

## Classical Computation Layer

Fix a finite braid representation `rho`. A controller can maintain

```text
g_(k+1) = g_k rho(sigma_i^sign)
```

as a discrete state while the continuous agents execute the corresponding
motion primitive. A desired finite state can be compiled into a shortest word,
executed, and checked against observed crossings.

This supplies:

- a finite topological task automaton;
- an exact target-state compiler for small quotients;
- a runtime nontriviality certificate when `rho(beta) != identity`; and
- a natural interface between symbolic planning and continuous assurance.

It does not supply cryptographic unpredictability or quantum universality.

## Drone-Control Architecture

```text
target quotient or braid word
    -> shortest-word / topology planner
    -> clearance-aware geometric primitive compiler
    -> trajectory-tracking controller
    -> runtime clearance and crossing monitor
    -> accept, slow, replan, or return to a safe configuration
```

The monitor should retain both levels of state:

- continuous margins such as pair clearance, actuator reserve, and tracking
  error; and
- discrete progress through the intended braid word or quotient state.

A safe fallback must be designed so that aborting a primitive does not
accidentally complete a different crossing. This is a hybrid-control problem,
not merely waypoint tracking.

## New Control Conjectures

### C32. Control energy has nonabelian word geometry

After adding nontrivial workspace geometry, dynamics, or robustness constraints
beyond the equal-spacing compiler, minimum energy is not determined by reduced
length or exponent sum alone. A useful predictor should combine weighted
shortest-word distance with packet order and continuous path geometry. T25 in
the follow-up note proves that the unconstrained equal-spacing compiler itself
is order-blind.

**Falsifier:** After matching endpoints and reduced length, an abelian statistic
fully determines optimal cost across all tested target classes.

### C33. Target-braid bridge large deviations

In the small-noise limit, the logarithmic probability of leaving the target
braid component is governed by the least-action path that reaches its
path-space boundary. T27-T28 in the follow-up note settle only exit from the
sufficient half-clearance tube.

**Falsifier:** The upper and lower path-space variational bounds remain
separated, or a fully specified model has an asymptotic rate different from
the minimum boundary action.

### C34. Overlap-aware spectral braid control

For a nonnormal matrix process, eigenvector-overlap information lowers the
control energy needed to steer a selected eigenvalue triple to a target braid
relative to a gap-only controller, while excessive overlap reduces the
available collision margin.

**Falsifier:** Overlap-aware control provides no held-out energy or reliability
improvement after conditioning on gaps and actuator authority.

### C35. Decentralized braid-state assurance

For a swarm with local two- and three-agent interactions, finite local
braid-state monitors and geometric barrier certificates compose into a global
collision-free braid-task guarantee under explicit communication,
compatibility, and disturbance assumptions.

**Falsifier:** A compatible collection of locally certified states admits a
global collision or forbidden global braid despite all declared assumptions.

## What Was Gained

The control branch does not solve the Ginibre quotient-mixing conjectures.
It does produce a more concrete mathematical object:

```text
topological target
    + exact finite-state compiler
    + continuous realization
    + deterministic robustness tube
    + stochastic bridge fidelity bound.
```

That object is suitable for a later swarm-control sandbox and for comparing
free stochastic braiding against deliberately controlled braiding.

The exact energy and small-noise follow-up is recorded in
`BRAID_CONTROL_ENERGY_AND_LARGE_DEVIATIONS.md`.

## Novelty Boundary

Configuration-space braid realization, braid-group representations, Brownian
bridge supremum estimates, and trajectory tracking are established ideas.
Cao et al. already use finite braid-pattern logic to prevent tether
entanglement, and Kitaev uses unitary anyonic braid representations for quantum
gates. The specific combination above is an engineering and research
formulation, not a claimed new theorem family until reviewed against the
control and robotics literature.
