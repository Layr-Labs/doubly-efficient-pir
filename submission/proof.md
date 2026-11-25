# Two-server PIR with bit-plane table preprocessing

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
differences shortens the Fourier reply lists. The planner
uses explicit odd moduli and a missing-symbol encoding that
stores each ordinary input word in a word of the same bit width.
The shared cap is $6n\lceil\log_2 n\rceil^2$ table bits per
server for large $n$. Temporary bit planes evaluate the
transforms with $O(n(\log n)^3)$ total bit operations in setup.

## 1. Public plan and labels

Fix an integer $n\ge2$, let $b=\lceil\log_2 n\rceil$, and set the per-server
table cap $M=\min\{8nb^2,1024n\}$ for $n\le 2^{16}$ and
$M=6nb^2$ for $n>2^{16}$. Enumerate table dimensions $m\ge2$ with
$2^{m-1}\le M$. A profile specifies its capacity $K$, its
per-server table length, and its probe cost. For the first five
table families the length is $2^m$. For a degree band it is the
compact length defined below, at least $2^{m-1}$. For a Fourier
prefix use the record lengths defined below, at least $2^m$.
Discard each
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

**Quadratic Fourier prefixes.** In dimension $m$ choose
$1\le D\le\lfloor m/2\rfloor$ and record width $1\le t\le b$.
Choose the plus profile or, for $t\ge2$, the minus profile.
The modulus $\rho$ is $2^t+1$ for plus and $2^t-1$ for minus.
Both use the ring $R=\mathbb Z/\rho\mathbb Z$. The list of
labels is all subsets of size at most $D$, including the empty
set, ordered by size and then lexicographically. Write
$K_D=\sum_{d=0}^D\binom md$ for the label count.
For plus, each label represents $t$ database bits, the bit
capacity is $K=tK_D$, and the profile uses one logical query per
role. For minus, split the label list into consecutive groups
of $\rho$ labels, using only complete groups. Each group serves
$t(\rho-1)$ bits, and the bit capacity is
$K=t(\rho-1)\lfloor K_D/\rho\rfloor$. The first label is its
marker, and the others are data labels. The profile uses two
logical queries per role. In either profile the final occupied
record or group is padded with zeros. Discard zero capacity.

Let $k=\lfloor D/2\rfloor$. The public offset set $\mathcal V$
consists of the vectors of weight at most $k$ and the complements
of those of weight at most $k-1$. These groups are disjoint
and the second is empty for $k=0$. Keep those offsets whose
public recovery coefficient from Section 3 is nonzero in
$R$, giving $\mathcal V_*$.

For the plus profile at $t=1$ also choose a packing exponent
$0\le e\le\lfloor\log_2 m\rfloor$. In all other cases use $e=0$.
Set $B_e=2^e$ and let $d_{\rho,e}$ be the least integer
with $2^{d_{\rho,e}}\ge\rho^{B_e}$. A table contains
$2^{m-e}$ blocks, storing $B_e$ residues in $d_{\rho,e}$ bits
per block. Its exact length is $G=d_{\rho,e}2^{m-e}$.
The list $\mathcal P_e$ consists of distinct projections of
$\mathcal V_*$ onto the first $m-e$ coordinates, in
weight and lexicographic order. A weight $j$ belongs exactly
when some kept weight belongs to $[j,j+e]$.
The count uses binomial rows and the exact probe cost is
$2z d_{\rho,e}|\mathcal P_e|$, where $z=1$ for plus and $z=2$ for
minus. With $e=0$ an address is its own projection and each
residue uses $t+1$ bits for plus or $t$ bits for minus.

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
mode, and lexicographically by $(D,t,\text{profile sign},e)$ for Fourier prefixes, with plus first,
$(a,d)$ for the weighted mode,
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

For a Fourier prefix, interpret each $t$-bit word in
database order from least significant. In plus, input those
words directly at their chosen labels. In minus, split the
input words into groups of $\rho-1$, including any padding.
For each such group choose the least $v\in[0,\rho-1]$
which does not occur among its words. This exists because the
group has at most $\rho-1$ distinct words. Store $v$ as
the input at its marker label. For a word $x\in[0,\rho]$
in the group, use the residue with representative
$y=x-\mathbf 1[x>v]$ at its data label. Since $x\ne v$,
$0\le y\le\rho-1$ and $x=y+\mathbf 1[y\ge v]$.
All unused labels have zero input. Write $D_x$ for the
resulting input residue at vector label $x\in\mathbb F_2^m$.

Put
\[
 \mathcal Q(x)=\sum_{a\le b}x_ax_b\quad\text{in }\mathbb F_2,\qquad
 B(w,x)=\mathcal Q(w+x)+\mathcal Q(w)+\mathcal Q(x).
\]
$B$ is bilinear. Write $b(w)$ for its coefficient vector
in $x$, so $B(w,x)=b(w)\cdot x$. The servers store the
Walsh tables over $R$
\[
 F_j(v)=\sum_{x\in\mathbb F_2^m}
            D_x(-1)^{j\mathcal Q(x)+v\cdot x}
       \quad(j=0,1).
\]
Split a table address into high $m-e$ and trailing $e$ bits.
The $B_e$ residues at a high address are the base-$\rho$
digits of an unsigned integer, with increasing trailing
address order from least significant. It occupies exactly
$d_{\rho,e}$ bits. Block $v$ starts at bit address
$d_{\rho,e}v$ relative to its part.

For local bit index $i$, put $a=\lfloor(i-1)/t\rfloor$,
$j_0=(i-1)\bmod t$. In plus, the target logical label is at
zero-based index $a$. In minus, its marker is at index
$\rho\lfloor a/(\rho-1)\rfloor$ and its word at that index
plus $1+(a\bmod(\rho-1))$. Query those two labels in marker
then data order. For each logical label $w$, independently
draw $m$ fair bits $r$, and send $q_0=r$, $q_1=r+b(w)$.
Both logical queries to a role are segments of the one
physical message. For each logical query $q_j$, role $j$
reads and returns the block at high address
$\operatorname{hi}(q_j)+p$ for every $p\in\mathcal P_e$.
These addresses are distinct within a logical reply.
Across segments the server makes and charges the listed
reads even if an address repeats. The client unpacks each
logical reply to obtain $A_j(u)=F_j(q_j+u)$ for all
$u\in\mathcal V_*$. The high part of $u$ selects the reply
block and the trailing part of $q_j+u$ selects its digit.
The total reply is $z d_{\rho,e}|\mathcal P_e|$ bits per role.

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
cancellation of Henzinger and Ragavan, with an integer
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
last by the binomial series. Reduce these integer values in $R$.
The calculation uses no division by an original $j$ in that ring.

The quadratic cone $\mathcal Q(x)=0$ consists of weights $0$ or $3$
modulo four, since $\mathcal Q(x)=|x|(|x|+1)/2\bmod2$. In that cone any
nonzero difference of two labels has positive $|x|+\pi(x)$
divisible by four and at most $2D$. Indeed $|x|\le2D$ and an
odd weight is at most $2D-1$. Such a difference is a root of
$H_D$. Also $H_D(0)=4^k$, a unit in $R$ because $\rho$ is odd.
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
integrality of $H_D$. Every power of two is a unit in $R$, so
reduction into that ring preserves the vanishing coefficients. The coefficient on a character
of weight $k$ is $2^{-k}$ over the rationals. For $k=0$ this
is the constant polynomial. For $k>0$, the term with $k$
distinct coordinate signs can only come from taking one
linear coordinate sign in each factor of
$\prod_{j=1}^k(4j-|x|-\pi(x))/k!$. There are $k!$ orders,
each contributing $2^{-k}/k!$, and products using the parity
sign give character weights at least $m-k+1>k$. Thus the
weight-$k$ shell always survives in $R$. In particular
$|\mathcal V_*|\ge\binom mk$. Since each projected offset
has at most $B_e$ lifts and $d_{\rho,e}\ge t B_e$, total probes
are at least $2t\binom mk$. Each projection
of a low offset has weight at most $k$, and each projection
of a complemented low offset is a complement of weight at
most $k-1$. This gives the corresponding two-tail upper
bound in dimension $m-e$. Walsh inversion over $R$ holds by character orthogonality and
invertibility of $2^m$,
and terms outside $\mathcal V_*$ have coefficient zero.

The client first recovers the following ring element:
\[
 4^{-k}\frac{(-1)^{r\cdot w}}2
 \sum_{u\in\mathcal V_*}\widehat H_D(u)(-1)^{u\cdot w}
       \left(A_0(u)+(-1)^{\mathcal Q(w)}A_1(u)\right).
\]
Expanding the replies and using Walsh inversion, the term for
label $x$ is $D_x$ times
\[
 4^{-k}(-1)^{r\cdot(x+w)}H_D(x+w)
 \frac{1+(-1)^{\mathcal Q(x)+\mathcal Q(w)+B(w,x)}}2 .
\]
The bracket is zero off the cone at $x+w$, and in the cone
$H_D(x+w)$ vanishes for distinct labels. For $x=w$ the factor
is one. The result is $D_w$. In plus its least nonnegative representative
is the original word. In minus the logical replies give
the marker $v$ and residue $y$, whose least nonnegative
representatives yield the original word $y+\mathbf 1[y\ge v]$.
Take the retained bit $j_0$. This proves perfect correctness
for every mask.

## 4. Perfect complete one-server view privacy

Fix the database. The setup and plan depend only on that database
and the public size, with the plan depending on the public size alone.
For each logical query of a table part, role 0 receives a
uniform vector and role 1 receives its translate, with zero
translation for affine low targets and translation $b(w)$
for Fourier prefixes. Each marginal is uniform for every
local target. A singleton query is empty. All logical masks
are independent, including the marker and its data mask. Thus the joint query law is the same product law for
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
$T=O(n^\alpha(\log n)^{-J})$ for every fixed $J>0$. We declare $J=10000$.
The exact worst-case communication is $T+2\sum_j z_jm_j$,
where $z_j$ counts logical queries per role, $m_j=0$ for a
singleton, and all $z_j\le2$. The dimension sum is
$O((\log n)^2)$ since the grid uses at most one part per dimension. Communication has the same upper envelope.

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
one. There are $O((\log n)^3)$ band and Fourier-prefix profiles of
each kind. They use capacity and cost sums from the binomial rows.
For $e=0$, $d_{\rho,e}$ is $t+1$ or $t$ as specified above.
When $e>0$, compute the binary length from
the exact integer $3^{B_e}$ by repeated multiplication by three;
that integer has $O(m)$ bits. The modular coefficient calculation
below takes $O((\log n)^6)$ bit work per Fourier profile, and
projection takes at most $O(m^2)$ weight checks. Thus computing
all profiles still costs $O((\log n)^{20})$ bit operations.
There are $O((\log n)^{12})$ profiles and $O((\log n)^2)$ length
groups. Compact lengths use $(m,\ell)$, packed ternary lengths
use $(m,e)$ and the other Fourier lengths use $(m,t)$.
Comparison sorting and scanning suffix minima use
$O((\log n)^{12}\log\log n)$ record operations. The one-part test and
the pair search together use $O((\log n)^{14}\log\log n)$ such
operations including the binary searches. With $O((\log n)^2)$ bit
work per operation for capacities, lengths, costs, profile identifiers
and explicit addresses, the $O((\log n)^{20})$ overall bound still
holds. The rounded plan can find its best band profiles by one pass
over the band records. In the grid, $N_g=O(b^2)$ and $M_g=O(b^4)$, so there are
$O(b^6)$ states per layer and at most $O(b^2)$ profile choices per
dimension. Full path records of $O(b^2)$ bits can be copied and
compared in $O(b^2)$ bit operations, including explicit addresses.
The $O(b)$ layers thus take at most $O(b^{11})$ bit operations in all.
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

**Setup.** The temporary representation uses bit planes to
evaluate the transforms in $O(n(\log n)^3)$ bit operations.
Fix a RAM word width $\Theta(b)$ large enough for all temporary
addresses and the $O(b)$-bit numbers used below. Take $W$ to
be the greatest power of two at most $b$, and group temporary
binary array indices into aligned tiles of $W$ consecutive
indices, with zero padding if the whole array has fewer than
$W$ indices. A plane is a word whose low $W$ bits contain a
given residue bit for all the indices of a tile. A Boolean array
has one plane per tile. Use $p=\lceil\log_2\rho\rceil$ planes
per Fourier tile, storing the canonical residue. Store the
planes of one tile consecutively. Bitwise word operations,
word addressing, word moves and additions of address-size
integers cost $O(b)$ bit operations each, including all bits
moved. Use an explicit network of $\log_2 W$ stages of
two-input selectors for a variable shift within a plane,
costing $O(b\log(2b))$ bit operations. The public plane masks,
including the one-hot mask for each lane and the masks
selecting lanes having a specified zero coordinate, are
generated with polylogarithmic setup work. The layout is
temporary and used only during setup.

Initialize the Boolean coefficient arrays to zero. Write
the database coefficients at their selected supports using
the label iterator. In an affine staircase precompute the
relative correction vector of each high type. Apply it to
the low coefficients to obtain the correction added to each
high coefficient. Write only corrected high coefficients into
the transform array and retain the low coefficients in scratch
for evaluating $\ell$. Scanning a high label and applying its correction costs
$O(mb)$ with explicit addresses. For a Fourier part, use
the ordered labels to write the unsigned records and the
records signed by $(-1)^{\mathcal Q(x)}$ into two zeroed
arrays. Each written label can be scattered into the
appropriate planes using a one-hot lane mask once per
record bit. Compute the base address once per record by
schoolbook multiplication of the tile number by the plane
count in $O(b^2)$ bit operations, then advance the plane
address by an $O(b)$ addition per plane. Each indexed access
and mask operation costs $O(b)$ as well. Computing the sign by checking the label
weight also fits $O(b^2)$ per label. Zero data records may
be skipped. In minus, for each occupied group initialize a
scratch array of $\rho$ flags, mark the given words less
than $\rho$ and scan for a missing value. Mark the value
zero also if the group has padding. Store the marker and
recode the present data records. Read the real words in two
passes, first to mark the flags and then to recode after finding
the marker. Loading, flag indexing, comparison and recoding
take $O(tb)$ bit operations per real word, padding its final
partial word in registers. The scan and initialization cost
$O(\rho b)$ per occupied group, and each group contains
$\rho$ labels in the fixed array, so this work summed over
groups is $O(2^m b)$. There are at most $\lceil s/t\rceil\le s$
real words and at most that many occupied groups. The
marker is one extra written record per occupied group.
Implicit zero records remain zero after recoding because
$x=0$ gives $x-\mathbf 1[x>v]=0$ for all $v\ge0$.
Use the same label iterator through occupied groups, omitting
writes for their padded zero words. The only such trailing
padding is in the final group, so the iterator may stop at the
final real word. These steps take $O(s b^2+G b)$ per part,
plus public polylogarithmic work.

For a Boolean array, stage $j$ of the subset transform XORs
the plane bit at $X\setminus{j}$ into the one at $X$ for
each $X$ containing $j$. After the first $j$ stages the
value at $X$ is the sum of the initial values at subsets
obtainable by deleting only coordinates among the first
$j$. The donor lacks the current coordinate and stays
unchanged during the stage. This gives the desired truth
table after the final stage. For a Fourier array the
corresponding butterfly on the two entries $(a,c)$ with
coordinate zero and one computes $(a+c,a-c)$ modulo $\rho$.
The $m$ stages successively perform the one-coordinate
Walsh transform on each of the $m$ coordinates, which
gives the specified signed and unsigned Walsh tables.

For a coordinate at or above $\log_2 W$ in the binary index,
a butterfly pairs two entire tiles, with matching lanes.
A Boolean step uses an XOR of their planes. A Fourier step
uses the same ripple addition, subtraction and comparison
circuits in every lane. Evaluate each gate on one plane
word by AND, XOR, OR or NOT, masking padding where needed.
Use at most $p+2$ intermediate planes per sum or difference.
For example, first compute $a+c$ and subtract $\rho$ when it
is at least $\rho$, using the subtraction borrow to select
between the results. Compute $a+\rho-c$ by the same method
and reduce once to obtain $a-c$. Both temporary unsigned
values lie in $[0,2\rho)$, and selection on a mask of lane
bits takes a constant number of plane operations per
output plane. This gives $O(p)$ word operations per tile
pair, including the indexed accesses to each plane and
scratch. Address the tiles in contiguous pairs of runs. Advance the
two base pointers by the plane count after each pair. After
a run advance the two run starts by the precomputed run
stride. Initial offsets and strides are found during public
setup from the current coordinate and the plane count. A run pairs the two
adjacent equal-length tile ranges defined by the current
coordinate. Their starts advance by twice the run length,
times the plane count. No multiplication per tile is needed.

For each of the at most $\log_2 W$ lower coordinates, a
butterfly stays within a tile. On each plane mask the
zero-coordinate lanes and shift the one-coordinate lanes
to align with them. Run the same plane circuit and shift
the second output into the one-coordinate lanes. Mask
the outputs to their respective lane sets before joining.
Use the same procedure for the Boolean butterfly $(a,c)
\mapsto(a,a+c)$ over $\mathbb F_2$. The last tile is complete
unless the whole array fits within one tile, and each
actual coordinate then pairs valid indices in that tile.
Thus the high stages cost $O(\lceil 2^m/W\rceil p b m)$
and the low stages cost
$O(\lceil 2^m/W\rceil p b(\log(2b))^2)$, with $p=1$
in a Boolean transform. The total is $O(Gb+b^3)$ per
part, since $p2^m=O(G)$, $p=O(b)$, $m=O(b)$,
$W=\Theta(b)$, and $(\log(2b))^2=O(b)$.

Finally copy the results to the prescribed persistent
layouts. Extract a bit from a plane with its one-hot
lane mask and a word zero test. A single extraction and
addressed output uses $O(b)$ bit operations. Traverse
consecutive Fourier tile bases using the plane count as
a stride. For packed blocks visit the tiles and their lanes
in reverse order within each block, with the same address
increment costs. Both the tile length and the trit count
of a packed block are powers of two, so each block is
entirely within one tile or consists of entire tiles. In an affine
staircase traverse the full binary index tree in index
order, updating $\ell(1_X)$ by XOR with the appropriate
linear coefficient on each included-coordinate edge,
starting with the constant term at the root. At each leaf
write the transformed $f_{\rm hi}$ bit to role 0 and that bit
XOR $\ell(1_X)$ to role 1. The additional work is $O(2^m b)$, including explicit stack and cell
addresses. In a degree band traverse a pruned binary
index tree for each retained weight, including the
current coordinate before excluding it to implement
lexicographic combination order. Keep a branch exactly
when its remaining weight fits the remaining coordinate
count. At depth $m-d$ each of the $2^{m-d}$ prefixes
can appear for at most $d+1$ retained weights. Thus
there are $O(2^m)$ visited nodes summed over the
weights, and maintaining the support, remaining weight,
plane address and stack costs $O(b)$ per node. In a
packed ternary profile use Horner's rule with multiply
by three implemented by a one-bit shift and addition,
visiting trits in decreasing trailing address order as
required by the block representation. Each trit of a block
is obtained from the planes in
$O(b)$ bit operations, its Horner step costs $O(b)$
on an $O(b)$-bit accumulator, and each output bit of
the block is written with $O(b)$ work. The number of
trits is at most the number of output bits. All
persistent writes and all temporary extraction and
addressing therefore cost $O(Gb)$ per part.

Discard the input and every temporary array, plane mask
and stack after setup. There are $O(b)$ parts, their
total length is at most $M$, and the sum of part sizes
is $n$. Singleton setup costs $O(b)$. Including the
public planning cost, total preprocessing is
$O(b^{20}+nb^2+Mb)=O(n(\log n)^3)$ bit operations.
If $B$ is the sum of table lengths, per-server persistent length is
$B+O(\log n)=O(n(\log n)^2)$ including the public size. The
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
       \sum_{e=0}^j(-1)^e\binom je\binom{m-j}{w-e}\pmod{\rho} ,
\]
where $H_D(w)$ is the common value at weight $w$ and out-of-range
binomial counts are zero. The inner sum groups vectors by
intersection with the frequency support. Compute this table for
$j=0,\ldots,m$ using at most $O(m^3)$ modular additions and
multiplications. Residues have $O(\log n)$ bits; schoolbook
arithmetic and explicit addresses take $O((\log n)^3)$ bit
operations per modular operation. Inverses of powers of two
are powers of $(\rho+1)/2$ in $R$ and have the same
polynomial generation bound. This fits within public
planning even across all profiles.
The resulting nonzero weights determine the exact profile cost
and the reply list, with the same coefficients used by the client.
The query shift can be computed directly from the quadratic polar
form in $O((\log n)^2)$ bit operations. Iterate only projected
weights in $\mathcal P_e$ on the server. For $e>0$ the client
decodes a received block by repeated division by three, costing
$O(B_e^2)$ bit operations. Since $d_{\rho,e}\ge B_e$ and $B_e\le m$, this costs
$O(\log n)$ per reply bit before explicit addressing, which
can add a factor $O(\log n)$. The client processes the two roles'
contributions separately. For each projected block, enumerate
the $B_e$ trailing offset patterns, keep exactly those with a
nonzero weight coefficient, and accumulate that role's signed
term using the digit at the pattern XOR the trailing query bits.
The repeated divisions by three are used for $e>0$, which
requires $t=1$. For $e=0$ each block already holds a residue,
and a modular multiplication costs $O(t^2\log n)$ bit work
with explicit addresses. This is at most $O((\log n)^2)$
per transmitted bit because a residue occupies at least $t$ bits in the $e=0$ case.
Addressing, weight and parity work and signed accumulation
fit the same online bounds.
Each bound holds on every random branch. Program arithmetic and table addressing
depend only on public dimensions, the actor's query and its transient
state.

The six full worst-case upper envelopes for this one protocol are:

| Resource | Envelope | Growth index |
|---|---:|---:|
| $T$ total data-memory bit probes | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $S$ maximum persistent bits on a server | $n(\log_2 n)^2$ | $1$ |
| $C$ total message bits | $n^\alpha(\log_2 n)^{-10000}$ | $\alpha$ |
| $P$ total preprocessing bit operations | $n(\log_2 n)^3$ | $1$ |
| $U$ total server online bit operations | $n^\alpha(\log_2 n)^{-9996}$ | $\alpha$ |
| $L$ client bit operations | $n^\alpha(\log_2 n)^{-9996}$ | $\alpha$ |

The fixed polynomial in $\log n$ is absorbed because $\alpha>0$.
Since $\alpha<9/10$, the bounds are jointly within the budgets.
The exact growth index of $n^\alpha(\log_2 n)^j$ is $\alpha$ by the
logarithmic limsup, as $\log_2\log_2 n/\log_2 n\to0$. Claim 0 supplies
the scored probe index. No constant-probe milestone is claimed.

The sharp probe estimate at this cap and comparison to the
linear-cap predecessor are proved in [Sections 7–9](scale.md).
