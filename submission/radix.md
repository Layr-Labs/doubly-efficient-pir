# Short-spill radix chains and wide contiguous reads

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

## Read one aligned batch

The public batch size is $B_{\rm batch}=2^h$ digits,
with $3\le h\le2b$. Thus every batch consists of an
integer number of four-digit groups and is fully
contained in one region. Let its first and last group
indices be $j$ and $j'$. Read the contiguous span of
all complete fields $m_j,\ldots,m_{j'}$ as one
addressed word. If there is a successor group, read
only its upper $l_{j'+1}-k_b$ bits, starting at its
public low-part boundary. Otherwise read the final
spill. The quotient
$\lfloor\lfloor m_{i+1}/B\rfloor/c_{i+1}\rfloor$
determines $y_i$ for all $j\le i\le j'$
except at a final spill. Use the exact identity
$x_i=C_i y_i+(m_i\bmod C_i)$ and extract the
four radix-$Q$ digits of each group.

We have $P\le c_j<2P$ and $Y_j\le P$, by
$X<BP^2=2^{4b}$. Hence $l_j\le4b$, and the
last extra field uses at most $4b-k_b$ bits.
The full contiguous batch uses at most
$b B_{\rm batch}+4b$ persistent bit probes,
counting all reads including repeats across batches.
This total is at most $\ell$ by the public guard,
so both addressed transfers are short enough for
the full address plus payload charge $O(\ell)$.
Each reply sends $b B_{\rm batch}$ decoded bits.

For local decoding, generate a temporary table for
each actual width $b$. Its key consists of $O(b)$
bits giving the two short fields needed for a group
and the short scheduled divisors $C_i,c_{i+1}$
or a terminal-spill indicator. Its output consists
of the four $b$-bit digits. Enumerate all padded
bit patterns, use exact schoolbook arithmetic, and
write a fixed-size entry for each. Invalid patterns
can return zero. The number and generation charge
of entries are $2^{O(b)}\operatorname{poly}(b)
=\operatorname{poly}(\ell)$, including addressed
writes. The table is built from public sizes for
each query, not preprocessed into persistent state.
Every local key and entry has $O(b)$ bits, and
temporary padded addresses have $O(\log\ell)$ bits.
Copy the global transfers into one local bank.
Read its group fields by schedule offsets and
apply the table, charging $O(b+\log\ell)$ bit work
per group, including temporary lookups and copying.
The whole local decoding, addressing and response
transfer take $O(\ell+B_{\rm batch}(b+\log\ell))
=O(\ell)$ bit work.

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
The region and aligned batch ordinals use shifts
and masks. The schedule offset locates the full
contiguous batch and its optional high successor
field or terminal spill. Compute each full global
address using addresses.md and the exact public
region stride. All data transfers include the
address and every bit transferred. All schedules,
tables and strides are public temporary structures
with their generation charged.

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
