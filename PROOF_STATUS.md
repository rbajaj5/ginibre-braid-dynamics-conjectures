# Proof Status

| ID | Claim | Status | Evidence |
| --- | --- | --- | --- |
| T0 | A simple-spectrum complex matrix loop defines a spectral braid | `standard_theorem` | `pi_1(UConf_n(C)) = B_n` |
| T1 | Discriminant winding equals braid exponent sum | `proved_exact` | Generator calculation plus homomorphism property |
| T2 | Conjugation-invariant path law gives mirror-symmetric braid law | `proved_exact` | Pushforward of path-law symmetry under equivariant extraction |
| T3 | Level-two pair-log signature detects canonical packet order | `proved_exact` | Chen concatenation; bounded numerical regression |
| T4 | B3 has the displayed `SL(2,Z)` modular shadow | `standard_theorem` | Generator matrices and full twist checked exactly |
| T5 | B3 knot determinant equals `|2-trace(rho_-1(beta))|` | `standard_theorem` | Reduced Burau-Alexander formula plus `det(I-M)=2-tr(M)` |
| T6 | One-component B3 closures have odd determinant shadow | `proved_exact` | Reduction modulo two and `SL(2,F_2)=S3` |
| T7 | Traces of repeated braid packets obey a second-order recurrence | `proved_exact` | Cayley-Hamilton |
| T8 | Two-bridge knots are prime and have determinant equal to the Schubert numerator | `standard_theorem` | Schubert classification and double branched cover |
| T9 | An invariant three-dimensional perturbation reduces exactly to its active block | `proved_exact` | Unitary change to the eigenvector basis |
| T10 | Pure B3 pair winding is an additive integer vector | `standard_theorem` | Pure-braid abelianization plus exact label tracking |
| T11 | Pair winding does not detect packet order | `proved_exact` | Equal winding vectors and unequal Burau matrices for `1122` and `2211` |
| T12 | The local braid is trivial below the gap-normalized amplitude threshold | `proved_exact` | Bauer-Fike enclosure plus contraction inside disjoint spectral disks |
| T13 | Weak off-block coupling enters through a resolvent self-energy | `proved_exact` | Schur-complement determinant identity |
| T14 | Stationary finite-range-dependent pair-winding episodes obey a multivariate CLT | `standard_theorem` | Hoeffding-Robbins plus Cramer-Wold |
| T15 | The modular Burau image is all of `SL(2,F_p)` | `proved_exact` | Upper and lower elementary matrices generate `SL(2,F_p)` |
| T16 | The lazy IID quotient walk converges to uniform | `proved_exact` | Irreducible aperiodic doubly stochastic finite chain |
| T17 | The IID quotient baseline has logarithmic mixing time | `standard_theorem` | Bourgain-Gamburd uniform expansion |
| T18 | Deterministic braid projections cannot increase min-entropy | `proved_exact` | Data processing for maximum point mass |
| T19 | Small-amplitude drivers force an identity atom in every quotient | `proved_exact` | Probabilistic corollary of T12 |
| T20 | Every signed Artin word has an explicit collision-free point-path realization | `proved_exact` | Concatenated semicircle generator paths |
| T21 | Every modular Burau state has a shortest finite control word | `proved_exact` | T15 plus finite Cayley-graph breadth-first search |
| T22 | A fixed-endpoint path inside half the reference clearance has the same braid | `proved_exact` | Collision-free straight-line homotopy |
| T23 | First-order tracking preserves the braid when `2D/k<Delta` | `proved_exact` | Variation of constants plus T22 |
| T24 | Independent planar Brownian bridges obey the stated target-fidelity lower bound | `standard_theorem` | Brownian-bridge supremum tail, union bound, and T22 |
| T25 | The canonical compiler has the stated energy and optimal timing | `proved_exact` | Primitive semicircle energy plus Cauchy-Schwarz |
| T26 | Shortest quotient words minimize equal-spacing canonical compiler energy | `proved_exact` | T21 plus strict length monotonicity from T25 |
| T27 | The minimum pinned-bridge radius-`r` exit action is `2r^2/T` | `proved_exact` | Two-interval Cauchy-Schwarz bound and midpoint tent path |
| T28 | The small-noise pinned-bridge tube-exit exponent is `-2r^2/T` | `standard_theorem` | Schilder LDP, contraction to bridges, and T27 |
| T29 | Feed-forward moving wells reduce exactly to autonomous co-moving gradient diffusions | `proved_exact` | Ito translation and stationary Fokker-Planck substitution |
| T30 | The radial quartic well has the stated deterministic and mean-square localization bounds | `proved_exact` | Strong convexity, Lyapunov estimate, Ito, and Gronwall |
| T31 | Rigid regular-polygon rotation through `m` turns is the central full twist `Delta^(2m)` | `standard_theorem` | Exact pair-difference winding plus classical rotation-braid identification |
| T32 | The splay potential has one zero global mode and relative rate `nK` | `proved_exact` | Hessian `K(nI-11^T)` and exact chord bound |
| T33 | Rigid clock rotation has minimum energy `2 pi^2 n R^2 m^2/T` | `proved_exact` | Cauchy-Schwarz with fixed lifted phase increment |
| T34 | A perfect B3 clock reaches only `I` and `-I` in odd-prime Burau quotients | `proved_exact` | Central full twist maps to `-I` |
| T35 | Feed-forward nonlinear wells can compile every finite signed Artin word | `proved_exact` | T20 center path plus T29 exact tracking and T22 robustness |
| T36 | Cotler's integer-Bessel weights form a Skellam law over angular modes rather than winding sectors | `correction_from_standard_results` | Polar heat-kernel expansion; Aharonov-Bohm flux inversion; Yor lace law |
| T37 | A free circle Brownian bridge has discrete-Gaussian winding sectors | `standard_theorem` | Lifted Gaussian heat kernel and method of images |
| T38 | Periodic-diffusion bridge winding is encoded by a twisted diagonal heat kernel | `standard_theorem` | Covering-space deck decomposition and exact gauge conjugation |
| T39 | The Cotler angular-mode proxy family is not one homogeneous constant-rate Poisson-slip process | `proved_exact` | Matching requires rate `r0*r1/(2T^2)` |
| T40 | Normalized McShane summands define a conditional probability law | `standard_theorem` | McShane identity and positive normalization |
| T41 | The Weil-Petersson-annealed selected length has density `(12/pi^2)l/(1+exp(l))` | `proved_exact_from_standard_results` | Mirzakhani unfolding divided by `Vol_WP(M_(1,1))` |
| T42 | The annealed McShane length has the displayed exact MGF and zeta moments | `proved_exact_from_standard_results` | Fermi-Dirac integral and exponential-series integration |
| T43 | The selected hyperbolic trace has critical moment exponent two | `proved_exact_from_standard_results` | Comparison with `exp(L/2)` and McShane-Rivin counting |
| T44 | The McShane weight is not a positive exponential mixture | `proved_exact` | Failure of complete monotonicity at the third derivative |
| T45 | Generalized McShane summands define a pants-selection probability kernel | `standard_theorem` | Mirzakhani identity; Eynard-Orantin loop-equation correspondence |
| T46 | Yor Brownian-lace winding has an inverse-square point-probability tail | `standard_theorem_plus_elementary_corollary` | Yor Cauchy mixture and Cauchy-cell asymptotics |
| T47 | Nonlinear Gibbs winding sectors are exact conditional partition-function ratios | `proved_exact` | Conditioning on the winding number |
| T48 | Bounded nonlinear energies give uniform likelihood and winding-TV bounds | `proved_exact` | Bounded ratios; Hoeffding; data processing; Pinsker |
| T49 | Conditional energy gives the first-order log-PMF correction with uniform remainder | `proved_exact` | Two log-Laplace Taylor bounds |
| T50 | Quartic OU bridge perturbation has the displayed radial Girsanov score | `proved_exact_under_Girsanov_integrability` | Girsanov and Ito formula |
| T51 | Pair angle is Brownian motion under an exact eigenvector-overlap clock | `proved_exact_from_standard_results` | Published overlap covariance, holomorphic Ito formula, and Dambis-Dubins-Schwarz |
| T52 | A capped overlap clock gives an exponential winding-suppression bound | `proved_exact_from_standard_results` | Continuous-martingale maximal inequality |
| T53 | Gap and diagonal-overlap caps bound the angular clock | `proved_exact` | Positive-semidefinite overlap inequality plus T51-T52 |
| T54 | Ising characters recover the complete mod-two pair-winding law | `standard_theorem` | Walsh-Fourier inversion on `(Z/2Z)^m` |
| T55 | Independent marked encounters obey the compound-Poisson master equation | `standard_theorem` | Poisson forward equation and character diagonalization |
| T56 | The spectral-discriminant angle has an exact full-overlap clock | `proved_exact_from_standard_results` | Published circular eigenvalue covariance, holomorphic Ito formula, and Vandermonde scaling identity |
| T57 | A capped discriminant clock bounds angular excursions and the braid tail on a closed-loop event | `proved_exact_from_standard_results` | Classical discriminant abelianization plus continuous-martingale maximal inequality |
| T58 | Positive two-block B3 knot closures satisfy Dunfield--Tiozzo coefficient positivity | `proved_exact` | Classical connected-sum/Chebyshev inputs; exact `h` formula apparently unrecorded, pending specialist confirmation |
| T59 | Positive torus words `(sigma_1 sigma_2)^n` satisfy Dunfield--Tiozzo coefficient positivity when their closures are knots | `proved_exact` | Standard torus/Chebyshev formula rewritten in the conjecture's coordinates |
| T60 | The proved positive-B3 families satisfy `span Delta = s = word_length-2` | `proved_exact_from_standard_results` | Torus-knot formulas, connected-sum multiplicativity/additivity, and Pardon's Lee filtration |
| T61 | Canonical cable Alexander Newton intervals obey dilation plus Minkowski addition | `proved_exact_from_standard_results` | Standard satellite Alexander formula and noncancellation of extreme coefficients |
| T62 | Every displayed torus-of-revolution embedding of `T(3,n)` has distortion at least `pi n/4` | `proved_exact_restricted_embedding_family` | Total length, an arclength-antipodal pair, and the containing-ball diameter |
| T63 | Axis action divided by twice the diameter bounds distortion; every standard torus-of-revolution `T(p,q)` has distortion greater than `pi abs(q)/4` | `proved_exact_restricted_embedding_family` | Unit-comass angular one-form, exact period integral, and arclength antipodes |
| T64 | A perturbation smaller than relative-path clearance preserves closed pair winding and bounds open pair-angle change | `proved_exact_elementary` | Straight-line puncture-avoiding homotopy and endpoint angle geometry |
| T65 | Ordered primitive-curve Dehn twists give an exact B3 mapping-class ledger that retains some packet order but kills `(sigma1 sigma2)^6` | `proved_exact_from_standard_results` | Symplectic transvection formula, braid relation, kernel fixture, and exact actor regression |
| T66 | Signed two-block dwell has trace `2-ab`; its modular phase diagram and balanced opposite-sign stretch optimum are explicit | `proved_exact_from_standard_results` | Triangular twist powers, determinant-one trace classification, and fixed-sum product bound |
| T67 | Repeated `1122` and `11 -2 -2` Dehn-twist actions have exact linear and exponential homology-growth laws | `proved_exact_from_standard_results` | Nilpotent binomial expansion for the parabolic fixture and Cayley-Hamilton recurrence for the hyperbolic fixture |
| T68 | Four anchored traces plus exponent sum give a faithful B3 feature signature, while standard-channel equivariant linear layers reduce to channel mixing | `proved_exact_from_standard_results` | Common-commutant calculation, exact trace inversion, and the classical B3 central-extension kernel |
| T69 | Dense convolution events in mod-prime pure-B3 pair-winding shadows admit low-codimension almost-period subspaces | `proved_exact_from_standard_results` | Wigderson finite-field almost-periodicity applied after pure-braid abelianization |
| T70 | The faithful matrix-plus-exponent congruence chain defines a bi-invariant ultrametric and canonical sofic approximation of B3 | `proved_exact_from_standard_results` | T68 faithfulness plus the standard separating finite-quotient construction |
| T71 | The symmetric transition chain uniquely maximizes entropy under prescribed local anticorrelations and the `alpha_n=1/n` schedule has factorial endpoint correlation | `proved_exact_from_standard_results` | Markov correlation recursion and the entropy chain rule |
| T72 | Finite-Bohr forcing is preserved by the linear two-state filter and the declared Kramers ansatz produces an interior noise optimum with a unique single-mode critical point | `proved_exact_under_declared_reduced_model` | Exact frequency response and monotonicity of the critical-balance function |
| L1 | Free reduction is idempotent | `proved_exact` | Stack-reduction argument; bounded exhaustive check |
| L2 | Free cancellation preserves per-generator exponent sums | `proved_exact` | Each cancellation removes `i,-i` or `-i,i` |
| L3 | Free cancellation preserves the induced strand permutation | `proved_exact` | Adjacent inverse generators induce the same transposition twice |
| L4 | Mirror and generator swap commute with free reduction | `proved_exact` | Both maps preserve the inverse-pair relation |
| L5 | IID generator-index switch count is binomial | `proved_exact` | Bijection between initial generator plus switch bits and index words |
| L6 | Uniform IID signed-motif expectation | `proved_exact` | Linearity of expectation |
| C1 | Overlap-conditioned local crossing law | `open` | Eigenvalue-overlap SDE literature motivates but does not prove it |
| C2 | Weak-non-Hermiticity braid crossover | `open` | Appropriate path-level scaling is not established |
| C3 | Local B3 dynamical universality | `open` | Stronger than static local eigenvalue universality |
| C4 | Matrix and particle Ginibre braid laws differ | `open` | The two processes have not been compared under canonical matching |
| C5 | Two spectral-pocket basins | `empirically_supported` | Existing finite pocket diagnostics; no held-out replication |
| C6 | Source dependence beyond reduced length | `empirically_supported` | Existing length-matched corpus comparisons |
| C7 | Integrated nonnormality predicts braid complexity | `open` | Existing experiments did not save eigenvector overlaps |
| C8 | Structured link reservoir | `open` | Strong link-identification tooling remains incomplete |
| C9 | Overlap-twisted holonomy generator | `open` | Proposed covariant generator has not been derived |
| C10 | Bridge deck law differs from matched word-IID law | `open` | Universal-cover formulation is standard; Ginibre comparison is untested |
| C11 | Degree-two holonomy predicts interleaving | `open` | Canonical order fixture passes; corpus prediction is untested |
| C12 | Discriminant-stratum packetization | `open` | Requires time-refined paths and overlap data |
| C13 | Local-dependence CLT for additive holonomy shadows | `open` | No controlled block decomposition or mixing proof |
| C14 | Modular-trace law separates local driver ensembles | `open` | Exact observable; no held-out source comparison |
| C15 | Arithmetic bias within validated prime-knot closures | `open` | Requires independent prime-knot validation |
| C16 | Gap-normalized pair-winding onset | `open` | T12 proves only the trivial-braid side of the threshold |
| C17 | Exact-block and weak-coupling pocket regimes differ | `open` | T9 and T13 separate the models but do not compare their laws |
| C18 | Spectral-edge suppression of pair winding | `open` | No edge asymptotic or matched finite-size proof |
| C19 | Resolvent-clock collapse for weakly coupled blocks | `open` | Exact self-energy exists; its stochastic clock law is unproved |
| C20 | Ginibre episode reduction beyond finite-range dependence | `open` | T14 resolves the abstract finite-range case; the process reduction is missing |
| C21 | Overlap-graph locality controls winding covariance | `open` | No covariance decay theorem for overlapping spectral windows |
| C22 | Closed-driver winding universality after clock matching | `open` | No invariance principle for singular relative-coordinate winding |
| C23 | Bulk Ginibre quotient equidistribution | `open` | Full quotient image is available but the source transition law is unknown |
| C24 | Abelian mixing can hide nonabelian source dependence | `open` | T11 proves information loss only on one exact fixture |
| C25 | Spectral-edge quotient entropy deficit | `open` | No matched bulk-edge quotient analysis |
| C26 | Eigenvector overlaps predict quotient entropy loss | `open` | Quotient transitions have not been joined to overlap paths |
| C27 | Endpoint bridges produce identity or central bias | `open` | No length-matched finite-quotient comparison |
| C28 | Threshold-corrected identity mass collapses across gap scales | `open` | T19 supplies only the mandatory atom lower bound |
| C29 | Weak coupling has an interior quotient-entropy optimum | `open` | Exact resolvent identity does not imply an entropy law |
| C30 | Twisted-generator gap controls quotient mixing | `open` | Associated-bundle generator and boundary domain are not yet constructed |
| C31 | Multi-prime outputs jointly equidistribute | `open` | Marginal mixing does not establish product mixing |
| C32 | Constrained control energy has braid geometry beyond the order-blind compiler | `open` | T25 settles only the unconstrained canonical baseline |
| C33 | Target-braid changes obey a full path-component large-deviation law | `open` | T27-T28 settle sufficient-tube exit, not braid change |
| C34 | Eigenvector overlaps determine local spectral-braid control authority | `open` | No controlled nonnormal eigenvalue SDE has been derived |
| C35 | Decentralized local monitors compose into a global braid-state assurance case | `open` | Local quotient certificates do not yet imply global collision avoidance |
| C36 | Strongly confined nonlinear moving wells concentrate on the center braid at a quasipotential rate | `open` | Fixed-time localization does not determine path-component exit |
| C37 | Rare phase slips converge to a central full-twist random walk | `open` | Metastable time-scale separation has not been proved; T39 blocks inference from the Skellam proxy |
| C38 | Sequential nonlinear dwell wells generate noncentral packet order | `open` | No reliable symbolic protocol family has yet been characterized |
| C39 | Reliable noncentral output is maximized at intermediate synchronization strength | `open` | Central collapse and weak-coupling clearance loss are only boundary mechanisms |
| C40 | Small symmetry breaking expands finite-quotient support before reliability fails | `open` | T34 supplies only the perfectly symmetric obstruction |
| C41 | A positive McShane pants-tree/metric-ribbon-graph coupling exists with specified marginals | `research_question_novelty_uncertain` | Geometric recursion overlaps strongly; sample spaces and marginals remain undefined |
| C42 | Smooth radial confinement preserves the inverse-square point-puncture winding tail | `open` | High winding should be controlled locally near the puncture; no proof yet |
| C43 | The quartic OU sector score has a stable large-winding asymptotic | `open` | Flux-twisted Feynman-Kac differentiation is available; asymptotics are not |
| C44 | Overlap-marked near-discriminant encounters have a Ginibre Boltzmann limit | `open` | Scaling, augmented state, and kinetic kernel remain unspecified |
| C45 | Non-tree encounter molecules have negligible twisted weight | `open` | No Ginibre recollision or cutting estimate exists |
| C46 | Ising pair-winding characters close under the limiting kinetic equation | `open` | Depends on C44-C45 and loss of encounter-history memory |
| C47 | Dunfield--Tiozzo positive-B3 transformed coefficients are all positive | `open_with_bounded_exact_no_counterexample` | Published Conjecture 7.10; exact exhaustive check through word length 20 found no counterexample |
| C48 | `delta(T(2,q))` diverges through odd `q` | `published_open_question` | Pardon (2011); Studer's sublinear upper construction does not settle divergence |
| C49 | Polygonal and rectifiable knot distortion infima agree | `published_open_question_with_regular_regime_progress` | Pardon (2011); T73 covers regular representatives only |
| C50 | `delta(T(3,n))` diverges through `gcd(3,n)=1` | `open_after_restricted_standard_embedding_progress` | Hill's fixed-`p` expectation and `O(n/log n)` upper construction; T62 proves restricted linear growth; a 1,296-candidate topology-preserving CUDA study through `q=49` found improved sampled upper candidates but no bounded sequence, and the advantage narrowed after `q=25` |
| C51 | A clearance-separated winding or braid-shadow observable converges along a calibrated discrete-GFF-to-SLE approximation | `research_question_novelty_uncertain` | T64 gives continuity only after a valid curve-level scaling limit is supplied |
| C52 | Clearance-certified local spectral paths have convergent ordered Dehn-twist cocycles in fixed modular quotients | `open` | Exact cocycle and stability gates exist; packetization and overlap-driven limiting generator do not |
| C53 | Spectral packet shadows enter a nontrivial almost-period regime | `open` | Source density, small-doubling, or energy hypotheses have not been established |
| C54 | Congruence-sofic entropy separates additive, nonabelian, and central braid channels | `open` | No stationary B3 action, invariant measure, or entropy comparison has yet been fixed |
| C55 | An SPDE metastable reduction retains noncommuting braid order and exhibits target-event stochastic resonance | `open` | Published SPDE resonance has two scalar branches, not braid-labelled sectors |
| T73 | Inscribed polygons recover the distortion of a regular embedded loop | `proved_exact_from_standard_results` | Tangent-modulus near/far decomposition and finite-total-curvature isotopy |
| T74 | Finite projective character gaps lower-bound total variation of B3 laws | `proved_exact_from_standard_results` | Bounded-test-function inequality plus exact projective fixed-point counts |
| T75 | Finite Yablo tail systems have incompatible unique fixed points and no infinite limit solution | `proved_exact_from_published_construction` | Direct finite truncation of Yablo's argument |
| T76 | Alexander augmentation towers vanish and nonaugmentation local support is detected modulo `p` | `proved_exact_from_standard_results` | Square Alexander presentation, residue determinant, and Nakayama lemma |
| C56 | A Habiro-Frobenius profile detects Alexander-invisible prime summands | `open_after_alexander_nakayama_no_go` | The Frobenius-compatible lift exists; prime-factor detection is not established |
| T77 | Fixed finite-shadow braid languages are Gold-learnable and admit a finite-class PAC bound | `proved_exact_from_standard_results` | Finite-state exposure and the standard finite-hypothesis union bound |
| C57 | Compatible finite-shadow learners identify an inverse-limit braid grammar | `open` | Requires a finite characteristic level or a declared approximation criterion |
| T78 | Exchangeable winding variance decomposes into single-site variance and pair roughness | `proved_exact_from_standard_results` | Direct covariance expansion |
| C58 | Weakly nonnormal local pair-winding superconcentration is equivalent to subroughness | `open_inspired_by_surface_growth` | Chatterjee's hypotheses have not been transferred to spectral winding fields |
| T79 | The Berkovich open disc about `t=1` is Alexander-zero-free | `proved_exact_from_standard_results` | `Delta_K(1)=+-1` and the strong non-Archimedean triangle inequality |
| T80 | Endpoint ranks erase pure-braid history | `proved_exact_from_standard_results` | Standard exact sequence `1 -> P_n -> B_n -> S_n -> 1` and the B3 full-twist witness |
| T81 | Raw Brownian-loop winding lies outside T78's L2 domain | `proved_exact_from_published_result` | Hannay's infinite marginal second moment plus the explicit T78 hypothesis |
| C59 | A transverse circular-Dyson lift obeys a clearance-gated braid-class LDP | `open` | The published ordered-chamber LDP does not supply crossings or the lifted continuity argument |
| T82 | Delaunay flip histories do not determine braid class | `proved_exact_from_standard_results` | Stationary and rigidly rotating triangles have the same zero-flip Delaunay history |
| C60 | Augmented Voronoi-local winding charts recover finite braid shadows | `open` | Kinetic locality exists but event coverage and chart compatibility are unproved |
| T83 | Twin primes are equivalent to prime-valued determinant-gap-two pairs in `T(2,n)` | `proved_exact_from_standard_results` | Standard torus-knot determinant and crossing formulas |
| T84 | Infinitely many prime-determinant `T(2,n)` pairs have gap at most 246 | `proved_exact_from_published_result` | Polymath8b `H_1<=246` transferred through T83 |
| C61 | Infinitely many prime-determinant `T(2,n)` pairs have gap two | `equivalent_to_twin_prime_conjecture` | Exact reformulation with no new arithmetic input |
| T85 | Fixed-length finite-shadow braid languages have linear-size ZDDs | `proved_exact_from_standard_results` | Layered DFA symbol-choice construction and standard ZDD reduction |
| C62 | Rich local braid grammars have subexponential reduced-ZDD growth | `open` | Quotient-only languages are linear; richer geometric constraints are unanalysed |
| T86 | Finite ZDD families admit exact rank-based uniform generation | `proved_exact_from_standard_results` | Cached subtree counts define a bijective unranking map |
| T87 | FIFO minimizes maximum and strictly convex dependency-retention costs | `proved_exact_from_standard_results` | Permutation-sum conservation and Jensen's inequality |
| T88 | Position-major orders beat symbol-major on bounded B3 shadow fixtures | `verified_bounded_exhaustive` | Calibration lengths 2,4,6 and held-out length 8 |
| C63 | Directional ZDD order selection generalizes for asymmetric braid grammars | `open` | Current reversal-symmetric language ties FIFO and LIFO directions |
| T89 | Soft Bellman partition equals the accepted finite-language count | `proved_exact_from_standard_results` | Entropy-regularized finite-horizon recursion |
| C64 | A braid-sensitive finite-shadow Bellman scheme converges to continuous HJB | `open` | Markov sufficiency, collision stopping, and convergence remain unspecified |
| T90 | Classical HJB fails at a standard stationary Burgers shock while viscosity/distributional forms persist | `standard_theorem_with_exact_fixture` | Hopf-Lax solution and Rankine-Hugoniot calculation |
| C65 | Non-isospectral KdV-type branch-point dynamics produce controlled braid modulation | `open` | Pure KdV is isospectral; perturbation and Whitham regime are unspecified |
| T91 | Closed orientation-preserving linear-frame loops add only central full twists | `proved_exact_from_standard_results` | Polar retraction, configuration-space action, and the standard full-twist center |
| C66 | Local discriminant-complement driver loops have a noncentral braid-monodromy image | `open` | T91 removes the global frame channel; no local-block monodromy image has been computed |
| T92 | Bounded finite-shadow braid languages admit exact word-uniform generation with an NP oracle | `proved_exact_from_published_result` | Bellare-Goldreich-Petrank uniform NP-witness generation |
| C67 | Canonical witnesses enable quotient-uniform braid or closure generation | `open` | Word-uniform laws retain presentation and closure multiplicity bias |
| T93 | Unrestricted ordinal research-priority aggregation obeys Arrow's impossibility boundary | `proved_exact_from_published_result` | Direct specialization of Arrow's theorem plus a Condorcet-cycle fixture |
| T94 | Entropy-regularized cardinal research allocation is the Boltzmann softmax law | `proved_exact_from_standard_results` | Strict concavity, KKT stationarity, and exponential-family derivatives |
| T95 | Fixed-score SPMA allocation gains expected score by `eta` times score variance | `proved_exact_from_published_update` | Exact simplex preservation and one-step expectation expansion |
| T96 | Boltzmann selection at `beta=epsilon/(2 Delta_u)` is differentially private | `proved_exact_from_published_result` | Dwork-Roth exponential mechanism and finite-range utility bound |
| T97 | Processing-time/weight order minimizes weighted completion time for a finite batch | `proved_exact_from_standard_results` | Smith's adjacent-interchange rule |
| T98 | FCFS M/G/1 mean waiting is linear in the service-time second moment | `proved_exact_from_standard_results` | Pollaczek-Khinchine formula |
| T99 | Frozen deterministic service regimes have no smaller mean wait than their jobwise mixture | `proved_exact_from_standard_results` | Pollaczek-Khinchine plus positive association and Jensen |
| T100 | ILR coordinates remove the structural covariance singularity of LDA topic proportions | `proved_exact_from_standard_results` | Simplex closure, Helmert basis, and Aitchison isometry |
| T101 | Positive B3 knot words with at most three linear syllables satisfy Conjecture 7.10 | `proved_exact_from_T58_and_standard_closure_conjugacy` | Cyclic end-block merger reduces the closure to T58 |
| C68 | Four-odd-block positive B3 transformed polynomials dominate paired two-block products | `open_with_bounded_exact_no_counterexample` | Exact exhaustive parameter box `0<=a,b,c,d<=10`; no proof |
| T102 | Four-color weighted planar conflict selection | `proved_exact_from_standard_results` | Four Color Theorem plus averaging over independent color classes |
| C69 | Planar route-conflict subclass for nice SSUF decompositions | `open_application_question` | Conflict-graph planarity is not implied by planarity of the flow network |

The automated checker proves only its explicitly discrete statements and
numerically verifies the canonical T1 and T3 fixtures. It also regression-checks
the exact integer arithmetic behind T4-T7 and pair-winding identities behind
T10-T11 and finite-image conventions behind T15-T16. The separate control
checkers regression-check T20-T28 fixtures. The moving-well checker verifies
T29-T35 formulas on explicit clock, Hessian, energy, quotient, and compiler
fixtures. The winding checkers evaluate the angular-mode proxy algebra behind
T36-T39, the deterministic bounds behind T46-T53, the finite character
algebra behind T54-T55, and the normalization fixtures behind T56-T57. They
do not replace Yor's theorem, Girsanov integrability hypotheses, the
published eigenvalue-overlap covariance, or a proof of C42-C46. The T62
checker evaluates its closed-form bounds but does not replace the symbolic
shortest-arc proof or extend it to arbitrary embeddings. The T63 checker
evaluates the action and diameter formulas but does not make the axis action
isotopy invariant. They do not
prove a new Ginibre asymptotic theorem or establish literature novelty.
