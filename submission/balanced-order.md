# A deterministic address order with balanced raw occupancy

Keep the 32 prescribed Walsh columns from layouts.md.
For a wide padded trial, let
\[
 K=2^{\lfloor \xi p/2\rfloor},\qquad
 k=\lfloor \xi p/4\rfloor,\qquad
 A^+=\sum_{v\ne0}2^{\mathrm{wt}(c(v))}.
\]
Find the floors by the exact integer comparison
used for $\xi p$ in layouts.md, with the candidate
integer multiplied by two or four as appropriate.
Minimize $KA^-+A^+$ using exact conditional
expectation on the remaining columns.
The unsigned moment expansion for $A^+$ uses
$3/2-(1/2)(-1)^{c_i}$ instead of the plus sign.
All words of the prefix parity space have even
weight, so the same rational multiplier $\kappa$
bounds both initial expectations. Hence
\[
 A^-\le(1+1/K)\kappa\,2^d(3/2)^p,\qquad
 A^+\le(K+1)\kappa\,2^d(3/2)^p.
\]
Both moment score contributions are computed by
the Walsh scoring method of proof.md with the same
complexity. At all trial dimensions $d=\xi p+O(1)$,
\[
 A^-=O(M^\theta),\qquad A^+/M=O(M^{-\xi/2}).
\]
Allow the hash trial if $k\ge1$, $A^-<M$ and
$2^{k-1}A^+<M$. All these tests eventually pass
uniformly over the fixed finite range of offsets
from the floor dimension. Below that threshold
the previous public trials remain available.

We construct $k$ linear hash rows whose restrictions
to every coordinate subspace
$E_v=\{x:x\odot c(v)=0\}$ are independent.
At stage $j<k$, suppose the previous $j$ rows have
independent restrictions. A new uniform binary row
lies in their span on $E_v$ with probability
$2^{j-(p-\mathrm{wt}(c(v)))}$.
The sum over nonzero $v$ starts at $2^j A^+/M<1$.
Fix the bits of the new row in increasing order,
choosing the smaller bit attaining the smaller
conditional expected failure count. To compute
one contribution, restrict to the already fixed
free positions of $E_v$ and test whether those
bits lie in the restricted span of the previous
rows. If inconsistent the contribution is zero.
If consistent with restriction rank $r_0$, the
number of possible full span words matching is
$2^{j-r_0}$, since the previous rows are independent
on all free positions of this $E_v$. Their
distinct remaining values each have probability
$2^{-F}$ to match, where $F$ is the number of
remaining free positions. Exact elimination and
integer arithmetic after clearing denominators
compute each contribution. When all bits are fixed,
the integer number of failures is below one.
Induction yields the claimed rows at total
cost $2^d\operatorname{poly}(p)$, including
all exact arithmetic and linear systems.

The hash rank on one $E_v$ proves global
independence. Complete the rows in canonical
coordinate order to an invertible $p$ by $p$
binary matrix $J$. This acts as a public logical
record ordering on the physical cube, with its
first $k$ bits the hash. Place the $s$ true bits
in that logical order, $b$ per record and with
public zero padding. Interpret any missing
bits in the last record as zero in the digit.
Each $E_v$ projects surjectively onto the high
$k$ bits, and every fiber in every translate has
size $|E_v|/2^k$. The real records lie within
the first $\lceil\lceil s/b\rceil/2^{p-k}\rceil$
whole high-hash buckets. With
\[
 \rho=2^{-k}\lceil\lceil s/b\rceil/2^{p-k}\rceil
       \le s/(bM)+2^{-k}+1/M,
\]
the raw probe count is at most $b\rho A^-$ for
every mask. This is the advertised public integer
raw upper; no maximum over all masks is needed.

The client computes $J^{-1}$ on the logical target
address in polynomial bit work once, then samples
uniform masks in physical coordinates. The raw
list enumerates each $E_v$ by a physical Gray scan.
Whenever bit $t$ toggles, update its logical
address by XOR with the $t$th column of $J$.
Sort and deduplicate the physical addresses with
their $p$-bit logical payloads. This adds $O(p)$
work per entry to the bounds of proof.md. Form
$J(r)$ once per component in polynomial work.
A requested physical sum $r+x$ then has stored
logical position $J(r)+J(x)$, costing $O(p)$
per scanned offset including the lookup and
bit address. The raw role stores only the true
bits in logical order. The client uses the same
addresses to parse the response and reconstruct.
In the earlier setup used for smaller components,
a Gray scan over the entire physical cube applies
the same update and obtains $D$ at
all physical addresses in $O(Mp)$ charged work.
The larger components use the setup in batched-setup.md.
The Walsh layout and masking proof are unchanged.

For power lengths with no padding, the ordinary
prefix code suffices. With padding the factor in
the raw term is $b\rho(1+1/K)=s/M+o(1)$
uniformly for each fixed record size. The
vanishing terms decay as fixed negative powers
of $M$, including the hash bucket error. These
costs apply to all eligible record widths below.
