# ZDD Braid-Family Report

The checker compiles the fixed-length language whose
declared finite braid signature is the identity modulo 2.
Finite quotient states are discovered by FIFO breadth-first
search; the ZDD is built by memoized LIFO recursion.

For word length `L`, quotient state count `s`, and alphabet
size `a`, the direct layered construction has at most
`L*s*a` nonterminal nodes before any additional sharing.
Every generated fixture satisfies this exact bound.

A uniform integer rank on `[0,count)` maps bijectively to
an accepted word by cached low/high subtree counts. The
sample CSV checks this exact generator without rejection.

The family cardinalities are computed from the DAG without
enumerating accepted words. Node count depends strongly on
the variable order and accepted state set; no universal
compression ratio is claimed.

ZDDs preserve finite set-family semantics. They do not by
themselves preserve infinite braid equality, closure type,
or Tsirelson black-noise structure.
