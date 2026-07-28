# Dehn-Twist Actors and the Configuration-Space Stack

## Purpose

This branch adds an exact mapping-class layer between continuous
configuration-space paths and later braid-closure topology. It adapts the
architectural idea in
[ActorGPU](https://github.com/mdaiter/ActorGPU), not its unfinished code:

1. every actor owns persistent state;
2. every actor receives an ordered mailbox;
3. every synchronous round consumes one message; and
4. large families of similar actors are evaluated together.

The Actor Model predates LLMs by decades. Hewitt, Bishop, and Steiger's 1973
IJCAI paper proposed actors as modular computational objects or virtual
processors for concurrent AI systems. Current "agentic AI" often reuses the
language of autonomous components and messages, but it is not synonymous with
the Actor Model. An actor needs a message protocol and state-transition
semantics; it need not plan, call tools, use a learned model, or pursue an
open-ended goal.

In this implementation, one actor represents one candidate three-strand
trajectory. Its persistent state is a matrix in `SL(2,Z)`. Its mailbox contains
primitive torus curves and integer Dehn-twist powers. The GPU evaluates many
mailboxes in parallel; a Python arbitrary-precision oracle independently
checks selected outputs.

## Exact genus-one layer

Fix column coordinates on `H_1(T^2;Z)` and

```text
J = [[0,1],[-1,0]].
```

For a primitive curve `v=(p,q)` and integer `k`, use the convention

```text
T_v^k(x) = x + k (v^T J x) v,
T_v^k    = I + k v(v^T J)
         = [[1-kpq, kp^2],[-kq^2,1+kpq]].
```

Because `(v(v^T J))^2=0`, powers add exactly:

```text
T_v^k T_v^l = T_v^(k+l).
```

For `a=(1,0)` and `b=(0,1)`,

```text
A = T_a = [[1,1],[0,1]],
B = T_b = [[1,0],[-1,1]].
```

The curves intersect once, and direct multiplication gives

```text
ABA = BAB.
```

This is the Dehn-twist braid relation. It identifies the two standard B3
generators with twists on the one-holed torus at the level used here.

## What this adds

Pair winding and generator exponent sums are additive but order-blind. The
Dehn-twist ledger is order-sensitive:

```text
rho(sigma1^2 sigma2^2) != rho(sigma1 sigma2 sigma1 sigma2).
```

It therefore supplies a cheap noncommutative observable for:

- comparing Brownian or Ginibre path packets with equal winding totals;
- detecting order changes introduced by coarse time sampling;
- grouping local B3 windows by elliptic, parabolic, or hyperbolic torus action;
- finite-quotient random-number projections; and
- rejecting proposed braid equivalences when their matrices differ.

It can sit after a clearance-certified path-to-word extractor and before
Regina/Spherogram closure analysis.

For the standard B3 generators this is exactly the repository's existing
reduced Burau representation specialized at `t=-1`. The new layer does not
introduce a competing convention. It supplies the geometric Dehn-twist
interpretation, accepts twists about arbitrary primitive torus curves, and
adds explicit mailbox/state execution semantics.

## What it does not add

The representation is not faithful on B3:

```text
(AB)^3 = -I,
(AB)^6 = I.
```

Thus the nonempty central word `(sigma1 sigma2)^6` collides with the empty word
in this shadow. Equal matrices never prove equal braids or isotopic closures.
They only mean that this particular obstruction did not separate them.

For higher-genus mapping class groups, the analogous homology action lands in
`Sp(2g,Z)` and loses the Torelli subgroup. A serious higher-genus extension
would need an additional representation or normal form, for example:

- an action on a surface fundamental group;
- train-track or measured-foliation data;
- certified Nielsen-Thurston normal forms; or
- a faithful finite computation on an explicitly bounded subgroup.

## ActorGPU design audit

ActorGPU's repository documents actors with `react` and `send`, per-actor
state, and synchronization between actor-system phases. Its checked-in
`MessageBox` is empty and its generic actor-system source is incomplete, so it
is not suitable as a dependency.

The present adaptation deliberately replaces:

| ActorGPU prototype idea | This branch |
| --- | --- |
| device-side virtual actors | tensor rows with one uniform reaction kernel |
| unspecified message box | explicit `[actor,round,curve/power]` tensors |
| mutable actor object | persistent exact 2x2 integer state |
| thread synchronization | host-declared bulk-synchronous mailbox rounds |
| atomic relocation | no shared-state mutation between actors |

This preserves the useful concurrency model without inheriting the prototype's
unfinished memory and dispatch machinery.

## Goroutine implementation

Go channels can implement the same actor semantics, but the ordering contract
must be explicit because matrix multiplication is noncommutative. A minimal
control-plane design is:

```go
type TwistMessage struct {
    Round int
    P, Q  int64
    Power int64
}

type TwistActor struct {
    State [2][2]int64
    Inbox <-chan TwistMessage
    Ack   chan<- int
}

func (a *TwistActor) Run() {
    expected := 0
    for msg := range a.Inbox {
        if msg.Round != expected {
            panic("out-of-order Dehn-twist message")
        }
        a.State = Mul2(a.State, Twist(msg.P, msg.Q, msg.Power))
        a.Ack <- expected
        expected++
    }
}
```

This is suitable for orchestration, checkpointing, and independent CPU
verification. It is not the efficient numerical data plane for millions of
short words. A practical hybrid would use:

1. goroutines to own queues, group work, and write checkpoints;
2. a coordinator to enforce round order or immutable sequence numbers;
3. a fixed worker pool to assemble contiguous mailbox tensors;
4. CUDA batches to evaluate many actors per reaction round; and
5. CPU arbitrary-precision goroutines to audit a deterministic sample.

Launching one goroutine per tiny 2x2 multiplication would replace useful
batching with scheduler and channel overhead. The actor boundary belongs
around a trajectory or a sizeable chunk, not around each scalar operation.

## Research direction

The next mathematical question is not whether the matrix layer can classify
knots. It cannot. The useful question is whether a local spectral path admits a
stable, clearance-certified packetization whose induced Dehn-twist cocycle has
a tractable stochastic generator.

The first exact packet calculation is developed in
`DEHN_TWIST_DWELL_BLOCK_THEOREM.md`. For `sigma_1^a sigma_2^b`, the trace is
`2-ab`; this separates same-sign target motifs from mixed-sign hyperbolic
packets and gives a closed fixed-budget stretch optimum.

One concrete target is:

> For a time-refined, simple-spectrum B3 window, determine conditions under
> which the distribution of the ordered Dehn-twist ledger converges in finite
> `SL(2,Z/mZ)` quotients, while the full path remains collision-free.

This is a configuration-space/mapping-class refinement of the existing
finite-quotient conjectures. It remains open; the actor pilot only provides an
exact and scalable observable.

## Sources

- Carl Hewitt, Peter Bishop, and Richard Steiger, "A Universal Modular ACTOR
  Formalism for Artificial Intelligence," IJCAI 1973, pp. 235-245:
  [DBLP record](https://dblp.org/rec/conf/ijcai/HewittBS73).
- Benson Farb and Dan Margalit, *A Primer on Mapping Class Groups*, especially
  the Dehn-twist braid relation:
  [open manuscript](https://newton.kias.re.kr/~kuessner/buch/mcgv50.pdf).
- Michael Daiter, ActorGPU prototype:
  [GitHub repository](https://github.com/mdaiter/ActorGPU).
