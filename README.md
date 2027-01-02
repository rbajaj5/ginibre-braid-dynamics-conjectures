# Ginibre Eigenvalue Braid Dynamics

This repository collects conjectures, exact identities, and reproducible finite
checks connecting:

- complex and elliptic Ginibre matrix dynamics;
- nonnormal eigenvector overlaps and eigenvalue motion;
- braid-valued observables of collision-free spectral loops;
- local B3 grammar in finite spectral pockets; and
- knot and link observables of closed eigenvalue braids.

The project is exploratory. It is not affiliated with the authors cited in the
literature notes, and it does not claim that its open conjectures are new
theorems.

## Central Question

What probability law on braid words and braid closures is induced by a
collision-free non-Hermitian random-matrix path, and which parts of that law are
controlled by local eigenvalue gaps, eigenvector overlaps, endpoint
conditioning, and the Hermitian-to-Ginibre crossover?

## Highlighted Candidate Novel Corollary

T56-T57 give an exact discriminant-angle clock and a clock-capped braid
exponent-sum bound for circular complex matrix Brownian/OU dynamics. The
derivation combines published eigenvalue-overlap covariance with the
Vandermonde logarithmic gradient and classical braid abelianization.

A targeted search found close predecessors, especially Yabuoku's
reciprocal-Vandermonde martingale and time-change argument, but did not find
this complete chain. The repository therefore labels it a **candidate novel
corollary pending specialist confirmation**, not merely an implementation
observation and not a claim of a major new theory.

The accessible statement, Bourgade-Dubach connection, software opportunities,
and questions for external review are collected in
[NOVEL_COROLLARY_REVIEW_BRIEF.md](NOVEL_COROLLARY_REVIEW_BRIEF.md).

## Model Boundary

The phrase "Ginibre dynamics" can refer to distinct stochastic objects. This
repository keeps them separate.

| Object | Definition | Role here |
| --- | --- | --- |
| Matrix Ginibre Brownian/OU process | Matrix entries diffuse; the complex Ginibre law is a one-time or stationary matrix law | Primary source of eigenvalue paths |
| Elliptic Ginibre matrix process | Correlated off-diagonal entries interpolate between non-Hermitian and Hermitian regimes | Crossover model |
| Ginibre interacting Brownian motion | Planar Coulomb particles with the Ginibre point field as equilibrium | Literature comparator and possible limiting model |
| GOE/GUE plus local nonnormal perturbation | Hermitian background with an embedded complex 3x3 path | Finite-N local-pocket experiment |
| Nonlinear moving-well diffusion | Planar Brownian particles confined around controlled moving centers | Tractable non-Gaussian braid and synchronization model |

The eigenvalues of a nonnormal matrix diffusion are not generally an autonomous
Dyson gas. Their increments are coupled to left/right eigenvector overlaps.
That coupling is central to the conjectures below.

## Exact Topological Bridge

Let `A(t)` be a closed complex matrix path with simple spectrum. Its unordered
eigenvalues form a loop in the unordered configuration space
`UConf_n(C)`, whose fundamental group is the braid group `B_n`.

For the spectral discriminant

```text
Disc(A(t)) = product_{i<j} (lambda_i(t) - lambda_j(t))^2,
```

the winding number of `Disc(A(t))` around zero equals the exponent sum of the
spectral braid. This is the braid abelianization, not a complete braid
invariant. The repository includes a proof note and canonical half-twist
regression fixtures.

## Evidence Levels

| Label | Meaning |
| --- | --- |
| `proved_exact` | A complete argument is included. |
| `proved_exact_from_standard_results` | A complete deduction is included, but its substantive inputs are cited classical theorems. |
| `proved_exact_from_published_result` | A complete scope deduction is included from a specifically cited published theorem. |
| `equivalent_to_twin_prime_conjecture` | An exact reformulation of the unresolved arithmetic conjecture; no progress is claimed. |
| `candidate_novel_corollary` | The deduction is complete and a targeted search found no matching statement; literature priority still requires specialist confirmation. |
| `standard_theorem` | A published or classical theorem is cited; no authorship is claimed. |
| `verified_bounded_numeric` | A numerical identity check passed on an explicit finite fixture set. |
| `proved_bounded` | Exhaustive discrete computation proves a statement only within an explicit bound. |
| `empirically_supported` | Existing finite experiments support the claim. |
| `open` | No proof or decisive experiment is available. |
| `falsified` | A counterexample or failed prediction is recorded. |

Numerical agreement, automated testing, and bounded enumeration are never
promoted to asymptotic theorems.

## Repository Map

- [GINIBRE_MODEL_BOUNDARY.md](GINIBRE_MODEL_BOUNDARY.md): precise model distinctions.
- [CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md](CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md):
  diffusion generators, deck laws, KZ holonomy, and new conjectures.
- [NUMBER_THEORY_AND_PRIME_KNOTS.md](NUMBER_THEORY_AND_PRIME_KNOTS.md):
  the B3 modular representation, determinant traces, and prime-knot cautions.
- [TWIN_PRIME_TORUS_KNOT_BOUNDARY.md](TWIN_PRIME_TORUS_KNOT_BOUNDARY.md):
  the exact `T(2,n)` twin-prime dictionary, inherited bounded-gap theorem,
  and the reason prime knots do not sieve prime integers.
- [ZDD_BRAID_FAMILY_FRAMEWORK.md](ZDD_BRAID_FAMILY_FRAMEWORK.md):
  canonical sparse set-family representation and the linear-size theorem
  for fixed-length finite-shadow braid languages.
- [BELLMAN_HJB_BRAID_CONTROL_BOUNDARY.md](BELLMAN_HJB_BRAID_CONTROL_BOUNDARY.md):
  exact finite-shadow Bellman control and the boundary before continuous HJB.
- [SHOCK_DISTRIBUTION_MICROLOCAL_BOUNDARY.md](SHOCK_DISTRIBUTION_MICROLOCAL_BOUNDARY.md):
  the classical/viscosity shock boundary, distributional continuation,
  KdV distinction, and Hitrik semiclassical scope.
- [BLOCK_PAIR_WINDING_THEOREMS.md](BLOCK_PAIR_WINDING_THEOREMS.md):
  exact local-block reduction, pair-winding coordinates, amplitude threshold,
  and the weak-coupling resolvent identity.
- [FINITE_QUOTIENT_RANDOMNESS.md](FINITE_QUOTIENT_RANDOMNESS.md):
  finite arithmetic projections, IID expander baselines, entropy boundaries,
  and source-dependent randomness conjectures.
- [GQ2_STYLE_BRAID_VERIFICATION_GATE.md](GQ2_STYLE_BRAID_VERIFICATION_GATE.md):
  finite-shadow falsification, exact B3 equality, closure-scope warnings, and
  a formalization/axiom ledger modeled on the Q2 presentation workflow.
- [FOUR_COLOR_KNOT_PROOF_PROGRAM.md](FOUR_COLOR_KNOT_PROOF_PROGRAM.md):
  a Penrose/Tait exact-fixture engine and a knot-theoretic proof program based
  on smoothing states of reduced alternating link diagrams.
- [CONTROLLED_BRAID_SANDBOX.md](CONTROLLED_BRAID_SANDBOX.md):
  target-braid synthesis, clearance-tube assurance, Brownian-bridge fidelity,
  and the classical-versus-anyonic computation boundary.
- [BRAID_CONTROL_ENERGY_AND_LARGE_DEVIATIONS.md](BRAID_CONTROL_ENERGY_AND_LARGE_DEVIATIONS.md):
  exact canonical compiler energy, optimal timing, and bridge tube-exit
  action.
- [NONLINEAR_MOVING_WELL_BRAIDS.md](NONLINEAR_MOVING_WELL_BRAIDS.md):
  nonlinear co-moving wells, phase-offset clock synchronization, central
  full twists, and the finite-quotient bottleneck.
- [BROWNIAN_WINDING_SKELLAM_BOUNDARY.md](BROWNIAN_WINDING_SKELLAM_BOUNDARY.md):
  correction of the angular-mode/winding-sector conflation, the
  discrete-Gaussian circle-bridge law, twisted periodic generators, and the
  constant-rate proxy boundary.
- [FOURIER_WINDING_CERTIFICATE.md](FOURIER_WINDING_CERTIFICATE.md):
  a clearance-certified finite-Fourier winding gate, together with the
  maximum-radius counterexample and bounded CUDA stress-test scope.
- [BRAID_ZERO_SHOT_COORDINATION_GATE.md](BRAID_ZERO_SHOT_COORDINATION_GATE.md):
  an exact four-action separation of state coverage, private conventions,
  oracle consistency, and bounded test-time protocol adaptation.
- [Arithmetic linking](ARITHMETIC_LINKING.md) reproduces Dot's census and
  checks 9,100 Redei triples. [Triple linking and Burau reduction](BURAU_TRIPLE_LINKING.md)
  derives the exact residue retained at each matrix modulus for pure
  three-strand braids with zero pairwise linking.
- [CIRCULAR_DYSON_PATH_AND_WINDING_BOUNDARY.md](CIRCULAR_DYSON_PATH_AND_WINDING_BOUNDARY.md):
  endpoint-rank information loss, the circular-Dyson path-LDP boundary, and
  the Brownian-loop winding L2 correction.
- [KINETIC_VORONOI_BRAID_BOUNDARY.md](KINETIC_VORONOI_BRAID_BOUNDARY.md):
  Voronoi/Delaunay local patches, the zero-flip full-twist obstruction, and
  the sparse local-winding conjecture.
- [NONLINEAR_BROWNIAN_WINDING_PERTURBATIONS.md](NONLINEAR_BROWNIAN_WINDING_PERTURBATIONS.md):
  Yor's heavy-tailed Brownian-lace baseline, exact Gibbs sector
  reweighting, uniform perturbation bounds, and the quartic-OU Girsanov score.
- [NONLINEAR_WINDING_NOVELTY_AUDIT.md](NONLINEAR_WINDING_NOVELTY_AUDIT.md):
  claim-by-claim review separating classical inputs, elementary deductions,
  and the open radial-confinement and quartic-score targets.
- [EIGENVECTOR_OVERLAP_ANGULAR_CLOCK.md](EIGENVECTOR_OVERLAP_ANGULAR_CLOCK.md):
  exact overlap-weighted pair-angle clock and clock-capped winding bounds.
- [DISCRIMINANT_ANGULAR_CLOCK_NOVELTY_AUDIT.md](DISCRIMINANT_ANGULAR_CLOCK_NOVELTY_AUDIT.md):
  full discriminant-angle clock, braid exponent-sum tail, and close-prior-art
  audit.
- [NOVEL_COROLLARY_REVIEW_BRIEF.md](NOVEL_COROLLARY_REVIEW_BRIEF.md):
  accessible statement of the candidate novel corollary, its
  Bourgade-Dubach lineage, and review/software questions.
- [LITERATURE_CONJECTURE_QUEUE_V2.md](LITERATURE_CONJECTURE_QUEUE_V2.md):
  source-backed open conjectures and questions ranked by exact symbolic,
  controlled computational, and GPU-geometry readiness.
- [RESEARCH_PRIORITY_UPDATE_PARDON_TROPICAL.md](RESEARCH_PRIORITY_UPDATE_PARDON_TROPICAL.md):
  post-T60/T61 ranking delta, rationale for placing C50 at rank 4, and the
  explicit threshold decision that no new ranking-change alert is required.
- [CONWAY_BOUND_OBSTRUCTION_FOR_C47.md](CONWAY_BOUND_OBSTRUCTION_FOR_C47.md):
  exact demonstration that general positive-braid Conway positivity and
  coefficient bounds cannot by themselves prove the positive-B3 conjecture.
- [POSITIVE_B3_TWO_BLOCK_THEOREM.md](POSITIVE_B3_TWO_BLOCK_THEOREM.md):
  exact proof of the Dunfield--Tiozzo coefficient conjecture for every
  positive two-block word `sigma_1^(2a+1) sigma_2^(2b+1)`.
- [POSITIVE_B3_TORUS_FAMILY_THEOREM.md](POSITIVE_B3_TORUS_FAMILY_THEOREM.md):
  exact Lucas-polynomial proof for every knot in the positive
  `(sigma_1 sigma_2)^n` torus family.
- [POSITIVE_B3_LOW_SYLLABLE_COROLLARY.md](POSITIVE_B3_LOW_SYLLABLE_COROLLARY.md):
  exact closure-conjugacy reduction showing that every positive B3 knot word
  with at most three linear syllables is already in the two-block theorem.
- [POSITIVE_B3_FOUR_ODD_BLOCK_CONJECTURE.md](POSITIVE_B3_FOUR_ODD_BLOCK_CONJECTURE.md):
  an explicit coefficientwise four-block strengthening with a 14,641-case
  exact parameter-box check and no claim of an unbounded proof.
- [PETALUMA_FINITE_TYPE_SCOPE_AUDIT.md](PETALUMA_FINITE_TYPE_SCOPE_AUDIT.md):
  source audit separating published `c2`/`v3` moments from the genuinely open
  every-order limiting-law program.
- [POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md](POSITIVE_B3_SUBCLASS_NOVELTY_AUDIT.md):
  source, citation-graph, formula-equivalence, and independent-algebra audit
  separating exact correctness from literature novelty for T58, T59, and the
  Conway-bound obstruction.
- [PARDON_LEE_TROPICAL_COMPLEXITY.md](PARDON_LEE_TROPICAL_COMPLEXITY.md):
  exact Lee/Alexander profiles for the proved positive-B3 families, the
  canonical cable Newton/Minkowski formula, Pardon's distortion boundary, and
  a topology-cell sequential-convexification roadmap.
- [STANDARD_TORUS_B3_DISTORTION_BOUND.md](STANDARD_TORUS_B3_DISTORTION_BOUND.md):
  a radii-uniform proof that every displayed standard torus-of-revolution
  embedding of `T(3,n)` has distortion at least `pi n/4`, with the
  arbitrary-embedding boundary kept explicit.
- [C50_STANDARD_TORUS_NOVELTY_AUDIT.md](C50_STANDARD_TORUS_NOVELTY_AUDIT.md):
  source-by-source separation of Hill's fixed-`p` expectation, Pardon's known
  standard-embedding order, and T62's explicit radii-uniform formulas.
- [ARNOLD_GEOMETRIC_READING_OF_PARDON.md](ARNOLD_GEOMETRIC_READING_OF_PARDON.md):
  action/sweepout reinterpretation of Pardon's integral geometry, including
  T63's exact axis-action bound and standard `T(p,q)` corollary.
- [C50_GPU_AMBIENT_ISOTOPY_PILOT.md](C50_GPU_AMBIENT_ISOTOPY_PILOT.md):
  bounded CUDA search over explicit topology-preserving ambient shears,
  aspect-ratio controls, and four-times-denser winner reevaluation.
- [C50_GPU_ADAPTIVE_RESOLUTION_STUDY.md](C50_GPU_ADAPTIVE_RESOLUTION_STUDY.md):
  checkpointed CUDA continuation through `q=49`, with adaptive resolution
  audits that separate stable upper candidates from grid artifacts.
- [DAUBECHIES_BERTOZZI_BRAID_QUANTUM_FRAMEWORK.md](DAUBECHIES_BERTOZZI_BRAID_QUANTUM_FRAMEWORK.md):
  compactly supported D4 braid descriptors, a cycle-spun
  wavelet-Ginzburg-Landau control energy, and Fibonacci-anyon compilation
  gates with an explicit non-invariance fixture.
- [IMAGINARY_GEOMETRY_MULTISCALE_BRAID_FRAMEWORK.md](IMAGINARY_GEOMETRY_MULTISCALE_BRAID_FRAMEWORK.md):
  the discrete/continuum boundary for GFF flow visualizations, an exact
  clearance certificate for multiscale pair winding, and a CUDA refinement
  audit that never promotes mollified ODE paths to SLE.
- [DEHN_TWIST_ACTOR_MAPPING_CLASS_FRAMEWORK.md](DEHN_TWIST_ACTOR_MAPPING_CLASS_FRAMEWORK.md):
  ordered Dehn-twist mailboxes, the exact genus-one mapping-class action, a
  goroutine/CUDA control-data-plane split, and the representation's central
  kernel boundary.
- [DEHN_TWIST_DWELL_BLOCK_THEOREM.md](DEHN_TWIST_DWELL_BLOCK_THEOREM.md):
  the exact `trace=2-ab` two-block phase diagram, repository motif
  classifications, and the balanced opposite-sign dwell optimum.
- [DEHN_TWIST_ITERATE_GROWTH_THEOREM.md](DEHN_TWIST_ITERATE_GROWTH_THEOREM.md):
  exact linear-versus-exponential homology growth for the parabolic `1122`
  and hyperbolic `11 -2 -2` fixtures.
- [DEHN_TWIST_GEOMETRIC_LEARNING_THEOREM.md](DEHN_TWIST_GEOMETRIC_LEARNING_THEOREM.md):
  the exact equivariant-layer restriction, lossless anchored-trace encoder,
  faithful matrix-plus-exponent B3 signature, and additive-holonomy
  obstruction.
- [VISUAL_EVIDENCE_POLICY.md](VISUAL_EVIDENCE_POLICY.md):
  the generation, threshold, provenance, analysis, and limitation gate for
  every 2D or 3D figure used as supporting evidence.
- [DIAGRAMMATIC_CONJECTURE_MINING.md](DIAGRAMMATIC_CONJECTURE_MINING.md):
  image-first extraction gates for published knot projections, beginning with
  hard unknot diagrams and exact Regina fixtures.
- [FABLE_INDEPENDENT_REPLICATION_TASK.md](FABLE_INDEPENDENT_REPLICATION_TASK.md):
  blind two-phase review protocol for the image-to-Gauss and Regina claims.
- [ISING_BOLTZMANN_WINDING_KINETICS.md](ISING_BOLTZMANN_WINDING_KINETICS.md):
  exact Ising parity transforms, the marked-Poisson kinetic baseline, and
  open overlap-marked collision-history conjectures.
- [MCSHANE_PROBABILITY_AND_MATRIX_MODELS.md](MCSHANE_PROBABILITY_AND_MATRIX_MODELS.md):
  the conditional McShane measure, its exact Weil-Petersson-annealed length
  law, trace/Markoff moment threshold, and the matrix-loop-equation bridge.
- [MCSHANE_NOVELTY_AUDIT.md](MCSHANE_NOVELTY_AUDIT.md):
  specialist-facing literature audit separating known results, immediate
  corollaries, elementary observations, and unresolved research questions.
- [FORMALIZATION_BLUEPRINT.md](FORMALIZATION_BLUEPRINT.md):
  proof-assistant targets and the external supervision checklist.
- [CONJECTURES.md](CONJECTURES.md): statements, evidence, and falsifiers.
- [conjectures.csv](conjectures.csv): machine-readable conjecture registry.
- [PROOF_STATUS.md](PROOF_STATUS.md): proof and evidence ledger.
- [results/knot_idea_registry_audit/KNOT_IDEA_REGISTRY_AUDIT.md](results/knot_idea_registry_audit/KNOT_IDEA_REGISTRY_AUDIT.md):
  cross-artifact schema, ID, status, and literature-rank integrity audit.
- [MEANDER_CROSSING_DIRECTION_AUDIT.md](MEANDER_CROSSING_DIRECTION_AUDIT.md):
  separates the literal and contextually intended directions of
  Owad--Tsvietkova Question 4.8 before any Catalan enumeration.
- [proofs/README.md](proofs/README.md): exact arguments and automation limits.
- [results/README.md](results/README.md): generated finite-check results.
- [results/CONTROLLED_BRAID_SANDBOX_RESULTS.md](results/CONTROLLED_BRAID_SANDBOX_RESULTS.md):
  generated finite control and Brownian-bridge results.
- [results/CONTROL_ENERGY_RESULTS.md](results/CONTROL_ENERGY_RESULTS.md):
  generated exact control-energy and bridge-action checks.
- [results/MOVING_WELL_BRAID_RESULTS.md](results/MOVING_WELL_BRAID_RESULTS.md):
  generated clock topology, quartic-well, splay-stability, energy, and
  quotient checks.
- [results/BROWNIAN_WINDING_BRIDGE_RESULTS.md](results/BROWNIAN_WINDING_BRIDGE_RESULTS.md):
  generated angular-mode proxy, circle-winding, and twisted-generator checks.
- [results/fourier_winding_certificate/FOURIER_WINDING_CERTIFICATE_REPORT.md](results/fourier_winding_certificate/FOURIER_WINDING_CERTIFICATE_REPORT.md):
  36,864 CUDA truncation comparisons testing the clearance certificate and
  the invalid maximum-radius shortcut.
- [results/braid_zero_shot_coordination/BRAID_ZERO_SHOT_COORDINATION_REPORT.md](results/braid_zero_shot_coordination/BRAID_ZERO_SHOT_COORDINATION_REPORT.md):
  exact convention enumeration and 131,072-pair CUDA protocol adaptation
  results for the signed local-B3 action alphabet.
- [results/NONLINEAR_WINDING_PERTURBATION_RESULTS.md](results/NONLINEAR_WINDING_PERTURBATION_RESULTS.md):
  deterministic checks of nonlinear reweighting bounds, Cauchy-cell tails,
  and the quartic-OU score.
- [results/OVERLAP_ANGULAR_CLOCK_RESULTS.md](results/OVERLAP_ANGULAR_CLOCK_RESULTS.md):
  deterministic formula checks for the overlap clock and cap bounds.
- [results/DISCRIMINANT_ANGULAR_CLOCK_RESULTS.md](results/DISCRIMINANT_ANGULAR_CLOCK_RESULTS.md):
  deterministic normalization checks for the discriminant clock and braid
  tail.
- [results/ISING_BOLTZMANN_RESULTS.md](results/ISING_BOLTZMANN_RESULTS.md):
  exact finite Walsh-inversion and compound-Poisson fixtures.
- [results/literature_diagram_automation/LITERATURE_DIAGRAM_AUTOMATION_REPORT.md](results/literature_diagram_automation/LITERATURE_DIAGRAM_AUTOMATION_REPORT.md):
  full pixel-to-Gauss reconstruction for D28 and D43, an explicit two-sequence
  raster ambiguity for PZ78 resolved by Regina classical realizability, and
  independent solid-torus checks.
- [results/literature_diagram_benchmark/LITERATURE_DIAGRAM_EXTRACTION_BENCHMARK.md](results/literature_diagram_benchmark/LITERATURE_DIAGRAM_EXTRACTION_BENCHMARK.md):
  in-sample image-first calibration over all 21 coded figures in the
  hard-unknot paper, including exact matches and declared unsupported styles.
- [results/TWIST_PROJECTION_FINGERPRINT_RESULTS.md](results/TWIST_PROJECTION_FINGERPRINT_RESULTS.md):
  exact obstruction showing that naive independent winding-product scores are
  diagram scores rather than rational-tangle invariants.
- [results/LITERATURE_CONJECTURE_MINING_V2_REPORT.md](results/LITERATURE_CONJECTURE_MINING_V2_REPORT.md):
  primary-source conjecture audit and the exact bounded positive-B3
  coefficient-positivity result.
- [results/positive_b3_coefficient_positivity/POSITIVE_B3_COEFFICIENT_POSITIVITY_REPORT.md](results/positive_b3_coefficient_positivity/POSITIVE_B3_COEFFICIENT_POSITIVITY_REPORT.md):
  exhaustive exact check of Dunfield--Tiozzo Conjecture 7.10 through positive
  word length 20.
- [results/conway_bound_obstruction/CONWAY_BOUND_OBSTRUCTION_REPORT.md](results/conway_bound_obstruction/CONWAY_BOUND_OBSTRUCTION_REPORT.md):
  exact trefoil-sum family showing why a proof of C47 must use
  three-strand-specific structure.
- [results/positive_b3_two_block/POSITIVE_B3_TWO_BLOCK_THEOREM_CHECK.md](results/positive_b3_two_block/POSITIVE_B3_TWO_BLOCK_THEOREM_CHECK.md):
  exact regression table comparing the two-block closed formula with direct
  polynomial Burau calculations.
- [results/positive_b3_torus_family/POSITIVE_B3_TORUS_FAMILY_THEOREM_CHECK.md](results/positive_b3_torus_family/POSITIVE_B3_TORUS_FAMILY_THEOREM_CHECK.md):
  exact regression table for the positive B3 torus-family determinant and
  Lucas formulas.
- [results/positive_b3_four_odd_block/POSITIVE_B3_FOUR_ODD_BLOCK_CHECK.md](results/positive_b3_four_odd_block/POSITIVE_B3_FOUR_ODD_BLOCK_CHECK.md):
  exhaustive exact four-parameter check of C68 on
  `0<=a,b,c,d<=10`.
- [results/positive_b3_subclass_novelty/positive_b3_subclass_novelty_classifications.csv](results/positive_b3_subclass_novelty/positive_b3_subclass_novelty_classifications.csv):
  machine-readable conservative novelty labels.
- [results/positive_b3_subclass_novelty/positive_b3_subclass_literature_search_log.csv](results/positive_b3_subclass_novelty/positive_b3_subclass_literature_search_log.csv):
  primary-source and citation-follow-up search record.
- [results/pardon_tropical_complexity/PARDON_TROPICAL_COMPLEXITY_REPORT.md](results/pardon_tropical_complexity/PARDON_TROPICAL_COMPLEXITY_REPORT.md):
  exact bounded regression tables for the T60 positive-B3 profile and T61
  canonical cable Newton identity.
- [results/standard_torus_b3_distortion/STANDARD_TORUS_B3_DISTORTION_CHECK.md](results/standard_torus_b3_distortion/STANDARD_TORUS_B3_DISTORTION_CHECK.md):
  closed-form regression table for the restricted T62 standard-embedding
  bound.
- [results/arnold_action_distortion/ARNOLD_ACTION_DISTORTION_CHECK.md](results/arnold_action_distortion/ARNOLD_ACTION_DISTORTION_CHECK.md):
  110-row regression table for T63's action, diameter, and uniform
  standard-torus formulas.
- [results/c50_gpu_isotopy_pilot/C50_GPU_ISOTOPY_SEARCH_REPORT.md](results/c50_gpu_isotopy_pilot/C50_GPU_ISOTOPY_SEARCH_REPORT.md):
  CUDA pilot results for `T(3,q)` at `q=4,7,10,13`, with analytic isotopy
  control and 2048-point reevaluation.
- [results/c50_gpu_resolution_study/c50_gpu_resolution_study.csv](results/c50_gpu_resolution_study/c50_gpu_resolution_study.csv):
  adaptively selected machine-readable CUDA results through `q=49`, retaining
  each candidate's optimization and validation resolution.
- [results/braid_wavelet_quantum_pilot/DAUBECHIES_BERTOZZI_BRAID_PILOT_REPORT.md](results/braid_wavelet_quantum_pilot/DAUBECHIES_BERTOZZI_BRAID_PILOT_REPORT.md):
  exhaustive CUDA wavelet census and fixed-length Fibonacci-anyon gate
  compilation probe.
- [results/imaginary_geometry_multiscale_audit/IMAGINARY_GEOMETRY_MULTISCALE_AUDIT.md](results/imaginary_geometry_multiscale_audit/IMAGINARY_GEOMETRY_MULTISCALE_AUDIT.md):
  nested-cutoff CUDA audit of mollified periodic-GFF ODE trajectories,
  including exact clearance certificates and explicit non-SLE labels.
- [results/imaginary_geometry_clearance_sensitivity/CUDA_CLEARANCE_SENSITIVITY_REPORT.md](results/imaginary_geometry_clearance_sensitivity/CUDA_CLEARANCE_SENSITIVITY_REPORT.md):
  13,824-row paired CUDA test showing that a pooled fine-scale susceptibility
  score is largely parameter-confounded after within-refinement
  stratification.
- [results/dehn_twist_actor_pilot/DEHN_TWIST_ACTOR_PILOT_REPORT.md](results/dehn_twist_actor_pilot/DEHN_TWIST_ACTOR_PILOT_REPORT.md):
  exact relation fixtures and a bounded actor census of all signed B3 words
  of length 10 in the genus-one mapping-class shadow.
- [results/dehn_twist_dwell_blocks/DEHN_TWIST_DWELL_BLOCK_REPORT.md](results/dehn_twist_dwell_blocks/DEHN_TWIST_DWELL_BLOCK_REPORT.md):
  exact two-block motif table, 1,024-row exponent regression, and
  fixed-dwell-budget stretch optima.
- [results/dehn_twist_visual_evidence/DEHN_TWIST_VISUAL_EVIDENCE_REPORT.md](results/dehn_twist_visual_evidence/DEHN_TWIST_VISUAL_EVIDENCE_REPORT.md):
  an exact 2D trace phase diagram and provenance-gated 3D torus illustration
  of parabolic versus hyperbolic Dehn-twist iterate growth.
- [results/dehn_twist_geometric_learning/DEHN_TWIST_GEOMETRIC_LEARNING_REPORT.md](results/dehn_twist_geometric_learning/DEHN_TWIST_GEOMETRIC_LEARNING_REPORT.md):
  exact geometric-learning feature fixtures and the bounded
  additive-versus-nonabelian-holonomy analogy.
- [results/almost_periodic_braid_shadows/ALMOST_PERIODIC_BRAID_SHADOW_REPORT.md](results/almost_periodic_braid_shadows/ALMOST_PERIODIC_BRAID_SHADOW_REPORT.md):
  exact finite-field calibration and the nonabelian boundary for Wigderson
  almost-periodicity applied to block pair-winding shadows.
- [results/braid_padic_sofic/BRAID_PADIC_SOFIC_REPORT.md](results/braid_padic_sofic/BRAID_PADIC_SOFIC_REPORT.md):
  exact prime-power congruence distances, finite-model size bounds, and the
  standard-derived ultrametric/sofic consequence of the faithful B3 signature.
- [results/alternation_randomness_interpolation/ALTERNATION_RANDOMNESS_REPORT.md](results/alternation_randomness_interpolation/ALTERNATION_RANDOMNESS_REPORT.md):
  exact factorial-correlation and maximum-entropy analysis of the archived
  alternation-to-randomness schedule.
- [results/stochastic_resonance_almost_periodic/STOCHASTIC_RESONANCE_BOHR_REPORT.md](results/stochastic_resonance_almost_periodic/STOCHASTIC_RESONANCE_BOHR_REPORT.md):
  analytic finite-Bohr response, noise-optimum fixtures, and the rigorous
  boundary to published infinite-dimensional stochastic resonance.
- [PROBABILISTIC_KNOT_MODEL_BOUNDARIES.md](PROBABILISTIC_KNOT_MODEL_BOUNDARIES.md):
  separates random shadows, random braid words, random polygons, and
  Brownian matrix-eigenvalue braids, with a representation-character method
  for certifying that two induced braid laws differ.
- [results/polygonal_distortion_stability/POLYGONAL_DISTORTION_STABILITY_REPORT.md](results/polygonal_distortion_stability/POLYGONAL_DISTORTION_STABILITY_REPORT.md):
  T73 analytic near/far bounds for regular polygonal approximation around
  Pardon's still-open rectifiable-versus-PL distortion question.
- [results/projective_character_shadows/PROJECTIVE_CHARACTER_SHADOW_REPORT.md](results/projective_character_shadows/PROJECTIVE_CHARACTER_SHADOW_REPORT.md):
  T74 exact finite-character lower bounds separating selected braid laws
  that pair winding cannot distinguish.
- [results/yablo_tail_dependencies/YABLO_TAIL_DEPENDENCY_REPORT.md](results/yablo_tail_dependencies/YABLO_TAIL_DEPENDENCY_REPORT.md):
  T75 finite-horizon fixed points, prefix incompatibility, and the failed
  infinite limit from Yablo's tail-dependency construction.
- [results/alexander_nakayama_congruence/ALEXANDER_NAKAYAMA_REPORT.md](results/alexander_nakayama_congruence/ALEXANDER_NAKAYAMA_REPORT.md):
  T76 augmentation-tower vanishing and exact non-augmentation
  Alexander-module support fixtures.
- [results/braid_language_learning/BRAID_LANGUAGE_LEARNING_REPORT.md](results/braid_language_learning/BRAID_LANGUAGE_LEARNING_REPORT.md):
  T77 finite-shadow Gold-text stabilization and finite-class PAC fixtures.
- [results/winding_superconcentration/WINDING_SUPERCONCENTRATION_REPORT.md](results/winding_superconcentration/WINDING_SUPERCONCENTRATION_REPORT.md):
  T78 exact exchangeable winding-variance fixtures and the boundary to C58.
- [results/berkovich_alexander/BERKOVICH_ALEXANDER_REPORT.md](results/berkovich_alexander/BERKOVICH_ALEXANDER_REPORT.md):
  T79 exact open-augmentation-disc Gauss-norm fixtures.
- [results/circular_dyson_path_boundary/CIRCULAR_DYSON_PATH_BOUNDARY_REPORT.md](results/circular_dyson_path_boundary/CIRCULAR_DYSON_PATH_BOUNDARY_REPORT.md):
  T80-T82 exact endpoint and Delaunay erasure witnesses with literature
  boundaries for C59-C60.
- [results/twin_prime_torus_knots/TWIN_PRIME_TORUS_KNOT_REPORT.md](results/twin_prime_torus_knots/TWIN_PRIME_TORUS_KNOT_REPORT.md):
  T83-T84 exact torus-knot arithmetic fixtures and the C61 boundary.
- [results/zdd_braid_families/ZDD_BRAID_FAMILY_REPORT.md](results/zdd_braid_families/ZDD_BRAID_FAMILY_REPORT.md):
  T85-T88 ZDD bounds, exact generation, FIFO/LIFO retention, and held-out
  variable-order selection.
- [results/braid_bellman/BRAID_BELLMAN_REPORT.md](results/braid_bellman/BRAID_BELLMAN_REPORT.md):
  T89 hard/soft Bellman fixtures and independent ZDD count agreement.
- [results/hjb_shock_boundary/HJB_SHOCK_BOUNDARY_REPORT.md](results/hjb_shock_boundary/HJB_SHOCK_BOUNDARY_REPORT.md):
  T90 classical HJB failure and distributional entropy-shock continuation.
- [REVIEW.md](REVIEW.md): external proof-review checklist.
- `src/braid_stats.py`: exact word operations and canonical spectral-loop fixtures.
- `src/controlled_braids.py`: finite target synthesis and bridge perturbations.
- `src/braid_wavelets.py`: exact periodic D4 transforms, cycle-spun braid
  descriptors, wavelet multiwell energies, and Fibonacci B3 matrices.
- `src/imaginary_geometry_multiscale.py`: shared-realization spectral GFF
  proxies, batched mollified-flow integration, pair winding, and exact
  adjacent-scale clearance certificates, plus frozen-path increment
  sensitivity diagnostics.
- `src/dehn_twist_actors.py`: primitive-curve symplectic transvections,
  ordered actor mailboxes, exact 2x2 batch arithmetic, and a Python
  arbitrary-precision oracle.
- `src/dehn_twist_dwell.py`: exact two-block matrices, modular trace type,
  stretch factor, entropy, and fixed-budget optimizer.
- `src/dehn_twist_visual_evidence.py`: exact homology iterates, closed growth
  fixtures, and sampled standard-torus curves for reproducible figures.
- `src/dehn_twist_geometric_learning.py`: exact equivariant channel maps,
  anchored trace features, exponent repair, and additive-ledger fixtures.
- `src/almost_periodic_braid_shadows.py`: exact finite-field convolution and
  block pair-winding shadow utilities.
- `src/braid_padic_sofic.py`: exact prime-power signatures, congruence depth,
  and rational B3 ultrametric distances.
- `src/alternation_randomness_interpolation.py`: exact symmetric binary path
  probabilities, correlations, entropy, and KL formulas.
- `src/stochastic_resonance_almost_periodic.py`: analytic two-state response
  and unique single-frequency noise-optimum formulas.
- `src/alexander_nakayama.py`: exact finite-field Alexander-module support
  calculations.
- `src/braid_language_learning.py`: finite-shadow Gold and PAC learning
  fixtures.
- `src/winding_superconcentration.py`: exact exchangeable second-moment
  identities for winding observables.
- `src/berkovich_alexander.py`: exact Laurent expansion and Berkovich
  augmentation-disc certificates.
- `src/circular_dyson_path_boundary.py`: exact endpoint-rank and
  kinetic-Delaunay braid-erasure witnesses.
- `src/twin_prime_torus_knots.py`: exact `T(2,n)` Alexander, determinant,
  crossing-number, and twin-prime fixtures.
- `src/zdd_braid_families.py`: reduced ordered ZDD construction and direct
  finite-automaton compilation.
- `src/dependency_ordering.py`: exact FIFO/LIFO retention costs.
- `src/braid_bellman.py`: hard and entropy-regularized finite Bellman
  recursions.
- `src/hjb_shock_boundary.py`: exact HJB/Burgers shock fixture.
- `scripts/check_finite_claims.py`: bounded proof and regression checks.
- `scripts/run_controlled_braid_sandbox.py`: bounded control experiment.
- `scripts/check_control_energy_claims.py`: exact rational control checks.
- `scripts/check_moving_well_claims.py`: nonlinear-well and clock-braid
  symbolic fixture checks.
- `scripts/check_winding_bridge_claims.py`: Cotler angular-mode Skellam proxy,
  circle discrete-Gaussian winding, and twisted-generator checks.
- `scripts/run_fourier_winding_certificate_gpu.py`: bounded CUDA stress test
  for finite-Fourier winding preservation under a certified clearance gate.
- `scripts/run_braid_zero_shot_coordination_gpu.py`: bounded CUDA cross-play
  and online convention-learning experiment over four signed B3 actions.
- `scripts/check_nonlinear_winding_perturbations.py`: bounded Gibbs,
  Cauchy-cell tail, and quartic-OU regression fixtures.
- `scripts/check_overlap_angular_clock_claims.py`: deterministic T51-T53
  overlap-clock fixtures.
- `scripts/check_ising_boltzmann_claims.py`: finite T54-T55 character and
  marked-encounter fixtures.
- `scripts/check_almost_periodic_braid_shadows.py`: T69 finite-field
  calibration and nonabelian-boundary fixtures.
- `scripts/check_braid_padic_sofic.py`: T70 congruence-distance and
  finite-model fixtures.
- `scripts/check_alternation_randomness_interpolation.py`: T71 exact schedule
  and entropy fixtures.
- `scripts/check_stochastic_resonance_almost_periodic.py`: T72 analytic
  response and noise-optimum fixtures.
- `scripts/check_polygonal_distortion_stability.py`: T73 regularity-envelope
  fixtures for the Pardon polygonal-distortion boundary.
- `scripts/check_projective_character_shadows.py`: T74 exact finite
  projective-character distribution certificates.
- `scripts/check_yablo_tail_dependencies.py`: T75 exact finite/infinite
  tail-dependency compatibility fixtures.
- `scripts/check_alexander_nakayama.py`: T76 exact finite-field
  Alexander-Nakayama support fixtures.
- `scripts/check_braid_language_learning.py`: T77 finite-shadow learning
  fixtures.
- `scripts/check_winding_superconcentration.py`: T78 exact exchangeable
  covariance fixtures.
- `scripts/check_berkovich_alexander.py`: T79 exact non-Archimedean
  augmentation-disc fixtures.
- `scripts/check_circular_dyson_path_boundary.py`: T80-T82 endpoint-rank,
  Brownian-winding-scope, and Delaunay-erasure fixtures.
- `scripts/check_twin_prime_torus_knots.py`: finite T83 twin-prime
  translation fixtures.
- `scripts/check_zdd_braid_families.py`: T85 finite-shadow ZDD fixtures.
- `scripts/check_dependency_ordering.py`: T87 FIFO/LIFO fixtures.
- `scripts/check_zdd_model_selection.py`: T88 calibration/holdout
  variable-order audit.
- `scripts/check_braid_bellman.py`: T89 ZDD/Bellman partition check.
- `scripts/check_hjb_shock_boundary.py`: T90 viscosity/distributional
  boundary fixture.
- `tests/`: deterministic unit tests.

## Reproduce

Only the Python standard library is required.

```bash
python -m unittest discover -s tests -v
python scripts/check_finite_claims.py --max-word-length 8 --write-results
python scripts/run_controlled_braid_sandbox.py --trials 500 --write-results
python scripts/check_control_energy_claims.py --max-word-length 7 --write-results
python scripts/check_moving_well_claims.py --write-results
python scripts/check_winding_bridge_claims.py --write-results
python scripts/check_nonlinear_winding_perturbations.py
python scripts/check_overlap_angular_clock_claims.py
python scripts/check_discriminant_angular_clock_claims.py
python scripts/check_ising_boltzmann_claims.py
python scripts/check_twist_projection_fingerprints.py
python scripts/check_pardon_tropical_profiles.py
py -3.12 gpu_dehn_twist_actor_pilot.py
python scripts/check_dehn_twist_dwell_blocks.py
python scripts/generate_dehn_twist_visual_evidence.py
python scripts/check_dehn_twist_geometric_learning.py
python scripts/check_alexander_nakayama.py
python scripts/check_braid_language_learning.py
python scripts/check_winding_superconcentration.py
python scripts/check_berkovich_alexander.py
python scripts/check_circular_dyson_path_boundary.py
python scripts/check_twin_prime_torus_knots.py --limit 100000
python scripts/check_zdd_braid_families.py
python scripts/check_dependency_ordering.py
python scripts/check_zdd_model_selection.py
python scripts/check_braid_bellman.py
python scripts/check_hjb_shock_boundary.py
```

The literature-diagram branch additionally requires Poppler, NumPy, OpenCV,
and the WSL Regina environment:

```bash
python -m pip install -r requirements-diagram-automation.txt
python scripts/check_literature_diagram_fixtures.py
```

It downloads or accepts the arXiv source bundle, renders vector figure PDFs,
and does not use caption text as its crossing detector input.

## What Is Actually New Here?

The configuration-space and discriminant-winding facts are classical. The
elementary word lemmas are also standard. The plausible research contribution
is the specific stochastic observable:

```text
Ginibre or locally nonnormal matrix path
    -> tracked local eigenvalue triple
    -> signed B3 word
    -> grammar and closure spectrum,
```

especially when conditioned jointly on spectral-pocket geometry and
eigenvector-overlap data. The present repository organizes that question; it
does not yet prove a new asymptotic law.

The control branch adds elementary but useful guarantees: every Artin word has
an explicit collision-free realization; fixed-endpoint tracking within half
the reference clearance preserves the full braid; and Brownian endpoint
pinning has a quantitative, non-unit fidelity bound. These are classical
control/topology sandbox results, not claims of fault-tolerant topological
quantum computation.

The follow-up energy layer shows that this simplest compiler is exactly
order-blind: at equal spacing, every length-`L` word executed in time `T` costs
`pi^2 L^2/(2T)`. It also identifies `Delta^2/(2T)` as the exact
Cameron-Martin action for exiting the sufficient half-clearance bridge tube.
Packet-order energy and actual braid-change large deviations remain open only
after this baseline is removed.

The nonlinear moving-well layer pursues the blog's earlier proposal to replace
Gaussian bridges by interacting measures on the circle. A feed-forward
quartic well has an exact autonomous co-moving Gibbs diffusion. Regular
phase-offset wells rotating like a clock realize the central full twist, with
every labelled pair winding together. This gives exact nontrivial topology but
also an exact negative result for random generation: a perfect B3 clock
reaches only `I` and `-I` in odd-prime Burau quotients. Rich nonabelian output
therefore requires phase slips, sequential dwell structure, or explicit
symmetry breaking. Controlled moving centers can compile any signed Artin word
exactly, but that T35 controllability result is not a stationary random-support
theorem; the autonomous claims remain C36-C40.

The Brownian-winding layer now corrects a foundational model boundary.
Cotler's normalized integer-order Bessel coefficients form a symmetric
Skellam law over angular Fourier modes, not over Brownian-loop winding
sectors. Yor's true point-puncture Brownian-lace winding law is a Cauchy
mixture with inverse-square tails and infinite variance. A Brownian bridge
confined to a circle instead has discrete-Gaussian deck-sector weights. A
periodic nonlinear well is governed by a twisted heat kernel, not
automatically by either closed form.

The nonlinear perturbation layer answers the blog's 2015 suggestion
symbolically. Exact conditional partition-function ratios describe the
perturbed winding law; bounded path energies give explicit likelihood, KL,
TV, and Taylor bounds; and a quartic OU drift has an explicit Girsanov radial
occupation score. These are exact deductions from standard machinery, not
claimed literature-new theorems. C42-C43 isolate the real open asymptotic
questions.

The overlap-clock layer turns the qualitative eigenvector warning into an
exact finite-dimensional statement. Before collision, pair angle is a
continuous local martingale whose quadratic variation is the
overlap-weighted inverse-square gap integral. Standard martingale inequalities
then show that substantial winding requires either a large clock or failure
of declared gap/overlap caps. Controlling that singular clock in a local
Ginibre regime remains open.

The discriminant follow-up packages all pairs into one exact scalar clock.
For circular complex matrix Brownian or OU dynamics, the discriminant angle
has a quadratic variation given by the full overlap matrix acting on the
Vandermonde logarithmic gradient. On a closed spectral loop, its winding is
the braid exponent sum, yielding a clock-capped exponential tail bound.
Yabuoku's reciprocal-Vandermonde martingale and overlap-dependent Brownian
time change are close prior art, so this is recorded only as an apparently
unrecorded synthesis pending specialist review, not as a new stochastic
Vandermonde theory. Conditioning a matrix diffusion to close changes its
drift, so the repository does not present the loop-event bound as a matrix
Brownian-bridge law.

The Ising-Boltzmann layer compresses pair winding in a different direction.
Ising signs recover the complete mod-two pair-winding law by finite Fourier
inversion, but they discard integer magnitude and nonabelian packet order.
Independent marked encounters obey an exact compound-Poisson master equation.
The new research question is whether overlap-marked near-discriminant
encounter histories converge to such a kinetic process after a justified
scaling. Deng-Hani-Ma's hard-sphere collision-history method motivates the
organization of tree and recollision histories; it does not prove the
Ginibre limit.

The McShane layer gives a second exact scalar law without simulation. On a
fixed punctured torus, normalized McShane summands define a probability measure
on simple geodesics. If the torus is first sampled from normalized
Weil-Petersson measure, the selected geodesic length has density
`(12/pi^2) l/(1+exp(l))`, with explicit zeta-valued moments. This is a
probability reformulation of McShane-Mirzakhani unfolding, not a claimed new
proof. Mirzakhani's generalized pants kernel becomes, after integration and
Laplace transform, the matrix-model recursion identified by Eynard and
Orantin. The claim-by-claim review in `MCSHANE_NOVELTY_AUDIT.md` finds no
defensible literature-new theorem in this branch. T43 is retained only as an
apparently unrecorded elementary corollary pending specialist review, and C41
is now a research question rather than a stated conjecture.

The holonomy branch replaces the informal phrase "continuous braid generator"
with three precise objects: a configuration-space diffusion generator, its
lift to a cover with braid-group deck labels, and KZ/Chen holonomy. A bounded
fixture verifies that second-level pair-log iterated integrals distinguish two
ordered pure-braid packets whose first-level pair winding agrees.

The arithmetic branch adds a second exact shadow. The reduced Burau
representation at `t=-1` maps B3 into `SL(2,Z)`. For a knot closure, its
determinant is `|2-trace(M)|`; powers of a braid packet therefore obey an exact
Cayley-Hamilton trace recurrence. This is a useful number-theoretic observable,
but a prime determinant is not a proof that the closure is a prime knot.

The symbolic block branch adds a third exact layer. A perturbation embedded
strictly through selected eigenvectors reduces to an autonomous `3 x 3`
spectral block; pure pair winding is an additive `Z^3` shadow but provably
forgets packet order; and winding is impossible when twice the perturbation
norm is smaller than the minimum active gap. Genuine influence from the
outside spectrum begins only after an off-block coupling is introduced, where
the Schur complement exposes an exact resolvent self-energy. A standard
finite-range-dependent CLT also settles the abstract additive pair-winding
limit under explicit stationarity, moment, and dependence assumptions; proving
that Ginibre-derived episodes satisfy such assumptions remains open.

The finite-quotient branch treats a braid as a random object to be compressed,
not necessarily closed and named as a knot. Reducing the Burau matrix modulo a
prime maps onto all of `SL(2,F_p)`. The lazy IID signed-letter baseline mixes
rapidly by congruence expansion, while the Ginibre-induced transition law
remains open. The exact amplitude threshold is stronger than a no-winding
claim: below it the complete braid is trivial, forcing an identity atom in
every quotient. Deterministic projection can expose or discard dependence but
cannot create entropy.

The Dehn-twist actor layer gives this arithmetic shadow a mapping-class and
systems interpretation. Primitive-curve twist messages act exactly on torus
homology, and synchronous mailbox order retains noncommutative information
that pair-winding totals lose. The exhaustive length-10 census is bounded
evidence about the implementation, not a group-growth theorem. The central
kernel fixture `(sigma1 sigma2)^6 -> I` is retained prominently: equal actor
states do not prove equal braids, mapping classes, or knot closures.

The two-block dwell corollary makes the motif consequence explicit. In the
modular homology shadow, `1122` is parabolic and `1222`, `-1112`, and `-1222`
are elliptic, whereas every nonzero opposite-sign two-block packet is
hyperbolic. At fixed absolute packet length, balanced opposite-sign dwell
maximizes the exact stretch factor. This is a grammar/mapping-class diagnostic,
not a knot-closure classification.

The selection-survivorship audit now exposes the validation funnel instead of
showing only the named-knot survivors. It reports the earliest available
validator denominator, one-component and multicomponent branches, confirmed
named rows, unresolved one-component rows, and the conditional Regina probe
decomposition. Eigen and tuned inputs are already reliability-filtered, so the
repository does not reinterpret their visible confirmation rates as
unconditional generator probabilities. See
`results/selection_survivorship_audit/SELECTION_SURVIVORSHIP_AUDIT.md`.

The sequential-depletion audit independently checks the residual-fraction swap
identity, extremal orders, log-majorization sandwich, nonlinear curvature
classification, precedence counterexample, and network context reversal. It
then applies the objective retrospectively to completed GPU timing groups.
Small-first minimizes the declared residual-fraction surrogate, but the report
does not reinterpret that algebraic fact as a wall-clock speedup. Heterogeneous
accelerator/host profiles exhibit state-dependent priority reversals, and the
focused timing set retains its 24.9x outlier. See
`results/sequential_depletion_experiment_audit/SEQUENTIAL_DEPLETION_EXPERIMENT_AUDIT.md`.
Independent Python and Kotlin scripts mirror the core numerical checks and use
paired common-random-number samples for the exponential
likelihood-ratio-order smoke test:

```text
python scripts/sequential_depletion_verification.py
kotlin scripts/sequential_depletion_verification.main.kts
```

These lightweight scripts are transcription/debugging checks, not substitutes
for the proofs or the repository's exact-rational Python audit.

The orthogonal-latent-regression note corrects a common dimensional mistake in
constrained random-effect models: an observation-level effect
`alpha in R^n` must use the left nullspace of the design matrix, so
`X.T @ alpha = 0`. The accompanying checker verifies the nullspace
parameterization, projection identities, fixed-effect recovery, and Gaussian
Gibbs moments. It is a methodological fixture, not a new posterior analysis of
the braid outputs. See `ORTHOGONAL_LATENT_REGRESSION_BOUNDARY.md`.

The Kelly/depletion boundary note records why the sequential-depletion theorem
is not a sports-betting rule. Kelly optimizes expected logarithmic wealth under
uncertain returns; deterministic log-depletion shocks telescope to an
order-independent endpoint even though the manuscript's raw fractional
surrogate remains order-sensitive. A model-error fixture also shows that a
small probability overestimate can turn an estimated full-Kelly stake into
negative true log growth. See `KELLY_DEPLETION_BOUNDARY.md`.

The moving-geometry note imports one disciplined lesson from
translation-surface dynamics: study a group action on a family of geometries,
not only motion in one fixed geometry. For planar braid configurations it
proves the exact boundary that a closed global `GL+(2,R)` frame loop contributes
only a central full twist. Noncentral grammar therefore requires local
deformation or discriminant monodromy. This is a standard-results corollary,
not an orbit-closure theorem. See `MODULI_FRAME_BRAID_TWIST.md`.

The NP-witness note connects finite braid languages to
Bellare-Goldreich-Petrank uniform generation. It separates exact uniformity
conditioned on success from generator failure and shows explicitly why
word-uniform sampling remains multiplicity-biased after projection to braid
or closure quotients. See `NP_WITNESS_BRAID_GENERATION_BOUNDARY.md`.

The research-priority aggregation note separates Arrow's ordinal impossibility
boundary from entropy-regularized cardinal allocation. A Condorcet fixture and
a Borda spoiler fixture show why reviewer rankings should not be silently
collapsed into one neutral order. A KKT calculation gives the Boltzmann
softmax rule for declared cardinal research scores, but the repository blocks
that allocation on the current queue because no cardinal priority scores have
been declared. The same note derives the exact one-step score improvement for
the fixed-score bandit SPMA update, while declining to transfer its published
convergence guarantees to nonstationary research assessment. It also records
the Dwork-Roth exponential mechanism as a private Boltzmann selector when
utility sensitivity and a privacy budget are declared. See
`ARROW_BOLTZMANN_RESEARCH_PRIORITY_BOUNDARY.md`.

The queueing boundary then separates budget allocation from execution order.
For finite known jobs it records Smith's weighted-completion rule; for
stochastic FCFS work it records the Pollaczek-Khinchine second-moment penalty
and checks it with seeded event-driven simulations. The note distinguishes a
measure-theoretic event from a simulation event and does not transfer
single-server size-aware optimality to unknown-size or multiserver workloads.
It also treats workload uncertainty as a measure on service-time measures and
separates a frozen random environment from a jobwise mixture law.
See `QUEUEING_RESEARCH_ALLOCATION_BOUNDARY.md`.

The C50 LDA covariate branch treats each completed extended-`q` optimization
as a bag of discretized configuration and learned-parameter tokens. Topic
count is selected by leave-one-`q`-out perplexity. Because topic proportions
lie on a simplex, the branch uses ILR coordinates before regularized
Mahalanobis analysis and keeps geometric outcomes out of topic construction.
The resulting topics and outliers are descriptive and do not alter C50. See
`LDA_SIMPLEX_MAHALANOBIS_BOUNDARY.md`.

The liquid-neural-control note evaluates a third-party LTC/CfC implementation
without adopting it as a dependency. A continuous-time network may be useful
as an adaptive proposal policy for dwell, drift, or well parameters, but it
does not certify clearance, endpoint closure, or braid type. Those checks stay
in a separate deterministic assurance layer. See
`LIQUID_NEURAL_BRAID_CONTROL_BOUNDARY.md`.

The Four Color/Goemans conflict audit isolates one exact conditional transfer:
a planar conflict graph admits four conflict-free rounds, and a
nonnegative-weight color class carries at least one quarter of the total
weight. Exact `K3`, `C4`, `K4`, and nonplanar `K5` fixtures enforce the scope
boundary. The underlying flow network or knot projection being planar does
not make an arbitrary route- or patch-conflict graph planar. The reported
July 2026 Goemans counterexample remains an unreviewed external candidate and
was not imported or independently certified. See
`results/four_color_goemans_conflicts/FOUR_COLOR_GOEMANS_CONFLICT_AUDIT.md`.

The Weyl-loop audit maps the experimentally reported geometric linking vector
`(2,2,2)` in the Brillouin three-torus to the repository's existing pure-B3
pair-winding layer. The central closure `T(3,6)` has the same signed pair
shadow, while multiplication by a nontrivial zero-shadow commutator preserves
that vector and changes the exact `SL(2,Z)` braid shadow. This makes the
material a useful physical calibration without identifying its essential
`T^3` link with an ordinary torus link. See
`results/weyl_loop_linking_shadow/WEYL_LOOP_LINKING_BRAID_SHADOW_AUDIT.md`.

## Research Discipline

- A matrix Ginibre process is not silently replaced by Ginibre interacting
  Brownian motion.
- Eigenvalue gaps are not assumed to determine nonnormal dynamics without
  overlap information.
- Braid exponent sum is not treated as a complete braid or knot invariant.
- Motif enrichment is not treated as a knot invariant.
- Pocket selection must be evaluated out of sample.
- Candidate topology labels remain separate from confirmed names.
