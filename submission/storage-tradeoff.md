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

For the construction in proof.md put $J=\lfloor\log_2\ell\rfloor+1$,
where $\ell=\lceil\log_2(n+1)\rceil$.
The total probes are $T=a+O(a/J)$, and $H=O(\ell)=o(a/J)$.
The maximum state is exactly $n-\lfloor(a-H)/2\rfloor$, so its
difference from the lower bound $n-T/2$ is $O(T/J)$.
The aggregate state is $2n-a+H-u$, with $0\le u\le3$, so
its difference from $2n-T$ is also $O(T/J)$.
Thus the leading storage-deficit coefficients approach the
lower bounds at the actual worst-case probe count. This
uses a growing raw reserve and the same deterministic
recoded punctured-flat core. The direct probe bound has an
additional $\log_2\log_2 n$ factor relative to the parent.
