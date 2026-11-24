# Finite-difference PIR with subset-transform setup

**Source:** Alexandra Henzinger and Seyoon Ragavan,
[*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*](https://eprint.iacr.org/2025/2008), EUROCRYPT 2026.

The masked queries, unequal offset sizes and subset-transform setup build on
the padded predecessor. This variant searches the full stated dimension
range within the storage budget and reconstructs directly by a parity of
selected reply bits. It proves the optimal leading subexponential saving
within the homogeneous full-table family with these offset thresholds.
Its declared rational upper growth index is
$\alpha=811278124459132864/10^{18}$. Logarithms are base two except $\ln$.

## 1. Public parameters and representations

For every integer $n\ge2$, let $t$ be the least dimension with
$\binom t{\lfloor t/2\rfloor}\ge n$. Put
$$b=t+\lfloor\log_2\lfloor\sqrt{t^3}\rfloor\rfloor.$$
For each integer $m$ from $t$ through $b$, choose the smallest positive
$D\le\lfloor m/2\rfloor$ with $\binom mD\ge n$. This exists since the
middle layer is nondecreasing with dimension by Pascal's identity.
Put $k_1=\lfloor D/2\rfloor$, $k_2=\lfloor(D-1)/2\rfloor$ and
$V_j=\sum_{w=0}^{k_j}\binom m w$. Select the smallest $V_1+V_2$ across
these dimensions, breaking ties toward smaller $m$.
All parameters are public functions of $n$.

Let $E(1),\ldots,E(n)$ be the first $n$ lexicographic $D$-subsets of $[m]$,
represented by indicator vectors. Unused $D$-subsets have coefficient zero.
All arithmetic in the encoding and retrieval polynomials is over $\mathbb F_2$.
There are no secret parameters or setup keys.

For an $n$-bit database define the **formal** homogeneous multilinear polynomial

$$f(x)=\sum_{s=1}^n DB[s]\prod_{j\in E(s)}x_j.$$

All summation is in $\mathbb F_2$. If $v=E(i)$, a degree-$D$ monomial is one at
$v$ exactly when its $D$-element support is $E(i)$; hence $f(v)=DB[i]$.
The formal polynomial, not just its Boolean-function representation, is used
in the reconstruction proof.

For endpoint $j$, use the offset set $\mathcal B_j=\{e:|e|\le k_j\}$
of size $V_j$. The server and the client enumerate this set in increasing
weight, then lexicographic order. A bit string of length $V_j$ is the entire
reply, with implicit positions.

## 2. The five algorithms

**Preprocess.** Make a length-$2^m$ bit array indexed by subsets. Initialize
its entries to the coefficients of $f$, with zero at every unused support.
For each coordinate $a=1,\ldots,m$, visit every subset $X$ containing $a$
and replace the entry at $X$ by its XOR with the entry at $X\setminus\{a\}$.
After pass $a$, the entry at $X$ is the sum of coefficients on subsets
obtained by dropping any selection of processed coordinates of $X$.
This holds by induction because the update splits the possibilities
according to whether they retain $a$, and source entries are unchanged in
that pass. After all passes the entry is therefore $f(1_X)$.
Each server receives an identical immutable copy. No original database or
database-dependent temporary state persists except through these two tables.

**Query.** On $n,i$, compute $v=E(i)$. Draw exactly $m$ independent uniform bits
$r$. Send $q_1=r$, $q_2=r+v$, and retain $(v,r)$ until this reply is reconstructed.
Each message is exactly $m$ bits. Retain nothing between requests.

**Answer_j.** For each $e\in\mathcal B_j$ in the public order, probe the one bit
at address $q_j+e$ in the table and append it to the reply. Perform no other
persistent data reads or writes. Parameters and subset enumeration are computed
from public $n$, the query and transient scratch space. Each server sends $V_j$
bits. It uses no randomness and sends no further messages.

**Reconstruct.** Let $W=E(i)$. For each reply in its prescribed order, XOR
the received bit into an accumulator exactly if the offset support is a
subset of $W$. Output the accumulator. The client reads no server table
directly. It need not solve a linear system.

## 3. Perfect correctness

Identify subsets with their Boolean indicator vectors. The first reply
contributes the evaluations $f(r+1_J)$ for $J\subseteq W$ with
$|J|\le k_1$. At the second center, $f(r+1_W+1_{J'})=f(r+1_{W\setminus J'})$
for $J'\subseteq W$. As $k_1+k_2=D-1$, the second reply contributes
exactly the remaining $J\subseteq W$ with $|J|>k_1$, each once.
Thus the returned parity is
$$\sum_{J\subseteq W}f(r+1_J).$$
This is the iterated Boolean difference across every coordinate in $W$:
expanding the product of operators
$g(x)\mapsto g(x)+g(x+1_{\{a\}})$ over $a\in W$ gives this sum.
For a multilinear monomial each such difference is zero if the
variable is absent and otherwise removes the factor in that variable.
Every monomial has degree $D=|W|$, so only the monomial with support
exactly $W$ contributes, and the result is its coefficient $DB[i]$.
This is deterministic correctness for every database, index and mask.
In degree one both thresholds are zero, so the same argument covers
the smallest instances.

## 4. Perfect one-server view privacy

Fix any $n$, database and server. Its entire setup state is a deterministic
function of the database, independent of all future indices and query coins.
The received query is uniform on $\{0,1\}^m$: this is immediate for $q_1=r$,
and for $q_2=r+E(i)$ it follows because translation by a fixed vector is a
bijection. In particular, each marginal query distribution is the same for
any pair of indices.

The server's addresses, accessed values, transient computations and outgoing
reply are deterministic functions of this fixed setup state and its uniform
query. Their complete joint distribution is therefore independent of the index.
This proves the stipulated view-level equality, not merely equality of some
query statistic. The two queries together reveal $v$, which is why the servers
must not collude. There are no computational assumptions, hints, correlated
setup coins, online server communication, or inter-request client state.

## 5. Storage and probe envelopes

Write $N=\log_2 n$. Stirling gives
$\binom v{\lfloor v/2\rfloor}=\Theta(2^v/\sqrt v)$, so the feasibility of
$t$ and minimality at $t-1$ imply $2^t=\Theta(n\sqrt t)$ and $t=\Theta(N)$.
Consequently $t=N+\tfrac12\log_2 N+O(1)$ and
$b=N+2\log_2 N+O(1)$, and $2^b=\Theta(nN^2)$.
The selected table has size $2^m\le2^b$ bits, excluding optional
public-parameter metadata of $O(m)$ bits.

We give an estimate that also describes the scale of the finite savings.
Suppose a homogeneous layer at dimension $m$ fits $n$ and the full
Boolean table uses $O(nN^2)$ bits. We may take $D\le m/2$ for purposes
of minimizing the probe count, since replacing any larger $D$ by
$m-D$ preserves capacity and lowers the thresholds, whenever such
a larger $D$ is feasible for $n\ge2$.
Then $N\le m\le N+2\log_2 N+O(1)$. Write $s=m/2-D$.
The binomial entropy bound $\binom m D\le2^{mH_2(D/m)}$, from the
binomial theorem applied with success probability $D/m$, implies
$D/m\to1/2$. Indeed $N/m\to1$ and binary entropy has unique maximum
one at $1/2$. Stirling and Taylor expansion in this central range give
$$\log_2\binom mD
=m-\tfrac12\log_2 m-\frac{2s^2}{m\ln 2}
  +O(1+s^4/m^3).$$
Near $1/2$, the quadratic term dominates the fourth-order remainder.
Since capacity is at least $n$, it follows first that
$s=O(\sqrt{m\log m})$, then that $s^4/m^3=o(1)$. Substituting the
storage cap gives
$$s\le(\sqrt3/2+o(1))\sqrt{N\ln N}.$$
At $m=b$ the minimum admissible $D$ achieves this leading value.
For large $n$ it is above one, and its capacity differs from that of
$D-1$ by the factor $(b-D+1)/D=1+o(1)$. The capacity of $D-1$ falls
below $n$, so the logarithm of the capacity of $D$ is $N+o(1)$.
Using $b=N+2\log_2 N+O(1)$ in the expansion proves the claimed
matching leading value of $s$ there.

For the indicated thresholds $k_1=m/4-s/2+O(1)$, the lower tail
through $k_1$ is at most $3/2$ times its last term by the consecutive
ratio, and at least that term. Hence $V_1+V_2$ is within constant
factors of $\binom m{k_1}$. Stirling and a Taylor expansion at $1/4$
where $H'_2(1/4)=\log_2 3$, with $h=H_2(1/4)$, yield
$$\log_2(V_1+V_2)=hN-\tfrac12(\log_2 3)s+O(\log N).$$
The candidate at $b$ and the bound for every feasible dimension imply
for the selected scheme
$$\log_2 T=hN-(\tfrac{\sqrt3}{4}\log_2 3+o(1))\sqrt{N\ln N}.$$
Thus $T=O(n^h(\log n)^{-16})$, since the square-root expression
dominates $\log_2 N$. The matching leading savings statement is only
for the homogeneous full-table family and specified offset thresholds,
not a general two-server PIR lower bound.

The exact rational inequality $h<\alpha$ follows from
$$\frac{\ln 3}{\ln 2}>\frac{4(2-\alpha)}3.$$
For a finite certificate define $L(z)=2\sum_{j=0}^{43}z^{2j+1}/(2j+1)$
and $U(z)=L(z)+2z^{89}/(89(1-z^2))$. Integration of the geometric series
gives $L(z)<\ln((1+z)/(1-z))<U(z)$ for $0<z<1$. Exact rational
arithmetic gives $3L(1/2)-4(2-\alpha)U(1/3)>0$.
For reproducibility the comparison can be evaluated as follows, with
all operations on exact fractions and no floats:
```python
from fractions import Fraction as Q
def L(z):
    return 2 * sum(z**(2*j+1) / (2*j+1) for j in range(44))
z = Q(1, 3)
upper = L(z) + 2*z**89 / (89*(1-z*z))
assert 3*L(Q(1,2)) > 4*(2-Q(811278124459132864,10**18))*upper
```
It follows that the declared probe envelope $n^\alpha(\log n)^{-16}$
is an upper bound. The stronger subexponential factor above is
proved directly at $h$, independently of rational rounding.

## 6. Uniform algorithms and full bit-operation accounting

Use a uniform bit-addressed RAM with addresses represented explicitly in binary.
Boolean operations on individual bits cost one; arithmetic and comparison on
$b$-bit integers are implemented by ordinary bit algorithms. Reading a stored
$w$-bit value costs $w$ bit reads; no arbitrary precision operation is unit cost.
For transient working memory, bit addressing/counter manipulation is included
in the estimates below. A public program generates every table and parameter.

**Parameter computation and index encoding.** Build Pascal's triangle through
row $t$ by testing each middle layer as the row is built. Compute $b$
and extend the triangle through $b$ even if a smaller dimension is chosen.
The integer square root is computed by binary search and ordinary
multiplication on $O(\log m)$-bit integers, and the floor logarithm by
bit length. For each row in the public range, scan for the smallest
feasible degree, sum each tail and compare exact counts. There are
$O(m^2)$ relevant Pascal entries and at most $O(m^2)$ additional
arithmetic operations in the scans, each on $O(m)$ bits.
Conservative bit cost including explicit scratch addresses is $O(m^4)$.
Lexicographic
unranking finds $E(i)$ without scanning $n$ indices: choose the smallest element
using the binomial counts of completions, subtracting whole blocks, then repeat
for the remaining elements. At most $O(m^2)$ binomial comparisons/subtractions
of $O(m)$-bit numbers suffice, hence $O(m^4)$ bit operations with addressing.
The table and unranking state are computed anew in transient memory and are
independent of the database. No persistent public lookup table is assumed free.

**Setup.** Initialize the coefficient array in $O(2^m m+nm^2)$ bit
operations, including binary addresses and a deterministic lexicographic
combination iterator to place the first $n$ input bits. For each of $m$
passes, enumerate all $2^m$ addresses by an $m$-bit counter, test the
selected bit, and perform at most two addressed bit reads and one write
for each counter value. Explicit binary addressing and counter operations
take $O(m)$ per address. Copying both final arrays also costs $O(2^m m)$.
The complete work, including $O(m^4)$ parameter generation and final
release of setup scratch state, is $O(2^m m^2+nm^2+m^4)$, hence
$O(n(\log n)^4)$. Each final table has $2^m$ bits, plus at most
$O(m)$ bits of any public-parameter metadata.

**Online answering.** Enumerate each weight-$t$ subset, $0\le t\le k_j$, by a
combination iterator, never by scanning all $2^m$ vectors and filtering. At most
$O(m^2)$ bit operations per emitted subset suffice, including the indicator
vector, counters, and producing $q_j+e$. One table probe returns one bit, which
is appended to the reply. Accounting conservatively for parameter computation,
reply buffering, indexing and the public planner gives
$O(Tm^2+m^4)$ operations across both servers. Transient server
memory can be $O(T+\mathrm{poly}(m))$ bits including buffers;
it contains no precomputed database information and is released
after the query. Each online table pointer, offset index and reply
counter fits in $O(m)$ bits since $V_j\le2^m$.

**Client.** Query generation, unranking and random bits cost
$O(m^4)$ bit operations. Reconstruction generates the same two
public streams of offsets. For each corresponding reply bit
it checks that every set offset coordinate belongs to $W$,
and then conditionally updates one accumulator. Including bit
addressing, counters and offset generation, this costs
$O(m^2)$ per consumed bit, hence $O(Tm^2+m^4)$ total client work.
Buffered client storage is $O(T+\mathrm{poly}(m))$ bits and is
discarded after the query. All counts are worst-case.

## 7. Joint bounds, admission, and score

For this one scheme and parameter choice, the preceding sections establish:

| Resource | Full claimed upper envelope | Growth index |
|---|---|---:|
| $T$, both servers' online data-bit probes | $n^\alpha(\log_2 n)^{-16}$ | $\alpha$ |
| $S$, maximum persistent bits on one server | $n(\log_2 n)^2$ | $1$ |
| $C$, total query and reply bits | $n^\alpha(\log_2 n)^{-16}$ | $\alpha$ |
| $P$, both servers' setup bit operations | $n(\log_2 n)^4$ | $1$ |
| $U$, both servers' online bit operations | $n^\alpha(\log_2 n)^{-14}$ | $\alpha$ |
| $L$, all client bit operations per request | $n^\alpha(\log_2 n)^{-14}$ | $\alpha$ |

Each table row denotes a Big-O bound for all sufficiently large $n$; correctness
and privacy hold for every $n\ge2$. In particular, exact probes are $T=V_1+V_2$,
exact communication is $C=2m+T$, and total server storage is
$2^{m+1}+O(m)$. Small instances need no different protocol. With public lengths,
no header is needed; even $O(m)$ framing bits would fit the communication bound.
The additive $O(m)$ communication and polynomial-in-$m$ online
work fit their envelopes since any fixed power of $\log n$ is
$O(n^\alpha(\log n)^{-16})$. Preprocessing reads are charged to $P$, not to the per-query probe count.

The bounds meet the storage, preprocessing and online budgets jointly.
For an envelope $n^a(\log_2 n)^b$ with $a>0$, the defined limsup index is
$a$, since $\log_2\log_2 n/\log_2 n\to0$. Thus claim 0 supplies the
numeric score $\alpha$ if all claims are accepted. No constant-probe
milestone is claimed.

## 8. Single-grade fallback: exact public two-part selection

Sections 1–7 specify the single-part primitive. This section governs the
fallback protocol. The public planner chooses between that primitive at size
$n$ and two parallel parts of positive sizes $u,n-u$. It minimizes total probes
across all splits. A tie with the single-part plan selects the single part.
All remaining details below fix these choices deterministically.

For a one-bit part, the first server stores and returns that bit after one
probe and the second stores and returns nothing. Both queries for that part
are empty. For every larger part use an eligible shape $(m,D)$ and run the
primitive at that shape, with the same thresholds and lexicographic
assignment as above. All shapes considered by the single-part planner can
be used here, including a nonminimal feasible degree. Since the probe count
is monotone in the degree at fixed dimension, such extra choices do not
lower the minimum except through ties.

Define $c(t)=\binom t{\lfloor t/2\rfloor}$ for integer $t\ge1$, and
$b(t)=t+\lfloor\log_2\lfloor\sqrt{t^3}\rfloor\rfloor$ for $t\ge2$.
Compute $t_n$ as the first dimension with $c(t_n)\ge n$.
For $2\le m\le b(t_n)$ let $v(m)$ be the smallest integer $t\ge2$ such that
$b(t)\ge m$ and put $a(m)=\max(2,1+c(v(m)-1))$. At each $m$ enumerate
$1\le D\le\lfloor m/2\rfloor$. The shape $(m,D)$ is eligible at precisely
the integer sizes in $[a(m),\binom mD]$ among $2,\ldots,n$. Indeed its
upper endpoint ensures coefficient capacity and implies the minimum
central dimension for that part is at most $m$. The lower endpoint
ensures its minimum central dimension is at least $v(m)$, exactly the
condition for its budget to allow $m$. All these functions are monotone
where required: $b(t)$ increases, and central capacities are nondecreasing
by Pascal's identity. In addition include the singleton with interval
$[1,1]$ and probe count one.

If two nonempty intervals $[a,b]$ and $[c,d]$ satisfy
$a+c\le n\le b+d$, choose the first part of size $\max(a,n-d)$ and
the second of the remaining size. These are feasible, since
$[a,b]\cap[n-d,n-c]$ is a nonempty integer interval. Conversely the
inequality is necessary for any feasible split between these shapes.
Each eligible pair's probe sum is public and constant over its allowable
sizes. Check every pair of nonempty intervals, take the smallest sum
strictly below the unsplit count if one exists, and break ties by the
first pair in lexicographic shape order, with singleton before the
other shapes. Use the first $u$ bits as the first part. This accounts
for every split because each part's minimum-probe primitive is within
its corresponding interval.

Setup builds the chosen part tables independently and concatenates
the states in public part order. In a split query the client runs
independent instances for both parts, using its real target in the
containing part and index one in the other. The single-bit primitive
has only one target. Concatenate the two query payloads to each
physical server and the two replies to the client. Part lengths are
public from $n$ and the planner. There are exactly two physical
servers and a single round. The client reconstructs locally from the
containing part. For any index each server's marginal query across
parts is a product of the same fixed per-part laws. The complete
view, including any public state and part ordering, follows
deterministically from that marginal and the fixed database state.
This proves perfect one-server privacy. Part correctness for every
mask proves correctness of the final scheme.

The final planner's additional cost is polylogarithmic. Compute
Pascal rows and the values of $b(t)$ through the largest needed
indices, at most $O(\log n)$, using ordinary bounded-width integer
arithmetic and explicit addresses. There are $O((\log n)^2)$ shapes
and $O((\log n)^4)$ shape pairs. Count sums, interval tests, comparisons
and indexing use integers with $O(\log n)$ bits. Even charging
$O((\log n)^2)$ operations per pair and for individual integer
operations in the initial loops yields $O((\log n)^6)$ total.
Use this planner at setup, at both servers and at the client, with
scratch memory only. The planner makes no persistent data probes.

The final probe count never exceeds that of the unsplit primitive,
so the upper bound in Section 5 applies. Each selected table at
size $w$ uses $O(w(\log(w+1))^2)$ bits and setup uses
$O(w(\log(w+1))^4)$ bit operations, with the singleton bounded
by constants. Summing at most two parts gives $O(n(\log n)^2)$
space per server and $O(n(\log n)^4)$ total setup, still valid with
the added planner. Total communication is the actual probe count
plus $O(\log n)$ for the queries. For either party the total online
work is $O(T(\log n)^2+(\log n)^6)$ by the primitive accounting
and public planner. The polynomial exponent $\alpha>0$ absorbs the
additive planning term into the same bound even with the declared
inverse logarithmic powers. Thus all six upper envelopes in
Section 7 are the submitted bounds. The sharp leading asymptotic
equality there and in Section 5 applies to the single-part
primitive only. This new submission claims smaller finite probe
counts with the same declared growth index.

## 9. Two-degree fallback: one table per server

This section extends the fallback planner. Retain all the single-grade
and split options in Section 8 as fallback. For each ordinary shape $(m,D)$
consider a second mode with the same thresholds, and let $g$ be the smallest
power of two strictly larger than $k_1=\lfloor D/2\rfloor$. Then
$k_2\le k_1<g\le D$, including $D=1$. In this mode replace the capacity
upper endpoint of the shape interval by
$$\binom mD+\binom m{D-g}.$$
The lower endpoint and the dimension limit remain exactly those in Section 8.
In particular, the increased capacity does not allow $m$ below the reference
minimum central dimension for that part: cap the new interval upper endpoint
by $c(m)$ as well. This check is needed because the sum of two layers may
exceed the central coefficient. All interval eligibility tests, range sums
and deterministic slot selection from Section 8 apply to these clipped
intervals. Consider both one- and two-part plans. Use a plan involving
the new mode only if its total exact probe count is strictly smaller than
the best original plan. Break ties among new plans by fewer parts, followed
by lexicographic shape and mode order with singleton first and old mode
before new at the same shape.

**Encoding and setup in the new mode.** Order the size-$(D-g)$ supports
first and the size-$D$ supports second, lexicographically within each
layer. Use the first $w$ supports for a part of size $w$. Let $f_\mathrm{lo}$
and $f_\mathrm{hi}$ be homogeneous multilinear polynomials of the two
respective degrees over $\mathbb F_2$, with unused coefficients zero.
Put each selected lower-layer database bit as its corresponding coefficient.
Compute the lower truth table by the subset transform of Section 2. For
each selected upper support $W$, set its upper coefficient to the target
database bit XOR $f_\mathrm{lo}(1_W)$ from that table. Compute the upper
truth table by the same transform. At a selected lower support all upper
monomials vanish. At a selected upper support the only upper monomial
that may contribute is the matching one. Thus $f_\mathrm{hi}(1_W)+
f_\mathrm{lo}(1_W)$ equals the assigned database bit at every used label,
including the possible empty lower-layer support.

Server one stores only the upper truth table. Server two stores only
the pointwise XOR of the two truth tables. Discard all database-dependent
setup intermediates, including the lower-only table, once the two states
have been built. This uses the same persistent size as a single-grade shape.
There are two transforms, each costing $O(2^m m^2)$ addressed bit
operations, plus $O(2^m m+w m^2)$ to write both final states and assign
the initial coefficients. The setup is deterministic and public except
for its database inputs and derived tables.

**Queries and replies.** A label $v=1_W$ can have either of the two weights.
Use an $m$-bit uniform mask $r$ and the same queries $r,r+v$. Each server
returns the same offset positions as in its ordinary shape and makes
exactly one bit probe at each. It probes its own newly defined truth table.
The selected mode is a public function of the part plan. Each query
marginal is uniform even if $v=0$, and the full view is deterministic from
that query and the fixed local state. Compose multiple parts exactly as in
Section 8, including dummy targets and independent masks. Hence the new
mode and its composition have perfect one-server privacy.

**Reconstruction.** Use the same direct parity decoder as in the ordinary
mode: XOR the reply bits with offset supports contained in the actual target
support $W$. Here we prove that this works for both label weights. Write
$\ell=D-g\le k_2$. When $|W|=\ell$, both replies cover all subsets of $W$.
Complementing the second offsets in $W$ shows their upper components
cancel, leaving the entire mixed difference of $f_\mathrm{lo}$ on $W$.
By degree and homogeneity this is $f_\mathrm{lo}(1_W)$, the target bit.

For an upper label, $|W|=D$, the two upper components together cover the
target subcube once and their XOR is $f_\mathrm{hi}(1_W)$. It remains to
compute the lower component in the second reply. Write $q=r+1_W$.
By multilinearity, expand $f_\mathrm{lo}(q+1_J)$ as the sum of mixed
derivatives at $q$ over supports $I\subseteq J$. A derivative with
support $I$ of size $s\le\ell$ occurs with multiplicity
$\sum_{a=s}^{k_2}\binom{D-s}{a-s}$, congruent modulo two to
$\binom{D-s-1}{k_2-s}$ by Pascal's identity and cancellation. If
$s<\ell$, the coefficient of $z^{k_2-s}$ in $(1+z)^{D-s-1}$
vanishes over $\mathbb F_2$: this polynomial is
$(1+z^g)(1+z)^{\ell-s-1}$, and $\ell-s-1<k_2-s<g$.
If $s=\ell$ the multiplicity is odd, since $(1+z)^{g-1}$ has
coefficient one at every degree from zero to $g-1$.
Derivatives of larger order are zero. Thus the second reply's lower
contribution is the sum of the highest mixed derivatives of
$f_\mathrm{lo}$ supported in $W$, equal to $f_\mathrm{lo}(1_W)$.
Including the upper contribution gives the assigned bit for every
mask. The lower-label argument includes $\ell=0$, and ordinary and
singleton modes keep their preceding decoders.

**Joint bounds.** Each shape has at most two mode intervals and all
operations in the public choice remain $O((\log n)^6)$ with explicit
bit addressing. Lexicographic unranking within either layer uses the
same Pascal table. Each ordinary or two-grade reply bit is consumed by the same
subset test and conditional XOR at cost $O(m^2)$ with explicit
addresses, so client and server online work are
$O(T(\log n)^2+(\log n)^6)$ across at most two parts.
The proof in Section 5 shows the fallback probe count is
$O(n^h(\log n)^{-K})$ for every fixed $K$, since
$\sqrt{N\ln N}/\log N$ tends to infinity. The selection rule
retains this upper bound. Using $K=16$ for probes, communication and online work proves the same six full
envelopes in Section 7. The setup and storage stay within the prior
bounds since the dimension cap is unchanged and there are at most
two tables per physical server. The additive planning cost, query
bits and public metadata also fit. This extension claims finite
probe improvements at unchanged growth index.

## 10. Five-part fallback and composition

Use the one- and two-part planner of Section 9 as the fallback.
Extend the same public interval search to ordered lists of three,
four or five eligible shapes, allowing repeated shapes. Here a shape
includes its mode, with the one-bit shape as a separate option.
For each list with intervals $[a_j,b_j]$, its cost is the sum of the
public probe costs and its feasible sizes are precisely
$[\sum_j a_j,\sum_j b_j]$. Indeed, start with sizes $a_j$ and distribute
the remaining records in order, assigning to each part the minimum
of the remaining number and $b_j-a_j$. This procedure attains any
integer in the interval. For every feasible list use that allocation
and assign contiguous database ranges in list order. Use the fallback
if no list has strictly lower cost. Otherwise choose a lowest-cost
list, breaking ties by fewer parts and then the lexicographic order
on shape and mode already specified. The resulting partition depends
only on $n$.

Build the state and run the selected mode independently for each part.
Send one concatenated query to each of the two physical servers using
independent masks and the target in its own part. Use a fixed valid
dummy target in every other part. Each server returns all part replies,
and the client decodes its target part with the applicable decoder.
Section 8's marginal privacy argument applies to the product of
the independent uniform masks, with empty queries in singleton parts.
The lengths and part boundaries are public, and each server can
address its concatenated state by adding the public part offset.
Correctness for every database and mask follows from the target mode's
decoder. The exact probe count is the sum of part costs, including
probes used for the dummy targets.

There are $O((\log n)^2)$ candidate mode intervals. Exhaustive
enumeration of all lists of length at most five uses
$O((\log n)^{12})$ bit operations, including the Pascal table,
stored interval access, summation, comparisons and addressed counters.
Each entry, capacity, cost, and index uses $O(\log n)$ bits. Compute
the selected plan at setup and independently in the client and each
server online using scratch memory. No persistent database probe is
required to choose the plan. The number of parts is at most five.
For a part of size $w$, the state size is $O(w(\log n)^2)$ on each
server and setup costs $O(w(\log n)^4)$, using the same bounds as
Sections 8 and 9; singleton parts have constant costs.
Across both servers, the total persistent storage is at most
$2\sum_{j:\,w_j>1}2^{m_j}+\#\{j:w_j=1\}+O(\log n)$ bits,
which is $O(n(\log n)^2)$. Summing over parts and adding the public
planning cost preserves
$S=O(n(\log n)^2)$ and $P=O(n(\log n)^4)$.
Total communication is $T+O(\log n)$, and total online work at
both servers and the client is $O(T(\log n)^2+(\log n)^{12})$,
using the per-probe addressing and decoding of Section 9.
Since the fallback is available and the selected cost never exceeds
its cost, $T=O(n^\alpha(\log n)^{-16})$. The fixed polylogarithmic
terms are absorbed in the same Section 7 envelopes. This final
extension improves finite probe counts at the same growth index.

## 11. Public partition planner with full two-degree capacity and up to eight parts

This section governs the final public plan. Use the modes and
decoders of Sections 8 and 9, retaining every eligible interval
there. Also allow any two-degree part whose size $w$ is within
the actual two-degree capacity but above the central coefficient
$c(m)$, by dropping the cap by $c(m)$ from that mode's interval.
Keep its lower endpoint and all other eligibility tests, with
upper endpoints at most $n$. In particular, for the minimum
reference middle-layer dimension $t(w)$ we still impose
$m\le b(t(w))$, but no longer impose $m\ge t(w)$ on this mode.
The two-degree encoding and both decoding cases use only the
availability of the chosen number of supports from the two
layers and the inequalities on $D,g,k_1,k_2$. Their arguments
therefore also apply to these added part sizes. The upper bound
on $m$ still gives $2^m=O(w(\log w)^2)$, with no lower bound
on $m$ needed for that estimate. The Pascal table and complete
interval list need dimensions only through $b(t(n))$.

Allow lists with at least one and at most eight parts. Use the
feasibility, size allocation, concatenated query and storage layout,
and independent masks of Section 10. For determinism, minimize
the tuple consisting of total probes, part count, and ordered
list of mode identifiers. Every previous plan has an available
plan of the same cost, including ties. Dummy parts still answer
and their probes are counted in full.

The public planner can find the exact minimum by pairing two
lists of length at most four. Enumerate records for all such
lists, including the empty list. Each record stores its two
sums of endpoints, its cost, its length, and its mode
identifiers. For any fixed left record with endpoints $a,b$,
a right record is eligible exactly when its lower endpoint
is at most $n-a$ and its upper endpoint is at least $n-b$.
For each right length separately, sort right records by
increasing lower endpoint. Process left records in order of
increasing $n-a$, inserting all newly eligible right records
into a tree whose leaves are the sorted distinct right upper
endpoints. Each leaf stores the lowest cost inserted right
record with that endpoint, breaking ties lexicographically.
Each internal node stores the minimum of its children by the
same comparison. Query the least-cost right record on the
suffix of upper endpoints at least $n-b$, using the disjoint
tree intervals covering that suffix. This supplies the
optimal right record for that left record and length. Skip
the empty concatenation, and take the smallest global
objective tuple among all pairs returned. Every eligible list
of length at most eight splits into two enumerated lists and
appears in one comparison class. The left-specific right
minimization is valid for the global tie rule because the
left list and right length are fixed in that comparison.

There are $O((\log n)^2)$ mode intervals and hence
$R=O((\log n)^8)$ records. Sorting, inserting into the tree,
binary searching endpoint thresholds, and querying suffix
minima take $O(R\log(R+2))$ record operations. Each has at
most $O((\log n)^2)$ bit cost with the counters, explicit
indices, table addressing, and comparisons included. Together
with the Pascal table and the allocation of at most eight
parts, the resulting public planning work is
$O((\log n)^{11})$. This is online scratch computation at
each actor and a setup computation at each server. The proof
of Section 10 applies with a fixed maximum of eight parts,
so maximum and total persistent storage are $O(n(\log n)^2)$
and both servers' preprocessing costs $O(n(\log n)^4)$ in
total. Communication is $T+O(\log n)$ and server and client
online work are each $O(T(\log n)^2+(\log n)^{11})$. Because
the previous probe envelope is an upper bound on the selected
cost, all six declared Section 7 bounds follow for this
family. The improvement is in finite probe counts.

## 12. Colexicographic probe pruning and fallback plan

Use the plan of Section 11, including that section's public choice
and allocation using the unpruned costs. Change the support order
inside each used degree layer to colexicographic order. In that
order compare two distinct subsets of the same size by their
largest differing element, with the set containing that element
coming later. In the two-degree mode the lower-degree layer still
precedes the upper-degree layer. Setup and decoding are otherwise
as in the chosen mode. In particular the triangular correction in
the two-degree setup and the mixed-derivative identities hold for
these labels because they depend on support sizes and containment,
not on the numerical order chosen within either layer.

For each part and reply threshold $k_j$, use only offsets $J$
with $|J|\le k_j$ that are subsets of at least one selected support
in that part. Enumerate retained offsets by increasing cardinality
and then by colex order. The omitted offsets cannot be used by any
target's direct parity decoder. The client reads the same reduced
sequence using the public enumeration and XORs precisely those
bits whose offset is contained in its actual target support.
Correctness for every mask follows from the original parity
identity. The same query, local state, and deterministic answer
view argument still establish privacy. Singleton parts are as in
Section 8.

To compute the enumeration bounds, let $H(w,d,k)$ be the number
of distinct $k$-sets contained in the first $w$ colex $d$-sets.
Take $H=0$ if $w=0$ or $k>d$, and $H(w,d,0)=1$ for $w>0$.
For $w>0$ and $1\le k\le d$, take the largest $a$ with
$\binom ad\le w$ and put $u=w-\binom ad$. The first $w$ sets
are all $d$-sets of $[a]$, followed by the sets obtained by
adjoining $a+1$ to the first $u$ colex $(d-1)$-sets of $[a]$.
If $a=m$, the second family is empty. Since $a\ge d$, the
first family contributes every $k$-set of $[a]$. Any additional
$k$-set must contain $a+1$, and its remaining $k-1$ elements
lie in the corresponding lower shadow of the second family.
Consequently the shadow is itself a colex prefix by induction,
of size
$$H(w,d,k)=\binom ak+H(u,d-1,k-1).$$
For two used layers their shadow union is the longer prefix at
each weight. Thus the actual finite probe cost is the sum of
these prefix lengths over the two servers' radii and all parts.
It never exceeds the cost used to select the plan.

Compute the required shadow lengths with the same public Pascal
table, scanning for $a\le m$ at each recursion level. The number
of levels and weights is at most $m+1$, and each arithmetic
operation, table access, and index uses at most $O(m^2)$ bit
operations. These public counts therefore cost at most $O(m^5)$
per part. For setup and target unranking, locate the block with
a given largest element by the same Pascal counts, recurse on
the remaining elements, and use at most $O(m^4)$ bit operations
per label. This fits $O(n(\log n)^4)$ setup across the parts.
For each of the public offset prefixes, start at the smallest
$k$-set and repeat the colex successor until its public count
is reached. In a strictly increasing list of elements, increment
the first element that can be moved one step without colliding
with the following element or passing beyond $m$, and reset all
earlier elements to the smallest possible values. This yields
the next set in the defined order. It takes at most $O(m)$
operations on indices of $O(\log(m+2))$ bits, including updates
to the bit mask, so even using $O(m)$ bit cost per addressed
index operation gives $O(m^2)$ bit work per emitted offset.
The address, subset test and XOR fit the same cost. Empty
prefixes are skipped, and counts and target unranking add only
polylogarithmic work. Thus online work remains
$O(T(\log n)^2+(\log n)^{11})$ with $T$ the actual pruned cost.
Communication remains $T+O(\log n)$. The tables and their
aggregate storage have the same sizes as in Section 11, and
all six declared resource envelopes follow.

For example, at $n=34674$ the unpruned planner selects the
ordinary one-part shape $(m,D)=(24,5)$ at 602 probes. Both
modes reach that cost and the ordinary mode is earlier in the
mode order. With the first 34,674 colex five-element labels,
each reply has 293 retained offsets, for 586 total probes.
This improvement concerns finite probes at the same growth
index.

## 13. Rounded shadow costs in the public planner

Use the colex encodings, exact shadow costs, and reduced reply
lists of Section 12. Its full plan remains the fallback. The
additional planner in this section jointly chooses part sizes
and modes using rounded versions of the actual pruned costs.
It selects its proposed plan only if that plan makes strictly
fewer probes than the fallback after both exact costs have been
computed.

Put $l=1+\lfloor\log_2 n\rfloor$ and let $B$ be the least power
of two at least $l^2$. For every nonnegative integer $e$, use
integer budget thresholds in $[2^e,2^{e+1})$ at spacing
$\Delta_e=\max(1,2^e/B)$, beginning at $2^e$. Use the
integer threshold at the next power of two as well. Round
each positive cost $x$ up to the first threshold at least
$x$. For $x\in[2^e,2^{e+1})$ the rounding is exact if
$\Delta_e=1$, and otherwise adds at most $2^e/B\le x/B$.
Thus the rounded cost lies between $x$ and $(1+1/B)x$.
Only $O(\log n)$ values of $e$ are required since all one-part
costs are at most $2^{b(t(n))+1}=O(n(\log n)^2)$. Include
one threshold at the first power of two at or above the
maximum unpruned shape cost to complete the grid.

For each of the Section 11 mode intervals, the actual colex
probe count is a nondecreasing function of its size $w$.
Increasing $w$ adds a label to one selected layer and leaves
the other layer unchanged, so all shadow sizes and their
unions are nondecreasing. For each grid budget, binary
search the largest size in the mode interval with actual
cost at most that budget, using the Section 12 cost
calculation. If no such size exists, return the lower
endpoint minus one. The successive nonempty integer
ranges between these maxima partition the original mode
interval into intervals of constant rounded cost. Retain
the originating mode and its budget as identifiers. The
singleton option has its original cost one.

Run the exact paired-list algorithm of Section 11 on these
intervals, allowing at most eight parts and comparing first
rounded cost, then part count, then the ordered list of mode
and budget identifiers. Allocate records in the same interval
order by starting at the lower endpoints and using the slack.
Every legal plan of the colex modes with at most eight parts
is represented because the intervals include each legal size
in exactly one cost class per mode. If $T_*$ is the minimum
actual cost over such colex plans, the rounded cost of an
actual minimizer is at most $(1+1/B)T_*$ by summing its
part costs. The newly proposed plan therefore has actual
cost at most $(1+1/B)T_*$. Compare its exact cost with the
fallback and choose the cheaper, using the fallback in a
tie. This rule gives no more probes than the fallback for
any $n$, as well as the displayed approximation guarantee.

An example at $n=34674$ is the one-part, two-degree mode at
$(m,D)=(24,5)$. It uses 24 singleton labels and 34,650
five-element labels. Their union of offset shadows at
weights zero, one and two has sizes 1, 24 and 267. Each
endpoint has radius two, for 584 total probes. Here $B=256$,
and 584 is a grid threshold, so the rounded optimizer has
cost at most 584. Consequently the final choice uses at
most 584 probes, compared with the fallback's 586.

There are $O((\log n)^3)$ grid thresholds and
$O((\log n)^5)$ rounded mode intervals. Binary searching
each original mode at each budget uses $O(\log n)$ actual
cost calculations, each of which is $O((\log n)^5)$ as in
Section 12. Including this generation and both planners,
the total public planning work is $O((\log n)^{23})$ bit
operations. Indeed there are $O((\log n)^{20})$ half-list
records, each handled with $O(\log\log(n+2))$ record
operations of $O((\log n)^2)$ bit cost by Section 11.
All these computations use public input and scratch space.
Independent uniform masks, deterministic public layouts,
and the unchanged encodings and decoders establish perfect
correctness and one-server view privacy. The setup, maximum
and total persistent storage, and communication bounds are
the Section 12 bounds with the additional planning cost in
setup absorbed by $O(n(\log n)^4)$. Both online operation
counts have the form
$O(T(\log n)^2+(\log n)^{23})$. Since the selected exact
probe count is at most that of the fallback, all six stated
envelopes follow. This extension improves finite counts at
the same growth index.

## 14. Eight-part fallback with the database-wide dimension budget

Keep the Section 12 fallback. In the rounded planner of Section
13, allow every dimension $2\le m\le b(t(n))$ and degree
$1\le D\le\lfloor m/2\rfloor$ in either mode. For an ordinary
mode use the entire size interval from 2 to
$\min(n,\binom mD)$. For a two-degree mode use the entire
interval from 2 to $\min(n,\binom mD+\binom m{D-g})$.
Omit empty intervals and retain the singleton shape. The
encoding and parity proofs require only enough labels at the
chosen degrees. Therefore these modes remain valid even when
their dimension exceeds the earlier cap evaluated at the
local part size. All choices and layouts are public.

Build the rounded classes and use the same paired-list search
as in Section 13. Compare the proposed plan with Section 12
using exact probe costs, choosing the fallback in a tie. The
rounding approximation now holds for the enlarged family by
the same argument. There are still $O((\log n)^2)$ original
mode intervals, and the planner's work is still
$O((\log n)^{23})$ bit operations. Every table now satisfies
$2^m\le 2^{b(t(n))}=O(n(\log n)^2)$ directly. Each server
stores at most eight tables and at most eight singleton bits,
so both its maximum storage and the aggregate storage across
the two servers are $O(n(\log n)^2)$. The transform work for
each table is $O(2^m m^2)=O(n(\log n)^4)$ and the sum over
at most eight parts has the same order. The colex coefficient
assignment and target unranking keep their previous bounds.
Communication and both online operation bounds follow as in
Section 13 with the selected exact cost. The fallback still
bounds that exact cost by the declared probe envelope.
Hence all six full bounds in Section 7 hold jointly.

At $n=1414$, the minimum central dimension is 13 and the
padded dimension limit is 18. Use two degree-three two-degree
parts of sizes 697 and 717 in dimensions 17 and 18. These
sizes fit capacities $\binom{17}3+17=697$ and
$\binom{18}3+18=834$. Each endpoint radius is one, so at
most $2(1+17)+2(1+18)=74$ probes suffice. The bit length is
11, so $B=128$ and both part costs are exact grid values.
The rounded optimizer has cost at most 74, and its selected
protocol makes at most that many probes. The Section 12
fallback makes 78 at this size.

## 15. Fallback planner with scaled aggregate resource budgets

For $n<16$ use Section 14 unchanged. For $n\ge16$, put
$l=1+\lfloor\log_2 n\rfloor$, $B=l^2$, and
$K=\min(\lfloor n/2\rfloor,\max(8,4l))$. In addition to the
Section 14 plan, consider plans of at most $K$ parts with
the same global dimensions, colex encodings and replies.
For table accounting assign weight $s=2^m$ to each nontrivial
part and weight 1 to a singleton. Let
$S_0=8\cdot 2^{b(t(n))}+K$ be the reference weight budget
and $\delta_S=\max(1,\lfloor S_0/(KB)\rfloor)$.
Use scaled storage weight $\lfloor s/\delta_S\rfloor$ and
require its sum to be at most $\lfloor S_0/\delta_S\rfloor$.
Every list satisfying the reference budget is feasible for
this scaled constraint. A list satisfying the scaled constraint
uses actual total weight at most $S_0+K\delta_S$, and at most
$S_0$ if $\delta_S=1$. In either case its weight is $O(S_0)$.

Try total probe guesses $G$ over positive powers of two up
to and including the first one at least $K\cdot2^{b(t(n))+1}$.
For a guess use
$\delta_T=\max(1,\lfloor G/(KB)\rfloor)$
and a scaled probe budget $Q=\lceil G/\delta_T\rceil+K$.
For each global nontrivial mode and each integer charge $p$
from 1 to $Q$, compute the maximum size with exact probe
cost at most $p\delta_T$ by the monotone binary search of
Section 13. If there is a feasible size, include the interval
from 2 to this maximum with scaled probe charge $p$ and the
scaled storage weight of the mode. Include also a singleton
option with size 1 and probe charge 1, which equals
$\lceil 1/\delta_T\rceil$. All options retain their original
encoding identifiers. Every legal actual size of cost $x$ can
thus be represented with charge $\lceil x/\delta_T\rceil$ if
that charge fits the budget.

Use a dynamic program for this guess indexed by exact part
count from 0 to $K$, exact scaled probe sum up to $Q$, and
exact scaled storage sum up to $\lfloor S_0/\delta_S\rfloor$.
At each reachable entry retain the largest sum of upper size
endpoints and a predecessor. Initialize the empty entry with
zero, and for each next part take the maximum over every
eligible previous entry and appended option. The maximum
is sufficient because future increments and indices depend
only on the retained costs and the appended option. Take the
least scaled probe sum among entries whose capacity reaches
$n$, with ties resolved by least part count, then least
scaled storage. Fix all dynamic program ties by first
encounter in increasing index and option order. For each
selected list, the sum of lower size endpoints is at most
$2K\le n$, so the public greedy allocation attains $n$.
Skip guesses with no feasible entry. Compare the exact costs
of all reconstructed proposals and the Section 14 plan.
Use the lowest exact cost, preferring Section 14 in a tie
and otherwise using the smallest guess. All choices use
only public data.

Let $T_*$ be the minimum exact cost among the colex modes
using at most $K$ parts and satisfying the reference weight
budget $S_0$. It exists by the unsplit fallback shape. For
the least power of two $G\ge T_*$, we have $G<2T_*$.
The sum of the individually rounded charges of a minimizing
list is at most $T_*/\delta_T+K$ and therefore at most $Q$.
The dynamic program finds a plan of no greater charge.
The actual selected probe count is consequently at most
$T_*+K\delta_T\le(1+2/B)T_*$ when $\delta_T>1$, and at
most $T_*$ when $\delta_T=1$. The chosen plan also never
exceeds the exact cost of Section 14.

Each scaled budget index has $O(KB)$ possible values: for
a numerator at least $2KB$ the floor grid unit is at least
half of the unrounded unit, and for a smaller numerator
the unit is at least one. With $K=O(\log n)$ and
$B=O((\log n)^2)$ there are $O((\log n)^7)$ dynamic program
entries, $O((\log n)^5)$ options per guess, and $O(\log n)$
guesses. Operations on entries, counters, table indices,
sums and predecessors take at most $O((\log n)^2)$ bit
operations each. Constructing options by binary search and
reconstructing and comparing proposals are also
polylogarithmic. In particular the entire added planner
fits $O((\log n)^{15})$ bit operations. Including the
Section 14 fallback, total planning remains
$O((\log n)^{23})$.

Store per-part tables as in Section 12. Their summed weight
per server is $O(n(\log n)^2)$, and their aggregate size
across both servers also has that order. Layout information
is recomputed publicly. The total transform work is
$O((\log n)^2\sum s)=O(n(\log n)^4)$, and coefficient and
record assignment take $O(n(\log n)^4)$ in total. The extra
public work fits that setup bound. Independent masks for
all parts give the same product query law for each server
regardless of the requested index. The persistent state,
query, address trace and reply therefore have perfect
one-server view privacy. For the target part the existing
colex parity argument gives perfect correctness. Send one
concatenated query and one concatenated reply per physical
server. Communication is $T+O(K\log n)$, and both online
work bounds are $O(T(\log n)^2+(\log n)^{23})$, counting
all dummy probes, address generation and public metadata.
This yields the same six Section 7 envelopes.

At $n=14353$ the global dimension cap is 23. Eight full
two-degree parts with $(m,D)=(23,3)$ have capacity 1794
and exact cost 48 each. One singleton completes the size,
so the actual witness uses 385 probes and weight $8\cdot
2^{23}+1\le S_0$. At guess $G=512$ the probe grid unit is
one, so the final selected plan uses at most 385 probes.
The exact Section 14 cost at this size is 420.

## 16. Mixed-degree lower polynomial and fallback plan

Retain Section 15 as the fallback. Add a third mode for every
global shape $(m,D)$ of Section 14 with the same $g,k_1,k_2$.
Write $\ell=D-g$, so $0\le\ell\le k_2\le k_1$.
Use the size interval from 2 to
$$\min\left(n,\binom mD+\sum_{j=0}^{\ell}\binom mj\right).$$
Order labels by increasing degree through $\ell$, colex within
each degree, followed by the colex degree-$D$ labels. Use the
first $w$ labels for a part of size $w$.

Let $f_{\mathrm{lo}}$ be a polynomial of degree at most $\ell$
interpolating the assigned bits on the used lower labels and
zero on any unused lower labels. It exists uniquely since the
matrix of evaluations of monomials indexed by the lower
downset on points of that downset is the Boolean subset zeta
matrix. Its inverse over $\mathbb F_2$ is the same matrix:
for $J\subseteq I$ the double sum has multiplicity
$2^{|I\setminus J|}$, which is odd exactly when $I=J$.
Let $f_\ell$ be the homogeneous degree-$\ell$ component
of $f_{\mathrm{lo}}$. Set the coefficient of the upper
homogeneous polynomial $f_{\mathrm{hi}}$ at each used support
$W$ to its database bit XOR $f_\ell(1_W)$, and set unused upper
coefficients to zero. The two tables are $f_{\mathrm{hi}}$ and
$f_{\mathrm{hi}}+f_{\mathrm{lo}}$, respectively. Use a constant
number of Boolean subset transforms to compute lower coefficients,
lower and top-component evaluations, and upper evaluations.
Discard the intermediates. Setup and persistent table weight
are as in the two-degree mode, including the cost of label
unranking and assigning the correction at each upper support.

Both servers use all offsets of weight at most $\ell$. Above
that weight, server $j$ uses the lower shadow of the selected
upper supports through weight $k_j$. Obtain the lengths of
these colex prefixes by Section 12. These fixed lists have
nondecreasing cost as $w$ grows. Their count never exceeds
the original full-radius total at this dimension and degree.

For an upper request use $r,r+1_W$ as before. Both reply lists
contain every offset needed by the upper parity decoder.
Section 9's multiplicity calculation eliminates every component
of $f_{\mathrm{lo}}$ of degree below $\ell$ and evaluates the
degree-$\ell$ component at $1_W$. Its addition to the full
mixed difference of $f_{\mathrm{hi}}$ gives the desired bit.

For a lower request at $v$, send the same uniform mask $r$ to
both servers. XOR the reply bits in pairs at all offsets of
weight at most $\ell$ to get $h(1_J)$ for
$h(y)=f_{\mathrm{lo}}(r+y)$ and $|J|\le\ell$. Since translation
preserves degree, $h$ has degree at most $\ell$. Put $z=r+v$.
Its coefficient of the monomial on $I$ is
$\sum_{J\subseteq I} h(1_J)$ by the same subset inversion.
Thus to evaluate $h(z)=f_{\mathrm{lo}}(v)$, XOR each $h(1_J)$
with $J\subseteq\operatorname{supp}(z)$ weighted by the parity of
$$\sum_{b=0}^{\ell-|J|}\binom{|\operatorname{supp}(z)|-|J|}{b}.$$
This is the number of allowable supersets $I$ of $J$ within
$\operatorname{supp}(z)$ of degree at most $\ell$. All such Pascal
prefix sums can be computed in public scratch space before
enumerating the offsets. The weighted XOR uses $O(m^2)$
addressed bit operations per offset, including testing
containment and obtaining the weight. It retrieves the lower
bit exactly for every database and mask.

In each branch either server's local mask is uniform and the
public offset list is fixed. Thus the use of equal masks on
lower requests preserves each server's marginal query law
and view privacy. Compose parts with independent masks as in
Section 15. Singleton parts and both older modes retain their
existing encodings and decoders.

Run Section 15's scaled proposal search with the added mode
options for $n\ge16$, and compare exact costs with the full
Section 15 fallback, keeping that fallback in a tie. The
additional mode intervals and offset counting operations do
not change the planning time exponents. The accounting of
every table by $2^m$ and all query and reply bits by their
actual lengths remains valid. The public prefix sums and mode
unranking add at most polylogarithmic work, and time per
retained offset remains $O((\log n)^2)$. Correctness, privacy
and the six joint bounds follow for this final plan, whose
probe count is at most the fallback's at every size.

At $n=14353$ the new mode at $(m,D)=(23,3)$ uses $\ell=1$
and has capacity $\binom{23}3+1+23=1795$ at 48 probes.
Eight such parts suffice within the reference storage budget
and give 384 probes. The $G=512$ guess represents them exactly.
For comparison, the predecessor needs at least 385 probes
there. To verify the finite lower bound, for each integer
$c\le384$ compute the maximum part capacity $M(c)$ across
its globally allowed ordinary and two-degree modes at cost
at most $c$, including the singleton. Use the Section 12
shadow count and binary search. Then repeatedly apply
$A_{j+1}(p)=\max(A_j(p),\max_{1\le c\le p}(M(c)+A_j(p-c)))$
starting from $A_0(p)=0$. Ignoring the storage constraint,
this upper bounds total capacity for at most $j+1$ parts
at probe budget $p$. The computation gives $A_{56}(384)=14352$.
Section 15's part count is 56 at this size. Its 385-probe
construction attains the lower bound. The new mode therefore
makes a strict probe improvement at the same growth index.

## 17. Final planner allowing one part to use the aggregate budget

Retain Section 16 as the fallback. For $n\ge16$, keep the same
$l,B,K,S_0$ of Section 15. In the scaled dynamic program,
allow every dimension $2\le m\le \lfloor\log_2 S_0\rfloor$,
in all three modes, at the same eligible degrees
$1\le D\le\lfloor m/2\rfloor$. Keep each mode's actual label
capacity and its monotone colex probe count. This permits a
part to use more than the previous per-part dimension cap
while the rounded aggregate storage constraint remains in
force. Build the Pascal table through the new maximum
dimension. For the probe guesses use powers of two through
the first one at least $2KS_0$, which bounds the full-radius
cost of any eligible $K$-part list. Use the same scaled probe
and storage indices, allocation, and exact cost comparison
as in Section 15, now retaining the whole Section 16 plan
unless the alternative strictly improves its probe count.
For smaller $n$ use Section 16 unchanged.

Each eligible mode has the same encoding and correctness
and privacy proofs because those proofs require only enough
labels at the chosen degrees. The enlarged dimension limit
is $O(\log n)$ because $S_0=O(n(\log n)^2)$. There are still
$O((\log n)^2)$ modes, and the integers representing their
capacities, masks, table weights and addresses have
$O(\log n)$ bits. The dyadic guesses and the scaled table
budgets have the same respective asymptotic counts as
before. The Section 15 analysis gives total scaled planning
work $O((\log n)^{15})$ and public work including the
fallback $O((\log n)^{23})$. Every selected list still
has weight at most $S_0+K\delta_S=O(n(\log n)^2)$,
so this bounds persistent storage on each server and in
aggregate. Summed transform work is at most
$O((\log n)^2)$ times the summed table weights, and the
other coefficient assignment and setup costs fit
$O(n(\log n)^4)$. The query and decoder work, addressed
probe costs, and exact reply length remain those in
Section 16. No additional server messages or verification
assumptions are used. The no-regression comparison retains
all six Section 7 resource envelopes.

At $n=14353$, Section 16's exact count is 384. To verify
the lower bound, use the same capacity recurrence of
Section 16 but include the mixed-degree lower mode when
computing $M(c)$, and compute through probe budget 383.
It yields capacity 14,129 at budget 383 even if the
number of parts and table weight are unrestricted,
so 384 is necessary under the predecessor's dimension
cap. The Section 16 witness gives 384.

The expanded planner allows the single mixed-degree mode
$(m,D)=(26,4)$ here. Its table weight $2^{26}$ is at most
$S_0=8\cdot 2^{23}+56$, and its capacity is
$\binom{26}{4}+1=14951$. This mode uses one lower constant
label and 14,352 colex upper labels. Their size-one and
size-two shadows have 26 and 323 members respectively,
computed by the recurrence in Section 12. The two reply
thresholds are two and one, so the probe count is
$2(1+26)+323=377$. The guess $G=512$ has probe unit one
and includes this plan under its storage budget. Hence
the final selection makes at most 377 probes at this size,
a strict finite improvement at the same growth index.
