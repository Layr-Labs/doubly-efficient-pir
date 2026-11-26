# Storage deficit and total probes

Consider any exact stateless single-round two-server protocol
with deterministic setup and answer routines, publicly fixed
persistent state lengths $S_1,S_2$, and perfect privacy.
Let $T$ be a worst-case upper bound on the total number of bit
probes for any database, target and allowed query branch.
Then
\[
                       S_1+S_2\ge 2n-T .
\]
This applies to the deterministic layouts in proof.md, with
the client's fresh private query randomness unchanged.

Fix any query word $q_2$ of positive marginal probability
for the second role. For every target $i$, one-server privacy
gives the same positive probability for $q_2$.
For that target choose a possible client execution with
received word $q_2$ on role two and correct reconstruction
for every database. Such an execution exists because there
are finitely many databases and each excludes a null event.
Its role-one query and decoding state are fixed once $i$ and
this execution are fixed. From the complete state of role
one and the single answer of role two at $q_2$, reproduce
role one's answer for each such execution. The role-two
answer is the same in each, so the decoder recovers every
input bit. Thus the pair of role-one state and this fixed-query
answer determines the database.

For a uniform random database, the entropy of those two
objects is at most $S_1+\mathbb E_D T_2(D,q_2)$, where
$T_2(D,q_2)$ is the number of bits probed by that answer.
To see the answer bound, consider the binary decision tree of
the fixed query and deterministic local algorithm. Its
branches are the returned bits. The transcript of probes and
its stopping point determine the reply, even with adaptive
reads and charged data-independent computation. Each node's
binary outcome contributes at most one bit of conditional
entropy times the probability of reaching that node.
Summing over nodes bounds answer entropy by mean depth.
It follows that $S_1\ge n-\mathbb E_D T_2(D,q_2)$.
Interchange the roles for $S_2$.

Now take a jointly possible pair $(q_1,q_2)$ for one fixed
target, with both marginals of positive probability.
The sum of the two mean depths at that pair is at most
$T$, by its worst-case total-probe bound on each database.
Adding the two inequalities proves the claimed lower bound.
In particular the larger server state is at least $n-T/2$.

In proof.md the raw prefix length $a$ satisfies
$a\le T(n)=O(a)$, metadata satisfy $H=O(n^\theta)=o(a)$,
and the maximum state is exactly $n-\lfloor(a-H)/2\rfloor$.
Consequently its deficit from $n$ is of order $T(n)$,
matching the order of the possible deficit in the scoped
bound above. The statement concerns the storage difference
at the actual common probe count, with all other resources
charged as in the submitted scheme.


## Entropy requirement for canonical Mersenne record widths

In the same deterministic fixed-length scope, suppose one
server's state consists of $s/b$ canonical residues modulo
$2^b-1$ and at most $n-s+h$ other bits. Here $s$ is a
positive multiple of $b$. Its entropy under a uniform
database is at most
$(s/b)\log_2(2^b-1)+n-s+h$, since the alphabet restricts
each residue even if its stored cell uses $b$ bits.
Fix a possible query to the other role. The preceding
fixed-query reconstruction and probe-transcript argument
give $n$ at most that state entropy plus $T$. Hence
\[
 T+h\ge\frac{s}{b}\bigl(b-\log_2(2^b-1)\bigr)
       \ge\frac{s}{b 2^b\ln 2}.
\]
The last inequality uses $-\ln(1-x)\ge x$ for $0<x<1$.
If $s=\Omega(n)$ and $T+h=O(n^\tau(\log_2 n)^c)$
for fixed $\tau<1$ and $c$, taking logarithms yields
$b+\log_2 b\ge(1-\tau)\log_2 n-O(\log_2\log_2 n)$.
When $b\ge\log_2 n$ the same lower order statement on
$b$ already holds. Otherwise $\log_2 b\le\log_2\log_2 n$.
Thus $b\ge(1-\tau)\log_2 n-O(\log_2\log_2 n)$ in this
canonical one-residue-per-record layout.

The present construction has a common width
$b=\xi\log_2 n+O(1)$ and $T+h=O(n^\theta(\log_2 n)^\xi)$
for its $O(n^\theta)$ metadata.
A largest component has $s=\Omega(n)$ because the
reserved prefix is sublinear and the record partition
has a largest power at least half the record count.
Thus the leading coefficient in the width meets the
scoped entropy lower bound with $\tau=\theta$.
The bound concerns canonical residue storage with the
stated remaining state budget.
