# Public rank counts inside raw bins

Use the integers $p,d,a,q$ from raw-histogram.md.
Choose a public order of the $p$ coordinate positions.
Put the first $d$ independent generator columns
in the high $a$ positions, completing that group
by the first remaining columns. Within each
group use increasing original coordinate order.
Find the independent columns by scanning original
positions in order and retaining each rank increase.
The two main plans use the balanced dimension
$d\le\xi p+1/2$. Since $\xi<1/4$ and $p\ge5$,
we have $d\le a=\lceil7p/16\rceil$. This
change is a reply order on raw offsets. All
persistent arrays and the spectral coordinate
order have their original layouts.

A bin fixes the high $a$ bits in the new order.
Take the span $R$ of generator columns selected
by those bits and work in the quotient by $R$.
Let $k=d-\dim R$. A low $q$-bit choice is in
the raw union precisely when its selected
quotient columns have span strictly smaller than
the full $k$-dimensional quotient. Set the public
threshold $h_* = \lfloor\sqrt p\rfloor$.
Call a bin easy if $k\le h_*$.
All other bins send their usual exact count.

## Exact counts when the quotient dimension is small

Write $V$ for the quotient and $g_1,\ldots,g_q$
for its low columns. For each subspace $S\le V$,
let $F(S)$ be the number of low choices whose
selected columns all lie in $S$. Without a
range restriction this is
$2^{|\{i:g_i\in S\}|}$.
The same count below a specified low ordinal
is obtained by a binary prefix scan: bits at
columns outside $S$ are forced to zero, and
the remaining bits are free. At each first
difference with the specified ordinal, count
the valid completions by the number of free bits.

Let $G(S)$ count low choices whose selected
span is exactly $S$. Then
$F(S)=\sum_{I\le S}G(I)$, for both counting
ranges. Define integer weights by
$\mu(V,V)=1$ and
$\mu(S,V)=-\sum_{S<T\le V}\mu(T,V)$.
Then
\[
 G(V)=\sum_{S\le V}\mu(S,V)F(S).
\]
Indeed, replacing $F(S)$ by its span sum leaves
the coefficient $\sum_{S\ge I}\mu(S,V)$, equal
to one for $I=V$ and zero otherwise by definition.
Subtract $G(V)$ from the number of low ordinals
in the range to obtain the exact raw count.
The same rule gives zero for $k=0$, when
every low choice has full rank in the quotient.

The weights depend only on codimension, since
the intermediate spaces are subspaces of $V/S$.
Their recursion uses the numbers of subspaces
of each dimension in a binary space of dimension
at most $k$. Those integers can be computed by
the ratio of the counts of ordered independent
tuples in the ambient space and in a given
subspace. All integers have polynomial bit length
in $p$. For example the number of subspaces is at
most $(k+1)2^{k+k^2/4}$ by row echelon forms,
and the weight recursion has depth at most $k$.
Generate the subspaces by all reduced echelon
forms in a fixed order, charging membership
tests, range counts, integer arithmetic and
addresses. One count therefore takes at most
\[
             2^{k^2/4+O(k)}\operatorname{poly}(\ell)
\]
bit operations, also for the restricted range.
For $k\le h_*$ this is
$2^{p/4+O(\sqrt p)}\operatorname{poly}(\ell)$.

## First count partition

The format choice uses only public data. Compute
which bins are easy by binary elimination on
the high-prefix columns. Write $B$ for the number
of hard bins. A header for $B>0$ with a count
for every hard bin uses a $p$-bit total and
$q+1$ bits per count, in increasing bin order.
Its length is $H_{\rm rank}=p+(q+1)B$.
Budgeted-prefix.md further reduces this header
by enumerating a bounded number of hard bins.
Each easy-bin count is recomputed by the client.

If every bin is easy, sum their exact counts
during public planning to get $Z=|E|$. Use
the distinct format with no header and public
raw certificate $bZ$. The client can regenerate
any easy count and the total needed to consume
each component. In either case the raw
certificate is at most the previous one. The
same duplicate lower bounds apply in the
new ordering.

There are at least
\[
           2^{a-d}\sum_{j=0}^{\min(h_*,d)}\binom dj
\]
easy bins. Select all but $j$ of the $d$ pivot
bits and any of the other high bits. The selected
independent columns give rank at least $d-j$.
Thus, in the hard-bin format, at least this many
full count fields are saved relative to a field
for every bin. In the all-easy format even
the total count is public and consumes no
reply bits.

For example $p=27,d=6$ gives $a=12,q=15$ and
$h_*=5$. Since at least one selected pivot makes a
bin easy, there are at most 64 hard bins, and
$H_{\rm rank}\le27+16\cdot64=1051$. Sending all
counts in the earlier format costs 65563 header
bits. If all twelve high columns are nonzero,
only the all-zero prefix is hard, so the header
has 43 bits. At $p=20,d=4$ every bin is easy for
any full-rank generator. Its public total is exact
and its guarded distinct reply needs no header.

Regenerating the public order and hard-bin mask
takes $O(2^a\operatorname{poly}(\ell))$ work.
If all counts are easy, their public computation
takes
$2^{(11/16+o(1))p}\operatorname{poly}(\ell)$
by multiplying the number of bins by the
single-bin bound. This is also a valid bound
on the client work for scanning all bins and
regenerating all easy counts. The exponent is
strictly below $\theta$. Thus the work can be
charged to setup and selection for the fixed
public menu and to the participants online,
in addition to the existing envelopes.

To generate the sorted raw reply, retain both
the original offset and its reordered key
during the witness Gray walks. Precompute
the two coordinate positions for a single
Gray toggle. At each step update both bit
positions in their registers, charging their
short directory accesses, and store the
two $p$-bit fields as one tagged tuple.
Sorting the tuples uses the same constant
number of radix passes on the key. In a
group use the retained original offset for
the actual state address. This preserves the
$O((A+2^{p/4})\ell)$ sort, addressing and
scan cost. Counts for transmitted bins follow
the sorted scan and budgeted-prefix.md. Field order is increasing
reordered key.

The client applies the order to its
correction offsets before sorting them.
For easy bins obtain both the total and
within-bin ranks by the formulas above.
For other bins get the count from the
budgeted enumeration or wire field. Obtain
within-bin ranks by the enumeration in
raw-histogram.md. At most $2^d$ such
ranks are needed, so all planning still
costs a smaller polynomial exponent
than $\theta$. Use serial gap processing
on the resulting sorted positions.
Persistent states, mask coupling and
the flat recovery identity are the
same as in the original protocol.
