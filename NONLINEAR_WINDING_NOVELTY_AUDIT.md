# Nonlinear Winding Perturbation Novelty Audit

## Audit Question

Which statements in the nonlinear Brownian-winding branch are classical,
which are elementary deductions, and which remain plausible research
questions?

This audit was prompted by the 2015 *New Random Topology* proposal to replace
the Brownian bridge by a nonlinear measure with an interaction term on the
circle. It is a literature-boundary review, not a priority claim.

## Foundational Correction

The first review result is negative but important. The normalized sequence

```text
exp(-a) I_|m|(a)
```

is a Skellam PMF over the integer index `m`, but in the polar heat kernel that
index is an angular Fourier mode. Winding sectors are Fourier dual to
Aharonov-Bohm flux. Yor's exact Brownian-lace law has inverse-square tails and
infinite variance, which excludes Skellam as the point-puncture winding law.

This correction should be reviewed by a specialist before any theorem
depending on the old T36 wording is reused.

## Claim-by-Claim Classification

| Claim | Classification | Audit result |
| --- | --- | --- |
| T36 angular-mode/winding-sector correction | correction from standard results | Supported by the polar heat-kernel expansion, flux-sector duality, and Yor's incompatible heavy-tailed law |
| T46 Yor Cauchy-mixture representation | standard theorem | Yor 1980; Mansuy-Yor Theorem 5.4 |
| T46 inverse-square tail constant | elementary derived corollary | Follows from Cauchy-cell asymptotics and `E[S]=exp(r)K_0(r)`; no literature novelty claimed |
| T47 conditional partition-function ratio | standard change-of-measure identity | Exact conditioning; useful specialization, not a new theorem |
| T48 likelihood/KL/TV bounds | standard inequalities specialized to winding | Bounded likelihood ratios, Hoeffding, data processing, and Pinsker |
| T48 preservation of divergent moments | immediate corollary | Two-sided likelihood envelope |
| T49 sector-energy Taylor formula | elementary derived formula | Difference of conditional and unconditional log-Laplace expansions |
| T50 quartic OU bridge score | standard stochastic calculus specialization | Girsanov plus Ito; integrability remains an explicit hypothesis |
| C42 radial-confinement tail stability | open; novelty uncertain | The local-near-puncture heuristic is plausible, but related winding, obstacle, drift, polymer, and magnetic-kernel literatures are substantial |
| C43 quartic sector-score asymptotics | open; novelty uncertain | The exact score is defined, but no large-winding asymptotic was located in this bounded search |

## Literature Overlap Located

The review found substantial neighboring work:

1. Yor's exact Brownian-lace index law and Hartman-Watson representation.
2. Infinite-variance Brownian-loop winding and Cauchy asymptotics.
3. Aharonov-Bohm heat kernels and flux/winding Fourier duality.
4. Brownian winding around finite-radius obstacles.
5. Winding under tangential point-vortex drift.
6. Winding transitions for polymers with inverse-square potentials.
7. Winding processes of planar Ornstein-Uhlenbeck diffusions.

This means that "nonlinear winding" by itself is not a new topic. A
defensible research contribution needs a sharply specified bridge,
interaction, endpoint condition, and theorem.

## What the Repository Actually Adds

The branch adds a coherent symbolic workflow:

```text
nonlinear path measure
  -> sector-conditioned partition functions
  -> exact likelihood envelopes
  -> first-order sector score
  -> flux-twisted Feynman-Kac derivatives
```

It also records the quartic-OU score explicitly for later analysis. This is
real progress in model formulation and error control, but it is not currently
a defensible literature-new theorem.

## Best Research Targets

### Target 1: C42 on an annulus

Prove two-sided winding-sector kernel bounds for a smooth radial potential on
an annulus. Then study the inner-radius limit. The annulus regularizes the
point singularity and makes finite exponential moments possible.

### Target 2: Flux derivative for the quartic score

Let `K_(alpha,eta)` be the Aharonov-Bohm heat kernel with a Feynman-Kac
coupling `eta` to the quartic score. Inverse Fourier transform in `alpha`
selects winding, while differentiation at `eta=0` gives the conditional
occupation numerator. This turns C43 into a concrete spectral-kernel problem.

### Target 3: Chirality versus radial nonlinearity

A reversal-invariant radial potential preserves `p(k)=p(-k)`. A circulation
term breaks that symmetry. On an annulus, determine whether the resulting law
is an Esscher tilt of the radial law or whether radial-circulation coupling
produces a genuinely different deformation.

## Verdict

No literature-new theorem is established by the current review.

The strongest completed results are:

1. correction of the Skellam/winding baseline;
2. an exact nonlinear sector-reweighting identity;
3. explicit uniform perturbation bounds;
4. a concrete quartic-OU Girsanov score.

C42 and C43 are suitable conjecture-level targets for specialist review. They
should not be advertised as new until the related diffusion, polymer,
Aharonov-Bohm, and winding literature has been searched more systematically.

## Sources

- Ravi Andrew Bajaj, "Trouble," *New Random Topology* (2015):
  https://rabajaj.wordpress.com/2015/06/09/trouble/
- Marc Yor, "Loi de l'indice du lacet brownien, et distribution de
  Hartman-Watson" (1980):
  https://doi.org/10.1007/BF00531612
- Roger Mansuy and Marc Yor, *Aspects of Brownian Motion* (2008), Theorem
  5.4:
  https://doi.org/10.1007/978-3-540-49966-4
- J. H. Hannay, "Winding number correlation for a Brownian loop in a plane"
  (2019):
  https://arxiv.org/abs/1809.08122
- Christopher C. Gerry and Vijay A. Singh, "Feynman path-integral approach
  to the Aharonov-Bohm effect" (1979):
  https://doi.org/10.1103/PhysRevD.20.2550
- J. H. Hannay and Michael Wilkinson, "Mean square winding angle of Brownian
  motion around an impenetrable cylinder" (2022):
  https://arxiv.org/abs/2201.04567
- Huanyu Wen and Jean-Luc Thiffeault, "Winding of a Brownian particle around
  a point vortex" (2018):
  https://arxiv.org/abs/1810.13364
- Cristiano Nisoli and Alan R. Bishop, "Attractive Inverse Square Potential,
  U(1) Gauge, and Winding Transitions" (2013):
  https://arxiv.org/abs/1304.2710
