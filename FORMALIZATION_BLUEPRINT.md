# Formalization Blueprint

Ben Burns is designated by the repository owner to supervise formalization.
This statement records the intended review role; it is not an assertion that
any proof has already been reviewed or approved.

## Target

Formalize the exact B3 arithmetic layer before attempting stochastic Ginibre
claims. A Lean, Isabelle, or Coq development should not depend on floating
point computation or knot-table software for T4-T7.

## Minimal Definitions

1. Signed B3 words over `{+/-1,+/-2}`.
2. Word evaluation in `Mat(2,2,Z)`.
3. The matrices

   ```text
   A = [[1,1],[0,1]]
   B = [[1,0],[-1,1]].
   ```

4. The induced permutation in `S3`.
5. The integer shadow `abs(2-tr(M))`.
6. The trace recurrence `u_(n+1)=r*u_n-u_(n-1)`.

## Lemma Dependency Graph

```text
det(A)=det(B)=1
          |
          v
      image in SL2(Z)

ABA=BAB --------------------> rho_-1 is a B3 representation
                                      |
                                      +--> (AB)^3=-I
                                      |
                                      +--> reduction mod 2 agrees with S3
                                                     |
                                                     v
                                      knot closure => odd shadow

det(M)=1 --> det(I-M)=2-tr(M)

Cayley-Hamilton --> trace-power recurrence
```

The Burau-Alexander theorem should initially enter as an imported classical
theorem with an explicit citation and convention. A later development may
formalize it from Seifert matrices or Fox calculus.

## Proposed Formal Statements

```text
burau_braid_relation:
  A * B * A = B * A * B

burau_generator_det:
  det A = 1 and det B = 1

burau_full_twist:
  eval [1,2,1,2,1,2] = -I

sl2_det_I_sub:
  det M = 1 -> det (I-M) = 2-tr M

knot_permutation_odd_shadow:
  cycles(perm word)=1 -> Odd (2-tr(eval word))

sl2_trace_power_recurrence:
  det M=1 -> tr(M^(n+2)) = tr(M)*tr(M^(n+1))-tr(M^n)
```

## Review Checklist for Ben

1. Fix one reduced-Burau convention and verify every generator matrix.
2. Distinguish equality in `SL(2,Z)` from equality in `PSL(2,Z)`.
3. Check that component count uses the standard closure permutation.
4. Keep the Burau-Alexander formula scoped to knot closures when calling the
   value a knot determinant.
5. Reject any inference from prime determinant to prime knot.
6. Keep Schubert's two-bridge primality theorem as an imported theorem unless
   bridge-number theory is intentionally formalized.
7. Require topology validation before C15 uses the phrase `prime knot`.

## Automation Boundary

The Python checker is a regression oracle, not a proof assistant. It can
generate examples and detect convention errors. Formal proof obligations must
not call Python, SnapPy, Spherogram, or Regina as trusted kernels.
