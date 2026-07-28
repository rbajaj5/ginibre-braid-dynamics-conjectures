# Finite-Shadow Braid Bellman Report

The hard finite-horizon Bellman recursion decides whether
the identity shadow is reachable. With zero stage cost,
the temperature-one soft Bellman value is `-log N`, where
`N` is the number of accepted action words.

The recovered partition counts match the exact ZDD counts
at every tested horizon 1 through 10.

This is a discrete dynamic-programming identity on a
declared finite quotient. It is not a Hamilton-Jacobi-
Bellman equation for continuous eigenvalue dynamics.
