# Literature Diagram Automation Fixture Report

## Scope

This calibration mines rendered projection figures rather than relying on
PDF text extraction. The selected fixtures are D28, D43, and PZ78 from
[Burton et al., *Hard Diagrams of the Unknot*](https://arxiv.org/abs/2104.14076). Their
orthogonal drawings expose undercrossings as gaps, and the paper source
supplies independent signed Gauss codes compatible with Regina.

This run does **not** solve an unknot simplification conjecture. It
recovers complete signed Gauss codes from D28 and D43. PZ78 produces
two structurally balanced raster traversals because a short tangential
overlap erases strand identity. Regina imports only one as a classical
diagram; that survivor is the paper code. All candidates are checked
without using the caption to choose the imported traversal.

## Gate Results

| Fixture | Image crossings | Expected | Raw candidates | Classical candidates | Unique classical code | Reference in raw set | Regina solid torus |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| D28 | 28 | 28 | 1 | 1 | True | True | True |
| D43 | 43 | 43 | 1 | 1 | True | True | True |
| PZ78 | 78 | 78 | 2 | 1 | True | True | True |

- Image crossing-count gate: **pass**.
- Unique image-to-Gauss gate: **partial**.
- Reference code contained in image candidate set: **pass**.
- Unique classical-realizability gate: **pass**.
- Signed-Gauss structural gate: **pass**.
- Paper-code Regina one-component/solid-torus gate: **pass**.
- Selected image-candidate solid-torus gate: **pass**.
- Committed Regina cache used for reference fixtures: **no**.
- Crossing/topology fixture gate: **pass**.

For each paper-supplied code, Regina's imported classical
reconstruction has a solid-torus complement. For D28 and D43 the
pixels also determine an equivalent code without caption
supervision.

## Why Image-First Matters

PDF text extraction inserted a spurious line-number token into the
PZ78 caption, producing an invalid 157-token sequence. Structural
validation rejected it because a 78-crossing signed Gauss code must
have 156 visits, with every label occurring twice with opposite
signs. Parsing the source fixture recovered the valid 156-token code.

By contrast, the raster detector uses only the rendered black curves
and under-strand gaps. At 300 DPI it recovered the exact 28, 43, and
78 crossing counts. This is evidence that paper diagrams can be
mined directly when text encodings are unreliable.

## Full Traversal Result

Skeleton traversal reconstructs the complete D28 and D43 signed Gauss
codes up to basepoint, orientation, and crossing relabeling. PZ78
contains two three-arm tangencies joined by a short coincident-strand
corridor. Raster pixels do not retain which incoming arc continues
onto which outgoing arc. The pipeline therefore emits both pairings.
Both pass the local twice-per-label and opposite-sign checks, but
Regina rejects the alternate with `fromGauss(): non-bipartite graph`.
Among the two pairings emitted by this one-corridor model, the
surviving classical realization agrees with the source code.

This is a general input-quality gate: exact image automation must
reject or branch on coincident strokes, not infer topology from the
visually smooth continuation.

## Conjecture Boundary

The paper proves m(D28)=3 and lower bounds for D43 and PZ78. It leaves
the exact Reidemeister height of PZ78 open and suggests that its
construction may extend to families requiring unbounded temporary
crossing increases. This branch has built fixtures for studying
those questions; it has not resolved either one.

A future result now requires a certified Reidemeister-graph search.
D28 and D43 pass image-to-code reconstruction. PZ78 passes only after
the classical-realizability gate removes its impossible alternate.
Crossing count and local signed-code balance alone are never knot
identifiers.

## Reproduce

```powershell
python -m pip install numpy opencv-python-headless
python scripts/check_literature_diagram_fixtures.py
```

Detector: `orthogonal_gap_morphology_v1`.
Traversal: `orthogonal_skeleton_traversal_v1`.
Regina invocation: `per-fixture WSL topology-tools Python + scripts/regina_verify_gauss.py`.
