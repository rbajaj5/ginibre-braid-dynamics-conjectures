# Orthogonal Latent Regression Boundary

## Question

For

\[
y=X\beta+\alpha+\varepsilon,\qquad
\varepsilon\sim N(0,\sigma^2 I_n),
\]

the intended constraint on the latent effect is

\[
X^\top\alpha=0.
\]

Here \(X\) is \(n\times p\) and \(\alpha\) is an \(n\)-vector. Therefore
\(\alpha\) belongs to the **left nullspace of \(X\)**, equivalently the
nullspace of \(X^\top\). The right nullspace of \(X\) lives in
\(\mathbb R^p\) and is generally the wrong object.

## Stable parameterization

Let \(r=\operatorname{rank}(X)\), and let

\[
Z\in\mathbb R^{n\times(n-r)}
\]

have orthonormal columns spanning \(\ker(X^\top)\). Parameterize

\[
\alpha=Z\gamma.
\]

Then \(X^\top\alpha=X^\top Z\gamma=0\) for every value of \(\gamma\).
With a spherical latent prior,

\[
\gamma\sim N(0,\tau^2I_{n-r}),
\]

the induced prior on \(\alpha\) is the singular Gaussian

\[
\alpha\sim N(0,\tau^2ZZ^\top).
\]

This construction is preferable to drawing an unconstrained \(\alpha\) and
blindly projecting it inside a Metropolis-Hastings step. A projected proposal
must still have its proposal law defined on the constrained subspace. Working
directly with \(\gamma\) makes that reference measure and proposal density
explicit.

For the Gaussian model, conditional on \(\beta,\sigma,\tau\),

\[
V_\gamma=
\left(\sigma^{-2}Z^\top Z+\tau^{-2}I\right)^{-1},
\qquad
m_\gamma=V_\gamma\sigma^{-2}Z^\top(y-X\beta).
\]

Because \(Z^\top Z=I\), this is an ordinary nonsingular Gaussian Gibbs update
in \(n-r\) dimensions. There is no need to ask a generic multivariate-normal
routine to handle a singular covariance for \(\alpha\).

## Projection formula

For diagnostics, the orthogonal projection is

\[
P_\perp=I-XX^+,
\qquad
\alpha_\perp=P_\perp\alpha,
\]

where \(X^+\) is the Moore-Penrose pseudoinverse. In NumPy:

```python
coefficients = np.linalg.lstsq(X, alpha, rcond=None)[0]
alpha_perp = alpha - X @ coefficients
```

The coefficient extraction is required; `np.linalg.lstsq` returns a tuple.
For rank-deficient \(X\), use its numerical rank rather than assuming that
the first \(p\) singular vectors span its column space.

## Project use

This parameterization could be used later to separate declared design effects
such as ensemble, driver, \(N\), or time resolution from a latent row-level
effect. It does **not**:

- turn an observational comparison into a causal estimate;
- repair omitted-variable bias or selection/survivorship bias;
- justify choosing \(X\) after inspecting outcomes;
- make MCMC necessary when the Gaussian block has a closed-form update.

Any such model should predeclare the columns and rank tolerance used to build
\(Z\). The present repository adds only deterministic linear-algebra fixtures;
it does not add a posterior analysis to existing braid results.

The same distinction appears in sports models. Public predictors and
market-implied probabilities can form \(X\), while \(Z\gamma\) represents a
putative matchup-specific residual signal. Orthogonality prevents that
residual from duplicating the declared predictors, but it does not establish a
profitable edge. Such a claim would additionally require chronological
out-of-sample evaluation, bookmaker-margin adjustment, leakage controls, and a
structured prior that does not assign an unconstrained effect to every game.

## Verification

Run:

```text
python scripts/check_orthogonal_latent_regression.py
python -m unittest tests.test_orthogonal_latent_regression
```

The checker verifies dimensions, orthogonality, projector identities,
fixed-effect recovery in a noiseless fixture, and the closed-form Gibbs
moments.
