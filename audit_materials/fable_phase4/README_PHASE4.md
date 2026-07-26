# Fable Phase 4 Inputs

This directory supplies every external input needed for the Phase 4
reconstruction-generalization task. It avoids a second discovery or handoff
round.

## Repository

Clone:

```text
https://github.com/rbajaj5/ginibre-braid-dynamics-conjectures.git
```

The Phase 4 input commit is the commit containing this file. Its parent,
`905c8722b769d0b498b0c9a195d6c4994ecd6a7e`, is the frozen reviewed
implementation baseline.

## Inputs

- `figures_blind/` contains all 21 vector PDF fixtures used by the existing
  literature-diagram benchmark.
- `figure_index.csv` is the complete reconstruction work list. It contains no
  caption Gauss codes.
- `caption_ground_truth_locked/main.tex` contains the paper captions and Gauss
  codes. Do not read it until image-derived candidates have been frozen.
- `SHA256SUMS.json` records fixture hashes.

The previous 21-figure outputs are already in:

- `results/literature_diagram_benchmark/diagram_extraction_benchmark.csv`
- `results/literature_diagram_benchmark/diagram_extraction_benchmark.json`
- `results/literature_diagram_benchmark/LITERATURE_DIAGRAM_EXTRACTION_BENCHMARK.md`

Relevant implementation and tests are:

- `src/literature_diagram_automation.py`
- `scripts/benchmark_literature_diagram_extraction.py`
- `scripts/check_literature_diagram_fixtures.py`
- `scripts/regina_verify_gauss.py`
- `tests/test_literature_diagram_automation.py`

## Required Phase 4 Work

1. Replace the global `overlap_pairing_index` with independent branch choices
   and enumerate all `2^k` assignments for `k` binary corridors.
2. Expose unresolved four-arm tangencies as explicit branches.
3. Deduplicate candidates under crossing relabeling, cyclic shift, traversal
   reversal, and explicitly documented global-sign handling.
4. Record the local branch decisions that produced every candidate.
5. Add synthetic tests proving complete enumeration for two and three
   independent corridors.
6. Investigate the rejected PZ78 candidate. Determine the exact graph Regina
   tests before claiming an odd-cycle obstruction; do not assume it is the
   plain chord-interlacement graph.
7. Freeze image-derived candidates for all 21 fixtures before opening
   `caption_ground_truth_locked/main.tex`.
8. Test every frozen candidate directly with Regina without transferred
   certificates or result caches.

## Deliverables

- `improved_branch_candidates.csv`
- `candidate_decision_provenance.jsonl`
- `gauss_realizability_obstruction_certificates.json`
- `full_21_figure_improved_results.csv`
- `IMPROVED_DIAGRAM_RECONSTRUCTION_REPORT.md`
- focused unit tests
- a reviewable patch or pull request

Cap enumeration at `2^12` assignments for a single figure. Checkpoint each
figure. Preserve partial outputs if interrupted. Describe uniqueness only
within the implemented reconstruction model.

