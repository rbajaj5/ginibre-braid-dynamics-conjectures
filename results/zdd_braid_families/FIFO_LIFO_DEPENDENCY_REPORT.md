# FIFO/LIFO Dependency Retention

Open items 1 through k, then close them in an arbitrary
permutation. Every order has total linear retention k^2.
FIFO uniquely minimizes the maximum retention at k and
the quadratic retention at k^3. LIFO has maximum
retention 2k-1 and quadratic retention
k(4k^2-1)/3.

The exhaustive fixture checks every permutation through
k=8. The general result follows from conservation of the
sum of close slots and Jensen's inequality.

This isolates dependency lifetime as a resource measure.
It does not claim that human sentence processing is a
literal queue or stack implementation.
