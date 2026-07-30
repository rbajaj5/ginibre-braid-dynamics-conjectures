# Standard Torus B3 Distortion Bound Check

## Result

For the torus-of-revolution embedding

```text
gamma(t)=((R+r cos(3t))cos(nt),
          (R+r cos(3t))sin(nt),
          r sin(3t)),
```

with `R>r>0`, `n>=4`, and `gcd(3,n)=1`, the symbolic
argument in `STANDARD_TORUS_B3_DISTORTION_BOUND.md` proves

```text
distortion(gamma)
  >= pi n/4.
```

The length-diameter proof is uniform over the aspect ratio
`R/r`. The earlier sector/inner-equator argument independently
gives

```text
distortion(gamma)
  >= pi sqrt(2/(sqrt(3) sin(3pi/n)))
  >= sqrt(2pi n/(3sqrt(3))).
```
Hill's separate nonstandard construction gives
`delta(T(3,n)) < 7n/log(n)` for sufficiently large coprime
`n`; this checker records the expression but does not infer the
unspecified threshold.

## Regression Scope

- Knot parameters checked: `4 <= n <= 120`, `gcd(3,n)=1`
- Rows: `78`
- Closed-form two-witness evaluations passed: `true`
- Combined evaluations passed: `true`
- Linear corollaries passed: `true`
- Square-root corollaries passed: `true`

## Scope Boundary

This table evaluates formulas; it is not a numerical distortion
optimization and is not the proof. The theorem concerns only the
displayed torus-of-revolution family. Knot distortion takes an
infimum over every embedding in the isotopy class, so this
restricted result does not prove C50.
