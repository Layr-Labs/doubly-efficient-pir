# Budgeted exact counts

Use prefix-rank-counts.md pivots, ranks and $h_*=\lfloor\sqrt p\rfloor$.
Easy counts are public. A bin with rank $<d$ after adjoining all low
columns to its high span is full: count $2^q$, rank its low ordinal.
Of remaining $B$ hard bins enumerate first
$K=\min(B,\lfloor2^{\lfloor25p/32\rfloor}/2^q\rfloor)$ by prefix,
using raw-histogram.md low-ordinal tests.
For $B'=B-K>0$ send $p$-bit total and $B'$ exact $(q+1)$-bit counts
in prefix order, $H'=p+(q+1)B'$. Otherwise $Z=|E|$ is public, $H'=0$.

For transmitted bin high span $R$, $k=d-\dim R$, enumerate nonzero
$v\in R^\perp$ in public basis with addresses. Witness $v$ forces zeros
at $w_v$ low columns of nonzero inner product. Repeated volume
$A_{\rm bin}=\sum_v2^{q-w_v}$. Low weight $j$ gives quotient rank
$\le j$, hence multiplicity $\ge2^{k-j}-1$ for $j\le k-2$. Thus
\[
Z_{\rm bin}^+=\min(2^q,A_{\rm bin}-\sum_{j=0}^{k-2}(2^{k-j}-2)\binom qj).
\]
Empty sum for $k<2$. Public $Z^+$ is the minimum of $A-D_*$
(raw-histogram.md) and the sum of exact and upper bin counts.
With header, use distinct bill $bZ^++H'$ iff $\le bA$, else
repeated $bA$. Without header use distinct $bZ$.
$Z^+\le A-D_*$ and $H'\le H_{\rm rank}$ preserve earlier
format eligibility and savings. At $(p,d)=(27,6)$ the pivot
bound $B\le64$ and $q=15$ give $K=B$ since $\lfloor25p/32\rfloor=21$.

Keep distinct field order, addresses, reads and two-field radix tags.
Process counts in order with old rank positions or count during
enumeration. For unused components use public/header totals.
Charge consumed bits and gaps. Upper counts cost
$O(2^{a+d}\operatorname{poly}(\ell))$, exponent $7/16+\xi<\theta$.
Easy/full retain $11/16+o(1)$, enumeration costs
$2^{\lfloor25p/32\rfloor}\operatorname{poly}(\ell)$ per component
with $25/32<\theta$ by $3^{16}>2^{25}$; hard positions $\xi+9/16<\theta$.
All public trials remain lower-order. States, queries and recovery as before.
