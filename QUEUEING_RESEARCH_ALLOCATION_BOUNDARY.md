# Queueing Boundary for Research Allocation

## Allocation Is Not Scheduling

The Arrow/Boltzmann priority branch answers two limited questions:

- whether ordinal reviewer rankings can be aggregated under declared axioms;
- how a divisible budget can be allocated from declared cardinal scores.

Neither answer specifies how indivisible proof attempts, topology validations,
or GPU jobs should enter a queue. Scheduling additionally depends on service
times, arrivals, preemption, server count, and the response-time or fairness
objective.

Mor Harchol-Balter's queueing program is relevant precisely at this boundary.
Her textbook treats high job-size variability, heavy-tailed workloads,
size-aware scheduling, response time, and starvation as coupled systems-design
questions rather than as consequences of one priority score.

## Two Meanings of Event

In measure-theoretic probability, an event is a measurable subset of a sample
space:

```text
(Omega, F, P),  A in F.
```

It is a proposition to which a probability is assigned. Queueing examples
include `{W > 5}`, `{N(t) >= 10}`, and `{the server is idle at time t}`.

In a discrete-event simulation, an event is a state-changing occurrence such
as an arrival, service completion, cancellation, or preemption. Its occurrence
time is a random variable. A statement such as `{T_arrival <= t}` is then an
event in the measure-theoretic sense.

The checker uses event-driven simulation only to validate formulas. A simulated
sample path is not a proof.

## Measures on the Space of Service Measures

For a Polish service-time space such as `R_+`, let `P(R_+)` carry its weak
topology and Borel sigma-algebra. A probability measure

```text
Q in P(P(R_+))
```

is a distribution over possible service-time laws. It can represent posterior
uncertainty about research runtimes or variation between operating regimes.

There is generally no canonical uniform distribution on `P([0,1])`. A
Dirichlet process is a specific law on probability measures determined by a
base measure and concentration parameter; it is not "the" uniform law over
all probability measures.

Two queueing experiments must be distinguished:

1. **Frozen environment:** draw `F ~ Q` once and use it for the whole queue.
2. **Jobwise mixture:** draw a fresh service law for each job, equivalently use
   the mixture `F_bar = integral F Q(dF)`.

Writing `m_k(F) = integral s^k F(ds)`, their FCFS `M/G/1` mean waits are

```text
W_frozen
  = E_Q[lambda m_2(F)/(2(1-lambda m_1(F)))],

W_mixture
  = lambda E_Q[m_2(F)]/(2(1-lambda E_Q[m_1(F)])).
```

They need not be equal because the queueing functional is nonlinear.

## T97. Smith Ordering for a Finite Research Batch

Suppose all jobs are available at time zero, job `i` has known processing time
`p_i > 0` and weight `w_i > 0`, and jobs run nonpreemptively on one server.
The order minimizing

```text
sum_i w_i C_i
```

sorts by nondecreasing `p_i/w_i`, equivalently nonincreasing `w_i/p_i`.

For two adjacent jobs `i,j` after a common prefix, the cost difference is

```text
cost(i,j) - cost(j,i) = w_j p_i - w_i p_j.
```

Every inversion of the ratio order can therefore be exchanged without
increasing cost. Repeated exchanges prove the result.

This is Smith's classical rule. It shows why descending score alone can be a
poor execution order: value and processing time must be combined under the
declared completion-time objective.

## T98. FCFS Variability Penalty in an M/G/1 Queue

For a stable FCFS `M/G/1` queue with Poisson arrival rate `lambda`, service time
`S`, and load `rho = lambda E[S] < 1`, the Pollaczek-Khinchine formula gives

```text
E[W] = lambda E[S^2] / (2(1-rho)),
E[T] = E[S] + E[W].
```

At fixed arrival rate and mean service time, mean waiting is linear in the
second service-time moment. If `E[S^2]` is infinite, the FCFS mean waiting time
is infinite even though `rho < 1`.

The fixture compares three mean-one workloads at `lambda=0.6`:

| Workload | `E[S^2]` | Exact `E[W]` |
| --- | ---: | ---: |
| deterministic | 1.00 | 0.75 |
| exponential | 2.00 | 1.50 |
| two-point heavy-variability | 6.76 | 5.07 |

Seeded event-driven simulations check these values. They are regression tests,
not evidence for T98.

## T99. Frozen-versus-Mixed Deterministic Regimes

Let `Q` be a law on deterministic service measures `delta_s`, supported in
`0 < s <= s_max < 1/lambda`. Then

```text
E_Q[W(delta_s)] >= W(integral delta_s Q(ds)),
```

with strict inequality unless `s` is constant `Q`-almost surely.

Indeed, `g(s)=1/(1-lambda s)` is strictly increasing and convex. Therefore

```text
E[s^2 g(s)]
  >= E[s^2] E[g(s)]
  >= E[s^2] g(E[s]).
```

Multiplication by `lambda/2` gives the claim. The first inequality is positive
association of increasing functions of one scalar variable; the second is
Jensen's inequality.

This ordering does not extend automatically to arbitrary random service laws.
For general `F`, the exact gap decomposes as

```text
(lambda/2) (
  Cov_Q(m_2(F), 1/(1-lambda m_1(F)))
  + E_Q[m_2(F)] (
      E_Q[1/(1-lambda m_1(F))]
      - 1/(1-lambda E_Q[m_1(F)])
    )
).
```

The Jensen term is nonnegative, but the covariance can have either sign.

## Scheduling Boundaries

- Smith's rule requires a finite batch and known deterministic sizes.
- Single-server SRPT minimizes mean response time when remaining sizes are
  known, but fairness, starvation, and preemption overhead remain separate
  criteria.
- Multiserver SRPT is not generally worst-case optimal. Grosof, Scully, and
  Harchol-Balter prove heavy-traffic asymptotic results under stated
  assumptions, not unrestricted optimality.
- Unknown proof runtimes require estimates or posterior distributions.
- A static softmax allocation can starve low-score targets as `beta` grows.
- A scheduling policy cannot turn an invalid proof or failed topology
  validation into useful work.

The repository should therefore retain four separate ledgers:

1. factual admissibility and proof status;
2. cardinal portfolio allocation;
3. queue discipline and capacity;
4. completed-result validation.

## Sources

- Mor Harchol-Balter, *Performance Modeling and Design of Computer Systems:
  Queueing Theory in Action*, Cambridge University Press (2013),
  https://www.cs.cmu.edu/~harchol/PerformanceModeling/book.html.
- Isaac Grosof, Ziv Scully, and Mor Harchol-Balter, "SRPT for Multiserver
  Systems," *Performance Evaluation* 127-128, 154-175 (2018),
  https://www.cs.cmu.edu/~harchol/Papers/Performance18.pdf.
