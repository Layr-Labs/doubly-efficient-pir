# Short-spill radix chains and eight-digit reads

For a packed primary component of width $b$ put
$Q=2^b-1$ and $X=Q^4$. A region has $2^{2b}$
consecutive digits, split into
$J=2^{2b-2}$ groups of four. Each four-digit group
is combined into $x\in[0,X-1]$ in radix $Q$.
This yields full regions and even $J$ because the
branch requires $b\ge2$ and $p\ge2b$.

Use an integer information carrier in the sense of
Dodis, Pătraşcu and Thorup, *Changing Base Without
Losing Space* (STOC 2010). Here the remainder
has a public low-bit section that the next read
can skip. Define
\[
 k_b=\max(0,2b-4\lceil\log_2(b+1)\rceil),\qquad
 B=2^{k_b},\qquad P=2^{2b-k_b/2}.
\]
Both $k_b$ and its half are integers. Start
$Y_0=1$, $y_0=0$. For $j=1,\ldots,J$ define
\[
 \begin{aligned}
 l_j&=k_b+\lceil\log_2(PY_{j-1})\rceil,\\
 c_j&=\left\lfloor 2^{l_j-k_b}/Y_{j-1}\right\rfloor,\qquad
 C_j=Bc_j,\quad Y_j=\lceil X/C_j\rceil .
 \end{aligned}
\]
Store $m_j=C_jy_{j-1}+(x_j\bmod C_j)$ in $l_j$ bits
and propagate $y_j=\lfloor x_j/C_j\rfloor$.
The stored field fits because
$Y_{j-1}C_j\le2^{l_j}$ and the propagated value is
in $[0,Y_j-1]$. Append the final spill $y_J$ in
$\lceil\log_2Y_J\rceil$ bits. All exact strides and
partial offsets are public. In particular
$B_{\rm chain}=\sum_j l_j+\lceil\log_2Y_J\rceil$
is the same for every full region of this width.

## Read two successive groups

A requested aligned eight-digit block consists of
groups $j,j+1$ with $j$ odd. Read both fields
$m_j,m_{j+1}$ in full. If there is a next group,
read just the upper $l_{j+2}-k_b$ bits of $m_{j+2}$.
The lower $k_b$ bits are not probed. The field
identity gives
\[
 y_{j+1}=\left\lfloor
      \left\lfloor m_{j+2}/B\right\rfloor/c_{j+2}
                   \right\rfloor .
\]
If $j+1=J$, read the final spill instead.
Also $y_j=\lfloor m_{j+1}/C_{j+1}\rfloor$.
Use $x_i=C_i y_i+(m_i\bmod C_i)$ for $i=j,j+1$,
then extract all eight radix-$Q$ digits. Explicit
short division, multiplication and addition on
$O(b)$ bits cost $O(b^2)$ per block.

We have $P\le c_j<2P$ and $Y_j\le P$, using
$X<B P^2=2^{4b}$. Thus $l_j\le 4b$,
the final spill width is at most $\log_2 P$,
and the extra read has width at most $4b-k_b$
including at the last block. An entire eight-digit
block is decoded using at most
\[
                 12b-k_b=10b+O(\log b)
\]
persistent bit probes, including repeated reads
made by different blocks. This is
$(5/4)b+O(\log b)$ per digit in a requested block.
The network reply contains exactly eight
$b$-bit digits in the public query order.

## Entropy and charged arithmetic

The redundancy of one group step is
\[
 l_j+\log_2Y_j-\log_2Y_{j-1}-\log_2X
  =\log_2\frac{2^{l_j-k_b}}{Y_{j-1}c_j}
        +\log_2\frac{C_jY_j}{X}.
\]
The ratios are at most $1+1/c_j$ and $1+C_j/X$.
Since $Q\ge2^{b-1}$,
$X\ge 2^{4b}/16=BP^2/16$ and $C_j<2BP$,
so the redundancy is $O(1/P)$.
The step bounds telescope and final spill rounding
loses at most one bit per region. At all sufficiently
large widths $P=2^b 2^{2\lceil\log_2(b+1)\rceil}$,
so the exact stored length for $M$ digits is
\[
 M\log_2Q+O\left(\frac{M}{2^b(b+1)^2}+M2^{-2b}\right).
\]
The same big-O bound holds by increasing its constant
for finitely many other widths. The length is at least
$M\log_2Q$ by injectivity on arbitrary digit arrays.

For each width, compute the entire schedule and
offsets in $\operatorname{poly}(\ell)$ bit work, since
$b=O(\log\ell)$. Keep it in transient local tables
using padded cells and $O(\log\ell)$-bit local indices.
A digit's region and aligned block ordinal use
shifts and masks. An online block forms at most
three full addresses using the polynomial public
stride construction of addresses.md and local
schedule offsets. The extra high field starts at
the public offset $k_b$ into the next field.
Addressing, transfer and arithmetic cost $O(\ell)$
bit operations per block. All tables and strides
depend only on public sizes and are charged.
There are no persistent probes for the schedule.

Setup streams the short input digit fields from
charged global pages into local counters, encodes
groups in order with their preceding spill, and
writes each region to charged output pages. A local
address has $O(\log\ell)$ bits. Schoolbook arithmetic
and indexed copies cost $O(b^2+b\log\ell)$ per group,
and whole input and output pages cost
$O(n+\ell^2)$ including addresses. Local and setup
schedule work therefore cost
$O(n(\log\ell)^2+\operatorname{poly}(\ell))$,
subleading to $n\ell/\log\ell$.
