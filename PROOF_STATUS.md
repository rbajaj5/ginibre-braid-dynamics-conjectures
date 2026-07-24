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
| C13 | Local-dependence CLT for additive holonomy shadows | `open` | Pardon-style architecture only; no mixing proof |
| C14 | Modular-trace law separates local driver ensembles | `open` | Exact observable; no held-out source comparison |
| C15 | Arithmetic bias within validated prime-knot closures | `open` | Requires independent prime-knot validation |

The automated checker proves only its explicitly discrete statements and
numerically verifies the canonical T1 and T3 fixtures. It also regression-checks
the exact integer arithmetic behind T4-T7. It does not prove C1-C15 or a new
Ginibre asymptotic theorem.
