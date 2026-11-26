# Exact-length local radix chains

For a packed primary component of width $b$ put
$Q=2^b-1$, $X=Q^3$ and $A=2^{\lceil3b/2\rceil}$.
Each consecutive region of $2^{2b}$ digits contains
$J=(2^{2b}-1)/3$ full groups of three and one trailing
digit, since $2^{2b}$ is one modulo three.
Combine each three-digit group into an integer
$x\in[0,X-1]$ in radix $Q$. Pack the $J$ groups as one
independent chain and append the trailing digit in
$b$ bits. Every region is full by the $p\ge2b$ guard.

The representation uses the information-carrier
idea of Dodis, Pătraşcu and Thorup, *Changing Base
Without Losing Space* (STOC 2010), with the following
fully specified local schedule. Put $Y_0=1$ and
$y_0=0$. For $j=1,\ldots,J$ compute the public integers
\[
 l_j=\lceil\log_2(A Y_{j-1})\rceil,\qquad
 C_j=\big\lfloor 2^{l_j}/Y_{j-1}\big\rfloor,\qquad
 Y_j=\lceil X/C_j\rceil.
\]
Use exact bit lengths to compute the ceiling logarithms.
For group value $x_j$ store
\[
       m_j=C_j y_{j-1}+(x_j\bmod C_j)
\]
in $l_j$ bits and propagate $y_j=\lfloor x_j/C_j\rfloor$.
The stored value satisfies $m_j<Y_{j-1}C_j\le2^{l_j}$,
and the propagated value is in $[0,Y_j-1]$. Append
$y_J$ in $\lceil\log_2Y_J\rceil$ bits, then append
the trailing digit. All regions have the same stride
\[
       B_{\rm chain}=\sum_{j=1}^J l_j+\lceil\log_2Y_J\rceil+b.
\]

To retrieve group $j$, read $m_j$ and either
$m_{j+1}$ or the final spill if $j=J$. In the former
case compute $y_j=\lfloor m_{j+1}/C_{j+1}\rfloor$.
Then
\[
       x_j=C_j y_j+(m_j\bmod C_j).
\]
Divide by the appropriate power of $Q$ and reduce
modulo $Q$ to retrieve the requested ring digit.
The power only ranges from $Q^0$ through $Q^2$.
Read the trailing digit directly when requested.
No other packed field is needed for any digit.

The public integers have $A\le C_j<2A$ and
$1\le Y_j\le A$ because $X<A^2$. Therefore
$l_j\le3b+1$ and the final spill uses at most
$\lceil3b/2\rceil$ bits. Retrieval reads at most $6b+2$ persistent data
bits per digit, including any repeated reads. All
arithmetic on the short decoded values uses
$O(b^2)$ bit operations by schoolbook division or
multiplication and ripple additions.

## Space and charged addresses

The step redundancy measured against logarithmic
alphabet sizes is
\[
 l_j+\log_2Y_j-\log_2Y_{j-1}-\log_2X
   =\log_2\frac{2^{l_j}}{Y_{j-1}C_j}
      +\log_2\frac{C_jY_j}{X}.
\]
The first factor is below $1+1/C_j$ by the floor
definition. The second is at most $1+C_j/X$
by the ceiling definition. Since $X\ge A^2/16$,
both logarithms together are $O(1/A)$ uniformly.
The chain telescopes, with less than one extra bit
of rounding in the final spill. The explicit trailing
digit costs $\delta_b=b-\log_2Q$ additional bits
per $2^{2b}$ digits. Across $M$ digits the length
is at most
$M\log_2Q+O(M/A+M(b+1)2^{-2b})
 =M\log_2Q+O(M2^{-3b/2})$.
The retrieval algorithm gives an injection on all
possible digit arrays, so the exact stored length
is at least $M\log_2Q$. The claimed space estimate
thus also holds as an equality up to that error.

Every $b$ is $O(\log\ell)$. For each width, compute
the schedule and its partial sums once in
$\operatorname{poly}(\ell)$ charged bit operations.
Temporary schedule fields and their padded indexed
directories are polynomial in $\ell$ with
$O(\log\ell)$-bit local addresses. A digit's chain,
group and within-group positions follow by shifts, masks
and division by three on an $O(b)$-bit local ordinal. Its primary address uses the public
stride $B_{\rm chain}$, at most polynomial in
$\ell$, and the schedule offset. Use addresses.md
for the stride product and include its temporary
table generation. The file and field bases are
$O(\ell)$ bits in all kept layouts. The packed
decoding and its addresses therefore cost
$O(\ell+b^2)=O(\ell)$ bit operations per digit.
The schedule and multiplication directories are
transient and depend only on public parameters.

Setup computes each $x_j$ by repeated addition and
multiplication on $O(b)$-bit values, updates the
chain spill and writes its bit string in order.
Input and output use charged contiguous global
$\ell$-bit pages. Inside their local buffers,
indices are $O(\log\ell)$ bits and a field of
$O(b)$ bits can cross at most one boundary for
large $n$. The paid operations sum to
$O(n(\log\ell)^2+\operatorname{poly}(\ell))$:
bound short arithmetic and local transfers by
$O(b^2+b\log\ell)$ per group, and global full
pages by $O(n+\ell^2)$. This is subleading to
$n\ell/\log\ell$. The same sequential packing
applies to the recoded input and the canonical
Walsh coefficients after the transform.
