# Kelly Growth and Sequential Depletion

## Source boundary

The linked UCLA document is Thomas Ferguson's lecture note, *The Kelly
Betting System for Favorable Games*. It explains the classical even-money
calculation and cites J. L. Kelly Jr.'s 1956 paper, *A New Interpretation of
Information Rate*. It is not itself the original Kelly paper.

For an even-money repeated gamble with win probability \(p\), staking fraction
\(f\in[0,1)\) gives conditional expected log growth

\[
g_p(f)=p\log(1+f)+(1-p)\log(1-f).
\]

This strictly concave function is maximized by

\[
f^*=(2p-1)_+.
\]

For net decimal payoff \(b>0\) per unit stake,

\[
g_{p,b}(f)=p\log(1+bf)+(1-p)\log(1-f),
\]

and

\[
f^*=\left(\frac{bp-(1-p)}{b}\right)_+
\]

subject to the admissible stake bound. These are standard Kelly formulas, not
new results of this repository.

## Exact separation from depletion ordering

For deterministic depletion sizes \(x_{\pi(k)}>0\), reserve \(q>0\), and

\[
R_k=q+\sum_{j=k}^n x_{\pi(j)},
\]

the log shock at step \(k\) is

\[
d_k=-\log\left(1-\frac{x_{\pi(k)}}{R_k}\right)
=\log\frac{R_k}{R_{k+1}}.
\]

Therefore

\[
\sum_{k=1}^n d_k
=\log\frac{q+\sum_i x_i}{q},
\]

independent of the order \(\pi\). This is the telescoping core behind the
log-depletion majorization analysis. By contrast, the raw surrogate

\[
\sum_k\frac{x_{\pi(k)}}{R_k}
\]

is order-sensitive.

Kelly and sequential depletion consequently answer different questions:

- Kelly selects exposure to uncertain multiplicative returns.
- Sequential depletion orders already-declared deterministic decrements.
- A deterministic loss has no favorable Kelly stake; the growth-optimal
  exposure is zero when abstention is available.
- The sequential-depletion ordering theorem is not a bankroll strategy.

## Estimated edges

Suppose a model estimates an even-money win probability \(\widehat p\) and
uses \(f=2\widehat p-1\). If the true probability is \(p\), the actual growth
rate is \(g_p(f)\), not \(g_{\widehat p}(f)\). For example, the checker records
that an estimate \(\widehat p=0.55\) recommends \(f=0.10\), but if
\(p=0.51\), that stake has negative expected log growth even though the game
has a small positive edge.

Orthogonalizing a latent predictor against public design variables can make
an incremental signal identifiable in the fitted model. It does not establish
that \(\widehat p\) is calibrated closely enough for Kelly sizing. A wagering
claim would additionally require:

- chronological out-of-sample calibration;
- odds and bookmaker-margin adjustment;
- dependence-aware portfolio treatment for simultaneous bets;
- leakage and selection controls;
- explicit model-uncertainty or robust/fractional sizing.

The repository does not place wagers, recommend a stake, or claim a profitable
sports model.

## Dynamic information

Ferguson's note also shows why the method is naturally sequential. At stage
\(k\), the relevant probability is the conditional predictive probability

\[
p_k=P(Y_k=1\mid\mathcal F_{k-1}).
\]

Under the note's assumptions, maximizing the one-step conditional expected
log increment yields the globally optimal expected terminal log wealth. This
does not automatically extend to arbitrary market impact, correlated
simultaneous positions, uncertain odds, or misspecified probabilities.

## Verification

Run:

```text
python scripts/check_kelly_depletion_boundary.py
python -m unittest tests.test_kelly_depletion_boundary
```

The checker verifies the closed-form optima, the telescoping identity over all
permutations of a small depletion fixture, the order sensitivity of the raw
surrogate, and the estimated-edge overbet example.

## References

- Thomas S. Ferguson, *The Kelly Betting System for Favorable Games*:
  <https://www.math.ucla.edu/~tom/stat596/Kelly.pdf>
- J. L. Kelly Jr. (1956), *A New Interpretation of Information Rate*,
  *Bell System Technical Journal* 35(4), 917-926:
  <https://doi.org/10.1002/j.1538-7305.1956.tb03809.x>
- Leo Breiman (1961), *Optimal Gambling Systems for Favorable Games*,
  *Proceedings of the Fourth Berkeley Symposium*, volume 1, 65-78.
