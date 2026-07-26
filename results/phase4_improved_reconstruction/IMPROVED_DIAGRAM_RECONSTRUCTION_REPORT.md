# Improved Diagram Reconstruction Report

## Scope

This is a CPU Phase 4 audit of the 21 vector figures. Image-derived
candidates were generated and checkpointed before the caption source
was opened. Caption codes are used only in this post-freeze comparison.
Every structurally valid candidate was passed directly to Regina.
Complement recognition was deliberately omitted because it is unrelated
to reconstruction completeness and caused an unbounded PZ78 smoke test.

## Aggregate

- Figures processed: **21**.
- Candidate rows tested with Regina: **12**.
- Unique reference-equivalent full reconstructions: **10**.
- Unique reference after Regina filtering: **1**.
- Incomplete crossing reconstructions: **8**.
- Full-count figures with no valid candidate: **0**.
- Full-count figures conservatively skipped for ambiguous contacts: **2**.

## Per Figure

| Figure | Expected | Detected | Decodable | Assignments | Candidates | Regina success | Reference candidates | Classification |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| D28 | 28 | 28 | 28 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| D43 | 43 | 43 | 43 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| PZ78 | 78 | 78 | 78 | 2 | 2 | 1 | 1 | unique_reference_after_regina |
| H | 9 | 4 | 4 | 1 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| J | 9 | 0 | 0 | 0 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| Culprit | 10 | 0 | 0 | 0 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| Monster | 10 | 0 | 0 | 0 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| Goeritz | 11 | 0 | 0 | 0 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| Thistlethwaite | 15 | 0 | 0 | 0 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| Ochiai_I | 16 | 16 | 16 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| TuzunSikora | 21 | 21 | 21 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| fake_FHW | 32 | 33 | 32 | 0 | 0 | 0 | 0 | ambiguous_contact_reconstruction_skipped |
| FHW | 32 | 33 | 32 | 0 | 0 | 0 | 0 | ambiguous_contact_reconstruction_skipped |
| Ochiai_II | 45 | 45 | 45 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| Ochiai_II_reduced | 35 | 35 | 35 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| Ochiai_III | 67 | 67 | 67 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| Ochiai_IV | 55 | 55 | 55 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| Haken | 141 | 141 | 37 | 0 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| PZ31 | 31 | 31 | 31 | 1 | 1 | 1 | 1 | unique_reference_equivalent |
| PZ120 | 120 | 117 | 5 | 0 | 0 | 0 | 0 | incomplete_crossing_reconstruction |
| PZ138 | 138 | 138 | 138 | 1 | 1 | 1 | 1 | unique_reference_equivalent |

## Branch-sensitive findings

- PZ78 emitted 2 candidates. The caption-equivalent candidate is the only Regina-importable candidate; the
competing branch has a transformed-interlacement odd-cycle
certificate on vertices `{1, 2, 5}`.
- PZ120 emitted 0 candidates from only 5 decodable crossings, versus 120 expected crossings. Reconstruction
was therefore stopped before branching; no partial-word Regina
result is treated as evidence about the complete PZ120 projection.

## Corrected validation language

The transformed-interlacement certificate is one-sided. An odd
cycle certifies Regina's non-bipartite rejection. A bipartite
transformed graph does not prove that the original signed sequence
passes Regina's other input checks. Randomized tests therefore count
only successful imports and explicit non-bipartite rejections as
comparable cases; other Regina exceptions are reported separately.

## Claim boundary

These are computational reconstruction results within a narrow
orthogonal-raster model. They do not establish theorem-level
uniqueness, Reidemeister height, or a general knot-diagram parser.
