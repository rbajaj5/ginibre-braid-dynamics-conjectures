# Literature Diagram Extraction Benchmark

## Scope

All coded vector figures in [Hard Diagrams of the Unknot](https://arxiv.org/abs/2104.14076)
were rendered at 300 DPI and processed without using caption text as
the image input or as a reconstruction gate. Caption Gauss codes serve
as fixture answers after image reconstruction.

This is an in-sample supervised calibration benchmark: the traversal
logic and this fixture set were developed together. It is not an
independent generalization test or a Reidemeister-height computation.

## Aggregate

- Coded figures processed: **21**.
- Provisional decodable-crossing count matches: **13/21**.
- At least one structurally valid image candidate, including partial rows: **13/21**.
- Unique exact Gauss reconstructions: **10/21**.
- Reference present in emitted candidate set: **11/21**.
- Multi-candidate raster ambiguities: `['PZ78']`.
- Crossing-count failures: `['H', 'J', 'Culprit', 'Monster', 'Goeritz', 'Thistlethwaite', 'Haken', 'PZ120']`.

## Per Figure

| Figure | Expected | Intersections | Decodable crossings | Ambiguous contacts | Valid candidates | Unique match | Reference in set | Status |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| D28 | 28 | 28 | 28 | 0 | 1 | True | True | unique_match |
| D43 | 43 | 43 | 43 | 0 | 1 | True | True | unique_match |
| PZ78 | 78 | 78 | 78 | 0 | 2 | False | True | ambiguous_match |
| H | 9 | 4 | 4 | 0 | 0 | False | False | failed |
| J | 9 | 0 | 0 | 0 | 0 | False | False | failed |
| Culprit | 10 | 0 | 0 | 0 | 0 | False | False | failed |
| Monster | 10 | 0 | 0 | 0 | 0 | False | False | failed |
| Goeritz | 11 | 0 | 0 | 0 | 0 | False | False | failed |
| Thistlethwaite | 15 | 0 | 0 | 0 | 0 | False | False | failed |
| Ochiai_I | 16 | 16 | 16 | 0 | 1 | True | True | unique_match |
| TuzunSikora | 21 | 21 | 21 | 0 | 1 | True | True | unique_match |
| fake_FHW | 32 | 33 | 32 | 1 | 0 | False | False | failed |
| FHW | 32 | 33 | 32 | 1 | 0 | False | False | failed |
| Ochiai_II | 45 | 45 | 45 | 0 | 1 | True | True | unique_match |
| Ochiai_II_reduced | 35 | 35 | 35 | 0 | 1 | True | True | unique_match |
| Ochiai_III | 67 | 67 | 67 | 0 | 1 | True | True | unique_match |
| Ochiai_IV | 55 | 55 | 55 | 0 | 1 | True | True | unique_match |
| Haken | 141 | 141 | 37 | 104 | 1 | False | False | failed |
| PZ31 | 31 | 31 | 31 | 0 | 1 | True | True | unique_match |
| PZ120 | 120 | 117 | 5 | 112 | 1 | False | False | failed |
| PZ138 | 138 | 138 | 138 | 0 | 1 | True | True | unique_match |

## Interpretation

A unique match means the raster alone determined the same signed
Gauss sequence up to basepoint, traversal orientation, and crossing
relabeling. A candidate-set match means raster geometry lost a local
strand pairing, but exhaustive local branching retained the intended
code. Failure means the current orthogonal-gap assumptions or local
branch model were insufficient.

The decodable-crossing count is provisional rather than a topology
certificate. In the FHW pair, one missed diagonal crossing and one
false four-way contact cancel numerically. The invalid junction graph
correctly prevents those rows from becoming Gauss candidates.

Haken and PZ120 emit structurally balanced codes for only the small
subset of crossings understood by this detector. They remain failed
full-diagram rows because their decodable counts do not match the
caption fixtures.

No failed or ambiguous image is silently repaired from its caption.
