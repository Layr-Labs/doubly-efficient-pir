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
 q+2m_h-2(q-d-k)\le-2,\qquad
 d+2m_h-2j_0\le-2 .
 \end{gathered}
\]
These comparisons are on integers. They eventually hold
uniformly in the packed component range $p\ge\lceil\ell/2\rceil$:
$k,m_h=O(\log\ell)$, $q=p-2$, and $d=\xi p+O(1)$
with $\xi<1/4$. The first two follow respectively
from $1-\xi>0$ and $1-2\xi-1/4>0$.
The last two initial exponents decrease linearly
since $2(1-\xi)>1$ and $2(1/4)>\xi$.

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

## Deterministic choice with exact dyadic arithmetic

First take all bits of $J$ independent and uniform. For each
listed space count the ordered pairs of independent output
dual vectors that annihilate $J(W)$. An independent pair
gives two independent uniform linear forms on $W$,
so its expected contribution is $2^{-2\dim W}$.
The sum over all listed spaces has expectation at most
\[
 2^{q+2m_h-2(q-d-k)}+2^{d+2m_h-2j_0}\le\tfrac12.
\]
Choose the bits of $J$ in row order, minimizing the
conditional expected sum and breaking ties by zero.
Its final value is a nonnegative integer below one,
so the desired rank condition holds on every space.

Compute this conditional expectation without listing the
ordered pairs. For dimension $D=\dim W$, let $\Phi_D(j,a)$
be the expected final ordered pair count when $j$ rows
are fixed and their restrictions have rank $a$.
At $j=m_h$ the count is
$(2^{m_h-a}-1)(2^{m_h-a}-2)$, zero if $m_h-a=0$ or $1$.
An additional entirely uniform row restricts uniformly
to the $D$-dimensional dual of $W$. It keeps rank $a$
with probability $2^{a-D}$, and otherwise increases it
to $a+1$, which gives a backward recurrence. The
increment branch is omitted at $a=D$.

If the next row is partly assigned, its restriction modulo
the span of the completed rows is uniform on a translated
linear subspace. The translation is the restriction of
the fixed part and the subspace is spanned by the restrictions
of the coordinate forms in the remaining positions. In the
quotient compute its dimension $e$ and membership of zero
by elimination. The probability of keeping rank $a$ is
$2^{-e}$ if zero belongs and zero otherwise. The two
corresponding values of $\Phi_D(j+1,\cdot)$ give the exact
conditional expectation for this space. When the trial bit
completes a row, treat it as completed before applying the
recurrence.

All conditional probabilities can use the common dyadic
denominator $2^{m_h(q-k)}$, the number of full bit assignments;
the same denominator works for each conditional distribution
since the number of still free bits never increases.
The summed objectives have $O(\ell^2)$ bits.
Precompute the recurrence for all possible $D,j,a$ in
$\operatorname{poly}(\ell)$ bit work. At every trial,
compute or load a basis for each space on the list.
Masked kernel elimination, projection and quotient rank
tests use a constant number of eliminations on matrices
with $O(\ell)$ rows and columns. Even charging a full
$O(\ell)$-bit address per bit access gives
$O(\ell^4)$ work per space. The dyadic combination and
rescaling add $O(\ell^4)$ with schoolbook operations.
There are $O(\ell^2)$ bit trials and $O(2^q)$ spaces,
so $O(2^q\ell^{10}+\operatorname{poly}(\ell))$ bounds
hash construction. The additive table work uses a fixed
polynomial in $\ell$.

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
