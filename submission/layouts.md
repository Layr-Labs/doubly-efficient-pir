# Code prefixes and Walsh replies

All modes use the component and public address generation
from proof.md. Try the ordinary binary mode at dimension
$d=\lfloor\xi p\rfloor$ and, when valid, the next dimension.
Use two fixed bits per ternary Walsh value. Its direct
upper is $V=B+2R$, with $R=2^{p-d}$, and upload $2p$.
A proper union is guaranteed at the original dimension
because the nonzero-message expectation is strictly less
than $2^p$; always discard a code with $A^-\ge M$.
A singleton may be handled directly as in proof.md.
For every record width used below, compute the integer
floor by $4^d3^p\le4^p$.

## Parity-table mode for small components

Let $n$ be the entire database bit length.
For a trial component of $s$ true bits with
\[
 2\le s\le t(n),\qquad
 t(n)=\max\{16,\lfloor(\log_2 n)/2\rfloor\},
\]
also offer the following layout. It uses no
physical padding and its mask width is $s$.
Each role stores a binary parity table
indexed by $a\in\mathbb F_2^s$ with entry
\[
               Q[a]=\sum_{j:a_j=1}D[j]\pmod 2.
\]
Build the $2^s$ entries in numeric mask
order by the following packed scan. It applies
also to each selected merged table below.
Put $w=\max(1,\lfloor\log_2 n\rfloor)$,
$a=\min(s,\lfloor\log_2 w\rfloor)$ and $B=2^a$.
Load the table's $s=O(w)$ true bits,
charging $O(w)$ per explicit input address.
Build a $B$-bit local word $Q_0$ of low
mask parities, in numeric order, by direct
bit scans of those $a$ data bits at every
low mask. This work is polynomial in $w$.

For one high mask $h$, the contiguous
entries with that high part are the word
$Q_0$ if the parity for $h$ on the high
data bits is zero, or its complement
otherwise. Compute that parity by bitwise
AND and a linear-size XOR reduction on the
high mask and the packed high data word.
This costs $O(w)$ per high mask, including
counter/address work, access to the local
words, and word copying. Write the resulting
$B$ bits at their one explicit global start
address, with one charged contiguous
transfer of cost $O(w+B)$. If $a<s$ then
$B>w/2$, so all $2^{s-a}$ writes and work
steps together cost $O(2^s)$.
If $a=s$ there is only one write.
Thus the total construction cost is
$O(2^s+\operatorname{polylog}(n))$
per role, with exactly $2^s$ data bits
in the persistent table. All local input,
counter and pattern words are transient.

The two independent-role query words
for a local target bit $i$ are $r$
and $r+e_i$, with $r$ uniform and
$e_i$ the coordinate unit. Each role
reads its one parity bit and replies
with that bit. XOR of the reply bits
equals $D[i]$. Both queries are
individually uniform. Exact addresses,
one read and one reply bit per role
give $O(s)$ online server and client
work (or polynomial address-width work
when part of the common mask plan).
The local direct probe price is exactly
two, independently of all data values
and mask choices. A dummy component may
use any shift, including zero, since
its parity is never needed.

The public table candidate is compared
before building its data. It is used
only for a selected small component,
never for a length-one component.
Across the selected partition there
are $O(\log n)$ components. Before grouping,
the total parity-table state and setup are
$O((1+\sqrt n)\operatorname{polylog}(n))$
because $2^{t(n)}\le65536+\sqrt n$.
This is subleading to the larger-component
setup and storage bounds. Its entire
local online work is polylogarithmic
in the full input length. For any
fixed physical component and an
existing layout with more than two
probes, selecting this candidate
lowers its direct count.

### Merge the selected parity tables within their upload width

After pricing the ordinary and parity options
for each component of a candidate partition,
list its chosen parity components in their
public order. Before grouping, let $h_0$ be
the common core mask width in shared-queries.md,
including these individual table dimensions.
Set the group capacity to
\[
             U=\min\{h_0,\max(16,\lfloor\log_2 n\rfloor)\}.
\]
Every individual table fits in that capacity.
If there is no parity component, perform no
grouping. Otherwise compute a minimum-size
feasible grouping by a public subset table.
For a subset $A$ of the parity components,
let $f(A)$ be the least feasible group count.
Set $f(\varnothing)=0$. For nonempty $A$, try
each subset $B\subseteq A$ that contains the
least listed member of $A$ and whose bit
length is at most $U$, then set
\[
                   f(A)=1+\min_B f(A\setminus B).
\]
The group of that least member in any
feasible partition appears among these
choices. A minimizing choice and the
previous optimum yield a feasible partition,
so the recurrence is exact. Break ties
by a canonical order on the subset index.
List the final groups by their first member,
with each group's pieces in original order.
If $m$ is the number of parity pieces, the
subset scans have at most $3^m$ pairs of
sets. Since distinct power sizes below
$t(n)=O(\log n)$ account for all but at most
three such pieces, $m=O(\log\log n)$.
All charged counters, subset tests and
backtracking therefore cost a fixed
polynomial in $\log n$ per plan.

Replace a group by one table for the
concatenation of its true component bits
in that order. Its public component occupies
those same database positions, even if
ordinary components separate its parts.
Use the shared projection of width equal to
this new table's true length. Its target unit
is the position of the desired bit in the
concatenation. Emit the new reply at the first
listed component's position and omit the other
group members from the final reply plan.
One table group sends exactly one bit per
role, and uses two persistent probes in total.
The common mask width does not increase:
the new width of every group is at most
the former core width $h_0$ and its domain is
full, using no reserved coordinate.

The power-size parity pieces fit in at most
two groups: put their largest piece in one
group, and the rest in a second group of
total length less than that largest piece.
Put each of the at most three additional
fixed or tail pieces in its own group.
Thus the optimal partition uses at most
five groups, independently of $n$.
Each uses at most $2^{\max(16,\lfloor\log_2 n\rfloor)}
\le 65536+n$ stored data bits.
Load its true bits from the listed input
pieces during setup, then construct its
one packed parity table as above. Including
full global addressing and the constant
number of group tables, setup for all
such groups is $O(n)$ work
and persistent state is $O(1+n)$ bits per
role. These remain within the same joint
setup and storage bounds, including the
smaller raw-role upper. The online work of
all tables is still polylogarithmic in $n$.

Use the grouped price two per group
when evaluating the candidate partition.
This price is at most its ungrouped
parity probe total, and decreases by
two for each merged-away table.
The price comparison concerns fixed
component choices. Only the selected
grouped tables are actually built.

## Prescribed parity spaces

The ordinary greedy generator with $d\ge1$
has nonzero columns, since a zero column gives
cost factor two on every nonzero message and
any nonzero column lowers it on some positive
weight. For $b=2$ the alphabet is $\mathbb Z/5\mathbb Z$.
When $p<128$, try ordinary greedy dimensions from
$\max(1,\lfloor\xi p\rfloor-1)$ through
$\min(11,p-5,\lfloor\xi p\rfloor+3)$. In the lowest
$d+5$ columns, choose a canonical five-dimensional
space $P$ in their annihilator. If a nonzero message
normal is orthogonal to at least $d+4$ columns
among the lowest $p-1$ coordinates, consider the
same rule on the first $d+4$ such columns. Choose
the smallest orientation count and break ties by
the increasing integer normal, with the first
message coordinate least significant. These choices
are public and preserve the underlying code.

When $p\ge128$ use a 32-coordinate prefix and
a parity space of dimension nine. The prefix
coordinates are $x\in F=\mathbb F_{32}$, in
polynomial-basis order for the first irreducible
binary monic degree-five polynomial. Define $P$
as the truth tables of $b+\operatorname{Tr}(a x+c x^3)$,
where $b\in\mathbb F_2$, $a\in F$, and $c$ ranges over
the binary span of $1,\eta,\eta^2$, with $\eta$
the polynomial-basis indeterminate. Use the orthogonal
complement of $P$ as the first 32 codeword coordinates,
via its canonical 23-row generator padded by zero
rows to the chosen message dimension. Try
$d_0=\lfloor\xi p\rfloor$ and $d_0+1$ if $d\ge23$
and $p-d\ge9$. Here and below take canonical
increasing coordinate pivots.

The trace pairing is nondegenerate since
$\operatorname{Tr}(1)=1$. For $c\ne0$, the polar form of
$Q_c(x)=\operatorname{Tr}(cx^3)$ is
$\operatorname{Tr}(c x^2t+c xt^2)$. Its radical is
defined by $cx^2+(cx)^{16}=0$, whose square is
$c^2x^4+cx=0$. There is one nonzero root since
the cube map permutes the group of order 31.
The polar form therefore has rank four and the
parity space has dimension $1+5+3=9$.
For fixed nonzero $c$ let $S_a=\sum_x(-1)^{Q_c(x)+\operatorname{Tr}(ax)}$.
Squaring, replacing the paired variables by $x,x+t$,
and using trace orthogonality gives $32$ times the
two-term character sum on that radical. Thus
16 values of $a$ have $|S_a|=8$ and 16 have $S_a=0$.
Both constants $b$ give weight counts $16,32,16$
at weights $12,16,20$ respectively. The affine words
at $c=0$ add 62 of weight 16 and one each of weight
zero and 32. In total the nonzero spectrum is
$112,286,112,1$ at weights $12,16,20,32$.

The uniform codeword on the prefix is uniform on
$P^\perp$. Expand the negative moment product
as $\prod_i(3/2+(1/2)(-1)^{c_i})$.
Only characters in $P$ survive its average.
Including uniform random later columns and dropping
the zero message gives
\[
 A^-_{\rm init}\le\kappa\,2^d(3/2)^p,\qquad
 \kappa=1+112\,3^{-12}+286\,3^{-16}+112\,3^{-20}+3^{-32}.
\]
For a power component use the ordinary conditional
expectation of $A^-$ with this prescribed prefix.

For a padded component also try minimizing the
weighted in-range repeated volume $W$ plus the
full regularizer, with score $10^6 W+2 A^-$.
In a forced-bit score for message $v$, the factor
for selecting coordinate $i$ of an offset is zero
or one when the column is known, and $1/2$ when
unknown. Compute the weighted volume for that
message by two cutoff sums over $x<\lfloor s/2\rfloor$
and $x<\lceil s/2\rceil$. A high-to-low digit scan
follows the cutoff and adds each smaller prefix
with all its lower-bit factors unrestricted.
This computes conditional expectation exactly.
The public weighted Walsh scoring rule in proof.md
works for this score with the same work bounds.
As $W_{\rm init}\le2A^-_{\rm init}$, the selected
full volume is bounded by $(10^6+1)A^-_{\rm init}$.

Let $\lambda(u)$ be the cumulative probability
below $u$ of independent binary digits with one
probability $1/3$, and put $u=s/(2M)\in[1/2,1]$.
Under initial random suffix columns, each possible
high offset word contributes $2^{-\mathrm{wt}}$,
which after normalization is exactly its biased
prefix probability. The low prescribed prefix has
the $\kappa$ bound above. Cutting inside one
high prefix can be overestimated by including
that whole prefix, whose mass is at most
$(2/3)^{p-32}$. The two real bit-plane cutoffs
differ from $u$ by at most $1/(2M)$ after scaling,
so each normalized error is bounded by a fixed
number of such prefix masses. Uniformly in $u$,
\[
 W_{\rm init}\le2\kappa\,2^d(3/2)^p(\lambda(u)+o(1)).
\]
The chosen $W$ is at most $W_{\rm init}+2A^-_{\rm init}/10^6$,
and bounds its exact raw maximum. Both adjacent
dimensions eventually pass the full-volume rank
test, since their volume is $O(M^\theta)$.
Record universe sizes may be twice a real
power-size component in a mixed cut, so the
bound explicitly allows $u=1/2$.

## Chunk orientations and radix data

Let $L=\dim P$ be five or nine. For a translated
query $y$, in the designated coordinates use the
first $\min(L,|Z|)$ zero-coordinate units for
the zero set $Z$. If fewer than $L$ were used,
complete the list by the first vectors of the
canonical basis of $\{v\in P:v|_Z=0\}$. Annihilating
$Z$ imposes at most $|Z|$ independent equations.
Thus there are enough vectors. The two lists
are independent, since the parity vectors
vanish on the zero positions. Their span $H_L$
is contained in $L_y^\perp$. The orientations
are indexed by the selected zero sets of size at
most $L$, with at most $\sum_{j=0}^L\binom Kj$
layouts for $K$ designated coordinates. Query
annihilators partition into full $H_L$ cosets,
which are the chunks. Canonical pivot-zero
representatives give their fixed address
and traversal order.

A fixed $L=5$ layout uses 75 bits per
32 mod-five coefficients. A fixed $L=9$
layout uses 1189 bits per 512, certified by
$2^{1188}<5^{512}<2^{1189}$. Either is a
fixed-length radix integer. Their probe and reply
uppers are $B+75R/32$ and $B+1189R/512$,
and upload is $2p$. The two state lengths
are $s$ and the total fixed records across
all orientations. All addresses and decoding
of constant-bit digits use the costs of proof.md.

A shared alternative for the fixed $L=9$ layout
uses initial spans $H_j$ from the same ordered
directions. If $P$ contains no coordinate unit,
the selected coordinate units in $H_j$ identify
its basis rule and its unique predecessor.
A parent coset contains two child cosets ordered
by their own pivot-zero representatives.
At level zero the integer is a mod-five value.
At level $j\ge1$ it is the radix concatenation
of the two preceding high quotients. At each
level store $k_j$ low bits and pass the high
quotient to the parent. Use
\[
 (k_j)=(0,0,0,9,8,16,4,11,9,7),\quad
 (Q_j)=(5,25,625,763,2275,79,391,75,11,1).
\]
The alphabets satisfy $Q_0=\lceil5/2^{k_0}\rceil$
and $Q_j=\lceil Q_{j-1}^2/2^{k_j}\rceil$.
All high values at the last level are zero.
Each needed chunk still reads exactly
$\sum_j2^{9-j} k_j=1189$ low bits.
The client reconstructs each child via quotient
and remainder by $Q_{j-1}$ and ultimately decodes
all residues. Charge every bit and address.
If $B_j=\sum_{i\le j}\binom Ki$,
the shared state is $\sum_j k_j B_j M/2^j$,
since smaller coset records have a unique encoding
under all parents using them. For $K=32$ this is
$883529689M/512$ bits. Construction proceeds by
level and uses temporary quotients, then frees
them. The number of levels, layouts and field
bits per coset are fixed constants, so setup and
online addressed work keep the previous bounds.

## Compact finite-width mode

For an admitted $L=5$ code with $p<128$, also
consider the nested record splits
\[
 (k_j)=(0,0,0,11,8,12),\qquad (Q_j)=(5,25,625,191,143,5).
\]
The same nesting rule applies when $P$ has no
coordinate unit, as for the ordinary codes
on their nonzero generator columns. The stored
lower-bit count per top chunk is 72. Its final
quotient $q$ belongs to $\{0,1,2,3,4\}$.
Store four additional bits for membership in
$\{0\},\{0,1\},\{1,2\},\{0,1,3\}$, call them
$b_0,b_1,b_2,b_3$. The following four modes
read the indicated adaptive trees.

* Start with $b_1$. On one use $b_0$ to tell
  0 from 1. Otherwise read $b_3$. One gives
  3, and zero leaves 2 or 4, told by $b_2$.
* Start with $b_2$. On one use $b_1$ to tell
  1 from 2. Otherwise read $b_3$. Zero gives
  4, and one leaves 0 or 3, told by $b_0$.
* Start with $b_3$. On zero use $b_2$ to tell
  2 from 4. Otherwise read $b_0$. One gives
  0, and zero leaves 1 or 3, told by $b_1$.
* Start with $b_3$. On zero use $b_2$ to tell
  2 from 4. Otherwise read $b_1$. Zero gives
  3, and one leaves 0 or 1, told by $b_0$.

The long quotient pairs are respectively
$\{2,4\},\{0,3\},\{1,3\},\{0,1\}$. In the
five-mode list that repeats the first mode,
every quotient is short three times. Thus
one mode has at least $\lceil3g/5\rceil$
shorts in any query's $g=R/32$ chunks.
Setup chooses a maximizing mode per nonempty
query and stores its two-bit index. For a
mode and orientation, set $a_u$ to one
at the pivot-zero representatives of its
short chunks and zero elsewhere. If $F_a$
is its exact integer Walsh transform, the
short count for $y$ of this orientation is
\[
 L(y)=2^{-d}\sum_{v\in\mathbb F_2^d}
         F_a(y\odot c(v)).
\]
Orthogonality proves this since $L_y$ has
dimension $d$ on nonempty queries. Compute
$F_a$ once in $O(Mp^2)$ charged bit work.
Then sum the indicated at most $2^{11}$
entries for each $y$ in $O(Mp)$ work, since
$d\le11$. Repeat for the fixed number of
orientations and modes. This $O(Mp^2)$
setup is $O(Mp)$ globally as the compact
mode is used only at $p<128$.

The reply first reads and sends the two
mode bits. For each chunk it then sends
the adaptive quotient bits in tree order
and the lower bits in the nested record
order. The client follows the tree until
it knows the quotient and can read the
fixed lower-bit sequence. Every needed
address and bit is charged. Its direct
upper for both probes and replies is
$B+2+75g-\lceil3g/5\rceil$, with
upload $2p$. A stored selector is needed
only for indices outside $E$. Its slot
is $y$ minus the number of smaller
offsets in the sorted public list.

For $d\le5$, the nested records also
support an exact public sparsity test.
For a level-$j$ orientation let $J$
be its selected zero units. If
the columns outside $J$ fail to
span the message space then no
nonempty query uses it, so omit it.
For a retained orientation, its
query set is a coordinate subcube.
If $|J|<j$, the zeros on the
designated coordinates are exactly
$J$. If $|J|=j$, its first $j$
zeros there are $J$. This specifies
fixed zero, fixed one and free
coordinates. A pivot-zero coset
representative $u$ is feasible for
some such query only if the sum
$w_u$ of its selected fixed-one
generator columns lies in the span
$S_u$ of its selected free columns.
This is exactly the solvability
condition for $\sum_i u_i y_i g_i=0$.
Retain the cosets passing this
condition, including any whose
witnesses happen to lie in $E$.
The same witness retains every
descendant, since the parent
orientation and its full coset
are inside the corresponding
annihilator. Orientation closure
also follows from any nonempty
query using the retained parent
orientation. The filtered flags
at omitted top chunks can be
zero, as no nonempty query uses
them in its orientation.

The public sizes and ranks of
retained arrays follow from a
suffix count on states $(w_u,S_u)$.
Process representative bits in
decreasing order, forbidding ones
at pivots. For a selected free
position insert that column into
the span; for a selected fixed-one
position XOR it into the sum.
The empty suffix counts one
exactly when the sum lies in the
span. Each previous count adds
its legal transitions. The root
count is the array size, and
the rank of a word sums counts
of its earlier zero branches.
The state space for $d\le5$ is
fixed, counters have $O(p)$ bits,
and ranks take $O(p^2)$ bit work
or $O(pm)$ with global address
width $m$. This is the ordinary
address-width bound on the finite
range $p<128$. No persistent
address directory is needed.
The stored count for each level
is its record width times the
sum of retained array counts.
The storage filter preserves all
actual query and reply lengths.

At a small dimension $d\le5$, the component trial
list also tries two rounds of exact single-column
replacement outside the designated support. Use
only nonzero columns and require the repeated
raw volume to stay below $M$ and not exceed its
original bound. Choose a strictly smaller exact
weighted raw maximum at each round, with ties
resolved by increasing coordinate and column
value. Retain both the original and resulting code
as independent trials. The same parity space
remains valid.

For the comparison, let $\mu(0)=1$ and
$\mu(U)=-\sum_{W\subsetneq U}\mu(W)$ for nonzero
binary subspaces of the message space. For each
$U\ne0$ form the mask $F_U$ of coordinates whose
columns annihilate $U$. The sum of $\mu(U)$ over
all $U$ in a kernel $K_x$ is zero for $K_x\ne0$
and one otherwise. Thus the raw union has
weighted count
\[
 -\sum_{U\ne0}\mu(U)
   \big(D(F_U,\lfloor s/2\rfloor)+D(F_U,\lceil s/2\rceil)\big),
\]
where $D(F,q)$ counts submasks of $F$ strictly
below $q$. Scan from high bits along $q$, adding
the full lower suffix count at every smaller
branch. The full repeated volume is the sum
of $2^{\mathrm{wt}(F_U)}$ for one-dimensional $U$.
There are a fixed number of these subspaces
for $d\le5$, so all column trials are polynomial
work in the address width. Generate the actual
offset lists for the final comparison only.
