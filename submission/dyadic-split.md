## 24. Splitting off the lower half without adding probes

Call Sections 1–23 the unsplit protocol. Given $n$,
the choice here is made solely from public integers.
For a power of two, use the unsplit protocol. For an
arbitrary segment of length one in the recursion,
the raw server stores and sends its single bit, with
no query content or Walsh storage. The top-level
domain remains $n\ge2$.

At a non-power size let $m=\lceil\log_2 n\rceil$,
$N=2^m$, $h=N/2$ and $a=n-h$, with $0<a<h$.
Compute the unsplit dimension $d$ at size $n$ as in
Section 21. Consider a split into the first $h$ bits
and the remaining $a$ bits. The head uses Sections
1–20 and 23 with the same dimension $d$, but in
ambient dimension $m-1$. It uses the same canonical
code rule and applies the corresponding packing
tests for that size and dimension. Discard the split
if $d>m-1$ or if that head code's raw multiset
length is at least $h$. Its admitted union is then
proper and the code injective. The tail recursively
applies this section at size $a$. There is only
one recursive subproblem at each stage, since the
head is a single power-size component.

Write $E$ for the unsplit union at $n$. The code of
dimension $d$ generated for the head is exactly the
prefix of the unsplit code, dropping its final
coordinate. Indeed at each step $j$ the conditional
integer score and public tie rule in Sections 1 and
12 depend on $d$ and the preceding columns, without
any other dependence on the eventual code length.
Deleting this coordinate projects each codeword-zero
subspace onto the corresponding one for the prefix,
and every offset in that image has its top-zero
preimage in the original subspace. Thus the head
union length $B_h$ counts exactly the elements of
$E$ with top bit zero. The head needs $R/2$ residues
on nonempty Walsh replies, where $R=2^{m-d}$ is the
unsplit residue count.

For the unsplit protocol take target $i=h$ and
masked index $y=(1,\ldots,1)$. This target is legal,
and $r=i+y$ has top bit zero. Every top-zero raw
offset stays below $h$ after adding $r$, so there
are at least $B_h$ raw probes and reply bits even
with omission of padding. The all-ones $y$ lies
outside $E$ and uses the original exceptional region
in packed mode. Its Walsh reply uses exactly $7R/4$
probes and bits there, or $2R$ in fallback. Define
the integer lower bound $Q$ as $B_h$ plus this
Walsh cost. Then $Q$ is a lower bound on the unsplit
worst probes, and $Q+2m$ is a lower bound on its
worst communication.

Alongside each public plan maintain an upper bound
$V$ on the total server probes and combined reply
length and an exact total query length $J$. For an
unsplit segment of length at least two use
$V=B_d+2R$, before omitting padding, and $J=2m$ for
that segment. For a singleton use $V=1$, $J=0$.
For the considered split let the tail plan have
bounds $V_a,J_a$. The head's direct upper bound is
$B_h+R$ with query length $2(m-1)$, so the split
plan would have
\[
 V_{\mathrm{split}}=B_h+R+V_a,
 \qquad J_{\mathrm{split}}=2(m-1)+J_a.
\]
Choose it only when $V_{\mathrm{split}}\le Q$ and
$V_{\mathrm{split}}+J_{\mathrm{split}}\le Q+2m$,
and when the sum of the head and tail Walsh state
lengths is at most the unsplit Walsh state length.
The state test uses their exact public lengths,
given by Section 18 including the reserved exception
regions or the $2N$-bit fallback at the appropriate
size. For the raw role the head and tail lengths
sum to $n$ by Section 23 and the singleton rule.
If the split is discarded or comparison fails, use
the unsplit protocol. This guards the actual worst
probes and communication and the exact persistent
lengths on both servers at each size. It adds no
storage for the public recursion.

## 25. Private parallel retrieval and uniform bit costs

At every leaf component of the selected plan, choose
the target's within-component index if the target
lies there, and otherwise choose zero as a dummy
index. Draw independent uniform masks for all
components of size at least two and use the ordinary
queries at their local widths. Concatenate all
component queries to each role in database order to
give one query to each. Each role answers all of
its component queries from consecutive regions of
its local state, and returns their concatenation in
one reply. The raw role always returns the single
bit from any singleton component. The client knows
the public plan, each mask and the masked points.
It computes the local reply schedules, which
determine all lengths including the omitted raw
zeros, parses the replies, and recovers just the
desired component's bit. Individual replies use
the same exact correctness arguments as before.
For each role the joint observation of its query
components has the product of uniform marginals,
regardless of which within-component indices are
real or dummy. The full local state and execution
are deterministic from the database and that role's
queries. This establishes perfect complete-view
privacy without disclosing the selected component.

For setup and for each online actor, generate the
public plan and each chosen component's lists and
schedule using the earlier algorithms. A segment of
length $q$ costs $O(q^\theta\log_2(2q))$ for the
dimension decision, all raw lists and public witness
checks, by Section 21. The head prefix generation
and counting have the same bound because the forced
dimension differs from $\lfloor\xi\log_2 h\rfloor$
by a bounded integer. There is at most one smaller
tail at each stage, with length less than half of
its parent. Thus the sum of the $q^\theta$ costs
over planning segments, and also over executed
components, is $O(n^\theta)$. Even if every index
operation pays for a full $O(m)$-bit global address
while working on smaller segments, the same proof
charges $O(m)$ per such operation. The online total
is $O(n^\theta m)$, including address base additions
and explicit query, reply and working buffers.
Setup of each disjoint chosen component costs
$O(qm)$ with global address width, by the bit-plane
setup and scans of Sections 11–12 and 18. Their
lengths sum to $n$, and the plan construction is
absorbed, giving $O(nm)$ preprocessing. No previous
query state is used.

If the final plan is unsplit, the worst probe count
is $\Theta(n^\theta)$ by Section 23. If it is split,
the head alone has a nonempty Walsh branch using
at least $R/8$ probes, and $R\ge N^\theta/8$
because $d\le d_0+3$. Such a branch is attained for
some head mask, regardless of the dummy or actual
index assigned there. Hence the total worst count
is still $\Theta(n^\theta)$ by the guarded
comparison, so the online bound is $O(T(n)m)$.
The complete six envelopes are preserved.

## 26. Uniform strict savings close to powers of two

Consider every sufficiently large $n$ such that
$1\le n-N/2\le N/1024$. The head passes its rank
and proper-union tests: its repeated volume is
$O(N^\theta)=o(h)$, and $d=\xi m+O(1)<m-1$.
The new guard accepts, with a strictly smaller
worst-case probe count and smaller Walsh state,
as follows.

At each unsplit segment of padded size $N'$ the
direct upper bound $B+2R$ is at most $12(N')^\theta$,
since the selected dimension is between $d_0$ and
$d_0+3$, giving $B\le8(N')^\theta$ and
$R\le2(N')^\theta$. If a segment is itself split,
its chosen $V$ is at most the unsplit actual worst
case by the guard, so the same bound applies. It
applies to the singleton with $N'=1$ as well. For
the tail here $N'\le N/1024$, hence
$V_a\le 12N^\theta/243=4N^\theta/81$ because
$1024^\theta=3^5=243$. The gap from the comparison
lower bound is
\[
 Q-V_{\mathrm{split}}
 \ge 3R/4 - V_a
 \ge (3/32-4/81)N^\theta> N^\theta/32.
\]
This uses the smaller packed exceptional cost in
the lower bound and is also valid in fallback.
The extra queries have $O(m^2)$ bits since there
are at most $m+1$ segments of width at most $m$.
For large sizes this is less than the available
gap, so both rate guards pass. That gap is a fixed
positive fraction of the preceding worst-case
$O(N^\theta)$ count.

The preceding Walsh state is at least $2N$ bits.
The head Walsh state is at most $9N/8+o(N)$ bits
by its exact layout lengths and the strict exception
entropy gap, which remains under a bounded change
of dimension. The tail state is no larger than its
own unsplit state by its guard, so it is at most
$9N/(4\cdot1024)+o(N)$. The latter error is uniform
over the tail sizes because the exception size is
$O((N')^{\theta+H_2(1/32)})$ with an exponent
strictly below one. The sum is strictly less than
$2N$ for all sufficiently large sizes. Thus the
state test also passes. Outside the stated range
the exact guard still guarantees no increase in
worst probes, worst communication, or either
persistent state length.

For a finite check, at $n=8193$ the unsplit width is
14 and Section 22 selects $d=4$. The head has 828
distinct offsets, obtained by counting the top-zero
entries of the dimension-four union of Section 22,
and the full union has 1136 entries. With $r$ of top
bit zero the head offsets all remain in range, and a
suitable $r$ aligns one of the top-one offsets with
the single tail bit. No $r$ can give more than 829
raw probes, since the top-one offset set projects
into the top-zero set and only one upper point is
stored. Every $r$ has some nonempty Walsh reply
because $n$ exceeds the full union length. Thus the
unsplit worst probe count in fallback is
$829+2\cdot1024=2877$. The accepted head and singleton
plan needs $828+1024+1=1853$ probes in the worst case.
Its Walsh state is 16384 bits instead of 32768.
