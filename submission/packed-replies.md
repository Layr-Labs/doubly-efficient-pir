# Packed spectral replies

Use six-width state and addressing, with the joint public
choice below. For groups with
leading level $p\ge38$, role one turns all selected fields
into their canonical residues before sending. It already
reads each touched label and every chosen rank. This adds
no probes. A repaired slot is recovered as before.
Deficient masks still produce an empty spectral reply.

For a width-$w$ head put $Q=2^w+1$, $g=1024$ and
$b_w=\lceil\log_2(Q^g)\rceil$. In each consecutive group of
$g$ canonical residues $a_0,\ldots,a_{g-1}$ in the public reply
order, send the fixed $b_w$ bits of $\sum_i a_i Q^i$.
The client recovers the residues by repeated division by $Q$.
The count $2^{q-d}$ is divisible by $g$: the offsets are at
most 11 and $d<\xi p+1$ or equals $\lfloor\xi p\rfloor+1$,
so $q-d\ge\theta p-12>10$. This also follows for the
rounded padded dimensions from $2^{d-\xi p}<2$.
These conversions use fixed-width integers because $g,w$
are bounded. They require only fixed-size work per group in
addition to the existing address and copy charges. The packed
bits are transient replies and do not change persistent state.

Use reply price $B'_w=b_w/1024$ with the same left
numerator and potential drop as for probes. For widths
1 through 14, the exact block bit counts $b_w$ are
$$1624,2378,3247,4186,5166,6167,7180,8198,9219,10242,
11265,12289,13313,14337.$$

## Joint public choice

For every affine-phase group, enumerate the allowed layout
and the product of its heads' allowed check and dimension
choices. A choice with lower-drop bound $D$, summed probe
numerator $at+b$, and summed reply numerator $at+c$ is
eligible precisely when
\[
 (at+b)^2\le(38966D/10000)^2t,\qquad
 (at+c)^2\le(3803D/1000)^2t .
\]
The reply intercept uses $B'_w$ and the same dimension.
Choose the first eligible layout, then its first eligible
tuple of checks and dimensions in listed order and increasing
dimension. This is an exact public rational comparison.
The syndrome still minimizes the physical probe charge.

For each row, a single tuple per interval below certifies
both inequalities. Its positive affine numerator divided
by $\sqrt t$ is convex in $\log t$. Thus at each pair of
adjacent endpoints it suffices to check that the same tuple
passes both endpoint tests. The endpoints are $1/4,s/32768,1$.
To reproduce the certificate, enumerate the tuples described
above and test the two pairs of endpoints separately. The
following $s$ values are in the row orders of the width-six
chart and the wider real/paired chart.

| Chart | Successive split numerators $s$ |
|:---|:---|
| Width six | 12672,12749,12761,12695,14768,12484,12483,12500,12501,12767,12485,12605,12483,12483,12496,12484,12503,12538,12607,12624,12744,13337,13326,13280 |
| Wider real or paired | 17005,18380,17770,17937,17668,17136,17143,16729,16838,17042,17186 |

For widths six at levels 38 through 43, use the filtered
choices at the exact phase, checking the two inequalities
for each of the 24 rows at each of those six phases.
Every row has an eligible tuple. For all wider single
padded heads retain the rounded rule. Their squared probe
price is bounded by $9AB/2$ before dividing by $D^2$.
The two squared reply endpoints are
$A(B+2B')^2/(2B)$ and $A(2B+B')^2/(2B)$, giving
largest upward reply coefficient 365838 in units $10^{-5}$.

Below level 38, keep the earlier replies and charge their
probe bounds, whose largest exact group coefficient is
369808 in the same units. The literal suffix pays $7/2$.
Thus total communication is at most $(3803/1000)n^\theta+2q_*$,
with literal-only cost $n$ below 384. All available layouts
pay their state allowance separately. Testing their fixed
finite menu with phase integers of $O(\ell)$ bits adds
polynomial public work per group to the existing accounting.
