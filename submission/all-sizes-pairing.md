## 31. Maximum raw reads when the database is padded

A set of binary words is a down-set if it is closed
under clearing any bits. The raw union $E$ is a
down-set. For every other down-set $I$ and every
translation $r$ in the binary group,
\[
             |(r+E)\cap I|\le |E\cap I|.
\]
Indeed, flip each one bit of $r$ to zero in turn.
For the chosen coordinate, pair words differing
only there. With all other bits fixed, the two
source memberships of $E$ in bit order zero-one
are nonincreasing, and so are the two target
memberships of $I$. Aligned products have a sum
at least as large as their swapped products. Sum
over pairs, and repeat across the one bits of $r$.

For binary leaves this gives the exact raw maximum
$B=|E\cap[0,q)|$ when the real leaf length is $q$.
For a two-bit record array of real length $n$ bits,
the valid record indices for either within-record
bit separately are initial intervals in binary
index order. Applying the inequality to both
shows that its raw maximum is
\[
    B^{(2)}=\sum_{x\in E}\min\{2,\max(0,n-2x)\}.
\]
Both maxima are attained at $r=0$ and computed
during the charged scan of the distinct offsets.

## 32. A lower witness for each leaf of the binary plan

At non-power sizes Sections 1–30 use the dyadic
plan of Section 24, whose leaves are binary
components, possibly with a singleton tail. We
compute a public lower bound $Q$ on its worst
probes and $Q+J$ on its worst communication,
where $J$ is the plan's total upload. A singleton
contributes one probe and reply bit. For a
power-of-two binary component, use the lower
routine of Section 21 at its actual dimension.
Its raw volume is independent of its mask, so
these Walsh witnesses can be realized even when
the component gets the dummy index zero.

There is at most one non-power binary component,
at the end if the recursion does not split its
last padded leaf. At this leaf use raw mask zero,
which realizes its raw maximum $B$ from Section
31. The leaf target can be any legal in-range
value, so set it equal to the masked word $y$.
Initialize its lower bound with the raw count
alone. At an unpacked leaf, add $2R$ if a legal
word outside the union exists, found by scanning
the sorted list for a missing in-range word. At a
packed leaf also consider the legal word whose
top bit is zero and all other bits are one. If
it is outside the union and in the exception
branch, its lower witness is $B+7R/4$.

For stronger packed witnesses let the leaf
width be $b$, and put $z=\lceil b/32\rceil$. Force
the top coordinate of $y$ to zero. If this
coordinate lies in a header, distribute all $z$
zeros as equally as possible between the two
headers, counting the forced bit in its header.
If it lies outside the headers, distribute the
other $z-1$ zeros as equally as possible between
them. Use both balanced allocations if two
are possible. If a prescribed choice is
impossible there is no witness of that pattern.
Enumerate the legal $y$ with those zero counts.
All these words lie in the lower half of the
padded index universe and so are in range.
For each such word outside the union, compute
$G_0(y),G_1(y)$ before overlap exclusion by
the same header scans as in Section 21. Its
lower witness is $B+2R-G_0(y)-G_1(y)$ for both
probes and reply length, using a point-mass
database with its one at the component's
zero index. On any full packed block both
decoders then read exactly seven bits.
Take the maximum of the available witnesses.

The sum of these per-leaf lower bounds is
attainable as a joint lower bound. Choose the
global target in the non-power leaf if present,
so that its designated target is the one just
chosen. Power leaves use arbitrary target
indices, including their dummy index, and
can realize their witnesses with independent
masks. The databases of all leaves can also
be chosen simultaneously, including every
point mass. This proves the lower claims
for $Q$ and $Q+J$. The unsplit predecessor
is covered by one-leaf planning. The upper
$U$ for that predecessor is the sum of
$B+2R$ over nonsingleton leaves and one per
singleton, with $B$ as in Section 31. Each
statement applies to the actually selected
plan, which depends only on $n$.

For sufficiently large leaf widths the binary
union misses all the balanced-zero witnesses:
the chosen dimension differs from $\xi b$ by a
bounded amount, and every nonzero codeword has
weight at least $\xi b-O(1)>z$. Average over the
zero choices of a fixed feasible balanced pattern.
The probability a pair is good is at most
$\rho+o(1)$ on average over every random header
tag, where $\rho=1/1024$ as in Section 22.
For pairs avoiding the forced top bit, this
is the same ratio of binomial counts on the
opposite header as before, with at most one
coordinate removed. Pairs containing the
forced bit have total uniform-tag mass
$O(1/b)$, since there are $O(b)$ such pairs
and each has mass at most $2/M$ with
$M=\binom{b-s}{2}$. The deterministic tag
bias is uniformly $o(1)$ at these dimensions.
Thus at least one witness has
$G_0+G_1\le(\rho/2+o(1))R$, and the leaf lower
is at least $B+(2-1/2000)R$ for all sufficiently
large widths. The power-size witnesses give the
same bound by Section 22. A forced head dimension
is no smaller than its own $\lfloor\xi b\rfloor$,
since the parent width is exactly $b+1$, so every
binary leaf has $R\le2N_{\mathrm{leaf}}^\theta$.

Summing over the geometric plan yields
\[
 U-Q\ \le\ \frac{N^\theta}{1000(\sqrt3-1)}+O(1).
\]
In detail, after $j$ splits the head at that
depth has padded length at most $N/2^j$ and
the eventual tail's padded length is at most
that of the last head. If there are $a\ge1$
splits, the sum of the padded lengths raised
to $\theta$, divided by $N^\theta$, is at most
$\sum_{j=1}^a 3^{-j/2}+3^{-a/2}$,
which is at most $1/(\sqrt3-1)$. The same
bound holds for the unsplit plan. All leaves
below the fixed witness width contribute only
$O(1)$ in total since sizes decrease geometrically.
The lower computations use at most $2^{s}$
times a fixed polynomial in the width for
each balanced witness, as in Section 21.
Their total is within $O(n^\theta\log_2 n)$
with charged addressing, including small-leaf
work and the scan for a legal missing word.

## 33. Padded two-bit records and the final choice

At non-power sizes also try the paired mod-five codes
of Sections 29–30 on $M=N/2$ records, padding the
last records with public zeros. The raw server
stores only the original bits and omits every
out-of-range bit of a record from both probes and
reply. The client restores those bits as zero
using the public list and raw mask. The query
encodes only the record index, so marginal
uniformity and all local views remain private
for the original bit target. Walsh setup uses
the same padding and exactly the same three-bit
coefficient and pair-flag representation. Its
probe upper and reply-length upper are both
$V=B^{(2)}+5R/2$, with $B^{(2)}$ from Section 31.
Its upload is $2(m-1)$, at most the old plan's
upload $J$, whether the old plan is unsplit or
has at least a power-size head.

Keep a candidate only if it fits in the original
whole binary protocol's Walsh state at that $n$,
and if $V<Q$. Choose the least such $V$, with
ties resolved as in Section 29. Otherwise retain
the old plan. This never increases worst-case
communication or probes. If its Walsh state
exceeds the dyadic state's smaller exact length,
there is a strict probe improvement by the
guard. Its state remains within the unsplit
binary state, and raw state is exactly $n$ bits.
At power sizes retain Sections 1–30 without change.

For every sufficiently large non-power size,
the $k=4$ codes of Section 30 fit the original
packed binary state and offer a trial with
$V\le\sqrt{205/27}\,N^\theta$, using the bound before
padding is omitted. If this candidate fails
the strict probe comparison, then $Q\le V$,
so the old upper $U$ is at most
\[
   \left(\sqrt{205/27}
       +\frac{1}{1000(\sqrt3-1)}\right)N^\theta+O(1).
\]
If it passes, the chosen count is at most $V$.
The constant in parentheses is strictly below
$2.757$, as can also be checked with
$\sqrt{205/27}<2.7555$ and $\sqrt3>1.732$.
Combined with Section 30, this proves
$T(n)<2.757N^\theta$ for all sufficiently large
sizes, with $N=2^{\lceil\log_2 n\rceil}$.

At $n=62464$ the previous plan is an unsplit
binary fallback and has exact worst case
9403. Its binary dimension is five, so it
has 2048 Walsh residues and an in-range raw
maximum of 5307. Some valid index lies
outside that union and realizes the full
Walsh cost at raw mask zero. A parity trial
has $p=15,k=3,d=4$ and weighted in-range raw
maximum 3060, plus $5\cdot2048/2=5120$
Walsh probes. It fits the original binary
Walsh state and yields a total at most
8180. All counts are derived by the generator
recurrence and distinct raw enumeration.

The guards and weighted raw counts require only
the charged scans of $O(n^\theta)$ offsets at
the finitely many paired candidates and at
the binary plan's geometrically smaller
components. The additional plan calculation
uses at most $O(n^\theta\log_2 n)$ bit work
including the earlier witness bounds.
Setup of the selected option remains
$O(n\log_2 n)$, and the online scans cost
$O(T(n)\log_2 n)$ since the worst count still
has order $n^\theta$. On the paired option
a nonempty Walsh branch exists and probes
at least one bit per pair for $R=\Theta(N^\theta)$
residues, regardless of raw omissions.
The single-round stateless protocol retains
all six stated structured bounds.
