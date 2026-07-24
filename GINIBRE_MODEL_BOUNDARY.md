# Ginibre Model Boundary

## 1. Matrix Ginibre Brownian and OU Dynamics

Let the entries of a complex matrix diffuse independently. A free matrix
Brownian model has the schematic form

```text
dG_t = sigma dB_t,
```

while a stationary matrix Ornstein-Uhlenbeck model has

```text
dG_t = -m G_t dt + sigma dB_t.
```

With compatible scaling, the stationary one-time law is complex Ginibre. The
eigenvalue motion is coupled to left/right eigenvectors. In particular,
eigenvector overlaps control spectral sensitivity and the covariance structure
of eigenvalue increments under Dyson-type non-Hermitian dynamics.

This is the closest literature model to the project's complex matrix OU
experiments.

## 2. Elliptic Ginibre Dynamics

The elliptic Ginibre ensemble introduces correlation between transposed matrix
entries. Its Hermiticity parameter interpolates between a genuinely
non-Hermitian planar spectrum and a Hermitian real spectrum. It is therefore
the natural setting for asking how braid activity vanishes or changes in a
weak-non-Hermiticity limit.

## 3. Ginibre Interacting Brownian Motion

Ginibre interacting Brownian motion is a different object: infinitely many
particles in the plane interact through the two-dimensional logarithmic
Coulomb potential, with the Ginibre random point field as reversible
equilibrium. Osada and collaborators prove existence, uniqueness,
finite-particle approximation, rigidity, and subdiffusive tagged-particle
behavior in this setting.

It should not be identified automatically with the finite-dimensional
eigenvalue process of a nonnormal matrix diffusion. Comparing their local
braid observables is itself a research question.

## 4. Project-Specific Deformations

The project's bridge-corrected OU paths, low-rank Gaussian-process paths, and
GOE/GUE local 3x3 perturbation paths are controlled deformations. They are not
exact samples from every canonical process named above. Any universality claim
must state which matrix or particle law is being sampled and how endpoints are
conditioned.

## 5. Braid Readout

For a simple-spectrum loop, the unordered eigenvalue set is a loop in
`UConf_n(C)` and therefore determines a braid. If the matrix endpoint is only
approximately closed, closure must be supplied by an explicit convention and
reported separately. Local B3 extraction additionally requires a stable
three-eigenvalue window with no outside intrusion.
