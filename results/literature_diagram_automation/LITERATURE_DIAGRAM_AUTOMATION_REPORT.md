# Literature Diagram Automation Fixture Report

## Scope

This calibration mines rendered projection figures rather than relying on
PDF text extraction. The selected fixtures are D28, D43, and PZ78 from
[Burton et al., *Hard Diagrams of the Unknot*](https://arxiv.org/abs/2104.14076). Their
orthogonal drawings expose undercrossings as gaps, and the paper source
supplies independent signed Gauss codes compatible with Regina.

This run does **not** solve an unknot simplification conjecture. It does
not recover a full Gauss or PD code from pixels. It calibrates crossing
localization, rejects malformed text-extraction artifacts, and verifies
the independent codes with topology software.

## Gate Results

| Fixture | Image crossings | Expected | Gauss structure | Regina components | Solid-torus complement |
| --- | ---: | ---: | --- | ---: | --- |
| D28 | 28 | 28 | pass | 1 | True |
| D43 | 43 | 43 | pass | 1 | True |
| PZ78 | 78 | 78 | pass | 1 | True |

- Image crossing-count gate: **pass**.
- Signed-Gauss structural gate: **pass**.
- Regina one-component/solid-torus gate: **pass**.
- Overall fixture gate: **pass**.

The solid-torus complement result independently confirms that each
paper-supplied code represents an unknot. It does not certify that
the pixels have already been converted into that code.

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

## Conjecture Boundary

The paper proves m(D28)=3 and lower bounds for D43 and PZ78. It leaves
the exact Reidemeister height of PZ78 open and suggests that its
construction may extend to families requiring unbounded temporary
crossing increases. This branch has built fixtures for studying
those questions; it has not resolved either one.

A future result would require image-to-code traversal, independent
code reconstruction checks, and then a certified Reidemeister-graph
or normal-surface computation. Crossing count alone is never a knot
identifier.

## Reproduce

```powershell
python -m pip install numpy opencv-python-headless
python scripts/check_literature_diagram_fixtures.py
```

Detector: `orthogonal_gap_morphology_v1`.
Regina invocation: `per-fixture WSL topology-tools Python + scripts/regina_verify_gauss.py`.
