# Hermitized Overlap Closure Gate

## Claim Under Test

Can the proposed nonnormal loop-equation program use only the moving
eigenvalues, their pairwise windings, or their braid word as its state?

**No, not in general.** The finite family

```text
X_a = [[1, a],
       [0, 2]]
```

has the same eigenvalues for every `a`, but diagonal left/right eigenvector
overlaps equal to `1 + a^2`. Its Hermitized second moment and regulated
Hermitized resolvent also vary with `a`.

This establishes a project-level obstruction:

> An eigenvalue braid is not a sufficient state variable for a Hermitized
> nonnormal hierarchy.

The obstruction is checked with exact rational arithmetic in
`src/hermitized_overlap_gate.py`. It is a standard finite phenomenon used
here to reject an invalid closure assumption, not a claim of a new
random-matrix theorem.

## Consequence

The next derivation must retain overlap or equivalent singular-vector data.
Only after obtaining and controlling a stopped, time-dependent Hermitized
identity should the analysis project to winding numbers or braid shadows.

## Reproduce

```bash
python scripts/check_hermitized_overlap_gate.py
python -m pytest tests/test_hermitized_overlap_gate.py -q
```

Generated artifacts are in
`results/hermitized_overlap_closure_gate/`.

## Sources

- J. Feinberg and A. Zee, *Non-Hermitean Random Matrix Theory: method of
  hermitization*, arXiv:cond-mat/9703087.
- Paul Bourgade and Guillaume Dubach, *The distribution of overlaps between
  eigenvectors of Ginibre matrices*, arXiv:1801.01219.
- Syota Esaki, Makoto Katori, and Satoshi Yabuoku, *Eigenvalues,
  eigenvector-overlaps, and regularized Fuglede-Kadison determinant of the
  non-Hermitian matrix-valued Brownian motion*, arXiv:2306.00300.
