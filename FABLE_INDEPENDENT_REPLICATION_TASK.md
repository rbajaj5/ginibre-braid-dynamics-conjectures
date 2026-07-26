# Fable Independent Replication Task

## Purpose

Independently audit the image-to-Gauss result for the D28, D43, and PZ78
figures from Burton et al., *Hard Diagrams of the Unknot*. Treat this as a
computational replication and scope review, not as a request to confirm the
author's interpretation.

Do not modify repository files during the first review pass.

## Phase 1: Blind Image Reconstruction

1. Start from the paper's vector figure files or a fresh source download.
2. Record source-file and rendered-image hashes.
3. Without opening or parsing the caption Gauss codes:
   - render D28, D43, and PZ78 at 300 DPI;
   - run crossing detection and skeleton traversal;
   - record every emitted signed sequence and every local pairing branch;
   - state whether the branching procedure is exhaustive for each detected
     overlap corridor.
4. Run Regina 7.4.1 directly on every emitted sequence. Do not transfer a
   certificate from a reference-equivalent sequence.
5. Record import status, exact sanitized error, component count, classical
   status, crossing count, and solid-torus complement result where available.

## Phase 2: Reveal the Fixture Answers

Only after Phase 1 is frozen:

1. Parse the caption Gauss codes.
2. Compare image candidates up to crossing relabeling, cyclic basepoint shift,
   and traversal reversal.
3. Check whether any caption value influenced Phase 1 control flow.
4. Report D28, D43, and PZ78 separately.

## Phase 3: Calibration Audit

Review the 21-figure run as an in-sample supervised calibration:

1. Confirm that reconstruction runs without using caption crossing counts as
   gates.
2. Reproduce:
   - provisional crossing-count matches;
   - figures with structurally balanced candidates;
   - candidate-set reference matches;
   - unique reference-equivalent matches;
   - unsupported diagram styles.
3. Distinguish incomplete partial codes from full-diagram recoveries.
4. Check that failed rows are not silently repaired from captions.

## Required Review Questions

1. Are PZ78's raw candidates generated without caption supervision?
2. Are all raw candidates tested directly in Regina?
3. Is classical uniqueness claimed only within the implemented local branching
   model?
4. Does the solid-torus statement describe Regina's reconstruction rather than
   overstate what an unsigned classical Gauss code determines?
5. Was any committed-result cache used?
6. Is the result described as repository-level computational evidence rather
   than a new knot-theory theorem or a solution of PZ78's Reidemeister height?

## Deliverable

Return findings first, ordered by severity, with file and line references.
Then provide:

- exact commands and versions;
- hashes of source and rendered fixtures;
- a compact results table;
- a pass, pass-with-corrections, or fail verdict;
- wording that can safely appear in the README; and
- a separate statement on whether any literature-priority claim is justified.

Do not call the work a new theorem unless a specialist literature search and
independent mathematical proof support that claim.
