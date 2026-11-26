## 48. Nested cosets and shared radix records

Apply this representation after the public plan of
Sections 1–47 is chosen. It covers the fixed 512- and
32-coefficient layouts in Sections 37 and 46–47,
and certain compact 32-coefficient layouts at $p<128$
as specified in Section 49. The raw server, selected
code, query masks, and full sets of needed spectral
coefficients are the same.

Let $L$ be the selected chunk dimension, five or
nine, and $P$ its designated $L$-dimensional
parity subspace on a public coordinate set of
size $K$. Use this representation only if $P$
contains no coordinate unit. For a query zero
set $Z$ in those coordinates, list the first
$\min(L,|Z|)$ zero-coordinate units in increasing
order. If fewer than $L$ were listed, append a
canonical row-echelon basis of vectors in $P$
vanishing on $Z$, stopping at $L$ directions.
Let $H_j$ be the span of the first $j$ directions,
for $0\le j\le L$. Thus $H_0=\{0\}$ and
$H_j\subset H_{j+1}$, all in the query annihilator.
This gives the same top-level chunk subspace
as before and a chain of refinements. The
addressing construction also applies to
noncontiguous designated coordinates as in
Section 44.

There are exactly
$B_j=\sum_{i=0}^j\binom Ki$ public subspaces at
level $j$ when storage is allocated for all
possible patterns. The unit coordinates in
$H_j$ are precisely the chosen subset $I_j$
of at most $j$ zero coordinates. This follows
because the other directions are in $P$,
vanish on $I_j$, and no coordinate unit is
in $P$. If $|I_j|=j$ the directions are its
units, and otherwise the remaining directions
are the first canonical basis vectors on the
shortened $P$. This shows that $H_j$ uniquely
determines its preceding subspace $H_{j-1}$:
when $|I_j|=j$ remove the last unit, and
otherwise truncate the specified ordered
directions. Each subset of size at most $j$
is realized by using it as the zero set, so
the count is exact irrespective of which
patterns use nonempty replies.

For each $H_j$ coset, encode an integer $z_j$
as follows. The base $z_0$ is one Walsh residue
in $[0,5)$. A parent coset at level $j\ge1$
contains two child cosets at level $j-1$.
Order them lexicographically by their pivot-zero
representatives. If their quotients from the
preceding stage are $a,b\in[0,Q_{j-1})$, set
$z_j=a+Q_{j-1}b$. At every stage choose a fixed
number $k_j$ of low bits, store those bits at
the coset record, and put
\[
 a_j=z_j\mathbin{\mathrm{div}} 2^{k_j},\qquad
 Q_j=\left\lceil\frac{M_j}{2^{k_j}}\right\rceil,
 \qquad M_0=5,\quad M_j=Q_{j-1}^2\quad(j\ge1).
\]
Here $a_j$ is the quotient fed to the next
stage. Every value below $Q_j$ is attainable if
all original residues may be prescribed freely:
by induction both child quotients span their full
ranges independently, and division of the resulting
full radix interval attains every quotient. At the
last stage a fixed-length
layout has $Q_L=1$ and no quotient to store.
The lower bits of a child coset are printed
in just one physical layout no matter how
many parent orientations use it, since its
entire predecessor chain is determined by
its own subspace.

To return a top-level coset, the server reads
the stored low bits of all its descendant
cosets, in a fixed traversal order, and sends
them. The client recovers the quotients for
the two children by base-$Q_{j-1}$ division
of the reconstructed $z_j$, then recurses to
the original residues. All divisions use
fixed positive integers, and all intermediates
have fixed bit length. For any query, cosets
from the same level of different top-level
chunks are disjoint, and each needed descendant
record is addressed once. With $M$ ambient
record positions the stored length is
\[
 \sum_{j=0}^L \frac{k_j B_j M}{2^j}
\]
bits on the Walsh role for this representation.
A nonempty top-level coset uses exactly
$\sum_{j=0}^L 2^{L-j}k_j$ probes and reply bits.
These statements count addresses as usual
in the online bit-operation costs.

For $L=9$, use these exact radix splits:
\[
\begin{array}{c|rrrrrrrrrr}
j&0&1&2&3&4&5&6&7&8&9\\\hline
k_j&0&0&0&9&8&16&4&11&9&7\\
Q_j&5&25&625&763&2275&79&391&75&11&1
\end{array}
\]
The table follows by the displayed integer
recurrence, and the bit sum is
$576+256+256+32+44+18+7=1189$.
With $K=32$ its Walsh state is
$883529689 M/512$ bits instead of
$51224465897 M/512$. The exact probe and
reply counts for every query remain equal
to those of the one-level layout.

For any fixed $L=5$ layout of Section 37
or its fixed-width version in Section 47,
use
\[
 (k_0,\ldots,k_5)=(0,0,7,0,7,5),
 \qquad (Q_0,\ldots,Q_5)=(5,25,5,25,5,1).
\]
The exact bit cost is $8\cdot7+2\cdot7+5=75$,
and the Walsh state is
$(56B_2+14B_4+5B_5)M/32$ instead of
$75 B_5 M/32$. The saving is strict since
$B_2,B_4<B_5$ for every designated set of
size $K\ge5$ with this option. Raw state
is exactly the previous raw state.

## 49. Sharing the compact adaptive layout

For a selected $p<128$ compact plan from
Sections 42–45 with no coordinate units
in $P$, also consider sharing the lower
bits of the record. Use this option only
when the public witnesses of Section 44
certify that the compact upper is the
exact actual worst-case probe and reply
count on this selected code. At a size
using the duplicated witness, require the
lower-half witness conditions explicitly,
including a lower-half index outside the
raw union and omission of the highest
coordinate from the selected support.
As in Section 44 the check scans public
raw offsets. Otherwise keep the selected
compact layout unchanged.

Use $L=5$ and
\[
 (k_0,\ldots,k_5)=(0,0,0,11,8,12),
 \qquad (Q_0,\ldots,Q_5)=(5,25,625,191,143,5).
\]
The integer recurrence gives the five
possible final quotients, which are encoded
at level five by the four Boolean indicators
and four trees of Section 42. The client
decodes the quotient exactly and then
the nested radix records as in Section 48.
The lower-bit cost per top coset is
$4\cdot11+2\cdot8+12=72$, and the
quotient adds two or three bits. During
setup the indicator transforms of Section
40 use the possibly different top quotient,
with exactly the same four short predicates.
Every quotient is short in three of the
five weighted modes, so the same direct
probe and reply upper follows. Its two-bit
selector and its upload are unchanged.
Since the prior lower witness equals that
upper whenever this refinement is enabled,
the worst cases do not increase. This
comparison is between separate maxima over
databases, targets and masks.

The compact state becomes
$(44B_3+16B_4+16B_5)M/32+2M$ bits on
the Walsh role, instead of $76B_5 M/32+2M$.
The saving $(60B_5-44B_3-16B_4)M/32$
is strict on every enabled size. For
$n=2^{20}$ the shortened ordinary support
of Section 44 has $K=9$, so
$(B_3,B_4,B_5)=(130,256,382)$.
The saving is $409.5 M=214695936$ bits
beyond Section 44. Its actual worst-case probe
count still equals 75734 because every final
quotient is attainable in each independently
prescribable chunk at a power size. The same
assignment and upload preserve exact worst-case
communication.

For both modes setup computes the Walsh
values in the previously charged bit planes,
then forms records level by level. Each
parent's two canonical representatives
are found by its public pivot rules, and
their temporary quotients read with
explicit addresses. There are a fixed
number of levels and a fixed number of
layouts at each level, with at most $M$
records per layout. Forming the records
takes $O(n\log_2 n)$ bit operations,
and temporary buffers are released after
setup. Each coset traversal and each address
uses $O(\log_2 n)$ bit operations, with
a fixed bound on the number of descendants
of a top-level coset. The work is therefore
within the previous $O(T(n)\log_2 n)$
online bounds. Adaptive indicators apply
only on the retained finite widths and
do not alter the final asymptotic
$O(n\log_2 n)$ preprocessing envelope.
Worst-case probes and communication never
increase relative to Sections 1–47.
All six structured resources and the
$2.642N^\theta$ direct bound continue
to hold. Correctness and privacy follow
from exact coefficient recovery and
deterministic role-local address selection.
