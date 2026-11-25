# Two-server PIR using weighted support layers and offset covers

The finite-difference retrieval identity comes from Alexandra Henzinger and
Seyoon Ragavan, [*Two-Server Private Information Retrieval in Sublinear Time
and Quasilinear Space*](https://eprint.iacr.org/2025/2008). We use the mixed
difference directly. A weighted support layer supplies an antichain of
database labels, allowing the labels to have different cardinalities. The
servers' offset lists come from a minimum-weight vertex cover on a small
graph of subset types. The construction also searches ordinary homogeneous
modes under the same table cap.

## 1. Public plan and labels

Fix an integer $n\ge2$, let $b=\lceil\log_2 n\rceil$, and set the per-server
table cap $M=8nb^2$. A mode chooses a dimension $m\ge2$ with $2^m\le M$.
Every label is a subset $W$ of $[m]$, represented by its $m$-bit indicator
$1_W$. The mode determines a family $\mathcal W$ of eligible labels, with
at least $n$ elements. The first $n$ in its designated order are denoted
$E(1),\ldots,E(n)$. In both kinds of mode $\mathcal W$ is an antichain:
if $W,W'\in\mathcal W$ and $W\subseteq W'$, then $W=W'$.

**Ordinary modes.** For each dimension with middle binomial coefficient
at least $n$, take the least $D\in[1,\lfloor m/2\rfloor]$ with $\binom mD\ge n$.
The eligible labels are all the $D$-subsets, in lexicographic order.
Define $k_0=\lfloor(D-1)/2\rfloor$ and $k_1=D-1-k_0$. Server $j=0,1$ uses
the offset family $\mathcal A_j$ of subsets of size at most $k_j$,
ordered by weight and then lexicographically. The cost is
$\sum_{t=0}^{k_0}\binom mt+\sum_{t=0}^{k_1}\binom mt$.

**Weighted modes.** In each dimension and for each $1\le a<m$, let
$A=[a]$ and $B=[m]\setminus A$. Write $a'=m-a$. For any subset $J$ its
type is $\tau(J)=(|J\cap A|,|J\cap B|)$ and its weighted size is
$|J\cap A|+2|J\cap B|$. For every integer $1\le d\le a+2a'$, the eligible
labels $\mathcal W$ are the subsets of weighted size $d$. Their count is
\[
 N(m,a,d)=\sum_{\substack{0\le i\le a,\;0\le j\le a'\\i+2j=d}}
               \binom ai\binom{a'}j.
\]
Keep the mode if this count is at least $n$. Label order is lexicographic
by type, then lexicographic within each group's subsets with the $A$-subset
as the primary key. Each coordinate has a strictly positive weight, so
distinct nested subsets have different weighted sizes. This proves the
antichain property for weighted modes even when labels have different
ordinary cardinalities.

For a weighted mode, take one left and one right vertex for each type
$(i,j)$ with $0\le i\le a$, $0\le j\le a'$. Its weight is the number of
subsets of that type, namely $\binom ai\binom{a'}j$. Connect left type
$(i,j)$ to right type $(i',j')$ if
\[
 i+i'\le a,\qquad j+j'\le a',\qquad (i+i')+2(j+j')=d.
\]
These are exactly the type pairs realized by disjoint subsets whose
union is an eligible label. A vertex cover is a set of vertices
containing at least one endpoint of every edge. Choose a minimum-cost
vertex cover, counting vertex weights. The offset family $\mathcal A_0$
contains every subset of each chosen left type. Similarly $\mathcal A_1$
contains every subset of each chosen right type. Offsets are ordered by
type and then by the same lexicographic product order as the labels.
The cost is the sum of chosen vertex weights.

The minimum cover is computed by a network with source arcs to the
left vertices and right-vertex arcs to the sink, each of capacity equal
to its vertex weight. The graph edges are arcs from left to right of
capacity $2^{m+1}+1$. A finite cut of smaller capacity always exists,
for instance cutting all the source arcs. Thus the minimum cut crosses
no left-to-right arc. A left vertex on the sink side and a right vertex
on the source side form the selected cover, and their total weight is
the cut capacity. Conversely any cover describes such a cut with its
weight as capacity. Use Edmonds–Karp with lexicographic adjacency
ordering and the source-reachable set of the final residual network to
fix a deterministic cut. All capacities and flows are integers.

Search both kinds of mode, choosing the least cost and breaking ties by
least dimension, then ordinary before weighted modes, then least $(a,d)$
in lexicographic order for weighted modes. Section 5 proves feasibility.
The mode, cover, and all message lengths depend only on $n$.

## 2. Encoding, queries, and replies

For an $n$-bit database form the multilinear polynomial over $\mathbb F_2$
\[
 f(x)=\sum_{s=1}^n DB[s]\prod_{i\in E(s)}x_i .
\]
The servers each store one Boolean truth table indexed by subsets
$X\subseteq[m]$, with cell $f(1_X)$. The tables are identical and the
construction retains no other database-dependent state. Setup
deterministically initializes the coefficient array at the selected
supports and builds the truth table by the subset transform in
Section 6, then discards the input database and intermediates.

On target $i$, write $W=E(i)$. The client draws exactly $m$ independent
fair bits $r\in\mathbb F_2^m$, sends $q_0=r$ and $q_1=r+1_W$, and retains
$W$ and the random mask for reconstruction. Server $j$ sends the
ordered sequence of table values at $q_j+1_J$ for $J\in\mathcal A_j$,
one bit per offset. It makes one data-memory read for each offset
and no other persistent data-memory access. It has no local randomness.
Both sides recompute the public plan and enumeration, so no headers,
addresses or offset labels are sent. The client discards state after
the request.

## 3. Correctness for every database and mask

The two lists of offsets cover the mixed difference at every target:
\[
  \forall J\subseteq W,\qquad
  J\in\mathcal A_0\quad\text{or}\quad W\setminus J\in\mathcal A_1 .
\]
In an ordinary mode, if $|J|>k_0$ then $|W\setminus J|\le D-1-k_0=k_1$.
In a weighted mode the offset types of $J$ and $W\setminus J$ are
endpoints of an edge, so the vertex cover guarantees the property.

The client XORs the role-0 reply when its offset $J$ is contained in
$W$. For the role-1 reply at offset $K\subseteq W$, it XORs that bit
exactly when $W\setminus K$ is not in $\mathcal A_0$. Thus it includes
each point $r+1_J$ with $J\subseteq W$ once, using
$r+1_W+1_K=r+1_{W\setminus K}$ for the second reply. Checking membership
in $\mathcal A_0$ uses only subset size in ordinary modes and the
public type flags in weighted modes.

For a single monomial with support $S$, its contribution to the XOR
over $J\subseteq W$ is zero if some coordinate of $W$ is absent from
$S$: pair terms that differ only in that coordinate of $J$. When
$W\subseteq S$, the product factors into a product on outside
coordinates $S\setminus W$ times a factor for each $i\in W$.
Each inner sum over the two values of the $i$th offset is
$r_i+(r_i+1)=1$ in $\mathbb F_2$. The antichain property implies that
only $S=W$ can contain $W$, so the contribution is exactly the
coefficient $DB[i]$. Hence all databases, indices, and mask branches
decode correctly.

## 4. Perfect complete one-server view privacy

Fix the database. The setup and plan depend only on that database
and the public size. The first query is uniform and the second is a
translate of a uniform vector, therefore each is uniform for every
target. Each server's setup state is fixed and all subsequent
computation, addresses, retrieved values, and its reply are
deterministic functions of its own query and state. Consequently the
distribution of its complete view is exactly independent of the target.
This uses no client hint, computational assumption or online server
communication, and applies to a single request or fresh independent
masks across requests.

## 5. Probe estimates and exact exponent

Unless otherwise marked, logarithms are base two. Let $m_0$ be the
least dimension with middle binomial coefficient at least $n$.
In row $m$, the middle coefficient is the maximum by the ratio of
successive terms, so it is at least $2^m/(m+1)$. The choice $m=2b+2$
works because $2^{2b+2}/(2b+3)\ge2^b\ge n$ for $b\ge1$. Minimality
gives $2^{m_0}<2nm_0\le8nb^2$. The ordinary mode search is nonempty.
Its returned cost is no greater than the earlier symmetric
homogeneous search under this cap: for each feasible shape,
$k_0,k_1\le\lfloor D/2\rfloor$. Taking the best mode including
the weighted ones preserves this pointwise comparison.

At $n=16$ the earlier symmetric homogeneous search uses 14 probes.
The first feasible middle binomial coefficient occurs at $m=6$,
where $D=3$ and $2(1+6)=14$. Dimension 5 has capacity 10, and
larger feasible dimensions are at most 11 because $M=2048$.
They require $D\ge2$ and hence have symmetric cost at least 16.
The weighted mode $(m,a,d)=(10,2,3)$ fits the same storage cap and
uses the 16 labels having one coordinate from each group. In each
role include the empty offset and each singleton from the $A$ group.
This covers all four ways to split a two-element label, so the
planner's cost is at most 6.

For the asymptotic estimate, consider the ordinary modes. For integer
$s\ge2$ set
\[
   \Delta_s=\left\lfloor\frac{\sqrt{s\lfloor\log_2 s\rfloor}}{16}\right\rfloor,
   \qquad D_s=\max\{1,\lfloor s/2\rfloor-\Delta_s\}.
\]
For large $s$ we have $1\le\Delta_s<s/8$. For $h_s=\lfloor s/2\rfloor$,
the $j$th downward binomial ratio is
$(h_s-j+1)/(s-h_s+j)\ge1-4j/s$. For $0\le x\le1/2$,
$-\ln(1-x)=\int_0^x dt/(1-t)\le2x$. Therefore
\[
 \frac{\binom s{D_s}}{\binom s{h_s}}
 \ge\exp(-4\Delta_s(\Delta_s+1)/s)
 \ge\exp(-\lfloor\log_2 s\rfloor/32)
 \ge s^{-1/16},
\]
using $\Delta_s+1\le2\Delta_s$ and $\ln2>1/2$. The capacity is at least
$2^s/((s+1)s^{1/16})$. Choose the least $s$ for which it holds that
$\binom s{D_s}\ge n$. It exists and is $\Theta(\log n)$ since $2^s\ge n$
and the capacity lower bound at $2b$ is eventually larger than $n$.
At $s-1$ the capacity is less than $n$, so
$2^s<2ns(s-1)^{1/16}=O(n(\log n)^{17/16})$. Thus $2^s\le M$ eventually.
The ordinary mode at $s$ can use $D\le D_s$, so its cost is at most
twice the Hamming-ball size at radius $K_s=\lfloor D_s/2\rfloor$.

Write $h=\log_2(4/3^{3/4})$. The weighted binomial theorem gives
\[
  \sum_{t=0}^{K_s}\binom st
    \le 3^{K_s} \sum_{t=0}^s\binom st3^{-t}
    \le 2^{hs} 3^{-\Delta_s/2}.
\]
Here is an exact rational certificate for $h<\alpha$ with
$\alpha=811278124459132863909695792039137618430139194231/1000000000000000000000000000000000000000000000000$.
For $z=2,3$ put
\[
 I_z(j)=\left\lfloor \frac{2\cdot 10^{55}}{(2j+1)z^{2j+1}}\right\rfloor.
\]
Integrating $2/(1-t^2)$ from $0$ to $1/z$ gives
$\ln((z+1)/(z-1))=2\sum_{j\ge0}1/((2j+1)z^{2j+1})$.
For $z=3$ the tail after 110 terms, scaled by $10^{55}$, is at most
$2\cdot10^{55}/(221\cdot3^{221}(1-1/9))<1$.
Each scaled floor error is less than one. The exact block sums are:

| Range of $j$ | $\sum I_3(j)$ | $\sum I_2(j)$ |
|---|---:|---:|
| 0–9 | 6931471805498117197391782750518282885847028443981001597 | 10986122297852059690234516085909274763763927850615157112 |
| 10–19 | 101335896765578771845426425166172456398225846 | 588828745908291239455859598386414536681137251816 |
| 20–29 | 14959692215167403357282127424491778 | 291315239075806740118085137584213512650189 |
| 30–39 | 2888966383893756858948561 | 187620885631741546229788214995680404 |
| 40–49 | 624558939740998 | 135084420790518104476405446683 |
| 50–59 | 143732 | 103474328508867494314985 |
| 60–69 | 0 | 82455206535046694 |
| 70–79 | 0 | 67531890160 |
| 80–89 | 0 | 56431 |
| 90–99 | 0 | 0 |
| 100–109 | 0 | 0 |

It follows that $\ln 2<U/10^{55}$ and $\ln 3>L/10^{55}$,
where $U$ is the sum of the first numeric column plus 111 and
$L$ is the sum of the second. Explicitly
\[
 U=\mathtt{6931471805599453094172321214581765680755001343602552623},\qquad
 L=\mathtt{10986122886681096913952452369225257046474905578227494474}.
\]
If $\alpha=p/q$ in reduced terms, the exact cross-product margin is
\[
 3Lq-4(2q-p)U=\mathtt{10002851999221044870980089449085304177585463887982071652}>0 .
\]
Thus $(3/4)\ln 3>(2-\alpha)\ln 2$, proving $h<\alpha$.
All estimates with real logarithms in this section analyze the mode
search. The algorithm only uses integers and does not compute $s$.

We have $\Delta_s=\Omega(\sqrt{\log n\log\log n})$. For every fixed
$J>0$ it follows that $3^{-\Delta_s/2}=O((\log n)^{-J})$, since the
ratio of $\sqrt{\log n\log\log n}$ to $\log\log n$ tends to infinity.
Combining with $2^{\alpha s}=O(n^\alpha(\log n)^{17\alpha/16})$ and
the minimizing choice, the actual total probe count
$T=|\mathcal A_0|+|\mathcal A_1|$ satisfies
$T=O(n^\alpha(\log n)^{-J})$ for every fixed $J>0$. We declare $J=128$.
The exact communication is $2m+T$, and $m=O(\log n)$, so it has the same
upper envelope.

## 6. Uniform bit-operation accounting and joint bounds

Use a uniform bit-addressed RAM. Addresses are explicit binary
integers, single Boolean operations cost one, and operations on longer
integers are charged to their bit algorithms. All table initialization,
metadata and addressing are included, as is scratch work.

**Plan and labels.** Compute the binomial rows up to $\lfloor\log_2 M\rfloor$
with Pascal additions on $O(\log n)$-bit integers. All searched dimensions
are $O(\log n)$. There are $O((\log n)^3)$ weighted modes to check.
Each network has $O((\log n)^2)$ vertices, $O((\log n)^4)$ arcs, and
$O(\log n)$-bit capacities. Edmonds–Karp searches each residual
path by breadth-first search. Its saturated-arc bound gives
$O(VE^2)$ elementary graph and capacity operations for $V$ vertices
and $E$ arcs: residual distances from the source do not decrease, and
a directed edge saturated on a shortest path cannot be saturated again
until the tail's distance has increased by at least two, because the
next reverse use lies on a later shortest path. There are $O(VE)$
saturations, at least one each augmentation, and $O(E)$ operations per
augmentation. When the sink is unreachable, the reachable cut has
every outgoing original arc saturated and every incoming flow zero,
so its capacity equals the flow and it is minimum. Capacities, indices,
and counters take $O(\log n)$ bits. Even allowing $O((\log n)^2)$ bit
operations per elementary graph, address or arithmetic operation, the
complete public plan takes $O((\log n)^{17})$ bit operations, including
network construction and binomial products.

For ordinary labels, use the binomial counts to unrank a combination
without scanning preceding labels. For weighted labels, subtract entire
type-block sizes using the product of the two binomial counts, divide
the remaining zero-based rank by the size of the second group
combination family, and unrank the two resulting ranks. There are
$O((\log n)^2)$ types in a mode. Ordinary integer division and binary
counters imply a finite fixed polynomial in $\log n$ cost for
unranking, bounded by $O((\log n)^{17})$. For setup, iterate labels
in order, maintaining the type and one lexicographic combination per
group. Each emitted label costs $O(m^2)$ bit operations including
support and address generation, in addition to a single polylogarithmic
cost for starting and switching type blocks.

**Setup.** Initially every cell of an array of $2^m$ bits is zero. Write
the database coefficients at their selected supports. In pass $j$ of
the transform, for each subset $X$ containing $j$ XOR the bit stored at
$X\setminus\{j\}$ into the bit at $X$. After the first $j$ passes the value
at $X$ is the sum of the initial values at subsets obtainable by deleting
only coordinates among the first $j$. The induction follows because the
donor lacks the current coordinate and stays unchanged during the pass.
This yields $\sum_{Y\subseteq X} c_Y=f(1_X)$ after all passes. Copy the
table to the other server and discard the coefficient input and
database-dependent scratch. The $m$ passes over $2^m$ entries take
$O(2^m m^2)$ bit operations with $O(m)$ explicit bit operations per
visited address. Including initialization, copying, public planning,
reading and writing the $n$ coefficients, and transient indexing gives
$O((\log n)^{17}+n m^2+2^m m^2)=O(n(\log n)^4)$ total setup work.
Per-server persistent length is at most $2^m+O(\log n)=O(n(\log n)^2)$
including the public size. The aggregate persistent length is
$2^{m+1}+O(\log n)$ bits. The plan can be recomputed each query, so no
table of offset types or networks is presumed free.

**Online work.** The public plan, unranking and random bit generation
take $O((\log n)^{17})$ bit operations per actor. For each designated
type, emit its offsets by lexicographic combination iterators in its
coordinate groups, traversing only chosen types and their actual
offsets. Empty or unused types cost at most a polynomial in $\log n$.
Each offset, address and output bit takes $O(m^2)$ bit operations at
the server. Each client inclusion test, complementary-type lookup
and XOR takes at most $O(m^2)$ bit operations as well. Using a
conservative bound, the sum of server work and separately the
client work are each $O((\log n)^{17}+T(\log n)^4)$, including
input and output buffering and scratch addressing. The memory for
buffers and public calculations is transient, at most $O(T)$ plus
a fixed polynomial in $\log n$, and is discarded. Each bound holds
on every random branch. Program arithmetic and table addressing
depend only on public dimensions, the actor's query and its transient
state.

The six full worst-case upper envelopes for this one protocol are:

| Resource | Envelope | Growth index |
|---|---:|---:|
| $T$ total data-memory bit probes | $n^\alpha(\log_2 n)^{-128}$ | $\alpha$ |
| $S$ maximum persistent bits on a server | $n(\log_2 n)^2$ | $1$ |
| $C$ total message bits | $n^\alpha(\log_2 n)^{-128}$ | $\alpha$ |
| $P$ total preprocessing bit operations | $n(\log_2 n)^4$ | $1$ |
| $U$ total server online bit operations | $n^\alpha(\log_2 n)^{-124}$ | $\alpha$ |
| $L$ client bit operations | $n^\alpha(\log_2 n)^{-124}$ | $\alpha$ |

The fixed polynomial in $\log n$ is absorbed because $\alpha>0$.
Since $\alpha<9/10$, the bounds are jointly within the budgets.
The exact growth index of $n^\alpha(\log_2 n)^j$ is $\alpha$ by the
logarithmic limsup, as $\log_2\log_2 n/\log_2 n\to0$. Claim 0 supplies
the scored probe index. No constant-probe milestone is claimed.
