# Finite-Quotient Randomness of Spectral Braids

## Research Question

A spectral braid is an infinite-group-valued random object. A fixed-width
random output requires a deterministic projection to a finite state space.
The mathematically useful question is:

> Which finite shadows of a Ginibre-derived braid approach equilibrium, at
> what rate, and which source dependencies survive the projection?

This is a probability and mixing problem before it is a random-number-generator
engineering problem. Nothing here claims cryptographic security.

## Projection Ladder

| Projection | State space | Maximum information | Main loss |
| --- | --- | ---: | --- |
| exponent sum modulo `m` | `Z/mZ` | `log2(m)` bits | all nonabelian order |
| strand permutation | `S3` | `log2(6)` bits | pure-braid information |
| pure pair winding modulo `m` | `(Z/mZ)^3` | `3 log2(m)` bits | packet order |
| Burau matrix modulo `p` | `SL(2,F_p)` | `log2(p(p^2-1))` bits | kernel of the representation |
| Burau trace modulo `p` | `F_p` | `log2(p)` bits | most matrix and conjugacy data |
| projective Burau state | `PSL(2,F_p)` | about `3 log2(p)-1` bits | central full-twist sign |

The complete Burau matrix modulo a prime is the preferred first nonabelian
projection. It is exact, inexpensive, incrementally updateable, and retains
the packet-order distinction already exhibited by `1122` and `2211`.

Knot names are not suitable primary outputs. Closure identification is
expensive, many-to-one, and sparse. Knot and link invariants remain scientific
response variables, not entropy conditioners.

## Exact Baseline

Let

```text
A = [[1,1],[0,1]]
B = [[1,0],[-1,1]].
```

### Full finite image

Modulo every prime `p`, powers of `A` and `B` give all elementary upper and
lower unipotent matrices. Those matrices generate `SL(2,F_p)`, so

```text
rho_p(B3) = SL(2,F_p)
|SL(2,F_p)| = p(p^2-1).
```

The quotient is not artificially trapped by the representation itself.
Source-specific trapping remains possible if the induced braid law uses only
a restricted set of words.

### IID reference walk

The lazy IID walk right-multiplies by a uniform choice from

```text
{I,A,A^-1,B,B^-1}.
```

It is irreducible, aperiodic, and has the uniform stationary distribution.
The Bourgain-Gamburd expansion theorem gives a prime-uniform spectral-gap
baseline for the corresponding fixed generators. Hence its mixing time is
logarithmic in the finite group size.

This is the null model. Ginibre-derived Artin events are not assumed IID.

### Exact identity obstruction

The strengthened T12 says more than zero pair winding. If

```text
kappa = 2 epsilon sup_t ||C(t)||_2 / g_min < 1,
```

then every active eigenvalue remains in its own disjoint disk. The whole
configuration loop is contractible, so the braid and every quotient state are
the identity. Therefore

```text
P(rho_p(Beta)=I) >= P(kappa<1).
```

This lower bound is a mandatory correction when measuring output entropy.

### Entropy cannot be created

For every deterministic projection `f`,

```text
H_infinity(f(Beta)) <= H_infinity(Beta).
```

A quotient can discard bias-sensitive structure or make mixing measurable. It
cannot add unpredictable information. A simulation driven by an existing PRNG
is only a deterministic transformation of that PRNG.

## Prioritized Conjectures

### Priority A: mathematical viability

1. **C23: bulk quotient equidistribution.** Determine whether independent
   closed Ginibre episodes generate all of `SL(2,F_p)` with a stable spectral
   gap.
2. **C24: abelian false-pass.** Test whether winding and permutation appear
   mixed while nonabelian characters still expose source dependence.
3. **C30: twisted-generator control.** Relate character decay to the spectral
   gap of the finite-monodromy-twisted diffusion generator.
4. **C31: joint multi-prime equidistribution.** Require the joint law, not only
   each marginal, before concatenating residues.

### Priority B: random-matrix mechanism

5. **C25: spectral-edge entropy deficit.** Compare bulk and edge after matching
   gaps and event count.
6. **C26: overlap-conditioned predictability.** Ask whether nonnormal
   eigenvector overlaps predict quotient increments and entropy loss.
7. **C28: threshold-corrected identity collapse.** Remove the exact
   `P(kappa<1)` atom before comparing scales.

### Priority C: driver design

8. **C27: bridge central bias.** Check whether endpoint conditioning produces
   excess `+I` or `-I`.
9. **C29: weak-coupling optimum.** Search for an interior entropy maximum
   before intrusion destroys reliability.

## Character Diagnostics

Total-variation distance is difficult to estimate on a growing state space.
Finite-group Fourier diagnostics provide a symbolic alternative. For each
irreducible representation `pi` of `SL(2,F_p)`, inspect

```text
mu_hat(pi) = E[pi(rho_p(Beta))].
```

Uniform measure has zero transform on every nontrivial irreducible
representation. Operator norms of `mu_hat(pi)` diagnose unmixed modes. The
trace in the defining two-dimensional representation is a cheap first
character, but it is not sufficient by itself.

For a cumulative product of independent episode states, Fourier transforms
multiply. This makes the second-largest representation mode the natural
mixing observable and connects directly to C30.

## Minimal Symbolic Program

1. Fix the Artin-letter, multiplication, basepoint, and branch-cut conventions.
2. Prove the quotient image and IID mixing baseline.
3. Define closed episodes independently of their observed quotient states.
4. Estimate or bound the identity atom, including T19's exact contribution.
5. Test support generation before any uniformity claim.
6. Compare abelian and nonabelian Fourier modes.
7. Separate bulk and edge before pooling.
8. Test joint reductions modulo several primes.
9. Only after min-entropy is defensible, apply a standard conditioning
   function to serialized quotient blocks.

## Security Boundary

Statistical uniformity is not cryptographic unpredictability. A serious
physical entropy-source proposal would additionally need:

- a declared physical noise source rather than simulated pseudorandom input;
- conditional min-entropy estimation under an adversary model;
- startup and continuous health tests;
- resistance to source manipulation and state compromise;
- a vetted conditioning component and standard deterministic random bit
  generator.

NIST SP 800-90B is the relevant engineering boundary. The braid projection is
an object of study, not a substitute for that validation framework.

## Novelty Boundary

Finite-group random walks, Burau representations, congruence quotients,
expander mixing, and entropy data processing are established mathematics.
The potentially new question is the quotient law induced by a nonnormal
random-matrix eigenvalue process, especially its dependence on overlaps,
spectral location, endpoint bridges, and weak outside-block coupling.

No conjecture in this note is claimed literature-new until a dedicated
novelty review is completed.

