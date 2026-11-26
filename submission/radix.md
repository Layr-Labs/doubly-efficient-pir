# Short-spill radix chains for contiguous quartet reads

For a packed primary component of width $b$ put
$Q=2^b-1$ and $X=Q^4$. A region has $2^{2b}$
consecutive digits, split into
$J=2^{2b-2}$ groups of four. Each four-digit group
is combined into $x\in[0,X-1]$ in radix $Q$.
This yields full regions because the
branch requires $b\ge2$ and $p\ge2b$.

For the raw array only, write $k=2b-2$ and
order the $2^k$ quartets within each region by
their logical low ordinal $G(j)=j\mathbin{\oplus}(j\gg1)$,
for physical index $j=0,\dots,2^k-1$. The high
region bits and the low position within a quartet
are unchanged. Thus given a logical quartet ordinal,
keep its high bits and invert $G$ on the low $k$
bits. The inverse is a suffix XOR computed by a
single high-to-low bit traversal. The order for the
spectral array is ordinary binary order. Both arrays
use exactly the same public schedule and lengths as
before, because the schedule depends only on the
region size and ring width.

Use an integer information carrier in the sense of
Dodis, Pătraşcu and Thorup, *Changing Base Without
Losing Space* (STOC 2010). Here the remainder
has a public low-bit section that the next read
can skip. Define
\[
 s_b=\lceil b/I_4(b+1)\rceil,\qquad k_b=2(b-s_b),\qquad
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

Both roles store rotated field encodings of the
same lengths. They use the quotient-preserving
inversion of rotations.md before extracting an
ordinary remainder. The following standard reads
describe the reference layout for initial setup.
The final raw run decoder and spectral quartet
decoder use the short prefixes in raw-rotations.md
and rotations.md.

## Read a single quartet

For an aligned quartet $j$, read all $l_j$ bits of
$m_j$. If $j<J$ read only the upper
$l_{j+1}-k_b$ bits of $m_{j+1}$. The field identity
gives
\[
 y_j=\left\lfloor
          \left\lfloor m_{j+1}/B\right\rfloor/c_{j+1}
             \right\rfloor.
\]
If $j=J$, read the final spill instead. Reconstruct
$x_j=C_j y_j+(m_j\bmod C_j)$ and extract its four
radix-$Q$ digits. Short division, multiplication
and addition on $O(b)$ bits cost $O(b^2)$ per quartet.

We have $P\le c_j<2P$ and $Y_j\le P$, using
$X<B P^2=2^{4b}$. Thus $l_j\le4b$,
the final spill width is at most $\log_2 P$ and
the high part of a successor field has width at
most $4b-k_b$. One quartet uses at most
$8b-k_b=6b+2s_b$ persistent bit probes,
including repeated reads for distinct quartets.
Send only the requested digits, in the sorted-offset
or high-Gray order specified by proof.md.

## Read a contiguous run

For a run of $h$ requested quartets in one
region, read the $h$ full fields in order. A
full field after the first supplies its predecessor's
spill by division by its own $C_j$. Read the upper
part of the field after the run, or the terminal spill,
once for the run's last quartet. The decoded quartets
can be streamed by keeping one preceding field and
its successor in transient memory.
The total persistent cost is at most
\[
 4bh+4b-k_b=4bh+2b+2s_b
\]
including repeats across different runs. A transfer
or the local arithmetic for each field costs $O(\ell)$
charged bit work. A run takes $O((h+1)\ell)$ work,
and runs are formed separately inside each region.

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
loses at most one bit per region. Here $P=2^{b+s_b}$ exactly,
so the stored length for $M$ digits is
\[
 M\log_2Q+O\left(M2^{-b-s_b}+M2^{-2b}\right).
\]
The length is at least
$M\log_2Q$ by injectivity on arbitrary digit arrays.

For each width, compute the entire schedule and
offsets in $\operatorname{poly}(\ell)$ bit work, since
$b=O(\log\ell)$. Keep it in transient local tables
using padded cells and $O(\log\ell)$-bit local indices.
A digit's region and aligned quartet ordinal use
shifts and masks. A quartet on either role
forms at most three full addresses using the
polynomial public stride construction of addresses.md and local
schedule offsets. The extra high field starts at
the public offset $k_b$ into the next field.
Addressing, transfer and arithmetic cost $O(\ell)$
bit operations per group. All tables and strides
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
