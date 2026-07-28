# NP-Witness Generation and Braid Multiplicity

## Source result

Bellare, Goldreich, and Petrank prove that for any fixed NP relation \(R\),
there is a probabilistic polynomial-time algorithm with an NP oracle that,
on input \(x\), outputs a uniformly distributed member of

\[
R_x=\{w:R(x,w)=1\},
\]

conditioned on the algorithm not returning its failure symbol. Their
construction applies limited-independence hashing directly to witness
generation.

The theorem distinguishes:

- exact uniformity conditioned on success;
- almost uniformity measured in statistical distance; and
- the generator's separate probability of failure.

Those distinctions match this repository's insistence that failure,
rejection, and conditional output laws be reported separately.

## T92. Bounded finite-shadow braid languages admit oracle-uniform generation

Fix:

- a finite signed Artin alphabet \(\Sigma\);
- a word length bound \(L\);
- a finite braid-shadow verifier \(V\), computable in polynomial time; and
- a declared accepting set of shadow states.

Define

\[
R(x,w)=1
\]

when \(w\in\Sigma^L\) and the verifier accepts \(w\), where \(x\) contains the
finite verifier, length, and target description. This is an NP relation
(indeed, its witness predicate is in P). Therefore the
Bellare-Goldreich-Petrank theorem yields an exact uniform generator over the
accepted braid words, conditioned on nonfailure, running in probabilistic
polynomial time with an NP oracle.

**Status:** `proved_exact_from_published_result`.

This is a direct specialization of the published theorem. It is not a new
complexity-theoretic result.

## Comparison with the ZDD route

T86 gives exact uniform generation after the accepted finite family has been
compiled into a ZDD. Rank-based unranking then has no rejection or oracle
calls. The two routes make different costs visible:

| Route | Up-front representation | Generation guarantee | Hidden cost |
|---|---|---|---|
| ZDD | Explicit reduced decision diagram | Exact uniform family member | ZDD construction may be large |
| NP-oracle hashing | Succinct NP verifier | Exact uniform witness conditioned on success | NP oracle and explicit failure probability |

Neither route provides cryptographic pseudorandomness merely from
distributional uniformity.

## Word-uniform is not braid-uniform

The witness relation above treats a word as the sampled object. Distinct words
can represent the same:

- permutation endpoint;
- braid element;
- conjugacy class;
- closure link or knot type.

Consequently the pushforward of the uniform word law is weighted by
presentation multiplicity. The checker enumerates all signed \(B_3\) words of
length two. Since signs disappear under \(B_3\to S_3\), the identity
permutation receives eight of the sixteen words while the two reachable
three-cycles receive four each. Thus exact word-uniformity pushes forward to

\[
(1/2,1/4,1/4),
\]

not the uniform law on the three reachable permutation states.

Uniform generation of braid elements would require a relation with one
canonical witness per element, or an explicit multiplicity correction. Uniform
knot-type generation is harder still because closure and Markov equivalence
introduce additional many-to-one structure.

## C67. Canonical quotient-uniform braid generation

Can one define a polynomially bounded canonical witness relation for a useful
finite family of braid elements, conjugacy classes, or closure types such that:

1. each target object has exactly one accepted witness;
2. membership and canonicity are polynomial-time verifiable; and
3. the family retains the source constraints needed by the stochastic-driver
   experiments?

**Status:** `open`.

Garside normal forms address equality of braid elements, but they do not by
themselves solve conjugacy-uniform or closure-knot-uniform generation under
the project's geometric reliability constraints.

## Verification

Run:

```text
python scripts/check_braid_witness_multiplicity.py
python -m unittest tests.test_braid_witness_multiplicity
```

The finite enumeration is a multiplicity fixture. It does not reproduce the
oracle generator or prove its complexity bound.

## Reference

M. Bellare, O. Goldreich, and E. Petrank, *Uniform Generation of NP-witnesses
using an NP-oracle*:
<https://cseweb.ucsd.edu/~mihir/papers/ug.pdf>
