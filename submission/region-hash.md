# A linear region hash with bounded load for every query

For a packed component let $q=p-2$, $k=2b-2$,
$m_h=\lceil\log_2(16pb^2)\rceil$ and $j_0=\lfloor p/4\rfloor$.
The rotation group of a physical quartet is the
value of a linear map $J:\mathbb F_2^{q-k}\to\mathbb F_2^{m_h}$
on its high $q-k$ bits. Each radix region stays
within one group. This also applies to the successor
of a nonterminal quartet in either physical order.
The group labels have a fixed array of $2^{m_h}$ rotations
on each role, including any empty groups.

## Public shape tests and restriction spaces

Use the checks
\[
 \begin{gathered}
 m_h\le\min(q-k,q-d-1),\qquad
 d+k+j_0\le q-d-1-m_h,\\
 2m_h+2d-(q-k)\le-2,\qquad
 d+2m_h-2j_0\le-2 .
 \end{gathered}
\]
These comparisons are on integers. They eventually hold
uniformly in the packed component range $p\ge\lceil\ell/2\rceil$:
$k,m_h=O(\log\ell)$, $q=p-2$, and $d=\xi p+O(1)$
with $\xi<1/4$. The first two follow respectively
from $1-\xi>0$ and $1-2\xi-1/4>0$.
The last two initial exponents decrease linearly
since $2\xi<1$ and $\xi<1/2$.

Let $\pi$ discard the low $k$ bits of a quartet ordinal.
For each full-rank spectral mask let $W=\pi(S_y)$,
where $S_y$ is its selected quartet subspace. Its
dimension is at least $q-d-k$. For each nonzero code
message $v$, consider the subspace spanned by the high
positions where the codeword $c(v)$ is zero. Include
this space in the list if its dimension is at least
$j_0$. These are the projected directions of the large
raw witnesses. The list has at most $2^q$ spaces of the
first kind and fewer than $2^d$ of the second, allowing
repetitions. It is independent of the database.
On every listed space require $\operatorname{rank}(J|_W)\ge m_h-1$.

## Deterministic choice by coordinate compatibility

For any ordered independent pair $u,u'$ in the output
dual $\mathbb F_2^{m_h}$, write $\lambda=u^\mathsf{T}J$
and $\lambda'=u'^\mathsf{T}J$. If both annihilate a
spectral space $W=\pi(S_y)$, extend them with zero
low bits to the full quartet cube. Their extensions
lie in $S_y^\perp$, the image of the masked generator
map in proof.md. Each extended row is the projected codeword
$c(v)\wedge y$ for some message $v$ after discarding
the two unconditional zero columns. In particular
for some ordered message pair $v,v'$ and every high
coordinate $i$,
\[
 (\lambda_i,\lambda'_i)\in
 \{(0,0),(c_i(v),c_i(v'))\}.
\]
This condition allows every pair of messages, including
zero or repeated messages. It captures every possible rank
defect of at least two even if the rows of $J$ are dependent.

Count one spectral bad event for each independent output
dual pair and each ordered message pair satisfying these
conditions. For a raw witness of high dimension at least
$j_0$, count one bad event per independent output dual pair
if both rows vanish on every high zero coordinate of $c(v)$.
A rank defect of at least two on either kind of space thus
contributes a bad event.

Begin with a uniform independent binary matrix. For each
fixed independent pair, the two linear forms on a column
give a uniform pair of bits, independently across columns.
Each high coordinate permits at most two pairs in the
spectral event. The raw event permits just one pair for
each of at least $j_0$ coordinates and has no restrictions
on other columns. Hence the expected total bad-event count
is at most
\[
 2^{2m_h+2d-(q-k)}+2^{2m_h+d-2j_0}\le\tfrac12.
\]
Choose the bits of $J$ in column order, minimizing the
conditional expected sum and breaking ties by zero.
Its final value is an integer below one, so every
listed space has the desired rank.

For a trial bit choice, evaluate each event as the
product of its conditional probabilities on the columns.
Knowing fixed bits of a column, the pair of output
coordinates is uniform on a computable affine subset of
$\mathbb F_2^2$. Start from the contribution of the fixed
bits, span the two-bit contributions of the unassigned
bits and count the overlap of the resulting at-most-four
points with the allowed set. This gives each column's exact
conditional probability. Denominators are powers of two
at most four per column and can use a common denominator
$2^{2(q-k)}$ for summing all events. The count and probability
units then require $O(\ell)$ bits, since there are at most
$2^{2m_h+2d}+2^{2m_h+d}$ events. There are only polynomially
many bit choices and columns in $\ell$, and $2^{2m_h}$
is polynomial in $\ell$. Evaluating code bits, probability
products and all addressed sums as described costs
$2^{2d}\operatorname{poly}(\ell)$ bit operations on the component.
This is below the leading setup bound by $2\xi<1$.

## Endpoint loads

Use the endpoint scales $H$ of rotations.md.
On the spectral role, each group of a full-rank reply has
either zero quartets or
\[
 |S_y|/2^{\operatorname{rank}(J|_{\pi(S_y)})}
 \le 2H/2^{m_h},
\]
by rank-nullity applied to the composition with $\pi$.
On the raw role a large witness has at most
$2D_v/2^{m_h}$ occupied quartets per group, even for its
arbitrary affine translation by the mask. Witnesses with
high dimension below $j_0$ have total occupied volume
at most $2^{d+k+j_0}\le 2^{q-d-1-m_h}\le H/2^{m_h}$.
The last inequality uses the raw scale comparison in
rotations.md. The union endpoints are a subset of the
occupied quartets, and $2D\le(1+1/p)H$ by groups.md
and the definition of the raw scale. Both roles thus
have an integer bound $G_0=4H/2^{m_h}$ on the number
of endpoints in any rotation group. It is an integer
because $H$ is a power of two, $H\ge2^{q-d-1}$,
and the shape tests bound $m_h$.

## Bit accounting

Store $J$ in row order alongside the rotations on each
role, charging $m_h(q-k)$ bits. Only the servers use it.
They read it into transient memory along with the rotation
bank. For address generation, divide the high region word
into four contiguous pieces, each of length at most
$\lceil(q-k)/4\rceil$, allowing empty pieces. Form a transient
table for each piece of the value of $J$ on words with
only that piece nonzero. Its entry at a nonzero word is
the entry with its lowest nonzero bit cleared XOR the
corresponding column of $J$. Thus table construction costs
$O(2^{p/4}\ell^2+\operatorname{poly}(\ell))$ addressed bit
work per component. The tables are discarded after the
reply. A hash uses four addressed lookups and their XOR,
in $O(\ell)$ bit operations. The charged online bound of
proof.md absorbs the table work, since the number of
components is $O(\ell)$ and $\theta>1/4$.
