# Nonlinear Moving Wells and Synchronized Clock Braids

## Motivation

The 2015 New Random Topology post
["Trouble"](https://rabajaj.wordpress.com/2015/06/09/trouble/) proposed
replacing a Gaussian Brownian bridge by a nonlinear measure with an
interaction term on the circle. A comment on that post separately suggested
adding an Ornstein-Uhlenbeck mass. The later
["Notification of an Ending"](https://rabajaj.wordpress.com/2015/07/29/notification-of-an-ending/)
again identified non-Gaussian loop measures as unfinished work.

The OU branch changes the linear drift but remains Gaussian. This note takes
the other fork: Brownian particles confined by nonlinear moving potentials.
It is deliberately simpler than a Ginibre eigenvalue process. The model has
an explicit co-moving reduction and, for gradient drift, an explicit Gibbs
law. That makes it a useful symbolic laboratory for winding and braid control.

The central distinction is:

```text
in-phase synchronization     -> particles approach collision
phase-offset synchronization -> a rigid "clock" with protected spacing
```

Rotating the phase-offset clock through a full turn realizes a nontrivial
central braid. Breaking that central symmetry is the open step needed for
rich nonabelian output.

## Model

Let `c_i(t)` be a prescribed moving well center in the plane and let

```text
V_(a,b)(y) = (a/2)|y|^2 + (b/4)|y|^4,
a>0, b>=0.
```

Consider the feed-forward Langevin system

```text
dX_i =
  [dot c_i(t) - grad V_(a,b)(X_i-c_i(t))] dt
  + sqrt(2D) dW_i.
```

The `dot c_i` term matters. A passively dragged physical well,

```text
dX_i = -grad V_(a,b)(X_i-c_i(t)) dt + sqrt(2D)dW_i,
```

has an additional `-dot c_i` lag in the co-moving frame. The exact autonomous
reduction below therefore describes a controlled moving well, not every
dragged-trap experiment.

## T29. Exact Co-Moving Nonlinear Reduction

Set `Y_i=X_i-c_i(t)`. Ito's formula gives

```text
dY_i = -grad V_(a,b)(Y_i)dt + sqrt(2D)dW_i.
```

Thus the moving centers determine the reference braid, while tracking error is
an autonomous nonlinear gradient diffusion. Its stationary density is

```text
pi_(a,b,D)(y) = Z^(-1) exp(-V_(a,b)(y)/D).
```

For the planar quartic well,

```text
Z = 2 pi D/a                                      if b=0,

Z = pi^(3/2) sqrt(D/b) exp(a^2/(4bD))
    erfc(a/(2 sqrt(bD)))                          if b>0.
```

The density follows by substituting `exp(-V/D)` into the stationary
Fokker-Planck equation. The normalizer follows from polar coordinates and the
substitution `u=r^2`.

**Status:** `proved_exact`. This is a standard Langevin/Gibbs calculation,
not a claimed new theorem.

## T30. Quartic-Well Localization Bounds

The gradient and Hessian are

```text
grad V(y) = (a+b|y|^2)y,

Hess V(y) = aI + b(|y|^2 I + 2yy^T) >= aI.
```

For deterministic gradient flow,

```text
d|Y|^2/dt
  = -2(a+b|Y|^2)|Y|^2
  <= -2a|Y|^2,
```

so

```text
|Y(t)| <= exp(-at)|Y(0)|.
```

For the `d`-dimensional Langevin diffusion, Ito's formula gives

```text
d E|Y|^2/dt
 <= -2a E|Y|^2 + 2Dd.
```

Therefore

```text
E|Y(t)|^2
 <= exp(-2at)|Y(0)|^2
    + (dD/a)(1-exp(-2at)).
```

In the plane the asymptotic upper bound is `2D/a`. The quartic term can only
improve this particular estimate; discarding it makes the bound conservative.

**Status:** `proved_exact`.

This is a fixed-time localization statement. It is not a supremum-in-time
braid-fidelity bound.

## T31. A Rotating Clock Realizes the Central Full Twist

Take regular-polygon centers

```text
c_j(t) = R exp(i(phi(t)+2 pi j/n)),
j=0,...,n-1,
```

with a continuous lift satisfying

```text
phi(T)-phi(0) = 2 pi m,  m in Z.
```

For every labelled pair,

```text
c_i(t)-c_j(t)
 = R exp(i phi(t))
   [exp(2 pi i i/n)-exp(2 pi i j/n)].
```

The bracket is a nonzero constant, so each pair difference winds exactly
`m` times. Consequently:

```text
minimum clearance = 2R sin(pi/n),
pair-winding vector = (m,...,m),
discriminant winding = n(n-1)m.
```

Rigid `2 pi` rotation of all punctures is the central full twist

```text
Delta^(2m) = (sigma_1 ... sigma_(n-1))^(nm).
```

For B3, one positive turn extracts the convention-dependent representative

```text
sigma_2 sigma_1 sigma_2 sigma_1 sigma_2 sigma_1,
```

which equals `(sigma_1 sigma_2)^3` because the full twist is central.

**Status:** `standard_theorem` for the full-twist identification, with exact
pair-difference proof and bounded extraction regressions.

## T32. Splay Synchronization Stabilizes Relative Phases

Ordinary synchronization is the wrong objective for equal-radius particles:
`theta_i=theta_j` is a collision. Instead fix offsets

```text
alpha_j = 2 pi j/n
```

and use the complete-graph phase potential

```text
U_alpha(theta)
 = K sum_(i<j)
   [1-cos((theta_j-theta_i)-(alpha_j-alpha_i))].
```

Every phase-shifted splay state

```text
theta = phi 1 + alpha
```

is a minimum. At such a state,

```text
Hess U_alpha = K(nI-11^T).
```

Its eigenvalues are:

```text
0             on the global rotation mode 1,
nK            on every relative phase mode.
```

Thus the linearized gradient flow contracts relative phase errors at rate
`nK` while leaving collective rotation free. An external moving phase or
common control can drive the zero mode around the circle.

If every phase remains within `delta<pi/n` of its splay target, then the
point clearance is at least

```text
2R sin(pi/n-delta) > 0.
```

**Status:** `proved_exact` for the Hessian, linearized rate, and geometric
clearance bound. Global nonlinear convergence from arbitrary phase data is
not claimed.

## T33. Minimum Energy of a Central Clock Braid

Give the center paths the kinetic control cost

```text
E = (1/2) sum_j integral_0^T |dot c_j(t)|^2 dt.
```

Since `|dot c_j|=R|dot phi|`,

```text
E = (nR^2/2) integral_0^T dot phi(t)^2 dt.
```

Cauchy-Schwarz and the winding constraint give

```text
E >= 2 pi^2 n R^2 m^2/T.
```

Constant angular speed attains equality.

**Status:** `proved_exact`.

This differs from T25's word compiler. T25 pays separately for local
semicircle generators; T33 moves every point through one rigid global mode.

## T34. Perfect Clock Synchronization Has a Quotient Bottleneck

Every rigid clock output lies in the center `<Delta^2>` of the braid group.
For B3, the reduced Burau representation at `t=-1` satisfies

```text
rho(Delta^2) = -I.
```

Therefore

```text
rho(Delta^(2m)) = (-I)^m.
```

Modulo an odd prime this process reaches at most two states, `I` and `-I`.
Modulo two they coincide, so it reaches only the identity. Perfectly
synchronized clock motion can be topologically nontrivial while carrying very
little finite-quotient randomness.

**Status:** `proved_exact`.

This negative result matters for the proposed random-generator direction:
winding alone is not enough. A useful braid source must leave the center.

## T35. Moving Wells Form a Universal Controlled Braid Compiler

Let `beta` be any finite signed Artin word. T20 supplies a piecewise-smooth
collision-free center path `c(t)` realizing `beta`. Place one feed-forward
nonlinear well at each labelled center:

```text
dX_i =
  [dot c_i-grad V(X_i-c_i)]dt
  + sqrt(2D)dW_i.
```

In the noiseless case with `X_i(0)=c_i(0)`, T29 gives `Y_i(t)=0`, so the
particles realize `beta` exactly. More generally, if an endpoint-pinned
realization has uniform per-agent error below half the center-path clearance,
T22 gives a collision-free fixed-endpoint homotopy to `c` and hence the same
full braid.

**Status:** `proved_exact` by T20, T22, and T29.

This is controlled universality, not a random-generation theorem. Directly
programming a word into moving wells does not show that a stationary nonlinear
potential spontaneously samples a rich braid law.

## Open Conjectures

### C36. Strong-Confinement Braid Concentration

For a fixed collision-free moving-center braid, the small-noise nonlinear
well process concentrates on the center braid. The logarithmic failure rate is
the quasipotential to the boundary of that braid's path component, not merely
the fixed-time second-moment scale.

**Falsifier:** Matching upper and lower sample-path bounds do not exist under a
fully specified potential, or the minimizing escape path does not control the
observed small-noise exponent.

### C37. Metastable Phase Slips Produce a Central Random Walk

Add a periodic global phase well with rare `+2 pi` and `-2 pi` slips while
relative splay modes remain locked. After time-scale separation, the full
twist count converges to a biased continuous-time random walk, with rates
determined by the two phase-slip barriers.

This is not a consequence of the angular-mode Skellam proxy in T36. The true
point-puncture Brownian-lace winding law is the heavy-tailed Yor law in T46.
A free circle bridge has the discrete-Gaussian law T37, and T39 shows that
the Cotler proxy family cannot be identified with one homogeneous
constant-rate slip process across horizons. C37 therefore requires its own
Eyring-Kramers rate calculation, metastable time-scale separation, and renewal
limit for the periodic nonlinear well.

**Falsifier:** Slip waiting times retain long-range dependence after
metastable rescaling, or relative-mode failures contribute at the same order.

### C38. Sequential Dwell Wells Generate Noncentral Packet Order

Time-dependent pair-specific wells that alternately hold and release adjacent
phase gaps can generate noncentral B3 packets with the same first-level pair
winding but different level-two pair-log signatures.

**Falsifier:** Every endpoint-closed protocol in the declared family reduces
to a central braid or an abelian statistic after reliability conditioning.

### C39. Synchronization Has a Topological Tradeoff

Attractive in-phase coupling increases collision risk, while splay coupling
protects separation. For fixed noise and winding demand, useful noncentral
braid output is maximized at intermediate relative coupling: weak coupling
loses clearance, while strong coupling collapses output toward the central
clock subgroup.

**Falsifier:** Reliable noncentral output is monotone in coupling after
matching event count and control energy.

### C40. Symmetry Breaking Unlocks Finite-Quotient Support

A minimal pair-asymmetric perturbation of the splay potential expands the B3
finite-quotient support beyond `{I,-I}` before causing a large loss of
clearance or endpoint closure.

**Falsifier:** Every small symmetry-breaking perturbation remains trapped in
the central quotient support, or support expansion occurs only after the
reliability certificate fails.

## Why This May Be Easier Than Ginibre

The nonlinear moving-well model has:

- an autonomous co-moving diffusion;
- an explicit non-Gaussian Gibbs density;
- a known strongly convex localization scale;
- a closed-form reference braid and clearance; and
- a transparent separation between global and relative phase modes.

The Ginibre matrix process has none of these simplifications at the eigenvalue
level because eigenvalue increments depend on nonnormal eigenvector overlaps.
The moving-well model is therefore a better place to prove a first
potential-to-braid theorem.

It is not automatically easy. Braid laws are path laws, collisions are
singular boundaries, and noncentral packet order is invisible to stationary
one-time density. The next symbolic target should be C37 or a restricted
version of C38, not a broad stochastic simulation.

## Literature Boundary

- Ravi Andrew Bajaj, ["Trouble"](https://rabajaj.wordpress.com/2015/06/09/trouble/)
  (2015): nonlinear interacting loop measures and an OU comment.
- Ravi Andrew Bajaj,
  ["Discrete Stochastic Processes 2: Potential Theory"](https://rabajaj.wordpress.com/2015/05/05/discrete-stochastic-processes-2-potential-theory/)
  (2015): configuration-dependent measures on pure braids.
- Shamik Gupta, Alessandro Campa, and Stefano Ruffo, "Kuramoto model of
  synchronization: equilibrium and nonequilibrium aspects" (2014),
  https://arxiv.org/abs/1403.2083.
- Michele Bonnin, "Phase oscillator model for noisy oscillators" (2019),
  https://arxiv.org/abs/1905.03185.
- Joan S. Birman and Tara E. Brendle, "Braids: A Survey" (2005),
  https://www.math.columbia.edu/~jb/Handbook-21.pdf.

Moving traps, gradient Langevin Gibbs measures, Kuramoto-type phase locking,
and the central full twist are established ideas. The proposed research object
is their combination into a controlled nonlinear source of braid-valued
randomness. No priority or novelty claim is made without a dedicated
literature review.
