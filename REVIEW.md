# External Proof Review

Formalization supervisor designated by the repository owner: Ben Burns.

This records an intended supervisory role. It does not imply that Ben has
reviewed, approved, or endorsed any current statement.

The repository owner should invite the reviewer through GitHub using the
privately supplied email address. The address is intentionally not stored here.

## Review Priorities

1. Check the distinction among matrix Ginibre OU dynamics, elliptic Ginibre
   dynamics, and Ginibre interacting Brownian motion.
2. Verify T1's discriminant-winding normalization on a positive half-twist.
3. Check that T2 explicitly states every symmetry assumption required by the
   braid extraction and reliability filter.
4. Check that each conjecture has a falsifier and does not hide an empirical
   assumption inside a definition.
5. Check L1-L6 independently of the Python implementation.
6. Inspect whether C1 can be formulated from the known overlap covariance
   equations without assuming a Markov eigenvalue process.
7. Check that the scaling in C2 is stated before examining outcomes.
8. Check that gap and overlap normalization in C3 is fixed before comparison.
9. Flag every place where a bounded computation could be mistaken for a general
   proof.
10. Verify the reduced-Burau convention and T5's specialization at `t=-1`.
11. Check the modulo-two proof of the odd determinant shadow in T6.
12. Confirm that no prime determinant is treated as a prime-knot certificate.
13. Select a proof assistant and review the dependency order in
    `FORMALIZATION_BLUEPRINT.md`.
14. Verify the fixed-label convention and parity argument for T10.
15. Check the exact `1122`/`2211` Burau witness in T11.
16. Check that T9's invariant-subspace model cannot be described as having
    dynamical outside-spectrum mixing.
17. Audit the endpoint closure, strict gap inequality, spectral-labelling
    argument, and full configuration-space contraction in T12.
18. Verify every sign and invertibility condition in the Schur-complement
    identity T13.
19. Keep C16-C35 conjectural and separate exact-block predictions from
    weak-coupling resolvent predictions.
20. Check that T14 is only conditional and that C20 still carries the burden
    of constructing and controlling Ginibre-derived episodes.
21. Verify T15's surjectivity and distinguish `SL(2,F_p)` from its projective
    quotient.
22. Verify the finite-chain argument in T16 and the exact hypotheses imported
    from Bourgain-Gamburd in T17.
23. Check that T18-T19 do not turn statistical mixing into a cryptographic
    security claim.
24. Audit C23-C31 for fixed-prime versus growing-prime scope and for marginal
    versus joint equidistribution.
25. Verify the endpoint and clearance conventions in T20-T22.
26. Check that T23 does not confuse asymptotic tracking with exact endpoint
    return.
27. Check the constants and independence assumptions in the T24
    Brownian-bridge union bound.
28. Keep finite-quotient task controllability distinct from physical swarm
    controllability.
29. Check that the Kitaev analogy never treats classical trajectories as
    non-Abelian anyonic computation.
30. Review C32-C35 as open control questions, especially local-to-global
    composition in C35.
31. Verify the energy normalization and equality case in T25.
32. Check that T26 claims optimality only within the equal-spacing canonical
    compiler.
33. Verify the midpoint tent minimizer and constants in T27.
34. Check the contraction from Brownian motion to the pinned bridge and the
    open/closed event bounds in T28.
35. Keep loss of the T22 sufficient certificate distinct from actual change
    of braid class in C33.
36. Check that T29's exact co-moving reduction includes center-velocity
    feed-forward and does not describe a passive dragged well.
37. Verify the quartic normalizer and every diffusion-factor convention in
    T29-T30.
38. Check T31's orientation convention while treating conjugate central-word
    representatives as the same full twist.
39. Keep T32's relative linear stability separate from global nonlinear
    synchronization.
40. Verify the energy normalization in T33 and the central-support obstruction
    in T34.
41. Review C36-C40 as open path-law claims; fixed-time Gibbs density and
    bounded clock fixtures do not prove them.
42. Check that T35 composes T20, T22, and T29 without turning controlled word
    programming into a claim about random braid support.
43. Verify that T36 separates angular Fourier modes from winding sectors and
    check the Aharonov-Bohm flux inversion convention.
44. Check that T37 conditions on return modulo the circle rather than exact
    return on the lift.
45. Audit the deck orientation, character sign, and gauge conjugation in T38.
46. Keep T39 scoped to the Cotler angular-mode proxy at fixed endpoint radii;
    it does not describe the true Yor winding law or rule out an asymptotic
    Poisson-slip law after a different rescaling.
47. Require a genuine metastability and renewal argument before C37 is
    described as Skellam or as a continuous-time random walk.
48. Verify the factor of two and Weil-Petersson volume convention in the
    annealed McShane density T41.
49. Check the domain of the MGF, the Fermi-Dirac moment formula, and the trace
    moment threshold in T42-T43.
50. Verify T44's use of Bernstein's theorem and keep its conclusion limited to
    positive exponential mixtures.
51. Distinguish the established equality of Mirzakhani and matrix-model
    recursions in T45 from the stronger positive pathwise coupling proposed in
    C41.
52. Verify the complex-noise normalization, stopping convention, and factor
    of two in the T51 overlap clock.
53. Check that T52-T53 never assume independence between the
    Dambis-Dubins-Schwarz Brownian motion and its random clock.
54. Keep T54's Ising characters explicitly limited to mod-two abelian pair
    winding; they do not detect packet order or knot type.
55. Treat T55 as an assumed independent marked-encounter baseline, not as a
    Ginibre derivation.
56. Audit C44-C46 for a declared rare-gap scaling, an overlap-augmented state,
    and a genuine recollision estimate before any kinetic-limit claim.
57. Check that the Deng-Hani-Ma analogy is confined to collision-history proof
    architecture and does not transfer the hard-sphere theorem by assertion.
58. Verify the covariance index order and factor of two in the T56
    discriminant-angle clock.
59. Check the identity `sum_i lambda_i b_i=N(N-1)/2` and that circular OU
    drift is purely radial in the discriminant.
60. Check T57's positive-half-twist orientation and its use of braid
    abelianization rather than a complete braid invariant.
61. Search independently for an explicit published combination of
    discriminant argument, overlap covariance, and braid exponent-sum tails;
    Yabuoku already supplies the reciprocal-Vandermonde martingale and time
    change, so novelty must remain provisional.
62. Verify T60's Rasmussen-`s`, Alexander-span, and Lee-filtration
    normalizations for both positive-B3 families.
63. Check that T61 uses the same winding/longitudinal cable coefficient in
    both Pardon's bound and the satellite Alexander substitution.
64. Determine whether the C50 `T(3,n)` distortion question has been resolved
    or explicitly posed in literature not found by the targeted search.
65. Keep KKT claims limited to convex local subproblems; no local optimizer
    certifies global minimal distortion or knot equivalence.
66. Check T62's length integral, arclength-antipodal pair, and containing-ball
    diameter, including the factor `pi n/4`.
67. Check the auxiliary intrinsic-distance choices, endpoint chords, and
    elimination of `x=(R-r)/r`; confirm that every result is stated only for
    the displayed torus-of-revolution family.
68. Search independently for the exact uniform-in-aspect-ratio T62 inequality
    before assigning any literature-novelty label stronger than
    `not_established`.

## Suggested Review Output

Open one GitHub issue per substantive concern using:

```text
[proof] short description
[definition] short description
[experiment] short description
[scope] short description
```

An approval should say which statements were checked. Silence is not treated as
proof approval.
