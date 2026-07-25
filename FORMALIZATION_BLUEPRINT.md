# Formalization Blueprint

Ben Burns is designated by the repository owner to supervise formalization.
This statement records the intended review role; it is not an assertion that
any proof has already been reviewed or approved.

## Target

Formalize the exact B3 arithmetic and pair-winding layers before attempting
stochastic Ginibre claims. The finite-dimensional block identities can follow
once a matrix library is selected. A Lean, Isabelle, or Coq development should
not depend on floating point computation or knot-table software for T4-T28.

## Minimal Definitions

1. Signed B3 words over `{+/-1,+/-2}`.
2. Word evaluation in `Mat(2,2,Z)`.
3. The matrices

   ```text
   A = [[1,1],[0,1]]
   B = [[1,0],[-1,1]].
   ```

4. The induced permutation in `S3`.
5. The integer shadow `abs(2-tr(M))`.
6. The trace recurrence `u_(n+1)=r*u_n-u_(n-1)`.
7. Fixed strand labels and labelled-pair signed crossing counts.
8. Pure words as words with identity induced permutation.
9. The pair-winding vector obtained by halving pure crossing counts.
10. Orthogonal decompositions and block matrices over `C`.
11. Entrywise reduction of `2 x 2` matrices modulo a prime.
12. Finite-group right-convolution and the lazy Burau step measure.
13. Maximum point mass and discrete min-entropy.

## Lemma Dependency Graph

```text
det(A)=det(B)=1
          |
          v
      image in SL2(Z)

ABA=BAB --------------------> rho_-1 is a B3 representation
                                      |
                                      +--> (AB)^3=-I
                                      |
                                      +--> reduction mod 2 agrees with S3
                                                     |
                                                     v
                                      knot closure => odd shadow

det(M)=1 --> det(I-M)=2-tr(M)

Cayley-Hamilton --> trace-power recurrence

label tracking --> pure pair counts are even --> integer winding vector
                                             |
                                             +--> additivity
                                             +--> mirror/inverse negation
                                             +--> 1122/2211 order blindness

invariant eigenspace --> exact block diagonalization

Bauer-Fike + disjoint disks --> trivial-braid threshold
                                      |
                                      +--> finite-quotient identity atom

block determinant identity --> weak-coupling resolvent self-energy

elementary matrices --> image mod p is SL2(F_p)
                                      |
                                      +--> lazy walk is irreducible
identity step -----------------------> aperiodic
right multiplication is a permutation --> uniform stationary law

maximum output fiber --> min-entropy data processing
```

The Burau-Alexander theorem should initially enter as an imported classical
theorem with an explicit citation and convention. A later development may
formalize it from Seifert matrices or Fox calculus.

## Proposed Formal Statements

```text
burau_braid_relation:
  A * B * A = B * A * B

burau_generator_det:
  det A = 1 and det B = 1

burau_full_twist:
  eval [1,2,1,2,1,2] = -I

sl2_det_I_sub:
  det M = 1 -> det (I-M) = 2-tr M

knot_permutation_odd_shadow:
  cycles(perm word)=1 -> Odd (2-tr(eval word))

sl2_trace_power_recurrence:
  det M=1 -> tr(M^(n+2)) = tr(M)*tr(M^(n+1))-tr(M^n)

pure_pair_crossing_even:
  perm word = identity -> forall pair, Even (crossingSum word pair)

pure_pair_winding_add:
  Pure alpha -> Pure beta ->
  pairWinding (alpha ++ beta) =
    pairWinding alpha + pairWinding beta

pair_winding_order_blind_fixture:
  pairWinding [1,1,2,2] = pairWinding [2,2,1,1]
  and eval [1,1,2,2] != eval [2,2,1,1]

invariant_block_reduction:
  A = H + epsilon * V*C*V^* ->
  U^* * A * U = blockDiag (Lambda3 + epsilon*C) LambdaOut

schur_complement_characteristic_identity:
  z notin spectrum Hout ->
  det(zI-A_delta) = det(zI-Hout) * det(activeSchur z)

burau_mod_prime_surjective:
  Prime p -> Set.range (evalMod p) = SL2(F_p)

lazy_burau_uniform_stationary:
  stationary (uniformMeasure (SL2(F_p))) lazyBurauKernel

projection_min_entropy:
  Hinf (map f X) <= Hinf X

moving_well_comoving:
  Xdot = cdot - gradV (X-c) -> Y=X-c -> Ydot = -gradV Y

quartic_strong_convex:
  a>0 -> b>=0 -> Hessian (quarticPotential a b) >= a * I

clock_pair_winding:
  phi T - phi 0 = 2*pi*m ->
  pairWinding (regularClockPath n R phi) = constantVector m

splay_hessian:
  Hessian (splayPotential n K alpha) alpha = K * (n*I-oneone)

clock_energy_lower_bound:
  liftedPhaseIncrement phi = 2*pi*m ->
  clockEnergy phi >= 2*pi^2*n*R^2*m^2/T

clock_burau_support:
  evalMinusOne (fullTwistPower m) = (-I)^m

moving_well_word_compiler:
  validArtinWord beta ->
  braidClass (movingWellCenters beta) = beta
```

The trivial-braid theorem additionally needs a trusted formal route from
spectral enclosure and disjoint clusters to a contraction of the complete
configuration loop. It should not be reduced to sampled numerical paths.

## Review Checklist for Ben

1. Fix one reduced-Burau convention and verify every generator matrix.
2. Distinguish equality in `SL(2,Z)` from equality in `PSL(2,Z)`.
3. Check that component count uses the standard closure permutation.
4. Keep the Burau-Alexander formula scoped to knot closures when calling the
   value a knot determinant.
5. Reject any inference from prime determinant to prime knot.
6. Keep Schubert's two-bridge primality theorem as an imported theorem unless
   bridge-number theory is intentionally formalized.
7. Require topology validation before C15 uses the phrase `prime knot`.
8. Verify whether T10 should import pure-braid abelianization or prove only the
   B3 signed-word version first.
9. Check the left-to-right word evaluation and fixed-label crossing convention.
10. Check that T9 does not call geometric isolation failure block mixing.
11. Check every strict inequality and endpoint hypothesis in T12.
12. Check the signs and invertibility hypothesis in T13's Schur complement.
13. Treat T14 as an imported probability theorem unless the chosen library
    already formalizes `m`-dependent central limit theory.
14. Verify elementary generation of `SL(2,F_p)` and the order formula in T15.
15. Separate T16's elementary convergence theorem from T17's imported uniform
    expansion theorem.
16. Check the conditioning convention used for min-entropy in T18.
17. Confirm that T19 is an event inclusion and not an entropy lower bound.
18. Formalize the elementary Artin generator path used in T20.
19. Prove the fixed-endpoint clearance-tube homotopy in T22.
20. Separate the elementary tracking estimate T23 from endpoint enforcement.
21. Import a verified Brownian-bridge supremum estimate before formalizing T24.
22. Formalize the exact primitive-energy calculation and Cauchy-Schwarz
    equality condition in T25.
23. Keep T26 scoped to the declared canonical compiler.
24. Formalize the pinned-path action minimizer in T27.
25. Import Schilder's theorem and verify the bridge contraction before
    formalizing T28.
26. State the regularity assumptions on moving centers before formalizing
    T29's Ito translation.
27. Verify the quartic Gibbs normalizer and distinguish stationarity from
    pathwise braid fidelity.
28. Import or prove the rigid-rotation identification with the central full
    twist in T31.
29. Keep T32 local: the Hessian calculation does not prove global convergence
    on the phase torus.
30. Verify the lifted-phase convention and kinetic-energy normalization in
    T33.
31. Confirm `rho(Delta^2)=-I` in the fixed Burau convention before using T34.
32. Keep T35 scoped to controlled moving centers; it is not a support theorem
    for an autonomous random potential.
33. Formalize T36 as a correction: distinguish the integer angular Fourier
    mode from the winding sector selected by inverse Fourier transform in
    Aharonov-Bohm flux.
34. Formalize T37 first as conditioning a Gaussian lift on the countable
    disjoint union of deck endpoints.
35. Check the winding-character sign convention and the kernel orientation in
    T38 before importing the twisted-semigroup identity.
36. Formalize T39 only as a no-go for the angular-mode proxy at fixed positive
    endpoint radii and two distinct horizons; do not turn it into a theorem
    about Brownian-loop winding.
37. Treat McShane's identity and Mirzakhani's unfolding formula as imported
    theorems when formalizing T40-T43; the repository's proof obligation is
    the probability normalization and subsequent integral algebra.
38. Formalize T44 early: three derivatives of `2/(1+exp l)` at zero and the
    necessary complete-monotonicity condition give a small self-contained
    obstruction.
39. Keep C41 outside the theorem namespace until a positive measure-level
    coupling is constructed; equality of transformed recursions is not enough.
40. Import Yor's Brownian-lace representation before formalizing T46; prove
    only the Cauchy-cell tail and mixing-time expectation locally.
41. Formalize T47-T49 for an abstract probability space and bounded energy
    before specializing to bridge paths.
42. Keep T50 conditional on a precise Novikov or equivalent exponential
    integrability hypothesis.

## Automation Boundary

The Python checker is a regression oracle, not a proof assistant. It can
generate examples and detect convention errors. Formal proof obligations must
not call Python, SnapPy, Spherogram, or Regina as trusted kernels.
