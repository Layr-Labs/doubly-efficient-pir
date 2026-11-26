# Selective-spill carrier chains for two packed digit arrays

For an ordinary packed component use modulus $Q=2^b-1$.
At role zero use groups of $g=4$ consecutive raw ring
digits. At role one use groups of $g=3$ consecutive
Walsh digits. At either role split the sequence into
regions of $2^{2b}$ digits. In a region take
$J=\lfloor 2^{2b}/g\rfloor$ groups, and at role one append
the remaining single final digit in $b$ bits. There is
no remaining digit at role zero. The size $2^{2b}$ is
one modulo three and divisible by four for $b\ge2$.
The branch's public $p\ge2b$ guard ensures full regions.

For either group size combine the $g$ digits into an
integer $x_j\in[0,X-1]$ in radix $Q$, with $X=Q^g$.
Use a local instance of the information-carrier method
of Dodis, Pătraşcu and Thorup, *Changing Base Without
Losing Space* (STOC 2010), with an explicit low part of
the remainder. Set the public integers
\[
 k=\max(0,(g-2)b-4\lceil\log_2(b+1)\rceil),\qquad
 B=2^k,\qquad P=2^{\lceil(gb-k)/2\rceil}.
\]
Start $Y_0=1$ and $y_0=0$. For $j=1,\ldots,J$ use
\[
 l_j=k+\lceil\log_2(PY_{j-1})\rceil,\qquad
 c_j=\left\lfloor 2^{l_j-k}/Y_{j-1}\right\rfloor,\quad
 C_j=Bc_j,\quad Y_j=\lceil X/C_j\rceil.
\]
Write $m_j=C_jy_{j-1}+(x_j\bmod C_j)$ in $l_j$ bits
and propagate $y_j=\lfloor x_j/C_j\rfloor$.
These widths suffice because
$Y_{j-1}C_j\le 2^{l_j}$ and $y_j<Y_j$.
Append the final spill in $\lceil\log_2Y_J\rceil$ bits,
then the final literal digit if $g=3$. The exact
stride and the within-region offsets depend only on
$b$ and the role's group size.

To retrieve data from group $j$, read all $l_j$ bits
of $m_j$. If $j<J$, read only the high $l_{j+1}-k$
bits of $m_{j+1}$ and divide the high integer by
$c_{j+1}$ to get $y_j$. This is valid because
$C_{j+1}=B c_{j+1}$ and the omitted portion is exactly
the low $k$ bits. If $j=J$ read the final spill instead.
With $y_j$ known compute $x_j=C_jy_j+(m_j\bmod C_j)$
and extract any of its $g$ values by exact division
and reduction modulo $Q$. The optional trailing digit
is read in its literal field. Short arithmetic takes
$O(b^2)$ charged bit operations.

For either role, $P\le c_j<2P$ and $Y_j\le P$, as
$X<B P^2$ and $X/C_j<P$. Thus $l_j\le gb+1$.
The high field width, or final-spill width, is at most
$gb+1-k=2b+O(\log b)$, including the finitely many
widths before $k>0$. Role zero reads one whole quartet
with at most $6b+O(\log b)$ persistent bit probes.
It sends only the requested digits from that group.
Role one recovers one requested digit with at most
$5b+O(\log b)$ probes, counting repeated field reads.
The literal tail satisfies the same bound.

The log-size redundancy of one step is
\[
 l_j+\log_2Y_j-\log_2Y_{j-1}-\log_2X
 =\log_2\frac{2^{l_j-k}}{Y_{j-1}c_j}
   +\log_2\frac{C_jY_j}{X}.
\]
The two ratios are at most $1+1/c_j$ and $1+C_j/X$.
We have $X\ge B P^2/32$ since $g\le4$ and
$B P^2\le2^{gb+1}$, and $C_j<2BP$.
Both rounding terms are therefore $O(1/P)$.
Telescope over the region and add final spill rounding
and the optional literal tail. The total $M$-digit
state size on either role is
\[
 M\log_2 Q+O\left(\frac{M}{2^b(b+1)^2}+M(b+1)2^{-2b}\right).
\]
Indeed $P\ge2^b(b+1)^2$ eventually by the choice of
$k$, and there are $M2^{-2b}$ regions. Finite widths
are covered by enlarging the constant. Injectivity on
all possible ring digit sequences gives the matching
lower bound $M\log_2Q$ on the fixed length.

The public schedules and guard arithmetic take
$\operatorname{poly}(\ell)$ bit operations since
$b=O(\log\ell)$. Use padded indexed temporary fields
with $O(\log\ell)$-bit local indices. Region ordinals
are obtained by shifts, and local group positions by
short division by three or shifts. The polynomial
public strides, offset bank, auxiliary base and bit
selects are charged as in addresses.md. Full addresses
take $O(\ell)$ work per decoded group or digit.
No public table is persistent data.

Setup processes the canonical or raw digit arrays
in charged contiguous pages, computing all group
fields and spills by short arithmetic in order.
Temporary input, output and schedules use local
$O(\log\ell)$-bit cursor and field indices.
Each group costs $O(b^2+b\log\ell)$ for local
arithmetic and copying, while charged global pages
cost $O(n+\ell^2)$. Total extra setup is
$O(n(\log\ell)^2+\operatorname{poly}(\ell))$,
subleading to the grouped transform cost.
