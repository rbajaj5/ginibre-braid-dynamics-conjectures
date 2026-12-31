# Which three eigenstates should remain coherent?

The [block argument](../../BLOCK_PAIR_WINDING_THEOREMS.md) separates an invariant spectral subspace from its complement. Here the operator is unitary. The experiment selects a block without fitting a time trace. Keeping all populations while dropping coherences outside that block is a separate approximation. It requires full spectral data in these tests. No stochastic Ginibre or braid law is assumed.

Let $U|a\rangle=e^{-i\theta_a}|a\rangle$, $|\psi\rangle=\sum_a c_a|a\rangle$, and $p_a=|c_a|^2$. For an index set $S$ of prescribed size $r\ge1$, let $\rho_S(n)$ be the pinching of the pure state at step $n$ onto the block $S$ and all individual levels outside it. In a degenerate eigenspace the definition depends on the chosen basis. All reported one-step spectra are numerically simple. Define the error

$$
e_X(n,S)=\operatorname{Tr} X(\rho(n)-\rho_S(n)).
$$

## 1. A sharp bound over all bounded observables

**Proposition.** At any fixed step the $r$ most populated eigenstates minimize $\sup_{X=X^\dagger,\ \|X\|_{\rm op}\le1}|e_X(n,S)|$. Put $q=\sum_{a\in S}p_a$ and $d=(q,(p_a)_{a\notin S})$, dropping zeros. For a given $S$ the exact supremum is $2\lambda$, with $\lambda=0$ for one nonzero entry and otherwise the unique positive root of

$$
\sum_i \frac{d_i}{d_i+\lambda}=1.
$$

**Proof.** Use the normalized projection of the evolved state in each occupied block as a basis vector. On their span the difference is $v v^\dagger-\operatorname{diag}d$ where $v_i=\sqrt{d_i}$. It vanishes on the orthogonal complement. The matrix is traceless, and negative on the subspace perpendicular to $v$. For at least two occupied blocks it is nonzero and has exactly one positive eigenvalue. The rank-one determinant identity gives the equation above. Its left side decreases from the number of occupied blocks to zero. Trace duality gives twice that root, attained by the sign of the matrix.

After padding with zeros, the grouped vector for the largest $r$ probabilities majorizes every other grouping. The largest $k$ grouped components use at most $r+k-1$ original entries, and the top-$r$ grouping attains their largest possible total for every $k$. Concavity of $x/(x+\lambda)$ for fixed positive $\lambda$ makes the secular sum smallest for that grouping. Its root is therefore smallest. This proves the claim.

The extremizing observable may be nonlocal and depend on the time point. This proposition does not optimize the specific central Pauli observable. Related trace-distance coherence work [Rana et al.](https://arxiv.org/abs/1511.01854) and [Chen et al.](https://arxiv.org/abs/1601.06269) also studies pure states and diagonal matrices. Here the comparison state is prescribed by pinching. No literature priority is claimed.

## 2. A different optimum for one observable

**Proposition.** Randomize the phase of each amplitude independently and uniformly on the unit circle, holding all probabilities fixed. For Hermitian $X$, the mean squared error is the total weight of the edges outside the induced subgraph on $S$, where

$$
w_{ab}=2p_ap_b|X_{ab}|^2,\quad a<b.
$$

**Proof.** The omitted signal is a sum over ordered pairs with $a\ne b$ and at least one endpoint outside the block. In its squared modulus the phase integral kills each cross term unless the two ordered pairs agree. Combining the two directions gives the displayed weight. Thus for $r=3$ maximizing the sum of the three internal edge weights minimizes this loss.

The search in [pockets.py](pockets.py) starts from the population triple and the best completion of a heaviest edge. Given an incumbent value $B$, every strictly better triangle has an edge of weight above $B/3$. For each qualifying edge $(i,j)$ maximize $w_{ik}+w_{jk}$ over $k\ne i,j$. Skipping an edge as the incumbent increases cannot hide a better answer. For $D$ levels the worst-case search cost is $O(D^3)$ time and $O(D^2)$ storage. Floating-point output is a numerical optimization. [validate.py](validate.py) compares it against exhaustive enumeration on 100 small graphs, including ties and zero weights.

An assumed off-diagonal bound $|X_{ab}|\le\epsilon$ would bound the phase-averaged omitted power by $\epsilon^2(1-q^2-\sum_{a\notin S} p_a^2)$. This is conditional. [Wigner QUE, Thm. 2.2](https://arxiv.org/pdf/2012.13215) concerns Wigner matrices with deterministic test observables. [Non-Hermitian singular-vector QUE, Thm. 2.2](https://arxiv.org/pdf/2301.03549) concerns a different ensemble and vectors. Neither supplies that hypothesis for these adaptive compressions.

## 3. Finite time and a near-resonance counterexample

For each omitted ordered pair write $z_{ab}=\overline c_a c_b X_{ab}$ and $\omega_{ab}=\theta_a-\theta_b$. With $u,v$ indexing those pairs, the exact finite mean square is

$$
\frac1M\sum_{n=1}^{M}|e_X(n,S)|^2
=\sum_{u,v}z_u\overline z_v D_M(\omega_u-\omega_v),\quad
D_M(x)=\frac1M\sum_{n=1}^M e^{inx}.
$$

This follows by expansion. In the infinite-time limit, group equal frequencies modulo $2\pi$ before taking squared moduli. Distinct ordered gaps suffice for equality with the phase-averaged formula. For stride $h$ the gaps must be tested after multiplication by $h$, and a time offset changes the phase of each coefficient. The experiment makes no assertion of gap nonresonance. For finite nonaliased gaps, the absolute difference from the phase average is bounded by the sum over $u\ne v$ of $|z_u z_v|\min(1,1/(M|\sin((\omega_u-\omega_v)/2)|))$. This follows from the geometric sum.

**Example.** Fix an integer $M\ge2$, $0<t<1/4$, and $w=(1-t)/3$. Take positive amplitudes with probabilities $(w,w,w,t)$, phases $(0,1,3,4+\eta)$ and $\eta=0.1/M$. Let the only nonzero observable entries be $X_{12}=X_{21}=\sqrt{t/w}$ and $X_{34}=X_{43}=-1$ (one-based). Its norm is one, all eigenbasis diagonals vanish, and the ordered gaps are distinct modulo $2\pi$. Indeed the positive differences are $1,1+\eta,2,3,3+\eta,4+\eta$ and all gaps are rational, so distinct signed gaps cannot be equal modulo $2\pi$.

Writing $A=2\sqrt{wt}$, the exact signal is $A[\cos n-\cos((1+\eta)n)]$. The diagonal prediction is zero. Its MSE on the first $M$ samples is at most $0.01 A^2$ since $n\eta\le0.1$. The most populated triple retains only the first cosine. Its residual MSE divided by $A^2$ is

$$
\frac1M\sum_{n=1}^M\cos^2((1+\eta)n)
\ge \frac12-\frac{1}{2M|\sin(1+\eta)|}>0.20 .
$$

Both active edges have equal weight, so this triple is also optimal for the phase-averaged criterion. It halves infinite-time MSE, yet increases finite-window MSE by more than a factor of 20. The retained mass tends to one as $t\to0$ and the absolute error tends to zero. This family varies with $M$. It shows how a finite-window relative comparison can reverse.

## 4. What this tests about ASOC

The spectral experiment is a diagnostic for the dephasing discussion in [Chi et al., Fig. 6](https://arxiv.org/pdf/2612.46167v1#page=5). The paper's alternating state–operator compression uses spatial tensor-network projections. The minimax and triangle results concern a separate spectral approximation. For the actual residual identity, see [the proof and two-qubit construction](ASOC-QUE.pdf) and the independent [small-chain guided sweeps](SWEEPS.md).
