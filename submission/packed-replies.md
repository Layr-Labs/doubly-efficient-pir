# Packed spectral replies

Use six-width state and addressing, with the joint public
choice below. For groups with
leading level $p\ge38$, role one turns all selected fields
into their canonical residues before sending. It already
reads each touched label and every chosen rank. This adds
no probes. A repaired slot is recovered as before.
Deficient masks still produce an empty spectral reply.

For a width-$w$ head put $Q=2^w+1$, $g=16384$ and
$b_w=\lceil\log_2(Q^g)\rceil$. In each consecutive group of
$g$ canonical residues $a_0,\ldots,a_{g-1}$ in the public reply
order, send the fixed $b_w$ bits of $\sum_i a_i Q^i$.
The client recovers the residues by repeated division by $Q$.
The count $2^{q-d}$ is divisible by $g$: the offsets are at
most 11 for $38\le p<44$ and at most 16 for $p\ge44$. Since $d\le\xi p+1$, this gives $q-d\ge\theta p-12>14$ in the early levels and $q-d\ge\theta p-17>14$ later. This also follows for the
rounded padded dimensions from $2^{d-\xi p}<2$.
These conversions use fixed-width integers because $g,w$
are bounded. They require only fixed-size work per group in
addition to the existing address and copy charges. The packed
bits are transient replies and do not change persistent state.

Use reply price $B'_w=b_w/16384$ with the same left
numerator and potential drop as for probes. For widths
1 through 14, the exact block bit counts $b_w$ are
$$25969,38043,51937,66969,82648,98671,114872,131165,
147503,163864,180236,196614,212995,229378.$$

## Phase selection and certificates

Use phase-certificates.md's explicit common tuples for the
two phase pieces of each affine row. Use the matching
first and successor widths on a wider row. Use its exact tuples
at levels 38 through 43 for width six. Both probe and reply
ceilings there use the same check and dimension and the
same drop. For the single rounded wider padded heads the
two squared reply endpoints are $A(B+2B')^2/(2B)$ and
$A(2B+B')^2/(2B)$, divided by $D^2$.
Before level 38 use the earlier rank wire, priced by the
finite-certificates.md probe cap. For a literal suffix below 384 bits, the coefficient is
$7/2$. At lengths 448 through 451 use the separate literal
price inequality in analytic-six-width.md. The resulting
reply coefficient is $38029/10000$,
before the two common masks.
