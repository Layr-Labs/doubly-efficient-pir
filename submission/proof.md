# Two-server PIR with compact Boolean degree-band tables

The finite-difference retrieval identity comes from Alexandra Henzinger and
Seyoon Ragavan, [*Two-Server Private Information Retrieval in Sublinear Time
and Quasilinear Space*](https://eprint.iacr.org/2025/2008). We use the mixed
difference directly. A weighted support layer supplies an antichain of
database labels, allowing the labels to have different cardinalities. The
servers' offset lists come from a minimum-weight vertex cover on a small
graph of subset types. The new staircase modes reverse this calculation,
constructing a label antichain of maximum capacity for each candidate offset
shape. The preceding weighted modes and ordinary homogeneous modes remain
available whenever they fit the cap below. A new mode enumerates short type
antichains directly and applies a minimum-cost cover to each. An affine
layer increases the capacity of a staircase by exploiting overlap in the
two lists and changing which reply supplies one split. A public partition
planner can combine two independently masked parts. It searches pairs of
exact capacity, table length, and probe profiles under the shared table cap.
A degree-band mode fills a constant fraction of one Boolean table with
coefficient labels of different degrees. It combines a mixed difference
with interpolation in the coordinates outside the target support. This
permits a linear table cap and retains a superpolylogarithmic savings
relative to the $n^{H_2(1/4)}$ probe scale. A bounded collection of table sizes can
approach a specified total length by rounding and binary expansion.
A degree-band table omits the evaluations known to be zero from the
minimum degree. A rounded integer dynamic program searches layouts with
distinct dimensions. It also searches two quadratic Fourier encodings
whose labels lie in a Boolean degree prefix. The restriction on label
differences shortens the Fourier reply lists at the same shared cap of
$6n$ table bits per server for large $n$.

## 1. Public plan and labels

Fix an integer $n\ge2$, let $b=\lceil\log_2 n\rceil$, and set the per-server
table cap $M=\min\{8nb^2,1024n\}$ for $n\le 2^{16}$ and
$M=6n$ for $n>2^{16}$. Enumerate table dimensions $m\ge2$ with
$2^{m-1}\le M$. A profile specifies its capacity $K$, its
per-server table length, and its probe cost. For the first five
table families the length is $2^m$. For a degree band it is the
compact length defined below, at least $2^{m-1}$. For a Fourier
prefix the length is $2^{m+1}$. Discard each
profile whose table length exceeds $M$. Each mode
can serve a part containing any integer $s\in[1,K]$ database bits.
Every high label is a subset $W$ of $[m]$, represented by its $m$-bit
indicator $1_W$. In the first four mode families, assign the first
$s$ labels of the eligible family $\mathcal W$ in its designated order
and denote them $E(1),\ldots,E(s)$. The fifth mode also uses affine
labels. In these five modes the high-label family $\mathcal W$ is an antichain:
if $W,W'\in\mathcal W$ and $W\subseteq W'$, then $W=W'$.

**Ordinary modes.** In each dimension enumerate the integers
$D\in[1,\lfloor m/2\rfloor]$. A mode's capacity is $\binom mD$.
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
This count is the mode capacity. Label order is lexicographic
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

**Staircase modes.** Use the same two groups and subset types as in a
weighted mode. Choose integers $0\le p\le a$, $-1\le p'\le p$,
and $0\le q\le q'\le a'$. For each second coordinate $j$ set
\[
 \ell_j=\begin{cases}
 p & 0\le j\le q,\\ p' & q<j\le q',\\ -1 & q'<j\le a'.
 \end{cases}
\]
Both roles use the same offset type set
$\{(i,j):0\le j\le a',\,0\le i\le\ell_j\}$, in the same order as in
weighted modes. Its exact per-role size is
$\sum_{j=0}^{a'}\binom{a'}j\sum_{i=0}^{\ell_j}\binom ai$,
where the inner sum is zero if $\ell_j=-1$.

An eligible type for a label \((I,J)\) must have
$0\le I\le a$, $0\le J\le a'$, and
\[
   I\le H_J:=\min_{0\le j\le J}(\ell_j+\ell_{J-j}+1).
\]
This condition exactly guarantees the offset cover property for all
labels of that type. Indeed, for a split with second coordinates
$j,J-j$, the first coordinates are $i,I-i$ for $0\le i\le I$.
Neither offset is in its role's list if and only if
$\ell_j+1\le i\le I-\ell_{J-j}-1$. Because the heights are at least
$-1$, an integer in this interval exists within $[0,I]$ exactly
when $I\ge\ell_j+\ell_{J-j}+2$. This proves the test.

Choose among the eligible nonempty types (\(I+J>0\)) a
maximum-capacity antichain for the coordinatewise order, giving type
\((I,J)\) capacity $\binom aI\binom{a'}J$. This is a finite public
dynamic program. Order types by increasing second coordinate. An
antichain lists types in strictly increasing second coordinate
and strictly decreasing first coordinate. The best nonempty
antichain ending at a type consists of that type together with
the best previously completed chain ending at strictly smaller
second and strictly larger first coordinate, or that type alone.
Take the best of these values, keeping lexicographically earliest
lists of types to fix ties. This recurrence examines every possible
predecessor of an ending type, so its computed capacity is exact.
Different eligible types on the recovered chain are incomparable.
Sets within a type are either equal or incomparable. Hence the union
of all its types' subset families is an antichain of actual labels.
Use the recovered capacity for the profile. Assign labels in the
same type and lexicographic order as before.

**Short-antichain modes.** Use the same two groups. For each group split
enumerate every collection of at most five nonempty types with
strictly increasing first coordinate and strictly decreasing second
coordinate. These comparisons make the types incomparable. The
family of all subsets of those types is therefore an antichain.
Its total capacity is the sum of $\binom aI\binom{a'}J$ over its
types $(I,J)$. Assign labels in the same type and lexicographic order
as in weighted modes.

Build the offset type graph, now connecting a left and a right type
exactly when their componentwise sum is a type in the eligible
antichain. Vertex weights remain the number of subsets of the
corresponding type. The same integer network as in weighted modes
selects a minimum-cost cover. The left and right selected types are
the two public lists, potentially different. Covering the whole
eligible family also covers the first $s$ selected labels.

**Affine staircase modes.** For each staircase use the same two offset
lists. Require that both lists contain the empty set and at least one
singleton. Let $F$ be the public set of coordinates whose singleton is
in both lists. Reserve the first $u=\min(s,1+|F|)$ database positions
for the constant coefficient and the first $u-1$ singleton coefficients
in coordinate order. Use zero for any unused singleton coefficient.
The remaining $s-u$ positions use an antichain of high labels.

In a high target split write $K\subseteq W$ for the role-1 offset.
It is mandatory if $W\setminus K\notin\mathcal A_0$ and ambiguous
if $W\setminus K\in\mathcal A_0$ and $K\in\mathcal A_1$.
Retain only staircase-eligible high types for which there are evenly
many mandatory offsets or at least one ambiguous offset. This
condition depends only on type. For a type $(I,J)$ every split with
role-1 counts $(i,j)$ represents $\binom I i\binom J j$ choices
of $K$. Iterate these count pairs to compute the parity of the
mandatory choices and to detect ambiguity. Choose the high-label
antichain by the same maximum-capacity dynamic program, using the
filtered set of types, with capacity zero if the filtered set is empty.
Add $1+|F|$ to this high capacity to get the total mode capacity.
Use its first $s-u$ high labels.

For each selected high label let $R_W$ consist of all mandatory
role-1 offsets, and, if their count is odd, one ambiguous role-1
offset. Choose the smallest ambiguous count pair in lexicographic
order, then choose the first $i$ and $j$ coordinates of $W$ in the
respective groups. In particular, $|R_W|$ is even. Define the public
vector $v_W=\bigoplus_{K\in R_W}1_K$. It can be stored in public
scratch in coordinates relative to $W$, using increasing order within
each group. For a fixed coordinate of the first group in $W$, the
mandatory contribution of a pair $(i,j)$ to its entry is
$\binom{I-1}{i-1}\binom J j$ modulo two. For a coordinate of the
second group it is $\binom I i\binom{J-1}{j-1}$ modulo two. A pair
with zero chosen coordinates in that group contributes zero, and a
group absent from $W$ needs no entry. Then XOR in the ambiguous
offset's relative indicator when it is used.

**Degree-band modes.** For each dimension enumerate
$1\le\ell<D\le\lfloor m/2\rfloor$. The labels are all subsets
of size between $\ell$ and $D$, ordered by size and then lexicographically.
The first $s$ give $E(1),\ldots,E(s)$ for a part of size $s$. The capacity
is $\sum_{k=\ell}^D\binom mk$. This label family can contain nested
sets. The two offset lists contain every subset up to respective radii
\[
 R_0=D-\ell+\lfloor(\ell-1)/2\rfloor,qquad
 R_1=D-\ell+\lfloor\ell/2\rfloor .
\]
Use the same offset order and formula for cost as in the ordinary mode,
using these radii. Section 3 gives a decoder for the band.
A degree band stores values only at points whose support has
size at least $\ell$. Its compact table length is therefore
\[
  G_{m,\ell}=\sum_{i=\ell}^m\binom mi\ge 2^{m-1}.
\]
A query position of smaller weight has value zero because every
monomial has degree at least $\ell$. Its reply position contains a
zero supplied without a memory read.

**Quadratic Fourier prefixes.** In dimension $m$, use each
$1\le D\le\lfloor m/2\rfloor$ as a candidate. The labels are
all subsets of size at most $D$, including the empty subset,
ordered by size and then lexicographically. Use the first $s$
for a part of size $s$, so the capacity is $K=\sum_{d=0}^D\binom md$.
Let $k=\lfloor D/2\rfloor$. The public offset set $\mathcal V$
consists of the vectors of weight at most $k$ and the complements
of those of weight at most $k-1$. List the first group by size
and lexicographically, followed by complements in the same order.
The groups are disjoint and the second is empty if $k=0$.
The public recovery coefficient defined in Section 3 only
depends on the weight of an offset. Keep the offsets whose
coefficient is nonzero in $\mathbb F_3$, preserving list order
and calling the resulting list $\mathcal V_*$. Both roles
reply with one field value per kept offset. The cost is
$4|\mathcal V_*|$ bit probes, computed by summing
$4\binom mj$ over the kept weights $j$ using the calculation
in Section 6. The length per server is $2\cdot2^m$ bits.

**One-part and two-part search.** Include a singleton profile of
capacity one, per-server table length one, and probe cost one. Both
servers store the bit. The queries are empty, and only server 0
reads and sends the bit. Discard table profiles of zero capacity.
The planner searches all one-profile and two-profile choices,
allowing the same profile twice. It accepts a choice if its total capacity
is at least $n$ and its total per-server table length is at most $M$.
For one part assign it $s=n$ positions. For a pair with capacities
$K_0,K_1$, assign the first part $s_0=\min(K_0,n-1)$ positions and
the second $s_1=n-s_0$. Then $1\le s_0\le K_0$ and $1\le s_1\le K_1$.
Use consecutive database positions. This chooses a feasible split
whenever the capacity and length tests pass.

Choose the feasible plan of minimum total probe cost, then fewest
parts. For the final tie order profiles by dimension, treating the
singleton as dimension zero, then by ordinary, weighted, staircase,
short antichain, affine staircase, degree band, and Fourier prefix.
Within each dimension and mode kind order by $D$ for the ordinary
and Fourier modes, and lexicographically by $(a,d)$,
$(a,p,p',q,q')$ for either staircase variant, $(a,\text{type list})$
for short antichains, or $(\ell,D)$ for degree bands. Use the lexicographically earliest
ordered plan among any final ties. This gives the least-cost one-part or two-part plan.

To search pairs, group profiles by exact table length and sort each
group by capacity, using profile order within a capacity tie. At every list
position record the least-cost profile at that position or later,
breaking ties by profile order. Compute these suffix minima in one
reverse pass. For each first profile and every second length
whose combined table lengths fit, binary-search its list for the
first capacity at least $\max\{1,n-K_0\}$. A nonempty suffix
contains every feasible second profile of that length. Its
recorded minimum is the cheapest such profile and resolves ties.
Compare these pairs and all feasible one-part choices to implement
the selection rule exactly.

**Rounded band plan.** For $n>2^{16}$ put $p=387/2500$,
$\eta=1829/2000$, $x=n/p$, $d_*=\lfloor\log_2 x\rfloor$ and
$u=2^{d_*-6}$. Compute these using integer comparisons and
division with fixed rationals. Let $Y=u\lceil x/u\rceil$. Use
the nonzero powers of two in the binary expansion of $Y$ as the
virtual lengths $2^m$. There are at most seven dimensions, all
in $[d_*-6,d_*+1]$, since
$64\le\lceil x/u\rceil\le128$. For each dimension select the
cheapest degree-band profile of capacity at least $\lceil p2^m\rceil$
and compact length at most $\eta 2^m$, using the profile order for
ties. If one of the dimensions has no eligible profile, omit this
rounded plan. Section 5 shows that it exists eventually.

Its total capacity is at least $pY\ge n$ and its actual length
sum is at most
\[
  \eta Y\le\eta(65/64)x=(594425/99072)n<6n .
\]
In increasing dimension order, with $r$ positions and $j$ tables
still to assign, give the next table of capacity $K$ exactly
$\min\{K,r-j+1\}$ positions. Each part size is positive, and the
remaining capacity is at least the remaining size by induction.

**Capacity and storage grid.** For $n>2^{16}$ let
$u_g=\max\{1,\lfloor n/b^2\rfloor\}$, $N_g=\lceil n/u_g\rceil$
and $M_g=\lfloor M/u_g\rfloor$. For every degree-band or
Fourier-prefix profile with capacity $K$, length $G$ and cost $t$, use grid capacity
$\lfloor K/u_g\rfloor$ and grid length $\lceil G/u_g\rceil$.
Discard profiles of zero grid capacity. Process dimensions in
increasing order. At each dimension either skip it or choose one
of its eligible profiles. The state is accumulated grid capacity, saturated at
$N_g$, and accumulated grid length, bounded by $M_g$.
Start at $(0,0)$ and retain the least total exact probe cost at each
state, breaking ties by part count and then lexicographic profile
sequence. Each layer uses only records from the preceding layer.
At the end minimize over states of capacity $N_g$. Every retained
layout at such a state has exact capacity at least $n$ and exact
length at most $M$. Assign positive part sizes in increasing dimension
order by the same rule as in the rounded band plan. The number of
dimensions is smaller than $n$ for the sizes using this search.

For $n>2^{16}$ compare the feasible plans from the one-part and
two-part search, the rounded band plan and the grid. Select the
smallest total probe cost, then fewest parts, then favor the searches
in the order just listed. For smaller $n$ use the one-part or two-part
search alone. The plan, including sizes and message lengths, depends
only on $n$. Section 5 proves all-size feasibility.

## 2. Encoding, queries, and replies

Execute each selected part protocol once. Setup encodes each
part into the matching region of each server's persistent state,
concatenating the regions in the plan order. The client gives the
true part its target position and uses local index 1 in each
other part. Draw fresh independent masks for the parts.
Concatenate the part queries into one message for each server and
use one concatenated reply per server. Each party can parse the
parts using the public lengths. Decode the reply segments for the
true part only. The singleton uses the rule in Section 1.

For a part of size $s$ in any of the first four table modes or a
degree band, form
the multilinear polynomial over $\mathbb F_2$
\[
 f(x)=\sum_{j=1}^s DB_{\rm part}[j]\prod_{i\in E(j)}x_i .
\]
The servers store the identical values $f(1_X)$ in each such part.
The first four modes store the whole table indexed by subsets $X$.
A degree band stores the compact table indexed by subsets of size
at least $\ell$, in order by size and then lexicographically.
The part retains no other database-dependent state. Setup
deterministically initializes the coefficient array at the selected
supports and builds the truth table by the subset transform in
Section 6, then discards the input database and intermediates.

In these modes, on target $i$ write $W=E(i)$. The client draws exactly $m$ independent
fair bits $r\in\mathbb F_2^m$, sends $q_0=r$ and $q_1=r+1_W$, and retains
$W$ and the random mask for reconstruction. Server $j$ sends the
ordered sequence of table values at $q_j+1_J$ for $J\in\mathcal A_j$,
one bit per offset. It reads one table bit for each offset whose
evaluation is stored. In a degree band, if the position has weight
below $\ell$, it supplies zero without reading memory. The server
makes no other persistent data-memory access. It has no local randomness.
Both sides recompute the public plan and enumeration, so no headers,
addresses or offset labels are sent. The client discards state after
the request.

For an affine staircase use the same reply rule and the same query
and reply lengths, with separate truth tables. Write $\ell(x)=c+\sum_{j\in F}a_jx_j$ for the low coefficients
and let $f_{\rm hi}$ have one monomial per assigned high label $W$.
Set its coefficient to the corresponding database bit plus
$\sum_{j\in F}a_j(v_W)_j$. Store $f_{\rm hi}$ at server 0 and
$f_{\rm hi}+\ell$ at server 1. Draw the same $m$ fair bits as above.
For a high target send $(r,r+1_W)$. For a low target send $(r,r)$.

For a Fourier prefix, let $D_x$ denote the database bit on label
$x\in\mathbb F_2^m$ and zero on unused labels. All entries are
viewed in $\mathbb F_3$. Put
\[
 \mathcal Q(x)=\sum_{a\le b}x_ax_b\quad\text{in }\mathbb F_2,\qquad
 B(w,x)=\mathcal Q(w+x)+\mathcal Q(w)+\mathcal Q(x).
\]
$B$ is bilinear. Its linear coefficient vector in $x$ is written
$b(w)$, so $B(w,x)=b(w)\cdot x$. In this mode the servers store
the respective Walsh tables
\[
 F_t(v)=\sum_{x\in\mathbb F_2^m}D_x(-1)^{t\mathcal Q(x)+v\cdot x}
       \quad(t=0,1).
\]
Use binary address order. Represent $0,1,2\in\mathbb F_3$
by $00,01,10$, respectively. The two bit addresses for the
table position indexed by integer $v$ are $2v$ and $2v+1$
relative to its part's start.
For target label $w$, send queries $q_0=r$ and $q_1=r+b(w)$ with
$m$ fresh independent uniform mask bits $r$.
Role $t$ returns $A_t(u)=F_t(q_t+u)$ for each public $u\in\mathcal V_*$,
reading both stored bits each time. These are distinct addresses
within each reply. Reply lengths and local parsers are public.

## 3. Correctness for every database and mask

Each retrieved position is decoded within its own part. The singleton
returns its stored bit. In any of the first five table modes, the two lists of offsets
cover the mixed difference at every high
target, which includes all targets in the first four modes:
\[
  \forall J\subseteq W,\qquad
  J\in\mathcal A_0\quad\text{or}\quad W\setminus J\in\mathcal A_1 .
\]
In an ordinary mode, if $|J|>k_0$ then $|W\setminus J|\le D-1-k_0=k_1$.
In a weighted mode the offset types of $J$ and $W\setminus J$ are
endpoints of an edge, so the vertex cover guarantees the property.
The short-antichain mode has the same graph property by its
componentwise sum rule. In a staircase mode the eligibility
inequality guarantees the same
property by its interval argument.

In the first four modes the client XORs the role-0 reply when its offset $J$ is contained in
$W$. For the role-1 reply at offset $K\subseteq W$, it XORs that bit
exactly when $W\setminus K$ is not in $\mathcal A_0$. Thus it includes
each point $r+1_J$ with $J\subseteq W$ once, using
$r+1_W+1_K=r+1_{W\setminus K}$ for the second reply. Checking membership
in $\mathcal A_0$ uses only subset size in ordinary modes and the
public type flags in weighted, staircase, and short-antichain modes.

For a single monomial with support $S$, its contribution to the XOR
over $J\subseteq W$ is zero if some coordinate of $W$ is absent from
$S$: pair terms that differ only in that coordinate of $J$. When
$W\subseteq S$, the product factors into a product on outside
coordinates $S\setminus W$ times a factor for each $i\in W$.
Each inner sum over the two values of the $i$th offset is
$r_i+(r_i+1)=1$ in $\mathbb F_2$. The antichain property implies that
only $S=W$ can contain $W$, so the contribution is exactly the
coefficient $DB_{\rm part}[i]$. Thus every target in these modes
decodes correctly for all masks.

For a high target in an affine staircase, use role 1 for exactly the
offsets in $R_W$ and role 0 for the remaining splits. The client
constructs the optional offset once from the public count pair and
$W$. It scans the reply lists as before, changing inclusion only for
that offset and its complement within $W$. Either reply is
available for the one split whose ownership can change. Each point
of the mixed difference of $f_{\rm hi}$ occurs once, so its XOR gives
the corrected high coefficient by the antichain argument. The
additional contribution from the role-1 replies is
\[
 \sum_{K\in R_W}\ell(r+1_W+1_K)
   =|R_W|\ell(r+1_W)+\sum_{j\in F}a_j(v_W)_j
   =\sum_{j\in F}a_j(v_W)_j
\]
in $\mathbb F_2$. This cancels the correction at every mask. For a
low target, both replies include the value at $r$ and at $r+1_{\{j\}}$
for every $j\in F$. Pairwise XOR across the replies gives $\ell(r)$
and $\ell(r+1_{\{j\}})$. Their XOR yields $a_j$ for a singleton
target, or the client computes $c=\ell(r)+\sum_{j\in F}r_ja_j$
for the constant target.

**Degree-band reconstruction.** Fix a target support $W$ of size
$d$, with $\ell\le d\le D$. Put $k=D-d$ and let $O=[m]\setminus W$.
For an outside-coordinate input $y\in\mathbb F_2^O$, let $g_W(y)$ be
the XOR of $f$ over all assignments to the coordinates in $W$ with outside
coordinates fixed to $y$. By the monomial cancellation argument above,
\[
 g_W(y)=\sum_{S\supseteq W} c_S\prod_{j\in S\setminus W}y_j ,
\]
where $c_S$ is the original coefficient on $S$, including zero for
an unassigned label. Thus $g_W$ has degree at most $k$ and $g_W(0)=c_W$.

Let $h_W(y)=g_W(r|_O+y)$, a translated polynomial of degree at most $k$.
Set $B=\operatorname{supp}(r|_O)$. For each $I\subseteq B$ of size
at most $k$, the coefficient of $h_W$ on $I$ is
$\bigoplus_{U\subseteq I} h_W(1_U)$. Indeed each monomial on a proper
subset of $I$ occurs an even number of times in this XOR. Evaluating
$h_W(1_B)=g_W(0)$ and grouping these coefficients by $U$ gives
\[
 g_W(0)=\bigoplus_{\substack{U\subseteq O\\|U|\le k}}
             \lambda(U) h_W(1_U),\qquad
 \lambda(U)=
 \begin{cases}
 \displaystyle\sum_{j=0}^{k-|U|}\binom{|B|-|U|}{j}\pmod 2
     & U\subseteq B,\\
 0   & U\nsubseteq B.
 \end{cases}
\]
A binomial coefficient with lower index beyond its row is zero.

The value $h_W(1_U)$ is the XOR of $f(r+1_{U\cup J})$ over $J\subseteq W$.
Assign a split to role 0 if $|J|\le\lfloor(d-1)/2\rfloor$, and to role 1
otherwise, using $U\cup(W\setminus J)$ as the role-1 offset under
query $r+1_W$. The role-1 inside weight is then at most $\lfloor d/2\rfloor$.
The required radii are at most $D-d+\lfloor(d-1)/2\rfloor$ and
$D-d+\lfloor d/2\rfloor$, respectively. Both expressions are
nonincreasing in $d$, so the fixed radii of the mode suffice.
The client can scan the replies once, using each offset's
intersection with $O$ and $W$ to determine $U$, the ownership test,
and the weight $\lambda(U)$. Thus the reconstructed XOR is $c_W$
for each database and each mask.

The profile cost is the exact worst-case probe count for a band,
including each part of a combined plan. To see this, fix any local
target of degree $d$. Choose a mask with ones everywhere outside
$W$ and $\lfloor d/2\rfloor$ ones in $W$. Both query centers have
weight at least $m-\lceil d/2\rceil$. For a shift of weight at most
$R_1=D-\lceil\ell/2\rceil$, the shifted position has weight at least
$m-\lceil d/2\rceil-R_1\ge\ell$, because
$D+\lceil d/2\rceil+\lfloor\ell/2\rfloor\le2D\le m$.
Thus every reply position requires a read in this branch. Masks in
different parts can realize their worst case simultaneously. All
non-band profiles always read their indicated number of bits.

**Fourier-prefix reconstruction.** This uses the two-phase cone
cancellation of Henzinger and Ragavan, with a fixed-field
coefficient lift and a cone restricted to the difference set of
the labels. [Henzinger and Ragavan, Section 6](https://arxiv.org/abs/2611.11859). Let $\pi(x)=|x|\bmod 2$ as an integer and define over
the rationals
\[
 H_D(x)=4^k\prod_{j=1}^{k}\left(1-\frac{|x|+\pi(x)}{4j}\right)
       =4^k(-1)^k\binom{(|x|+\pi(x))/4-1}{k}.
\]
An empty product equals one. These values are integers. If
$|x|+\pi(x)=4v$, the displayed binomial has integer first
argument, including $-1$ for $v=0$. If $|x|+\pi(x)=4v+2$, use
$(1+z)^{v-1/2}=(1+z)^v(1+z)^{-1/2}$ and
$[z^j](1+z)^{-1/2}=(-1)^j\binom{2j}{j}/4^j$ to obtain
\[
 H_D(x)=\sum_{e=0}^{\min(k,v)}
        (-1)^e4^e\binom ve\binom{2(k-e)}{k-e}.
\]
The first identity follows by multiplying the factors and the
last by the binomial series. Thus reduce $H_D(x)$ in $\mathbb F_3$,
without dividing by any of the original $j$ in that field.

The quadratic cone $\mathcal Q(x)=0$ consists of weights $0$ or $3$
modulo four, since $\mathcal Q(x)=|x|(|x|+1)/2\bmod2$. In that cone any
nonzero difference of two labels has positive $|x|+\pi(x)$
divisible by four and at most $2D$. Indeed $|x|\le2D$ and an
odd weight is at most $2D-1$. Such a difference is a root of
$H_D$. Also $H_D(0)=4^k\equiv1\bmod3$.
This only uses the differences of actual labels and permits
the polynomial order $k=\lfloor D/2\rfloor$.

The ordinary Walsh coefficients
$\widehat H_D(u)=2^{-m}\sum_x H_D(x)(-1)^{u\cdot x}$
are supported on $\mathcal V$. Over the rationals use
\[
 |x|+\pi(x)=\tfrac12\left(m+1-\sum_j(-1)^{x_j}-(-1)^{\sum_j x_j}\right).
\]
The expression for $H_D$ has degree at most $k$ in the $m+1$
sign variables. Reduce powers of each sign modulo two.
A monomial that omits the final parity sign gives a character
of weight at most $k$. One that includes it gives a complement
of weight at most $k-1$. This proves the support over the
rationals. All Walsh coefficients are dyadic rationals by
integrality of $H_D$, so reduction modulo three preserves
the vanishing coefficients. The coefficient on a character
of weight $k$ is $2^{-k}$ over the rationals. For $k=0$ this
is the constant polynomial. For $k>0$, the term with $k$
distinct coordinate signs can only come from taking one
linear coordinate sign in each factor of
$\prod_{j=1}^k(4j-|x|-\pi(x))/k!$. There are $k!$ orders,
each contributing $2^{-k}/k!$, and products using the parity
sign give character weights at least $m-k+1>k$. Thus the
weight-$k$ shell always survives modulo three. In particular
\[
 4\binom mk\le4|\mathcal V_*|\le
 4\left(\sum_{j=0}^k\binom mj+\sum_{j=0}^{k-1}\binom mj\right).
\]
Walsh inversion over $\mathbb F_3$ holds since $2^m$ is a unit,
and terms outside $\mathcal V_*$ have coefficient zero.

The client outputs the following field element as a bit:
\[
 \frac{(-1)^{r\cdot w}}2
 \sum_{u\in\mathcal V_*}\widehat H_D(u)(-1)^{u\cdot w}
       \left(A_0(u)+(-1)^{\mathcal Q(w)}A_1(u)\right).
\]
Expanding the replies and using Walsh inversion, the term for
label $x$ is $D_x$ times
\[
 (-1)^{r\cdot(x+w)}H_D(x+w)
 \frac{1+(-1)^{\mathcal Q(x)+\mathcal Q(w)+B(w,x)}}2 .
\]
The bracket is zero off the cone at $x+w$, and in the cone
$H_D(x+w)$ vanishes for distinct labels. For $x=w$ the factor
is one. This proves perfect correctness for every mask.

## 4. Perfect complete one-server view privacy

Fix the database. The setup and plan depend only on that database
and the public size, with the plan depending on the public size alone.
In a table part, the first query is uniform and the second is a
translate of a uniform vector, with zero translation for affine
low targets and translation $b(w)$ for Fourier prefixes.
Each query marginal is uniform for every local target. A singleton query is always empty. The part masks are
independent, so the joint query law is the same product law for
every global target, including the queries to dummy parts. Each
server's setup state is fixed and all subsequent
computation, addresses, retrieved values, and its reply are
deterministic functions of its own query and state. Consequently the
distribution of its complete view is exactly independent of the target.
This uses no client hint, computational assumption or online server
communication, and applies to a single request or fresh independent
masks across requests.

## 5. Probe estimates and exact exponent

Unless otherwise marked, logarithms are base two. For $n\le 2^{16}$,
an ordinary one-part plan fits. Let $m_0$ be the least dimension with
middle binomial coefficient at least $n$. The middle coefficient is
at least $2^m/(m+1)$ in dimension $m$. Hence $m_0\le2b+2$, since
$2^{2b+2}/(2b+3)\ge2^b$. By minimality,
$2^{m_0}<2nm_0\le8nb^2$. Also $2nm_0\le68n<1024n$ for $b\le16$.
So this dimension meets both caps used at small sizes. For
$n>2^{16}$ a one-part band always fits at $m=\lfloor\log_2(6n)\rfloor$.
The band from degree one through $\lfloor m/2\rfloor$ has capacity
at least $2^{m-1}-1\ge n$, since $2^m\ge3n$. Its compact length is
at most $2^m\le6n$. This proves feasibility for all sizes.

At $n=1050$ one feasible plan combines the size-1049 affine
staircase below with a singleton. The summed capacity is 1050,
the table length per server is $2^{19}+1\le8\cdot1050\cdot11^2$,
and the total probe count is 71. The same staircase can be used
as one part at size 1049 and need not be changed when the extra
position is added.

An affine staircase witness at $n=1049$ uses $m=19$, $a=6$,
$a'=13$ and $(p,p',q,q')=(2,0,0,1)$. Each list has 35 offsets,
including all 19 singletons and the empty set. Use the types
$(4,0),(3,1),(1,2),(0,3)$ for the high labels. The first type has
ambiguous splits of counts $(2,0)$; the other three have,
respectively, 8, 4 and 4 mandatory role-1 offsets. All four types
pass the parity test. Their capacities sum to
$15+260+468+286=1029$. Together with the 20 affine coefficients this
gives 1049 positions with 70 reads and with $2^{19}\le8nb^2$.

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

A staircase witness at $n=1024$ uses $m=19$, $a=6$, $a'=13$,
and $(p,p',q,q')=(2,0,0,1)$. Each reply has the empty offset,
the six singletons and fifteen pairs from the first group, and the
thirteen singletons from the second group, for 35 reads in each role.
The eligibility bounds $H_0,H_1,H_2,H_3$ are $5,3,1,0$ respectively.
The incomparable label types $(4,0),(3,1),(1,2),(0,3)$ have
capacities $15,260,468,286$, totaling 1029. Thus this mode fits
the 1024 labels and costs 70 probes. Its $2^{19}$ table bits fit
$M=819200$.

A short-antichain witness at $n=4437$ uses $m=22$, $a=3$, and
$a'=19$. The types $(0,4),(1,2),(2,1)$ have capacities
$3876,513,57$, totaling $4446$. Its $2^{22}=4194304$ table bits
fit $M=1024\cdot4437=4543488$. The left cover may take
$(0,0),(0,1),(0,2),(1,0)$ and the right cover
$(0,0),(0,1),(1,0)$. For a label of type $(0,4)$ this covers any
split by taking second coordinate at most two on the left or
at most one on the right. For a label of type $(1,2)$ the side
with first coordinate zero can cover second coordinate up to
two on the left or one on the right. In the only remaining split
with first coordinate zero and second coordinate two on the right,
the left offset is $(1,0)$ and is covered. For a label of type
$(2,1)$, if the first-coordinate split is $0+2$ or $2+0$, the
side with zero first coordinate covers its share. If the split
is $1+1$, exactly one side has second coordinate zero, and that
side covers the split. Hence the total weight is
$(1+19+171+3)+(1+19+3)=217$ or less under the minimum cut.

For an asymptotic band witness, take constants $a=7/20$ and $z=17/25$.
In any sufficiently large dimension $m$, set
\[
 D=\lfloor m/2-a\sqrt m\rfloor,\qquad
 \ell=\lceil m/2-z\sqrt m\rceil .
\]
By Stirling's formula, for an integer $j=m/2-t\sqrt m$ with $t$ in
a fixed bounded interval,
\[
  2^{-m}\binom mj=\sqrt{\frac{2}{\pi m}}\exp(-2t^2)(1+o(1)),
\]
uniformly in $t$. Indeed the factorial prefactor is
$\sqrt{2/(\pi m)}(1+o(1))$ since $j/m=1/2+O(m^{-1/2})$.
Expanding the natural-log entropy at $1/2$ gives the factor
$\exp(-2t^2+o(1))$ uniformly. The points $t$ are spaced
$1/\sqrt m$ apart, so the fraction of subsets in the witness band
converges to $\sqrt{2/\pi}\int_a^z\exp(-2t^2)\,dt$.

This limit exceeds $p=387/2500$. To certify the comparison, use
$\sqrt{2/\pi}>797/1000$ (from $\pi<22/7$) and the lower Taylor sum
$\sum_{j=0}^5(-2t^2)^j/j!$ on $[a,z]$, where $2t^2<1$.
The integrated lower bound is positive and equals
\[
 \frac{797}{1000}\sum_{j=0}^5
 \frac{(-2)^j(z^{2j+1}-a^{2j+1})}{j!(2j+1)}
 =\frac{13548879950219207196363409}{87500000000000000000000000}
 >p.
\]
By symmetry of the binomial distribution and the same uniform
estimate on $[0,z]$, the witness's compact fraction tends to
$1/2+\sqrt{2/\pi}\int_0^z e^{-2t^2}\,dt$. The even Taylor sum
through power four of $-2t^2$ bounds the exponential above.
Using $\sqrt{2/\pi}<4/5$ (from $\pi>25/8$) gives
\[
 \frac12+\frac45\sum_{j=0}^4
 \frac{(-2)^j z^{2j+1}}{j!(2j+1)}
   =\frac{6592811560168289}{7209777832031250}<\eta.
\]
Thus each witness band is eligible in its dimension for large $m$.
Its larger radius is
\[
 R_1=D-\lceil \ell/2\rceil\le m/4-(a-z/2)\sqrt m
      = m/4-\sqrt m/100.
\]
Write $h=H_2(1/4)=\log_2(4/3^{3/4})$, where $H_2$ is binary
entropy. The weighted binomial theorem bounds a role's reply by
\[
 \sum_{i=0}^{R_1}\binom mi
 \le3^{R_1}\sum_{i=0}^m\binom mi3^{-i}
 \le2^{hm}3^{-\sqrt m/100}.
\]
The cheapest eligible band in each selected dimension costs at
most twice this amount. In the rounded plan all table dimensions
are $\log_2 n+O(1)$ and there are at most seven tables. Consequently
$T=O(n^h3^{-\sqrt{\log_2 n}/100})$ for the selected protocol.

Here is an exact rational bracket for $h$, with
$\alpha=7520430552529828574906441356056916836440843379523818538573180567/9269854968101831272075969142328821118659846194446517878133936074$ as the upper endpoint and
$\beta=1732954550647750691589280225478373296280928559527671844820147132/2136079475584388374837405183669259626032564806512169789943947407$ as the lower endpoint.
For $z=2,3$, put
\[
 I_z(j)=\left\lfloor\frac{2\cdot10^{140}}{(2j+1)z^{2j+1}}\right\rfloor.
\]
The integrated geometric series gives
$\ln((z+1)/(z-1))=2\sum_{j\ge0}1/((2j+1)z^{2j+1})$.
After the first 280 terms the remaining tail, scaled by $10^{140}$,
is less than one for both $z$ values. Indeed for $z=2$ it is
bounded above by $2\cdot10^{140}/(561\cdot2^{561}(1-1/4))<1$,
and the $z=3$ tail is smaller. Each scaled floor error is less
than one. Denote the two column sums below by $L_2,L_3$,
respectively, and put $U_2=L_2+281$, $U_3=L_3+281$.

| Range of $j$ | $\sum I_3(j)$ | $\sum I_2(j)$ |
|---|---:|---:|
| 0–39 | 69314718055994530941723212145817656807543767846626678032803001491618851780703002138218491963068984681939014024143122341373546635994620239959 | 109861228866810969139524522341407327815458369602607395394123655648197236673220407017464658321811199268870320667550485084352531927218564469540 |
| 40–79 | 6245589398847379264999457720510416266448132643531319200899398807787471998881285843446865245880950257 | 1350845242649290686179666985430165206134118045579003470545244250525204076873369168357303851972610359752184385499018 |
| 80–119 | 21289724309417371984673453346605915064849880230424943615605597 | 564349180571581434147069324744951451817504665506250272161916386905762313189172155868872242 |
| 120–159 | 96271328097391696259815 | 312274173200849129692426292222928116553571108238873065880635265436 |
| 160–199 | 0 | 194062423848800972646721717952979709984086 |
| 200–239 | 0 | 128552173887891672 |
| 240–279 | 0 | 0 |

Thus $L_2<10^{140}\ln2<U_2$ and $L_3<10^{140}\ln3<U_3$.
Write $\alpha=p/q$ and $\beta=r/s$ in reduced terms as displayed.
The integer cross products are
\[
 3L_3q-4(2q-p)U_2=\mathtt{66652945557732591193296632683260624383441698621755189642371459190943126746152}>0,
\]
\[
 4(2s-r)L_2-3U_3s=\mathtt{14550700485806245992769045252605918402591503779783221185316331418877447584409}>0.
\]
The first proves $2-(3/4)\log_2 3<\alpha$ and the second proves
$\beta<2-(3/4)\log_2 3$. Also $ps-rq=1$ and $q+s>10^{64}-1$.
If $u/v$ in reduced terms lies strictly between $\beta$ and
$\alpha$, then $us-rv\ge1$ and $pv-uq\ge1$. Multiplying by $q$
and $s$ respectively and adding gives $v\ge q+s$, so no permitted
64-digit denominator represents a rational strictly between them.
In particular $\alpha$ is the smallest rational above $h$ with
a permitted denominator. Its numerator also has at most 64 digits.
The proof of the growth bound only needs the upper comparison.

The planner uses only integers. The auxiliary witness for the
asymptotic estimate is among its candidates. Since
$\sqrt{\log n}/\log\log n\to\infty$, the probe estimate gives
$T=O(n^\alpha(\log n)^{-J})$ for every fixed $J>0$. We declare $J=512$.
The exact worst-case communication is $T+2\sum_j m_j$, with $m_j=0$ for a
singleton, and the dimension sum is $O((\log n)^2)$ since the grid uses
at most one part per dimension. Communication has the same upper envelope.

## 6. Uniform bit-operation accounting and joint bounds

Use a uniform bit-addressed RAM. Addresses are explicit binary
integers, single Boolean operations cost one, and operations on longer
integers are charged to their bit algorithms. All table initialization,
metadata and addressing are included, as is scratch work.

**Plan and labels.** Compute the binomial rows up to $1+\lfloor\log_2 M\rfloor$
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
ordinary and weighted mode search takes $O((\log n)^{17})$ bit operations, including
network construction and binomial products. There are $O((\log n)^6)$
staircase candidates, and each eligibility and antichain computation
uses $O((\log n)^4)$ pair checks and arithmetic operations. Even storing
and copying full maximizing chains for tie comparisons per operation
costs at most $O((\log n)^2)$ bit operations, so the staircase search
fits the same bound as the preceding searches. A short-antichain
candidate fixes at most five increasing first and decreasing second
counts, so there are $O((\log n)^{12})$ such candidates, counting
dimensions and group splits. For each candidate there are
$O((\log n)^2)$ vertices and arcs: each of the at most five label types
has at most $(a+1)(a'+1)$ ordered splits. The same
$O(VE^2)$ algorithm with explicit bit costs gives at most
$O((\log n)^8)$ bit operations per network, including its construction.
Affine staircase eligibility and relative correction vectors use
$O((\log n)^4)$ pair checks over all types for each shape, with at
most $O((\log n)^2)$ bit work per check including binomial products.
The filtered dynamic program uses the same bound as the unfiltered
one. The $O((\log n)^3)$ band and $O((\log n)^2)$ Fourier-prefix profiles
use capacity and cost sums from the same binomial rows. The
coefficient calculation below uses at most $O((\log n)^5)$
bit work per Fourier prefix, so computing all profiles still takes
$O((\log n)^{20})$ bit operations.
There are $O((\log n)^{12})$ profiles and $O((\log n)^2)$ length
groups, since the compact lengths are specified by $(m,\ell)$. Comparison sorting and scanning suffix minima use
$O((\log n)^{12}\log\log n)$ record operations. The one-part test and
the pair search together use $O((\log n)^{14}\log\log n)$ such
operations including the binary searches. With $O((\log n)^2)$ bit
work per operation for capacities, lengths, costs, profile identifiers
and explicit addresses, the $O((\log n)^{20})$ overall bound still
holds. The rounded plan can find its best band profiles by one pass
over the band records. In the grid, $N_g,M_g=O(b^2)$, there are
$O(b^4)$ states per layer and at most $O(b^2)$ profile choices per
dimension. Full path records of $O(b^2)$ bits can be copied and
compared in $O(b^2)$ bit operations, including explicit addresses.
The $O(b)$ layers thus take at most $O(b^9)$ bit operations in all.
Store only the profile data, suffix indices and grid records until
the winners are known, then recompute their detailed covers and labels.

For degree-band and Fourier-prefix labels, subtract whole
degree-block counts to find the degree of the requested rank.
For ordinary, band, and Fourier-prefix labels, use the binomial
counts to unrank a combination
without scanning preceding labels. For grouped labels, subtract entire
type-block sizes using the product of the two binomial counts, divide
the remaining zero-based rank by the size of the second group
combination family, and unrank the two resulting ranks. There are
$O((\log n)^2)$ types in a mode. Ordinary integer division and binary
counters imply a finite fixed polynomial in $\log n$ cost for
unranking, bounded by $O((\log n)^{17})$. For setup, iterate labels
in order, maintaining the type and one lexicographic combination per
group. Each emitted label costs $O((\log n)^2)$ bit operations including
support and address generation, in addition to a single polylogarithmic
cost for starting and switching type blocks.

**Setup.** For each non-singleton Boolean-polynomial part,
initially every cell of an
array of $2^m$ bits is zero. Write
the database coefficients at their selected supports. In pass $j$ of
the transform, for each subset $X$ containing $j$ XOR the bit stored at
$X\setminus\{j\}$ into the bit at $X$. After the first $j$ passes the value
at $X$ is the sum of the initial values at subsets obtainable by deleting
only coordinates among the first $j$. The induction follows because the
donor lacks the current coordinate and stays unchanged during the pass.
This yields $\sum_{Y\subseteq X} c_Y=f(1_X)$ after all passes. For
non-band modes copy the table to the other server. In an affine
staircase first apply the
high-coefficient corrections while writing the coefficient array.
Precompute the relative correction vectors once, then scan each
high label and use its relative entries and the low coefficients
in $O(m\log n)$ bit operations per label, charging for explicit addresses.
After copying the transformed table, XOR $\ell(1_X)$ into each cell
of the second copy, also within $O(m\log n)$ bit operations per cell.
In a band run the transform in a full temporary array and copy
only its compact entries in the designated order. Iterate these
subsets with combination iterators and read each value by its
temporary binary address. Discard the coefficient input and all
database-dependent scratch. The $m$ passes over $2^m$ entries take
$O(2^m m\log n)$ bit operations with $O(\log n)$ explicit bit operations
per visited address. The copy costs at most $O(2^m(\log n)^2)$,
including address generation. Every part has $m=O(\log n)$.
For Fourier prefixes, initialize two arrays of $2^m$ field values
with the unsigned and $(-1)^{\mathcal Q(x)}$-signed data. Apply a Walsh
butterfly $(a,b)\mapsto(a+b,a-b)$ over $\mathbb F_3$ for each
coordinate. This yields the stated tables by induction on the
transformed coordinates. Field entries have constant bit size,
and address calculation costs $O(\log n)$ per butterfly. Labels
and phase initialization cost at most $O(2^m(\log n)^2)$. Thus
Fourier preprocessing per part is within the same bound. Across
all parts the full temporary lengths are $O(M)$, since compact
binary tables keep at least half their full lengths and the
Fourier tables have full length. Singleton setup costs $O(\log n)$ including addressing. Total setup
work is $O((\log n)^{20}+n(\log n)^2+M(\log n)^2)=O(n(\log n)^2)$.
If $B$ is the sum of table lengths, per-server persistent length is
$B+O(\log n)=O(n)$ including the public size. The
aggregate persistent length is $2B+O(\log n)$ bits. The plan can be
recomputed each query, so no table of offset types or networks is
presumed free.

**Online work.** The public plan, unranking and random bit generation
take $O((\log n)^{20})$ bit operations per actor. For each designated
type, emit its offsets by lexicographic combination iterators in its
coordinate groups, traversing only chosen types and their actual
offsets. Empty or unused types cost at most a polynomial in $\log n$.
Each offset, address and output bit takes $O((\log n)^2)$ bit operations
at the server. For a band, test the shifted weight first. For a
stored position, add the counts of earlier weights and its
lexicographic combination rank to the table's base address.
That rank is obtained by scanning the coordinate choices and
adding the binomial counts for skipped choices. There are
$O(m)$ such additions on $O(\log n)$-bit integers. Each client inclusion test, complementary-type lookup, optional ownership change
and XOR takes at most $O((\log n)^2)$ bit operations as well. Using a
conservative bound, the sum of server work and separately the
client work are each $O((\log n)^{20}+T(\log n)^4)$, including
input and output buffering and scratch addressing. The memory for
buffers and public calculations is transient, at most $O(T)$ plus
a fixed polynomial in $\log n$, and is discarded. In an affine staircase the low-target client can locate each common
offset by scanning both replies once, then compute the affine
coefficients with polylogarithmic scratch and extra work. For a band,
the client uses a table of Pascal row-prefix parities for the
$\lambda(U)$ weights, computed in public scratch space. An offset's
intersection, weight and ownership tests use $O((\log n)^2)$ bit
operations with explicit addressing, within the same scan bound.
For each Fourier profile, compute the residue of each $H_D$
weight by the integrality formulas above and Pascal rows. For a
frequency of weight $j$ use the public coefficient
\[
 2^{-m}\sum_{w=0}^m H_D(w)
       \sum_{e=0}^j(-1)^e\binom je\binom{m-j}{w-e}\pmod3 ,
\]
where $H_D(w)$ is the common value at weight $w$ and out-of-range
binomial counts are zero. The inner sum groups vectors by
intersection with the frequency support. Compute this table for
$j=0,\ldots,m$ using at most $O(m^3)$ modular additions and
multiplications, with at most $O((\log n)^2)$ bit work per
operation including index arithmetic and addresses. This is
within the public planning bound even across all profiles.
The resulting nonzero weights determine the exact profile cost
and the reply list, with the same coefficients used by the client.
The query shift can be computed directly from the quadratic polar
form in $O((\log n)^2)$ bit operations. Iterating the two offset
groups, reading the packed field entries, computing parities
and accumulating the weighted sum use at most $O((\log n)^4)$
bit work per offset. Thus the same online bounds apply.
Each bound holds on every random branch. Program arithmetic and table addressing
depend only on public dimensions, the actor's query and its transient
state.

The six full worst-case upper envelopes for this one protocol are:

| Resource | Envelope | Growth index |
|---|---:|---:|
| $T$ total data-memory bit probes | $n^\alpha(\log_2 n)^{-512}$ | $\alpha$ |
| $S$ maximum persistent bits on a server | $n$ | $1$ |
| $C$ total message bits | $n^\alpha(\log_2 n)^{-512}$ | $\alpha$ |
| $P$ total preprocessing bit operations | $n(\log_2 n)^2$ | $1$ |
| $U$ total server online bit operations | $n^\alpha(\log_2 n)^{-508}$ | $\alpha$ |
| $L$ client bit operations | $n^\alpha(\log_2 n)^{-508}$ | $\alpha$ |

The fixed polynomial in $\log n$ is absorbed because $\alpha>0$.
Since $\alpha<9/10$, the bounds are jointly within the budgets.
The exact growth index of $n^\alpha(\log_2 n)^j$ is $\alpha$ by the
logarithmic limsup, as $\log_2\log_2 n/\log_2 n\to0$. Claim 0 supplies
the scored probe index. No constant-probe milestone is claimed.

## 7. Sharp probe scale at the cap

Let $h=H_2(1/4)$, $g=\log_2 3$ and $L=\log_2 n$. Let $c_F$ be
the positive real number determined by $Q(2c_F)=2/3$, with
$Q$ the normal distribution function at twice its argument as
defined in Section 8. Its existence and uniqueness follow from
strict increase of $Q$ from $1/2$ at zero to $1$ in the limit.
The selected planner satisfies
\[
 \log_2 T(n)=hL-gc_F\sqrt L-\tfrac12\log_2 L+O(1).
\]
Sharpness here concerns the listed profiles and their reply rules,
with at most two parts or distinct table dimensions, under the
shared cap $6n$.

Write $J_m\sim\operatorname{Bin}(m,1/2)$. The [Berry–Esseen
theorem](https://doi.org/10.1090/S0002-9947-1941-0003498-3) applied to
$m$ independent symmetric signs bounds the uniform distribution
function error of $(m/2-J_m)/\sqrt m$ against $Q$ by $O(m^{-1/2})$.
The signs have unit variance and finite absolute third moment,
and the scaling by $1/2$ matches the variance of $Q$.
Threshold rounding changes normal probabilities by at most
$O(m^{-1/2})$ because $Q'$ is bounded. Consequently for a Fourier
prefix with $D=m/2-a\sqrt m$,
\[
 K/2^m=1-Q(a)+O(m^{-1/2}),\qquad G=2\cdot 2^m .
\]
If $k\le m/4-c\sqrt m$, then $a\ge2c-O(m^{-1/2})$, so
\[
 K/G\le F_c^{\rm F}+O(m^{-1/2}),\qquad
 F_c^{\rm F}=\tfrac12(1-Q(2c)).
\]
All errors are uniform in the band or prefix endpoints.

For a compact band write $D=m/2-a\sqrt m$ and
$\ell=m/2-z\sqrt m$. The same uniform estimate gives
$K/2^m=Q(z)-Q(a)+O(m^{-1/2})$ and $G/2^m=Q(z)+O(m^{-1/2})$.
By $G/2^m\ge1/2$ their ratio is
$1-Q(a)/Q(z)+O(m^{-1/2})$. If $R_1\le m/4-c\sqrt m$, the rounding
in $R_1=D-\lceil\ell/2\rceil$ gives $a-z/2\ge c-1/(2\sqrt m)$,
and thus $K/G\le F_{c-1/(2\sqrt m)}+O(m^{-1/2})$
for $c-1/(2\sqrt m)>0$, where $F_c$ is the band function of
Section 8. The function $F_c$ is decreasing: at a larger $c$ its
admissible $a$ range is contained in the earlier one and the
expression at any common $a$ decreases. Section 9 gives
$F_{1/40}<1/6$. Since
$Q(1/20)\le 1/2+(4/5)(1/20)<2/3$ we have $c_F>1/40$.
In a sufficiently small neighborhood of $c_F$,
both the Fourier and band capacity ratios for the stated
radii are at most $F_c^{\rm F}+O(m^{-1/2})$. Indeed
$F_{c-1/(2\sqrt m)}\le F_{1/40}<F_c^{\rm F}$ there for large $m$
by continuity of $F_c^{\rm F}$ and its value $1/6$ at $c_F$.
Its derivative is $-Q'(2c)$, so there are $0<\mu\le H$ with
\[
 \mu(c_2-c_1)\le F_{c_1}^{\rm F}-F_{c_2}^{\rm F}
                   \le H(c_2-c_1)
\]
for $c_1\le c_2$ in that neighborhood.

For the upper bound consider the following witness for the grid.
For dimensions $m=L+O(\log L)$ choose
\[
 D=\lfloor m/2-2c_F\sqrt m+A\rfloor .
\]
This is a legal Fourier prefix for large $n$ with any fixed
constant $A$. In view of the uniform probability estimate and
$Q'(2c_F)>0$, choose fixed $A$ sufficiently large so that
$K/2^m\ge 1/3+2/\sqrt L$ eventually in these dimensions.
Set $p_L=1/3+1/\sqrt L$ and $x=n/p_L$. Round $x$ upwards to a
multiple of $2^{\lfloor\log_2 x\rfloor-\lceil\log_2 L\rceil}$.
The resulting $Y$ satisfies $x\le Y\le(1+1/L)x$.
Use one Fourier prefix per dimension appearing in its binary
expansion. These are distinct dimensions $m=L+O(\log L)$,
there are $O(\log L)$ of them, and each is at most $L+O(1)$.
Before grid rounding the capacity exceeds $n$ by at least
$Y/\sqrt L$ and the per-server table length is
$2Y\le 2(1+1/L)n/p_L$, below $6n$ by $\Omega(n/\sqrt L)$.
The losses from rounding capacities down and lengths up are
each at most $O(u_g\log L)=O(n\log L/L^2)$ in unrounded units.
Thus the witness is admitted by the integer grid.

The witness has $k\le m/4-c_F\sqrt m+A/2$. Stirling's formula
and the entropy derivative at $1/4$ give
\[
 \binom{m}{\lfloor m/4-c_F\sqrt m+A/2\rfloor}
    = O(2^{hm-gc_F\sqrt m}/\sqrt m).
\]
Preceding binomial terms decrease geometrically with a ratio
bounded above by a constant less than one, since the top index
is $m/4+O(\sqrt m)$. The exact Fourier cost is therefore of
the same order from above. The square roots differ from
$\sqrt L$ by $O(\log L/\sqrt L)$, and the geometric sum of
$2^{hm}$ over distinct dimensions bounded by $L+O(1)$ is
$O(n^h)$. Thus the grid and the selected layout meet the upper
probe bound.

For the lower bound call a dimension small if $m<L-2\log_2 L$.
Across a layout each dimension occurs at most twice, so the sum
of full lengths in these dimensions is $O(n/L^2)$ by a geometric
series. A singleton adds at most two labels. All other dimensions
have $L-2\log_2 L\le m\le L+\log_2 12$. Each of the first five modes
has an antichain of high labels plus at most $m+1$ affine labels.
The antichain capacity is at most $\binom m{\lfloor m/2\rfloor}$,
since a uniform random maximal chain meets at most one member and
meets each fixed $W$ with probability $1/\binom m{|W|}$.
Stirling's estimate bounds this by $O(2^m/\sqrt m)$.
Since the sum of non-small full lengths is $O(n)$, the total
capacity outside the band and Fourier modes is $O(n/\sqrt L)$.

Suppose for some fixed $E>0$ the total worst-case probes are at
most $2^{hL-gc_F\sqrt L-E}/\sqrt L$. In any non-small band or Fourier prefix,
the binomial coefficient at its radius lower bounds this total.
Use $R=R_1$ for a band and $R=k$ for a Fourier prefix.
To bound its radius, put
\[
 r_m=\left\lfloor m/4-c_F\sqrt m+(h/g)(L-m)-E/g+A_0\right\rfloor .
\]
For each fixed $E$ and all sufficiently large $L$,
$|r_m-m/4|\le(c_F+1)\sqrt m$. Stirling and Taylor expansion
uniformly on that interval give
\[
 \log_2\binom m{r_m}
 \ge hm+g(r_m-m/4)-\tfrac12\log_2 m-O(1).
\]
The constant here is independent of $E$. Also $\sqrt m=\sqrt L+o(1)$
and $\log_2 m=\log_2 L+o(1)$ uniformly. Choose fixed $A_0$
large enough that the right hand side exceeds the assumed
logarithmic probe bound. Then $R<r_m$ for every such part.
With
$\delta_m=((E-h(L-m))/g-A_0)/\sqrt m$ we have
$R\le m/4-(c_F+\delta_m)\sqrt m$, so the ratio estimates and
the two-sided slopes of $F_c^{\rm F}$ above yield
\[
 K/G\le 1/6-\frac{\mu E}{g\sqrt m}
       + O\big((1+(L-m)_+)/\sqrt m\big),
\]
with constants independent of $E$. Indeed $\delta_m=o(1)$ for fixed
$E$, and the shift $E/(g\sqrt m)$ decreases $F_c^{\rm F}$ by at least
$\mu E/(g\sqrt m)$ while the remaining shift can increase it by
at most $H(A_0+(h/g)(L-m)_+)/\sqrt m$.

Let $W$ be the sum of these band and Fourier-prefix lengths. The discarded capacities
above give $W\ge n-O(n/\sqrt L)$ because $K\le G$.
The weighted error is at most $O(n/\sqrt L)$, since
$G\le2\cdot2^m$ and $\sum_m 2^m(1+(L-m)_+)=O(n)$ over the allowed
dimensions with multiplicity at most two. Summing over these parts and
adding the discarded capacities now gives
\[
 n\le W/6-\frac{\mu En}{2g\sqrt L}+O(n/\sqrt L).
\]
Here $W\le6n$ and $\sum G/\sqrt m\ge n/(2\sqrt L)$ for large $L$.
A sufficiently large fixed $E$ contradicts the inequality.
This proves the claimed logarithmic lower bound.

## 8. Storage constant and the reply-ball saving

For compact degree bands with fixed full reply offset lists, fix a
constant $c>0$ and define
\[
 Q(t)=\frac12+\sqrt{2/\pi}\int_0^t e^{-2v^2}\,dv,\qquad
 F_c=\max_{a\ge2c} \left(1-\frac{Q(a)}{Q(2a-2c)}\right).
\]
Among layouts with a uniformly bounded number of these profile
parts, the infimum asymptotic per-server table-length ratio for
$T=O(n^h3^{-c\sqrt{\log_2 n}})$ is $1/F_c$. The first five table
families and the singleton can participate in the layouts. This
comparison uses the stated encodings and exact worst-case probes
of their reply rules.

For the upper direction take any $C>1/F_c$. By continuity choose
rational $a,z,p,\eta$ with $z>a$, $a-z/2>c$,
$p<Q(z)-Q(a)$, $\eta>Q(z)$ and $\eta/p<C$. One can choose
these by slightly shortening a sufficiently good interval
$[a,2a-2c]$ and then choosing $p,\eta$ near the indicated masses.
Choose a fixed integer $J\ge1$ with $\eta(1+2^{-J})/p<C$.
As in Section 1, round $x=n/p$ upwards to a multiple of
$2^{\lfloor\log_2 x\rfloor-J}$ and use its binary expansion.
At most $J+1$ dimensions of size $\log_2 n+O(1)$ suffice.
In each one the corresponding band with endpoints $a,z$
has capacity at least $p2^m$ and compact length at most
$\eta2^m$ eventually by Section 5. Its radius meets the desired
saving, and the combined actual length is below $Cn$.
Integer profile tests and fixed rational constants suffice to
choose each band.

For the lower direction suppose a layout has at most $K$ parts,
total actual table length at most $(C+o(1))n$, and the stated
probe bound. Fix $\varepsilon>0$. Parts with table length below
$\varepsilon n$ contribute at most $2K\varepsilon n+o(n)$ labels,
since full lengths of compact tables are at most twice their
actual lengths. All other parts have $m=\log_2 n+O_\varepsilon(1)$.
Non-band capacities are $o(n)$ there by the antichain estimate in Section 7.
For the remaining bands, Section 3 shows that the worst-case cost
includes every point in the larger reply ball of each part.
It follows that $R_1\le m/4-c\sqrt m+o(\sqrt m)$. Otherwise, for
some fixed $\delta>0$, the larger ball contains the one of radius
$\lfloor m/4-(c-\delta)\sqrt m\rfloor$ along a subsequence. Its
logarithmic size is at least
$hm-(c-\delta)\log_2 3\sqrt m-O(\log m)$ by Stirling's formula,
contradicting the assumed probe bound.

Write $D=m/2-a_m\sqrt m$ and $\ell=m/2-z_m\sqrt m$.
Then $a_m-z_m/2\ge c-o(1)$. If $a_m$ tends to infinity along a
subsequence, the fraction of all subsets in the band tends to
zero by Chebyshev's inequality, and its actual length is at
least half the full length. For bounded $a_m$ the inequality
also bounds $z_m$. The uniform binomial estimates in Section 5
then give a capacity-to-actual-length ratio
$1-Q(a_m)/Q(z_m)+o(1)$. It is at most $F_c+o(1)$ because
$a_m\le z_m\le2a_m-2c+o(1)$ and $Q$ is increasing.
In both cases the bound on the ratio holds, hence it holds
along the full sequence. Summing the capacities gives
$n\le(CF_c+2K\varepsilon+o(1))n$. Taking the limit and letting
$\varepsilon$ decrease gives $C\ge1/F_c$.

## 9. Comparison to the compact grid

The band function satisfies $F_{1/40}<1/6$. To verify this
exactly, put $f=Q'/Q$. For fixed $c>0$, maximizing the expression
in $F_c$ is equivalent to maximizing $\ln(Q(2a-2c)/Q(a))$.
Its derivative in $a$ is $2f(2a-2c)-f(a)$. Since
$f'(a)/f(a)=-4a-f(a)$, the derivative of
$\ln(f(2a-2c)/f(a))$ at a critical point is $-12a+16c<0$ for
$a>2c$. Thus every critical point is a strict downward crossing.
The objective vanishes at the boundary and tends to zero at
infinity, with positive values inside, so its maximum is
attained at the unique critical point.

For $0\le t\le61/100$, define
\[
 E_j(t)=\sum_{k=0}^j\frac{(-2t^2)^k}{k!},\qquad
 I_j(t)=\sum_{k=0}^j\frac{(-2)^kt^{2k+1}}{k!(2k+1)}.
\]
Use $E_5\le e^{-2t^2}\le E_6$ and
$Q_-(t)=1/2+(797/1000)I_5(t)\le Q(t)\le
Q_+(t)=1/2+(4/5)I_6(t)$, from the same alternating Taylor
bounds as in Section 5. At $c=1/40$, the derivative sign is
the sign of $2e^{-2z^2}Q(a)-e^{-2a^2}Q(z)$ for $z=2a-1/20$.
Direct rational substitution gives
\[
\begin{aligned}
2E_5(3/5)Q_-(13/40)-E_6(13/40)Q_+(3/5)&>4/1000,\\
2E_6(61/100)Q_+(33/100)-E_5(33/100)Q_-(61/100)&<-5/1000,\\
Q_-(13/40)&>7418/10000,\\
Q_+(61/100)&<8899/10000.
\end{aligned}
\]
Hence the optimizer lies between $13/40$ and $33/100$, and
$F_{1/40}\le1-Q(13/40)/Q(61/100)<1/6$, since
$6\cdot7418>5\cdot8899$.

The planner without Fourier prefixes needs more than
$n^h3^{-\sqrt L/40}$ probes for all sufficiently large $n$.
If it met that bound on an unbounded sequence of sizes,
drop the small-dimension and antichain capacities by the
estimate in Section 7. Each remaining band has
$m=L+O(\log L)$. Stirling's estimate for its reply radius gives
$R_1\le m/4-(1/40-o(1))\sqrt m$ uniformly, since a fixed
deficit in the square-root saving would contradict the bound.
Its capacity-to-length ratio is at most $F_{1/40}+o(1)$.
For that last step, $F_c$ is continuous near $1/40$: its
expression extends continuously by zero for $a<2c$ and is
bounded above by $1-Q(a)\to0$ uniformly as $a\to\infty$.
Taking maxima on compact intervals and then using this
tail bound proves continuity. Since total length is at most
$6n$, the remaining bands and the discarded capacities
together provide at most $(6F_{1/40}+o(1))n<n$ labels, a
contradiction. The Fourier prefixes therefore strictly lower
the predecessor probes for every sufficiently large $n$ and
the planner retains all predecessor choices for each $n$.
