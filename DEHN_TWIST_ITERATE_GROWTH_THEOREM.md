# Dehn-Twist Iterate Growth Fixtures

## Statement

Use

```text
A = [[1,1],[0,1]], B = [[1,0],[-1,1]].
```

For the repository's parabolic motif `1122`, put

```text
P = A^2 B^2 = [[-3,2],[-2,1]].
```

Then, for every integer `k>=0`,

```text
P^k (1,0) = (-1)^k (2k+1,2k),
||P^k (1,0)||_1 = 4k+1.
```

For the mixed-sign hyperbolic motif `11 -2 -2`, put

```text
H = A^2 B^-2 = [[5,2],[2,1]].
```

If `s_k=||H^k(1,0)||_1`, then

```text
s_0=1, s_1=7,
s_(k+2)=6s_(k+1)-s_k,
lim_(k->infinity) s_(k+1)/s_k = 3+2 sqrt(2).
```

Thus these two equal-length dwell motifs have linear versus exponential
growth in this genus-one homology shadow.

## Proof

Write

```text
P = -I+N, N=[[-2,2],[-2,2]], N^2=0.
```

The binomial theorem gives

```text
P^k=(-1)^k(I-kN).
```

Applying this to `(1,0)` proves the displayed parabolic formula.

The hyperbolic matrix has determinant one and trace six, hence characteristic
polynomial

```text
x^2-6x+1.
```

Cayley-Hamilton gives `H^(k+2)=6H^(k+1)-H^k`. All entries of
`H^k(1,0)` are positive, so the same recurrence holds after taking the L1
norm. Its dominant characteristic root is `3+2 sqrt(2)`, which gives the
ratio limit.

## Scope

This is an exact comparison of two mapping-class homology actions. It is not
a statement about braid equality, closure knot type, geometric minimality, or
ambient-isotopy complexity. The calculation is an elementary consequence of
standard `SL(2,Z)` theory; no literature-new theorem is claimed.

