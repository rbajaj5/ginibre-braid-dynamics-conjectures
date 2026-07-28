# Primary References

The machine-readable literature-open-problem index is
[`conjecture_source_index_v2.csv`](conjecture_source_index_v2.csv). It keeps
published conjectures, published questions, empirical ansatzes, and
repository-derived targets distinct.

## Random Knots And Positive Three-Braids

- Nathan M. Dunfield and Giulio Tiozzo, "Roots of Alexander polynomials of
  random positive 3-braids," *Advances in Mathematics* 471 (2025), 110254.
  https://arxiv.org/abs/2402.06771
- Chaim Even-Zohar, "Models of Random Knots," *Journal of Applied and
  Computational Topology* 1 (2017), 263-296.
  https://arxiv.org/abs/1711.10470
- Nicholas Owad and Anastasiia Tsvietkova, "Random meander model for links"
  (2022).
  https://arxiv.org/abs/2205.03451
- Marthe de Crouy-Chanel and Damien Simon, "Random knots in three-dimensional
  three-colour percolation: numerical results and conjectures" (2018).
  https://arxiv.org/abs/1811.09066
- A. Xiong, A. J. Taylor, M. R. Dennis, and S. G. Whittington, "Knot
  probabilities in equilateral random polygons" (2021).
  https://arxiv.org/abs/2108.07197
- Jason Cantarella, Tetsuo Deguchi, Henrik Schumacher, Clayton Shonkwiler, and
  Erica Uehara, "Random knotting in very long off-lattice self-avoiding
  polygons" (2026).
  https://arxiv.org/abs/2601.04102
- Jason Cantarella, Harrison Chapman, and Matt Mastin, "Knot Probabilities in
  Random Diagrams" (2015).
  https://arxiv.org/abs/1512.05749
- Harrison Chapman, "Slipknotting in Random Diagrams" (2018).
  https://arxiv.org/abs/1803.07114
- Joan S. Birman and William W. Menasco, "Erratum: Studying Links via Closed
  Braids IV: Composite Links and Split Links" (2004).
  https://arxiv.org/abs/math/0407403

## Knot Distortion, Lee Homology, and Convex Optimization

- John Pardon, "On the distortion of knots on embedded surfaces," *Annals of
  Mathematics* 174 (2011), 637-646.
  https://arxiv.org/abs/1010.1972
- John Pardon, "The link concordance invariant from Lee homology," *Algebraic
  & Geometric Topology* 12 (2012), 1081-1098.
  https://www.math.stonybrook.edu/~jpardon/manuscripts/07_leeconcordance.pdf
- Elizabeth Denne and John M. Sullivan, "Convergence and isotopy type for
  graphs of finite total curvature," in *Discrete Differential Geometry*
  (2008).
  https://arxiv.org/abs/math/0606008
- Eric J. Rawdon and Jonathan K. Simon, "Polygonal approximation and energy
  of smooth knots."
  https://arxiv.org/abs/math/0305414
- Lukas Studer, "Note on the distortion of (2,q)-torus knots," *Archiv der
  Mathematik* 108 (2017), 109-114.
  https://doi.org/10.1007/s00013-016-0988-z
- Jacob Rasmussen, "Khovanov homology and the slice genus," *Inventiones
  Mathematicae* 182 (2010), 419-447.
  https://arxiv.org/abs/math/0402131
- Stephen Boyd and Lieven Vandenberghe, *Convex Optimization*, Cambridge
  University Press (2004).
  https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf

Pardon's distortion bounds, Lee filtration, and random-polygon methods are
distinct inputs. T60 uses the first two only as exact complexity coordinates.
T61 uses the standard satellite Alexander formula and elementary Newton
interval arithmetic. Boyd--Vandenberghe supplies the convex/KKT boundary:
KKT conditions certify the convex local subproblems, not the global
nonconvex knot-distortion problem.

T73 uses elementary tangent-modulus estimates and the published isotopy
theory for finite-total-curvature knots. Rawdon--Simon concerns convergence
of regularized knot energies, not Pardon's distortion infimum. Neither source
settles the low-regularity rectifiable-versus-polygonal question C49.

## Ginibre Ensembles and Matrix Dynamics

- Jean Ginibre, "Statistical ensembles of complex, quaternion, and real
  matrices," *Journal of Mathematical Physics* 6 (1965), 440-449.
  https://doi.org/10.1063/1.1704292
- Zdzislaw Burda, Jacek Grela, Maciej A. Nowak, Wojciech Tarnowski, and Piotr
  Warchol, "Dysonian dynamics of the Ginibre ensemble," *Physical Review
  Letters* 113 (2014), 104102.
  https://doi.org/10.1103/PhysRevLett.113.104102
- Jean-Paul Blaizot, Jacek Grela, Maciej A. Nowak, Wojciech Tarnowski, and
  Piotr Warchol, "Ornstein-Uhlenbeck diffusion of hermitian and non-hermitian
  matrices - unexpected links," arXiv:1512.06599.
  https://arxiv.org/abs/1512.06599
- Satoshi Yabuoku, "Eigenvalue processes of elliptic Ginibre ensemble and their
  overlaps," arXiv:2004.05872.
  https://arxiv.org/abs/2004.05872
- Syota Esaki, Makoto Katori, and Satoshi Yabuoku, "Eigenvalues,
  eigenvector-overlaps, and regularized Fuglede-Kadison determinant of the
  non-Hermitian matrix-valued Brownian motion," arXiv:2306.00300.
  https://arxiv.org/abs/2306.00300

## Eigenvector Overlaps

- Paul Bourgade and Guillaume Dubach, "The distribution of overlaps between
  eigenvectors of Ginibre matrices," *Probability Theory and Related Fields*
  177 (2020), 397-464.
  https://doi.org/10.1007/s00440-019-00920-4

Eigenvector overlaps quantify nonnormal spectral sensitivity and control the
joint increments of eigenvalues under Dyson-type matrix dynamics. They are not
optional nuisance variables in a path-level Ginibre braid model.

Yabuoku's elliptic-Ginibre noncollision proof is especially close to the
discriminant-clock branch: it defines the reciprocal Vandermonde, derives its
complex local-martingale SDE, computes overlap-dependent real quadratic
variations, and uses a Brownian time change. The repository therefore does
not claim the stochastic Vandermonde/overlap/time-change mechanism as new.
The narrower audited residue is the circular discriminant-argument clock
combined with classical braid abelianization.

## Ginibre Interacting Brownian Motion

- Hirofumi Osada, "Infinite-dimensional stochastic differential equations
  related to random matrices," *Probability Theory and Related Fields* 153
  (2012), 471-509.
  https://doi.org/10.1007/s00440-011-0352-9
- Yosuke Kawamoto and Hirofumi Osada, "Finite-particle approximations for
  interacting Brownian particles with logarithmic potentials," *Journal of the
  Mathematical Society of Japan* 70 (2018), 921-952.
  https://doi.org/10.2969/jmsj/75717571
- Hirofumi Osada, "Vanishing self-diffusivity in Ginibre interacting Brownian
  motions in two dimensions," *Probability Theory and Related Fields* 192
  (2025), 1325-1372.
  https://doi.org/10.1007/s00440-024-01303-2

These particle-system papers concern planar logarithmic interaction with the
Ginibre point field as equilibrium. They are not silently identified with the
finite-dimensional eigenvalue process of a nonnormal matrix OU diffusion.

## Eigenvalue Braids and Discriminants

- Charles C. Wojcik, Kai Wang, Avik Dutt, Janet Zhong, and Shanhui Fan,
  "Eigenvalue topology of non-Hermitian band structures in two and three
  dimensions," *Physical Review B* 106 (2022), L161401.
  https://doi.org/10.1103/PhysRevB.106.L161401
- Yogesh S. S. Patil et al., "Measuring the knot of non-Hermitian degeneracies
  and non-commuting braids," *Nature* 607 (2022), 271-275.
  https://doi.org/10.1038/s41586-022-04796-w
- Michael Lonne, "Braid monodromy of hypersurface singularities,"
  arXiv:math/0602371.
  https://arxiv.org/abs/math/0602371
- Heming Wang, Lingling Fan, and Shanhui Fan,
  "One-dimensional non-Hermitian band structures as Riemann surfaces,"
  arXiv:2401.11661.
  https://arxiv.org/abs/2401.11661

The configuration-space identity `pi_1(UConf_n(C)) = B_n` and the associated
discriminant description are classical. This repository applies them to random
matrix paths rather than claiming them as new.

## Brownian Braids and Covering-Space Statistics

- Sergei Nechaev and Raphael Voituriez, "Conformal geometry and invariants of
  3-strand Brownian braids," *Nuclear Physics B* 714 (2005), 336-356.
  https://doi.org/10.1016/j.nuclphysb.2005.02.019
- Xi Geng and Gautam Iyer, "Long time asymptotics of heat kernels and Brownian
  winding numbers on manifolds with boundary," *ALEA* 18 (2021), 1297-1323.
  https://doi.org/10.30757/ALEA.v18-48

Nechaev and Voituriez already study non-Abelian B3 statistics for independent
planar Brownian particles using a universal-cover construction. The proposed
Ginibre work must therefore distinguish itself through nonnormal
matrix-generated dynamics, overlap conditioning, bridges, or new observables.

## Diagrammatic Knot Computation

- Benjamin A. Burton, Ryan He, Amanda de Paiva, and Daniel Hui,
  "Hard diagrams of the unknot," arXiv:2104.14076.
  https://arxiv.org/abs/2104.14076
- Adam M. Lowrance, Emily R. McNeill, and Roland van der Veen,
  "The straight knots," arXiv:1801.10428.
  https://arxiv.org/abs/1801.10428
- Roger Frigerio and Daniel Tubbenhauer,
  "The KnotMosaics package for SageMath," arXiv:2605.14189.
  https://arxiv.org/abs/2605.14189

Burton et al. provide a particularly useful image-automation benchmark:
orthogonal diagrams D28, D43, and PZ78, exact crossing counts, and
Regina-compatible signed Gauss codes. The fixture branch uses the figure
pixels for crossing localization and the codes only as independent validation
data. It does not claim to resolve the exact Reidemeister height of PZ78 or
the proposed unbounded-family direction.

## Scalar Brownian Windings and Circle Diffusions

- Samuel F. Edwards, "Statistical mechanics with topological constraints: I,"
  *Proceedings of the Physical Society* 91 (1967), 513-519.
  https://doi.org/10.1088/0370-1328/91/3/301
- Christopher C. Gerry and Vijay A. Singh, "Feynman path-integral approach to
  the Aharonov-Bohm effect," *Physical Review D* 20 (1979), 2550-2554.
  https://doi.org/10.1103/PhysRevD.20.2550
- Jordan Cotler, *A Note on Brownian Windings* (unpublished note supplied to
  the repository owner, 2018).
- Marc Yor, "Loi de l'indice du lacet brownien, et distribution de
  Hartman-Watson," *Zeitschrift fur Wahrscheinlichkeitstheorie und Verwandte
  Gebiete* 53 (1980), 71-95.
  https://doi.org/10.1007/BF00531612
- Roger Mansuy and Marc Yor, *Aspects of Brownian Motion*, Springer, 2008,
  Theorem 5.4.
  https://doi.org/10.1007/978-3-540-49966-4
- J. H. Hannay, "Winding number correlation for a Brownian loop in a plane,"
  *Journal of Physics A* 52 (2019), 065001.
  https://arxiv.org/abs/1809.08122
- J. H. Hannay and Michael Wilkinson, "Mean square winding angle of Brownian
  motion around an impenetrable cylinder," *Journal of Physics A* 55 (2022),
  194006.
  https://arxiv.org/abs/2201.04567
- Huanyu Wen and Jean-Luc Thiffeault, "Winding of a Brownian particle around
  a point vortex" (2018).
  https://arxiv.org/abs/1810.13364
- Cristiano Nisoli and Alan R. Bishop, "Attractive Inverse Square Potential,
  U(1) Gauge, and Winding Transitions" (2013).
  https://arxiv.org/abs/1304.2710
- Anupam Kundu, Alain Comtet, and Satya N. Majumdar, "Winding statistics of a
  Brownian particle on a ring," *Journal of Physics A* 47 (2014), 385001.
  https://arxiv.org/abs/1406.0419
- Karel Proesmans and Bernard Derrida, "Large-deviation theory for a Brownian
  particle on a ring: a WKB approach," *Journal of Statistical Mechanics*
  (2019), 023201.
  https://arxiv.org/abs/1809.10587

Edwards and Gerry-Singh develop winding constraints and Aharonov-Bohm flux
methods. Cotler identifies normalized integer-order Bessel coefficients as
fixed-winding probabilities, but those integer labels are angular Fourier
modes. Actual winding sectors are Fourier dual to flux. Yor's Brownian-lace
law has a Cauchy-mixture representation; Mansuy-Yor state it explicitly, and
Hannay emphasizes its infinite variance. This corrects T36 rather than
extending the Skellam claim.

Kundu-Comtet-Majumdar and Proesmans-Derrida mark the separate circle-confined
literature. The repository's T37 is the elementary return-bridge
method-of-images law, while T38 records the standard twisted generator needed
for periodic nonlinear drift. None of these sources makes a general nonlinear
B3 law Skellam.

## McShane Probability and Matrix-Model Recursion

- Greg McShane, "Simple geodesics and a series constant over Teichmuller
  space," *Inventiones Mathematicae* 132 (1998), 607-632.
  https://doi.org/10.1007/s002220050235
- Greg McShane and Igor Rivin, "Simple curves on hyperbolic tori,"
  arXiv:math/0005220.
  https://arxiv.org/abs/math/0005220
- Maryam Mirzakhani, "Simple geodesics and Weil-Petersson volumes of moduli
  spaces of bordered Riemann surfaces," *Inventiones Mathematicae* 167
  (2007), 179-222.
  https://doi.org/10.1007/s00222-006-0013-2
- Bertrand Eynard and Nicolas Orantin, "Weil-Petersson volume of moduli
  spaces, Mirzakhani's recursion and matrix models," arXiv:0705.3600.
  https://arxiv.org/abs/0705.3600
- Francois Labourie and Ser Peow Tan, "The Probabilistic Nature of McShane's
  Identity" (preprint).
  https://math.univ-cotedazur.fr/~labourie/preprints/pdf/BowditchGD.pdf
- Robbert Dijkgraaf and Cumrun Vafa, "Matrix Models, Topological Strings, and
  Supersymmetric Gauge Theories," *Nuclear Physics B* 644 (2002), 3-20.
  https://arxiv.org/abs/hep-th/0206255

McShane's summands are geometrically normalized cusp-gap measures. Labourie
and Tan make the harmonic-tree probability interpretation explicit.
Mirzakhani's integration formula turns the conditional simple-geodesic law
into exact Weil-Petersson integrals, and Eynard-Orantin identify the
Laplace-transformed volume recursion with matrix-model loop equations. The
Dijkgraaf-Vafa correspondence is broader motivation, not the direct proof of
the McShane matrix-model link.

## Infinitesimal Braids, KZ Monodromy, and Iterated Integrals

- Toshitake Kohno, "On the holonomy Lie algebra and the nilpotent completion of
  the fundamental group of the complement of hypersurfaces," *Nagoya
  Mathematical Journal* 92 (1983), 21-37.
  https://doi.org/10.1017/S0027763000020123
- Toshitake Kohno, "Monodromy representations of braid groups and Yang-Baxter
  equations," *Annales de l'Institut Fourier* 37(4) (1987), 139-160.
  https://doi.org/10.5802/aif.1114
- Toshitake Kohno, "Higher holonomy maps for hyperplane arrangements,"
  *European Journal of Mathematics* 6 (2020), 905-927.
  https://doi.org/10.1007/s40879-019-00382-z
- Rafal Komendarczyk, Robin Koytcheff, and Ismar Volic, "Diagram complexes,
  formality, and configuration space integrals for spaces of braids,"
  arXiv:1805.09242.
  https://arxiv.org/abs/1805.09242
- Louis Funar, "Vassiliev invariants I: Braid groups and rational homotopy
  theory," arXiv:q-alg/9510008.
  https://arxiv.org/abs/q-alg/9510008

These references establish that KZ flat connections, infinitesimal braid
relations, and Chen iterated integrals are classical machinery. The open
question here is their stochastic law under Ginibre matrix dynamics.

## Burau Arithmetic, Modular B3, and Prime Knots

- Joan S. Birman and Tara E. Brendle, "Braids: A Survey," in *Handbook
  of Knot Theory* (2005), 19-103.
  https://www.math.columbia.edu/~jb/Handbook-21.pdf
- Hugh R. Morton, "The multivariable Alexander polynomial for a closed
  braid," *Contemporary Mathematics* 233 (1999), 167-172.
  https://arxiv.org/abs/math/9803138
- Horst Schubert, "Knoten mit zwei Bruecken," *Mathematische Zeitschrift*
  65 (1956), 133-170.
  https://doi.org/10.1007/BF01473875
- Richard E. Goodrick, "Two bridge knots are alternating knots," *Pacific
  Journal of Mathematics* 40 (1972), 561-564.
  https://msp.org/pjm/1972/40-3/pjm-v40-n3-p06-s.pdf
- Stefan Friedl and Taehee Kim, "Thurston norm, fibered manifolds and twisted
  Alexander polynomials," *Topology* 45 (2006), 929-953.
  https://arxiv.org/abs/math/0505594

The Burau-Alexander formula makes `|2-tr(rho_-1(beta))|` the determinant
of a knot closure of a three-braid. Schubert's theorem supplies a separate
geometric statement: nontrivial two-bridge knots are prime. The existence of
nontrivial Alexander-one knots prevents determinant primality from becoming a
general prime-knot test.

## Pure Braids and Pairwise Linking Coordinates

- Emil Artin, "Theory of braids," *Annals of Mathematics* 48 (1947), 101-126.
  https://doi.org/10.2307/1969218
- Joan S. Birman and Tara E. Brendle, "Braids: A Survey," in *Handbook
  of Knot Theory* (2005), 19-103.
  https://www.math.columbia.edu/~jb/Handbook-21.pdf

The abelianization of the pure braid group records one integer for every
labelled strand pair. In the signed-word convention used here, those integers
are half the corresponding labelled-pair signed crossing sums. This exact
first-level shadow is useful but cannot recover packet order.

## Matrix Perturbation and Block Reduction

- Friedrich L. Bauer and C. T. Fike, "Norms and exclusion theorems,"
  *Numerische Mathematik* 2 (1960), 137-141.
  https://doi.org/10.1007/BF01386217
- Douglas E. Crabtree and Emilie V. Haynsworth, "An identity for the Schur
  complement of a matrix," *Proceedings of the American Mathematical Society*
  22 (1969), 364-366.
  https://doi.org/10.1090/S0002-9939-1969-0255573-1

Bauer-Fike supplies the deterministic trivial-braid region for a diagonal
active block. The Schur-complement identity shows exactly how an outside
spectral block enters after genuine off-block coupling is added.

## Finite Quotients, Expansion, and Entropy Sources

- Jean Bourgain and Alex Gamburd, "Uniform expansion bounds for Cayley graphs
  of `SL_2(F_p)`," *Annals of Mathematics* 167 (2008), 625-642.
  https://doi.org/10.4007/annals.2008.167.625
- Persi Diaconis and Laurent Saloff-Coste, "Comparison techniques for random
  walk on finite groups," *Annals of Probability* 21 (1993), 2131-2156.
  https://doi.org/10.1214/aop/1176989013
- Meltem Sonmez Turan, Elaine Barker, John Kelsey, Kerry McKay, Mary Baish,
  and Mike Boyle, *Recommendation for the Entropy Sources Used for Random Bit
  Generation*, NIST SP 800-90B (2018).
  https://doi.org/10.6028/NIST.SP.800-90B

Bourgain-Gamburd supplies the rapid-mixing null model for the fixed Burau
generators reduced modulo primes. Diaconis-Saloff-Coste supplies general
finite-group random-walk comparison machinery. NIST SP 800-90B marks the
engineering boundary between studying a projected random process and claiming
a validated entropy source.

## Optional Local-Dependence Analogy

- Wassily Hoeffding and Herbert Robbins, "The central limit theorem for
  dependent random variables," *Duke Mathematical Journal* 15 (1948),
  773-780.
  https://doi.org/10.1215/S0012-7094-48-01568-3
- John Pardon, "Central limit theorems for random polygons in an arbitrary
  convex set," *Annals of Probability* 39 (2011), 881-903.
  https://doi.org/10.1214/10-AOP568
- John Pardon, "Central limit theorems for uniform model random polygons,"
  *Journal of Theoretical Probability* 25 (2012), 823-833.
  https://doi.org/10.1007/s10959-011-0376-4

These papers provide one possible model for local decomposition, moment
control, and quantitative dependence estimates. C13 and C20 do not depend on
their names or claim that polygon arguments automatically transfer. Any braid
application must independently establish its own decomposition and mixing.

## Controlled Braids and Topological Computation

- Alexei Kitaev, "Fault-tolerant quantum computation by anyons," *Annals of
  Physics* 303 (2003), 2-30.
  https://arxiv.org/abs/quant-ph/9707021
- Muqing Cao, Kun Cao, Shenghai Yuan, Kangcheng Liu, Yan Loi Wong, and Lihua
  Xie, "Path Planning for Multiple Tethered Robots Using Topological Braids"
  (2023).
  https://arxiv.org/abs/2305.00271
- Sergei Nechaev, Alexander Grosberg, and Anatoly Vershik, "Random walks on
  braid groups: Brownian bridges, complexity and statistics" (1996).
  https://cds.cern.ch/record/285710
- Sergei Nechaev and Raphael Voituriez, "Conformal Geometry and Invariants of
  3-strand Brownian Braids" (2004).
  https://arxiv.org/abs/hep-th/0407008
- Robert Ghrist, "Configuration spaces and braid groups on graphs in
  robotics" (1999).
  https://arxiv.org/abs/math/9905023
- M. Schilder, "Some asymptotic formulas for Wiener integrals,"
  *Transactions of the American Mathematical Society* 125 (1966), 63-85.
  https://doi.org/10.1090/S0002-9947-1966-0201892-6

Cao et al. use finite braid patterns to avoid tether entanglement. The control
sandbox studies the inverse design question: intentionally realize a selected
finite braid while maintaining clearance. Kitaev supplies the conceptual
computation analogy, but classical point particles or drones do not become a
topological quantum computer merely by tracing a braid. Kitaev's model also
requires non-Abelian anyons, a protected state space, a unitary braid-group
representation, and fusion or measurement operations.

Ghrist supplies an earlier configuration-space robotics boundary. Schilder's
sample-path large-deviation theorem, followed by contraction from Brownian
motion to a pinned bridge, supplies the standard probabilistic input for T28.

## Nonlinear Moving Wells and Synchronization

- Ravi Andrew Bajaj, "Trouble," *New Random Topology* (2015).
  https://rabajaj.wordpress.com/2015/06/09/trouble/
- Ravi Andrew Bajaj, "Discrete Stochastic Processes 2: Potential Theory,"
  *New Random Topology* (2015).
  https://rabajaj.wordpress.com/2015/05/05/discrete-stochastic-processes-2-potential-theory/
- Shamik Gupta, Alessandro Campa, and Stefano Ruffo, "Kuramoto model of
  synchronization: equilibrium and nonequilibrium aspects," *Journal of
  Statistical Mechanics* (2014), R08001.
  https://arxiv.org/abs/1403.2083
- Michele Bonnin, "Phase oscillator model for noisy oscillators,"
  *European Physical Journal Special Topics* 229 (2020), 3227-3237.
  https://arxiv.org/abs/1905.03185
- Arthur La Porta and Michelle D. Wang, "Optical torque wrench: angular
  trapping, rotation, and torque detection of quartz microparticles,"
  *Physical Review Letters* 92 (2004), 190801.
  https://doi.org/10.1103/PhysRevLett.92.190801

The blog explicitly raised replacing Brownian bridges by nonlinear measures
with interaction terms on the circle and, in a comment, an OU mass. The
present moving-well layer supplies a precise gradient-diffusion and
phase-offset synchronization model. The nonlinear winding note adds exact
Gibbs reweighting bounds and a quartic-OU Girsanov score. Kuramoto-type
synchronization, gradient Langevin Gibbs measures, moving optical traps, and
the central full twist are established ingredients. Their combination here
does not establish novelty without a dedicated literature review.

## Winding Spins and Collision-History Kinetics

- Tim van de Brug, Federico Camia, and Marcin Lis, "Spin systems from loop
  soups," *Electronic Journal of Probability* 23 (2018), paper 81.
  https://arxiv.org/abs/1803.03636
- Yu Deng, Zaher Hani, and Xiao Ma, "Long time derivation of the Boltzmann
  equation from hard sphere dynamics" (2024).
  https://arxiv.org/abs/2408.07818
- International Mathematical Union, "Fields Medals 2026: Yu Deng" (2026).
  https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2026

Van de Brug-Camia-Lis construct spin systems from loop-soup winding signs,
showing that Ising-like parity observables of winding are established objects.
T54 uses only elementary finite Fourier inversion and does not claim their
loop-soup results.

Deng-Hani-Ma retain complete hard-sphere collision histories and control
recollision cumulants through a cutting procedure in their long-time
Boltzmann derivation. C44-C46 borrow only that proof architecture. Ginibre
eigenvalue encounters are not hard-sphere collisions, have no literal
ballistic velocities, and depend on eigenvector overlaps. No theorem in their
paper establishes the proposed Ginibre kinetic limit.

## Scope Note

The stochastic objects here are non-Hermitian matrix processes, planar
eigenvalue configurations, and their braid-valued path observables. Classical
topology, KZ monodromy, Brownian braids, and local-dependence methods are used
as boundaries and possible proof architectures, not claimed as new results.

## Almost Periodicity for Additive Braid Shadows

- Yuval Wigderson, "An exposition of almost periodicity."
  https://ywigderson.math.ethz.ch/math/static/AlmostPeriodicity.pdf
- Ernie Croot and Olof Sisask, "A probabilistic technique for finding almost
  periods of convolutions."
  https://arxiv.org/abs/1003.2978

T69 is a direct specialization of Wigderson's finite-field theorem after
pure-B3 abelianization and block concatenation. Croot--Sisask includes
nonabelian directions, but those require small-doubling or multiplicative
energy input that has not been proved for the spectral packet sources here.

## Sofic Entropy and Finite Models

- Lewis Bowen, "Measure conjugacy invariants for actions of countable sofic
  groups."
  https://arxiv.org/abs/0804.3582
- David Kerr and Hanfeng Li, "Entropy and the variational principle for
  actions of sofic groups."
  https://arxiv.org/abs/1005.0399

T70 uses only the classical fact that a separating chain of finite quotients
gives a sofic approximation. C54 does not yet define a sofic entropy: that
requires a specified action, invariant measure or topological system, and
finite-model convention.

## Braid Congruence Subgroups

- Jessica Appel, Wade Bloomquist, Katie Gravel, and Annie Holden, "On
  quotients of congruence subgroups of braid groups."
  https://arxiv.org/abs/2011.13876
- Wade Bloomquist, Peter Patzt, and Nancy Scherich, "Quotients of braid groups
  by their congruence subgroups."
  https://arxiv.org/abs/2209.09889

These papers make clear that integral-Burau congruence subgroups are an
established topic. T70 adds no competing novelty claim. It records the exact
ultrametric and sofic consequences of the repository's faithful
matrix-plus-exponent refinement.

## Stochastic Resonance and Infinite Dimensions

- Luca Gammaitoni, Peter Hanggi, Peter Jung, and Fabio Marchesoni,
  "Stochastic resonance," *Reviews of Modern Physics* 70 (1998), 223-287.
  https://doi.org/10.1103/RevModPhys.70.223
- J. J. Collins, C. C. Chow, and T. T. Imhoff, "Aperiodic stochastic
  resonance in excitable systems," *Physical Review E* 52 (1995), R3321.
  https://doi.org/10.1103/PhysRevE.52.R3321
- Nils Berglund and Rita Nader, "Stochastic resonance in stochastic PDEs."
  https://arxiv.org/abs/2107.07292
- Nils Berglund, Giacomo Di Gesu, and Hendrik Weber, "An Eyring-Kramers law
  for the stochastic Allen-Cahn equation in dimension two."
  https://arxiv.org/abs/1604.05742
- Valerio Lucarini, "Stochastic resonance for non-equilibrium systems."
  https://arxiv.org/abs/1910.05048

T72 is only the analytic two-state linear-response calculation. Berglund and
Nader provide the rigorous infinite-dimensional result for a periodic
two-branch SPDE. C55 asks for substantially more: collision-free
braid-labelled sectors and retention of noncommuting transition order.

## Historical Project Provenance

- Ravi Andrew Bajaj, "Algorithm interpolating between alternation and
  randomness," MathOverflow (2014).
  https://mathoverflow.net/questions/191353/
- Ravi Andrew Bajaj, "Stochastic Resonance in Infinite Dimensions,"
  MathOverflow (2015).
  https://mathoverflow.net/questions/193621/
- Ravi Andrew Bajaj, answer to "Probabilistic knot theory," MathOverflow
  (2015).
  https://mathoverflow.net/questions/3400/probabilistic-knot-theory/204336

The 2015 probabilistic-knot answer already proposed independent Brownian
matrix entries, planar non-Hermitian eigenvalues, logarithmic repulsion, and
spectral trajectories as random braids. These links document project
provenance; they are not cited as proofs of the repository theorems.

## Representation-Theory Foundation

- Pavel Etingof, Oleg Golberg, Sebastian Hensel, Tiankai Liu, Alex
  Schwendner, Dmitry Vaintrob, and Elena Yudovina, *Introduction to
  Representation Theory*.
  https://math.mit.edu/~etingof/reprbook.pdf

The text supports the foundational use of representations, characters,
tensor products, and symmetric-group representations. It does not cover
braid groups, braid monodromy, Hecke algebras, or anyon representations, so
those topics require separate primary sources.

## Infinite Tail Dependencies

- Stephen Yablo, "Paradox without Self-Reference" (1993).
  https://www.mit.edu/~yablo/pwsr.pdf

T75 is a direct finite-truncation corollary of Yablo's construction. The
repository uses it only to expose a bounded-horizon compatibility failure.
It supplies no knot, braid, Ginibre, or stochastic theorem.

## Alexander Congruence and Habiro-Frobenius Direction

- Stavros Garoufalidis and Campbell Wheeler, "A lift of the colored Jones
  polynomial of a knot" (2026).
  https://arxiv.org/abs/2603.01619
- Stavros Garoufalidis and Thang T. Q. Le, "Asymptotics of the colored Jones
  function of a knot" (2005).
  https://arxiv.org/abs/math/0508100

T76 uses only standard Alexander-module and Nakayama arguments. The recent
Garoufalidis-Wheeler construction supplies a Frobenius-compatible Habiro-ring
setting for C56, but does not establish a prime-knot detector. Habiro
cyclotomic structure should not be conflated with the identically trivial
`(p,t-1)` Alexander-module tower.

## Gold Learning and Categorial Grammars

- E. Mark Gold, "Language identification in the limit" (1967).
  https://doi.org/10.1016/S0019-9958(67)91165-5
- Makoto Kanazawa, *Learnable Classes of Categorial Grammars* (1998).
- Gabriel D. Carroll, *Formal Properties of Categorial Grammars* (2005).
  https://www.math.harvard.edu/media/gabriel_carroll.pdf
- Alexander Clark and Remi Eyraud, "Polynomial identification in the limit
  of substitutable context-free languages" (2007).
  https://www.jmlr.org/papers/v8/clark07a.html
- Maxim Vishnikin and Alexander Okhotin, "Categorial grammars with unique
  category assignment" (2025).
  https://arxiv.org/abs/2505.14559

T77 is the elementary fixed-finite-shadow specialization of Gold learning,
not a new categorial-grammar result. Kanazawa's `k` bounds categories per
terminal. Carroll explains the fixed-`k` learnability framework. Vishnikin
and Okhotin establish an expressive homomorphic encoding result at `k=1`;
they do not transfer Gold learnability to unrestricted braid languages.

## Surface-Growth Superconcentration

- Sourav Chatterjee, "Superconcentration in surface growth" (2022).
  https://arxiv.org/abs/2103.09199

Chatterjee proves a superconcentration/subroughness equivalence for a
specified class of random surface-growth models. T78 is only the standard
finite exchangeable covariance identity. C58 asks whether a collision-stopped
spectral pair-angle field can ever be shown to satisfy a comparable theorem;
none of Chatterjee's dynamical hypotheses are assumed without proof.

## Berkovich Analytic Geometry

- Takumi Murayama, live notes from Mattias Jonsson's course, *Topics in
  Algebraic Geometry: Berkovich Spaces*.
  https://www.math.purdue.edu/~murayama/Berkovich.pdf
- Matthew Baker and Robert Rumely, *Potential Theory and Dynamics on the
  Berkovich Projective Line* (2010).
  https://doi.org/10.1090/surv/159

The course notes supply the multiplicative-seminorm definition, the
Berkovich closed-disc tree, residue-field examples, and spectral-radius
background. T79 is the elementary open-disc unit consequence of
`Delta_K(1)=+-1`; it does not claim a new Berkovich theorem or a stronger
knot invariant.

## Circular Dyson Paths, Brownian Winding, and Kinetic Cells

- Wouter Buijsman, "Efficient circular Dyson Brownian motion algorithm,"
  *Physical Review Research* 6, 023264 (2024).
  https://arxiv.org/abs/2309.07457
- Osama Abuzaid, Vivian Olsiewski Healey, and Eveliina Peltola,
  "Large deviations of Dyson Brownian motion on the circle and multiradial
  SLE(0+)" (2025).
  https://arxiv.org/abs/2407.13762
- J. H. Hannay, "Winding number correlation for a Brownian loop in a plane,"
  *Journal of Physics A* 52, 065001 (2019).
  https://arxiv.org/abs/1809.08122
- Haim Kaplan, Natan Rubin, and Micha Sharir, "A kinetic triangulation
  scheme for moving points in the plane," *Computational Geometry* 44
  (2011), 191-205.
  https://doi.org/10.1016/j.comgeo.2010.11.001

Buijsman's algorithm is an endpoint-evolution baseline when intermediate
dynamics are not needed. It does not recover braid history from endpoint
ranks. Abuzaid, Olsiewski Healey, and Peltola prove a path LDP in an ordered
cyclic chamber; the transverse braid-valued lift in C59 is not part of their
result. Hannay's infinite marginal second moment forces the T81 correction
to the T78 application domain. Kinetic triangulation supports the sparse
local data structure in C60, not its braid-reconstruction claim.

## Twin Primes, ZDDs, and Noise Boundaries

- D. H. J. Polymath, "Variants of the Selberg sieve, and bounded intervals
  containing many primes," *Research in the Mathematical Sciences* 1
  (2014).
  https://arxiv.org/abs/1407.4897
- Ben Lynn, "Families and ZDDs."
  https://crypto.stanford.edu/pbc/notes/zdd/
- Boris Tsirelson, "Noise as a Boolean algebra of sigma-fields,"
  *Annals of Probability* 42 (2014), 311-353.
  https://arxiv.org/abs/1111.7270
- Oded Schramm and Stanislav Smirnov, "On the scaling limits of planar
  percolation," *Annals of Probability* 39 (2011), 1768-1814.
  https://arxiv.org/abs/1101.5820

T83 is a reversible `T(2,n)` translation and T84 transfers Polymath8b's
unconditional `H_1<=246` theorem; neither proves twin primes. The ZDD notes
support the exact finite set-family representation in T85. ZDD sparsity does
not imply Tsirelson blackness: a black-noise claim requires the local
sigma-field factorization and trivial linear sector established in the
noise literature.

## Dependency Locality, Bellman, Shocks, and Semiclassics

- Himanshu Yadav, Stefan L. Frank, Richard Futrell, and Samar Husain,
  "Revisiting processing complexity of nested and cross-serial
  dependencies," *Glossa Psycholinguistics* 4(1), 2025.
  https://doi.org/10.5070/G6011209162
- F. G. Friedlander and M. Joshi, *Introduction to the Theory of
  Distributions*, second edition, Cambridge University Press, 1998.
- Michael Hitrik and Johannes Sjostrand, "Non-selfadjoint perturbations of
  selfadjoint operators in 2 dimensions II. Vanishing averages."
  https://arxiv.org/abs/math/0312222
- Michael Hitrik and Karel Pravda-Starov, "Eigenvalues and subelliptic
  estimates for non-selfadjoint semiclassical operators with double
  characteristics."
  https://arxiv.org/abs/1105.4801
- Tamara Grava and Christian Klein, "Numerical solution of the small
  dispersion limit of Korteweg-de Vries and Whitham equations."
  https://arxiv.org/abs/math-ph/0511011
- TCCA, "TETRA security disclosures," updated August 2025.
  https://tcca.info/tetra/tetra-documentation/research_disclosures/

Yadav et al. support a locality/retention interpretation rather than an
intrinsic cost for crossings. T87 is an abstract queue/stack theorem, not a
human-processing model. Friedlander-Joshi supplies the weak and microlocal
language for T90. Hitrik's work motivates the non-selfadjoint semiclassical
boundary but does not apply until an operator, symbol, and scale are fixed.
Small-dispersion KdV motivates C65; pure KdV remains isospectral.
