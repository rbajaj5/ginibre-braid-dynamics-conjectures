# What survives when the strands return?

Take the [two braids A and B](README.md#same-crossings-different-knots).
Follow A, then retrace B in reverse. The relative braid D = AB⁻¹ is pure.
Each strand returns to its own position. Every pair of strands has net
winding zero. Can a flat connection still detect the trip?

**Yes, at second order** for the connection below. This question concerns
a based loop of three labeled points. The separate [Alexander calculation](NUMBER_THEORY_AND_PRIME_KNOTS.md#what-the-determinant-forgets)
distinguishes the knots obtained by closing A and B individually. Closing D
would produce three components.

## Which information does exchange preserve?

| Observation | Value for D |
| --- | --- |
| Endpoint permutation | Identity |
| Pairwise windings in order 01, 02, 12 | (0, 0, 0) |
| Reduced Burau matrix at t = −1 | `[[-463, -1072], [-352, -815]]` |
| Coefficient of h² in the transport below | `[[8, -16], [16, -8]]` |

Two comparisons explain the example.

- **Little disks.** The space of three labeled little disks in the plane
  has the homotopy type of three distinct ordered points. Its fundamental
  group is the pure braid group. This is the part of the E₂ picture that
  remembers D. Restricting exchange to a symmetric tensor structure imposes
  two successive identical adjacent swaps equal to the identity. The braid
  action then factors through the symmetric group and loses D.
- **Shtuka legs.** Legs mark the points of bundle modifications, with the
  final bundle related to the initial one by Frobenius pullback. Ordinary
  geometric Satake fusion supplies a symmetric exchange constraint. That
  constraint alone cannot distinguish A from B. Shtuka cohomology can carry
  additional arithmetic data. No action of Frobenius is computed here.

In the flat-connection picture the singular loci are the **collision
diagonals** where two point coordinates agree. The residue matrices act
on a fiber over configuration space. A coweight specifying the relative
position of a modification at a leg has a different role. The comparison
does not identify these data or assign a shtuka to a complex matrix path.

## A calculation in two representations

Use the reduced Burau matrices from the [polynomial implementation](src/alexander.py).
Write S₀₁ and S₁₂ for the two generators evaluated at t = 1 and set
S₀₂ = S₀₁ S₁₂ S₀₁. The matrices Rᵢⱼ = I − Sᵢⱼ are

~~~text
R01 = [[2, -1], [ 0, 0]]
R02 = [[1,  1], [ 1, 1]]
R12 = [[0,  0], [-1, 2]].
~~~

Their sum is 3I. Thus each R commutes with the sum of the other two,
the infinitesimal braid relations for three points. Use positive
counterclockwise full twists, chronological products from left to right
and the [logarithmic connection](CONTINUOUS_BRAID_GENERATOR_AND_MONODROMY.md#3-infinitesimal-braids-and-kz-holonomy)
with transport defined by

~~~text
dU = U h Σ Rᵢⱼ dlog(zᵢ − zⱼ)/(2πi),    U(0) = I.
~~~

For a pure braid both this transport and the Burau matrix at t = 1+h
start with I. Their linear coefficients are the same sum of the Rᵢⱼ
weighted by the pairwise winding numbers. For transport, integrate each
logarithmic form. For Burau, differentiate the square of each generator
at t = 1 to obtain I − Sᵢⱼ, then conjugate for the remaining pair.

The pair windings give the abelianization of the pure braid group. Hence D
is a product of commutators of pure braids. With the convention
`[P,Q] = P Q P⁻¹ Q⁻¹`, the coefficient of h² in the commutator of
`I+hX+O(h²)` and `I+hY+O(h²)` is `XY−YX`. It only depends on the
linear coefficients. The two representations therefore agree through
order two on D. This argument makes no assertion about higher orders.

Expanding each Laurent monomial in the Burau matrix via
`(1+h)^k = 1 + kh + k(k−1)h²/2 + O(h³)` gives

~~~text
ρ₁₊ₕ(D) = I + h² [[8, -16], [16, -8]] + O(h³).
~~~

## Reproduce

Run `python -m unittest discover -s tests -p test_alexander.py -v`.
The [relative loop test](tests/test_alexander.py) checks the three Taylor
coefficients with integer arithmetic. It independently contracts the
sampled second-level pair-log signature with the ordered products of the
R matrices at 15, 32 and 63 steps per crossing. Entrywise errors must be
below 10⁻¹⁰. This numerical check only covers the stated paths and grids.

## Sources

- [Li-Huerta, *How shtukas were invented*](https://math.mit.edu/~sdlh/notes/shtukas_intro.pdf), definitions of legs and modifications.
- [Richarz, *A new approach to the geometric Satake equivalence*](https://arxiv.org/abs/1207.5314), Theorem 2.24(ii) on symmetric fusion.
- [Fresse, *Little discs operads, graph complexes and Grothendieck–Teichmüller groups*](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/benoit_fresse/Manuscripts/EnOperadHomotopy-II.pdf), on labeled configurations.
- [Wilson, *Five definitions of the (pure) braid group*](https://websites.umich.edu/jchw/RTG-Braids.pdf), Exercise 7 on abelianization.
- [Cirio and Faria Martins](https://arxiv.org/abs/1106.0042), introduction on KZ flatness, infinitesimal braid relations and monodromy.
