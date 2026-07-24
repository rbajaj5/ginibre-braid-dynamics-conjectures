# External Proof Review

Requested reviewer: Ben Burns.

The repository owner should invite the reviewer through GitHub using the
privately supplied email address. The address is intentionally not stored here.

## Review Priorities

1. Check the distinction among matrix Ginibre OU dynamics, elliptic Ginibre
   dynamics, and Ginibre interacting Brownian motion.
2. Verify T1's discriminant-winding normalization on a positive half-twist.
3. Check that T2 explicitly states every symmetry assumption required by the
   braid extraction and reliability filter.
4. Check that each conjecture has a falsifier and does not hide an empirical
   assumption inside a definition.
5. Check L1-L6 independently of the Python implementation.
6. Inspect whether C1 can be formulated from the known overlap covariance
   equations without assuming a Markov eigenvalue process.
7. Check that the scaling in C2 is stated before examining outcomes.
8. Check that gap and overlap normalization in C3 is fixed before comparison.
9. Flag every place where a bounded computation could be mistaken for a general
   proof.

## Suggested Review Output

Open one GitHub issue per substantive concern using:

```text
[proof] short description
[definition] short description
[experiment] short description
[scope] short description
```

An approval should say which statements were checked. Silence is not treated as
proof approval.
