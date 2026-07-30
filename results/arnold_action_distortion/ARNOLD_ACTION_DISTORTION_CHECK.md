# Arnold Action-Diameter Regression Check

- Rows: `110`
- Uniform-bound failures: `0`
- Arithmetic backend: Python standard library

For the standard torus-of-revolution curve

```text
gamma_(p,q)(t)=((R+r cos(pt))cos(qt),
                  (R+r cos(pt))sin(qt),
                  r sin(pt)),
```

the angular one-form `rho dtheta` has unit comass and
exact action `2 pi q R`. The curve has diameter at most
`2(R+r)`, so the action-diameter lemma gives

```text
distortion(gamma_(p,q))
  >= pi |q| R / (2(R+r))
  >  pi |q| / 4.
```

This finite table regression-checks the formulas over
several coprime winding pairs and aspect ratios. The
symbolic proof is in `ARNOLD_GEOMETRIC_READING_OF_PARDON.md`.
It is a statement about displayed embeddings, not the
infimal distortion of the knot type.
