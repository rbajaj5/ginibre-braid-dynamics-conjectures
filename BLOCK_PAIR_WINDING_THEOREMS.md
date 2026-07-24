# Exact Block and Pair-Winding Layer

This note isolates the symbolic content of the local spectral-triple model.
It proves exact block and pair-winding statements, then records the standard
finite-range-dependent CLT that applies once a valid episode process exists.

The results are exact deductions from standard linear algebra, eigenvalue
perturbation theory, and pure-braid abelianization. They are useful for this
model, but they are not presented as literature-new theorems.

## 1. Exact Spectral-Block Reduction

Let `H` be an `N x N` Hermitian matrix. Choose three orthonormal eigenvectors
and collect them as the columns of `V`. Complete them to a unitary matrix

```text
U = [V, V_perp].
```

Write

```text
H V = V Lambda_3
H V_perp = V_perp Lambda_out,
```

where `Lambda_3` is diagonal of size three. For an arbitrary continuous complex
`3 x 3` path `C(t)`, define

```text
A(t) = H + epsilon V C(t) V*.
```

Then

```text
U* A(t) U
  = diag(Lambda_3 + epsilon C(t), Lambda_out).
```

Indeed,

```text
U* H U = diag(Lambda_3, Lambda_out)
U* V C(t) V* U = diag(C(t), 0).
```

Therefore:

1. the three active eigenvalues are exactly the eigenvalues of
   `Lambda_3 + epsilon C(t)`;
2. every outside eigenvalue is fixed;
3. no active eigenvector can dynamically mix with the outside eigenspace;
4. full `N x N` eigensolves are mathematically unnecessary for this exact
   embedding.

This also gives a useful ensemble statement. Conditional on the selected
eigenvalue triple `Lambda_3`, the driver `C`, and `epsilon`, the internal active
eigenvalue path is independent of whether the eigenvectors came from a GOE or
GUE background. Any GOE/GUE difference in this exact model must enter through
the distribution of the selected eigenvalues or the selection rule, not
through the selected eigenvector basis.

### Isolation is geometric, not dynamical

An active eigenvalue may approach or cross a fixed outside eigenvalue in the
complex plane. That can make a local-three-strand interpretation unsuitable,
but it is not eigenvector mixing in the displayed model. The word `intrusion`
should therefore mean failure of spectral isolation relative to a fixed
outside spectrum, not dynamical transfer between blocks.

## 2. Pure-Braid Pair-Winding Coordinates

Track the initial strand labels through a signed B3 word. Each letter
contributes its sign to the two labels that cross and then swaps their
horizontal positions. Let

```text
c_01(beta), c_02(beta), c_12(beta)
```

be the resulting labelled-pair signed crossing sums.

If `beta` is pure, each `c_ij(beta)` is even. Define

```text
ell_ij(beta) = c_ij(beta) / 2.
```

Geometrically, `ell_ij` is

```text
(1 / 2 pi i) integral dlog(z_i-z_j)
```

along the corresponding labelled configuration-space loop. It is therefore
an integer winding number. The vector

```text
ell(beta) = (ell_01, ell_02, ell_12)
```

is the standard abelianization coordinate of the pure braid group `P3`.

For pure braids `alpha` and `beta`,

```text
ell(alpha beta) = ell(alpha) + ell(beta).
```

This follows either by concatenating the three relative-coordinate loops or
by adding labelled-pair crossing sums. Mirror and inverse satisfy

```text
ell(mirror(beta)) = -ell(beta)
ell(beta^-1) = -ell(beta).
```

The discriminant relation becomes especially transparent on pure braids:

```text
exp_sum(beta) = c_01 + c_02 + c_12
              = 2(ell_01 + ell_02 + ell_12).
```

Thus pair winding refines the total exponent sum, but remains abelian.

## 3. Exact Order-Blindness Witness

Let

```text
P = sigma_1^2
Q = sigma_2^2.
```

Both are pure, and

```text
ell(PQ) = ell(QP) = (1,0,1).
```

Nevertheless, their reduced Burau matrices at `t=-1` are

```text
rho(PQ) = [[-3, 2], [-2, 1]]
rho(QP) = [[1, 2], [-2, -3]],
```

which are unequal. Hence `PQ != QP` in `B3`.

This proves, without simulation, that all three first-level pair winding
numbers can agree while braid packet order differs. Pair winding is therefore
a useful proxy for activity and an exact abelian shadow, but it cannot replace
noncommutative braid or monodromy data. The level-two pair-log calculation in
T3 detects precisely this fixture's missing order.

## 4. A Deterministic Trivial-Braid Threshold

Let

```text
Lambda_3 = diag(lambda_1, lambda_2, lambda_3)
```

have distinct entries, and put

```text
g_min = min_{i<j} |lambda_i-lambda_j|.
```

Assume `C : [0,T] -> Mat_3(C)` is continuous and

```text
C(0) = C(T) = 0.
```

Set

```text
r = epsilon sup_t ||C(t)||_2.
```

If

```text
2r < g_min,
```

then the eigenvalue loop of `Lambda_3 + epsilon C(t)` represents the identity
braid.

### Proof

The unperturbed matrix `Lambda_3` is normal. Bauer-Fike therefore places every
perturbed eigenvalue in the union of the three closed disks

```text
D_i = {z : |z-lambda_i| <= r}.
```

The hypothesis makes these disks pairwise disjoint. Homotopy through
`Lambda_3 + s epsilon C(t)`, `0 <= s <= 1`, or equivalently the constancy of
the corresponding Riesz projection ranks, gives exactly one continuously
labelled eigenvalue `mu_i(t)` in each disk.

For every pair,

```text
|(mu_i-mu_j) - (lambda_i-lambda_j)| <= 2r
                                          < |lambda_i-lambda_j|.
```

More strongly, the labelled configuration path remains in

```text
D_1 x D_2 x D_3,
```

which is contractible and lies entirely inside ordered configuration space
because the disks are disjoint. The complete configuration loop is therefore
null-homotopic. Its pure braid is the identity. The relative path
`mu_i-mu_j` is consequently null-homotopic in `C minus {0}` and has winding
zero as a corollary.

Consequently, any nontrivial active braid requires

```text
2 epsilon sup_t ||C(t)||_2 >= g_min.
```

This is a necessary amplitude condition, not a sufficient condition for a
nontrivial braid. It also supplies a dimensionless control parameter

```text
kappa = 2 epsilon sup_t ||C(t)||_2 / g_min.
```

Every local braid and finite-quotient output is trivial for `kappa < 1`.

## 5. Weak Coupling and the Exact Schur Complement

The strict block model cannot express dynamical mixing with the outside
spectrum. A minimal extension is

```text
A_delta(t) =
  [[Lambda_3 + epsilon C(t), delta B(t)],
   [delta D(t),              H_out   ]].
```

For `z` outside the spectrum of `H_out`, block determinant factorization gives

```text
det(zI-A_delta)
  = det(zI-H_out)
    det(zI_3 - Lambda_3 - epsilon C(t)
        - delta^2 B(t)(zI-H_out)^(-1)D(t)).
```

Thus the active spectral equation contains the exact energy-dependent
self-energy

```text
Sigma(z,t) = delta^2 B(t)(zI-H_out)^(-1)D(t).
```

The outside spectrum enters through the resolvent, and its influence can grow
near a spectral edge or a nearby outside eigenvalue. This identity is exact.
Claims about the stochastic size, limiting law, or winding consequences of
`Sigma` remain conjectural.

## 6. A Conditional Pair-Winding CLT

Let `X_k` be the pair-winding vector of episode `k`. Suppose `(X_k)` is
strictly stationary, `m`-dependent, and has a finite `2+eta` moment. The
classical central limit theorem for dependent random variables, followed by
the Cramer-Wold device, gives

```text
n^(-1/2) sum_{k=1}^n (X_k-E[X_0])
  -> Normal(0,Sigma),
```

with

```text
Sigma = sum_{h=-m}^m Cov(X_0,X_h).
```

One proof separates the sequence into long blocks divided by gaps of width
`m`. The long-block sums are independent. The discarded gaps have variance
`o(n)` when block length tends to infinity slowly, and the `2+eta` moment
controls the independent triangular-array Lindeberg condition. Applying the
scalar result to every linear functional and using Cramer-Wold gives the vector
limit.

This is a standard conditional theorem, not a Ginibre limit theorem. The
remaining research burden is to construct a defensible closed-episode
decomposition from the matrix path and prove finite-range dependence, a
suitable mixing condition, or a controlled finite-range approximation.

## 7. Consequences for the Research Program

The symbolic layer changes how the earlier local-GOE/GUE experiments should be
read.

1. Exact invariant-subspace embedding tests the distribution of selected
   eigenvalue triples and local drivers, not eigenvector-mediated mixing.
2. Pair winding is an efficient exact proxy for pure-braid abelianization.
3. Pair winding cannot detect packet order, even when all pair coordinates are
   retained.
4. The normalized amplitude `kappa` has a rigorous trivial-braid region.
5. Genuine outside-background dynamics require a nonzero coupling block and
   are organized by a resolvent self-energy.

These points motivate sharply separated conjectures:

- a gap-normalized winding onset above `kappa=1`;
- distinct exact-block and weak-coupling pocket regimes;
- spectral-edge effects mediated by the outside resolvent;
- central limit behavior only for declared additive winding or holonomy
  coordinates under proved mixing assumptions.

## 8. Novelty and Proof Boundary

No claim in Sections 1-6 is asserted to be new to mathematics. The block
diagonalization, pure-braid abelianization, Bauer-Fike enclosure, and Schur
complement are standard, as is the finite-range-dependent CLT. The contribution
here is their combination into a clean boundary for the Ginibre/local-B3 model
and the removal of several simulation-dependent ambiguities.

The new research candidates are the stochastic laws formulated from this
boundary. They remain conjectures until their assumptions, scaling, and
literature novelty are independently checked.
