# B3 Selection and Survivorship Audit

## Scope

This is a denominator audit of existing CSV artifacts. It did not regenerate
braids, rerun Spherogram, SnapPy, or Regina, or modify any validation label.
Existing confirmed knot counts remain unchanged.

The central warning is the same one illustrated by the returning-aircraft
example of survivorship bias: the rows that reach named-knot confirmation are
the visible survivors of earlier filters. The missing and deferred rows are
part of the scientific result, not bookkeeping noise.

There is a complementary flux interpretation. Smith et al. (2026) found that
sprinkler torque tracks fluid momentum flux through the device rather than the
total angular momentum stored in the fluid. Here the useful quantity is
likewise the row flux through each selection boundary, not only the final stock
of named knots. This is an analogy about accounting, not a claim that the braid
pipeline obeys sprinkler fluid mechanics.

## Visible validation funnel

| Source | Validator rows | One component | Named confirmed | Confirmed / validator | Confirmed / one-component | Unidentified one-component |
| --- | --- | --- | --- | --- | --- | --- |
| direct_random_B3 | 30000 | 20078 | 1607 | 5.357% | 8.004% | 13300 |
| eigen_B3_original | 2889 | 462 | 17 | 0.588% | 3.680% | 367 |
| tuned_B3 | 353 | 103 | 5 | 1.416% | 4.854% | 78 |

`Validator rows` is the earliest denominator available in these three
validation files. It is not asserted to be the number of attempted paths.
In particular, the eigen and tuned inputs are already reliability-filtered.
Their upstream failed, ambiguous, empty, or excluded trajectories cannot be
recovered from the named-knot CSVs alone.

## Conditional Regina decomposition

| Source | Probe coverage | unknot_like_probe | nontrivial_signal_probe |
| --- | --- | --- | --- |
| direct_random_B3 | 13300/13300 (100.000%) | 4431 (33.316%) | 8869 (66.684%) |
| eigen_B3_original | 367/367 (100.000%) | 294 (80.109%) | 73 (19.891%) |
| tuned_B3 | 78/78 (100.000%) | 59 (75.641%) | 19 (24.359%) |

These percentages condition on rows that survived to a one-component closure
and then remained unidentified. They do not estimate unconditional knot
probabilities. `unknot_like_probe` is not `confirmed_unknot`, and
`nontrivial_signal_probe` is not a named knot.

## What the audit changes

It changes interpretation, not counts:

1. A confirmed-only spectrum describes the named tail among surviving rows.
   It does not by itself describe the full output distribution of a driver.
2. Cross-source confirmation rates are conditional on source-specific
   preselection. Direct random, eigen, and tuned rows do not share a documented
   common attempted-path denominator in these artifacts.
3. The Regina result remains useful because probe coverage of the unresolved
   one-component bucket is complete here. Its source contrast is still
   conditional on reaching that bucket.
4. Projection probes and curated candidate validation are later filters. Their
   hit rates must not be reported as corpus prevalence without restoring the
   earlier denominators.

## Required reporting rule

Every future topology claim should report a stage vector:

`attempted -> finite path -> reliable extraction -> nonempty reduced word ->
closure built -> one component -> invariant completed -> named confirmation`

If an earlier denominator is unavailable, the report should say
`not recorded`, not silently begin with the surviving subset. Counts for
timeouts, backend errors, deferrals, links, ambiguous rows, and empty words
should remain visible.

## Interpretation

The strongest existing statement remains conditional: among the current
validated short-word rows, source-dependent grammar is associated with a
different confirmed-knot spectrum, and the unresolved one-component reservoir
also differs by source under the auxiliary Regina probe. A stronger
generator-level probability claim requires a shared attempted-path denominator
and explicit accounting for every selection gate.

## Reversal caution

The reverse-sprinkler result also helps separate two operations that should not
be conflated. Exact time reversal of a collision-free labeled configuration
path represents the inverse braid, subject to the endpoint-label convention.
Reversing a physical forcing protocol in a dissipative, stochastic, or
geometry-dependent driver does not generally retrace the original path and
therefore need not generate the inverse braid. Any future "forward versus
reverse" experiment must specify which operation is being tested.

## Reference

J. E. Smith, M. Zuo, W. Kuhlke, B. Sprinkle, and L. Ristroph, "Geometry
controls momentum flux in the sprinkler problem," *Proceedings of the National
Academy of Sciences* 123(30), e2537479123 (2026).
https://doi.org/10.1073/pnas.2537479123
