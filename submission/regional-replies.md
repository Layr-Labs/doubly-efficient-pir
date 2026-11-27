# Region replies for the main spectral palette

This is an alternative code and spectral reply for a palette
component. The spectral data layout and its exact length are
those in spectral-palette.md. In particular the row index
array, dictionary bases, padded row counts and coefficient
fields do not change. The ordinary block-label reply remains
available. Neither alternative adds a persistent bit.

Write $g=h+k$ for the chunk's frequency dimension and
$m_*=g+\lambda$ for the region's. Let $c_g,c_m$ be the
least positive integers satisfying, respectively,
\[
 H4^{c_g}3^g\ge b8^g,\qquad
 KG4^{c_m}3^{m_*}\ge8^{m_*}.
\]
Try the code only when $c_g\le g$, $c_m\le m_*$,
$c_g\le c_m\le d$, and
$p-d\ge\max(g-c_g,m_*-c_m)$.
The palette region guard already ensures $m_*\le p$.
The lowest $g$ columns are restricted to the first
$c_g$ message coordinates, the next $\lambda$ columns
to the first $c_m$, and the remaining columns are
unrestricted. Use the exact conditional expectation rule
and require $A<M$ as in proof.md.

Let $\chi_g=2^{-c_g}(4/3)^g$ and
$\chi_m=2^{-c_m}(4/3)^{m_*}$.
In the initial expectation, a message nonzero in the
first $c_g$ bits gives the usual mean $3/2$ at every
column. A message zero there but nonzero in the first
$c_m$ bits gives a factor $(4/3)^g$ relative to that
mean, and a message zero in the first $c_m$ bits gives
$(4/3)^{m_*}$. The respective exceptional fractions
are bounded by $2^{-c_g}$ and $2^{-c_m}$ as in
proof.md. Thus the exact chosen code satisfies
\[
 A\le (2^d-1)(3/2)^p(1+\chi_g+\chi_m).
\]
Only another bounded number of column trials is added.
The integer weights in the code search are still products
of at most $p$ factors of bounded numerator and denominator,
so the same integer Walsh minimization and addressed costs
apply.

## Queries, ordering and bit charges

Use the same two uniform mask marginals and the same
rank-drop and raw-offset rules for the selected code.
For a full-rank spectral query set $V=L_y^\perp$ as in
proof.md. Let $U_j$ be the coordinate subspace on the
lowest $j$ frequency bits. The two restricted ranks give
\[
 \dim(V\cap U_g)\ge g-c_g,\qquad
 \dim(V\cap U_{m_*})\ge m_*-c_m .
\]
Compute ordered bases for the nested intersections by
binary elimination, choosing each basis and its extensions
in increasing pivot order. Extend the first to a basis
of $V\cap U_{m_*}$ and then to a basis of $V$. The span
of the final added basis elements yields one representative
per occupied region. Within each region the intermediate
added basis elements give one chunk representative per
occupied chunk. The innermost basis enumerates precisely
the selected frequency indices in that chunk. Enumerate
each of the three lists by binary reflected Gray order
on its ordered basis, adding the representatives from
the outer levels.

For each occupied region, read and send its whole padded
$KGb$-bit row dictionary once, including unused rows.
Then for each occupied chunk in that region read and
send once its $H$-bit row index, followed by its selected
$b$-bit coefficient fields in the stated order. Both index
and dictionary are already part of the spectral server's
state. The client knows the region, chunk and frequency
order from the masks and public code. It can use the
received dictionary as a temporary bank. The chunk index
and the middle $k$ bits of a frequency give the exact
row and within-row block position. Read the label
from that bank and invert deletion coding as before.
No other per-block reply is needed. Each requested
coefficient is read and sent once. Thus the total spectral
probes and spectral reply bits, separately, are bounded by
\[
 V_{\rm region}
   =b2^{p-d}+H2^{p-d-g+c_g}
                    +KGb\,2^{p-d-m_*+c_m}.
\]
The second and third terms use the minimum numbers of terms
in every occupied chunk and region. A rank-deficient query
returns the empty component reply as formerly. Otherwise
the client uses the recovered canonical fields in the same
flat identity. The target-independent uniform marginal masks and local
deterministic reply again prove complete-view privacy.

The dictionary size is polynomial in $\ell$ by the palette
bank guard and the bound on $K$. For the server charge
$O(\ell)$ bit operations per metadata bit read and appended.
Client-work.md gives the charged local client interface
for the same reply. In addition to the
code guards use the region reply only if the sum of the
last two terms in $V_{\rm region}$ is at most $2^{p-d}$,
by exact integer comparison. This gives
$O(2^{p-d}\ell)$ metadata work even with a full address
charge on every metadata bit. Region and chunk counts
are also at most the coefficient count. Each coefficient
field, frequency update and full address cost $O(\ell)$
as in proof.md and addresses.md. In the temporary client
dictionary, local addresses use $O(\log\ell)$ bits and
each label has $b=O(r)$ bits. Local indexing arithmetic and
the explicit label reads therefore cost
$O((\log\ell)^2+b\log\ell)=O(\ell)$ per coefficient.
All these operations count. The client can skip unused
component replies by their known lengths.

## Eventual comparison with the block-label certificate

Define
\[
 e_g=\sqrt{H/b}\,(2/3)^{g/2},\qquad
 e_m=\sqrt{KG}\,(2/3)^{m_*/2}.
\]
For all sufficiently large lengths the integer choices
round up the corresponding positive logarithms.
Then $\chi_g\le e_g$, $\chi_m\le e_m$, and
\[
 (H/b)2^{c_g-g}<2e_g,\qquad
 KG\,2^{c_m-m_*}<2e_m.
\]
These follow by placing $2^{c_g}$ and $2^{c_m}$ within
the factor of two above their defining square roots.
Using $g=b+s$, $k=3s$, and $B_*=2^s$, the old
per-block error scale from proof.md was
$e_{\rm old}=\sqrt{(H+b)/b}\,(2/3)^{h/2}$, so
\[
 \frac{e_g}{e_{\rm old}}\le(2/3)^{3s/2}.
\]
Also $H=O(B_*)$, and $\log_2(KG)=H+k\le2B_*+O(s)$
from spectral-palette.md. Since $m_*\ge4B_*$ and
$2\log_2(3/2)>1$, this gives $e_m\le2^{-\Omega(B_*)}$.
In particular $e_m=o(e_g)$ because $g=O(r)$ and
$B_*$ grows faster than every fixed power of $r$.

The logarithms defining $c_g,c_m$ tend to infinity.
For $c_g$ this follows from $\log_2(H/b)=O(s)=o(g)$.
For $c_m$ use $m_*\ge4B_*$ and
$\log_2(KG)\le2B_*+O(s)$. The latter also gives
$c_m=\Omega(B_*)$ and $c_m=O(B_*+r)$, whereas
$c_g=O(r)$ and $r=o(B_*)$. These ranks are eventually
at most their respective coordinate dimensions and below
$d$ uniformly for the palette components
$p\ge\lceil\ell/2\rceil$. Indeed $m_*=o(\ell)$
and $d=\xi p+O(1)$. The exponent guards follow
from these bounds, $p-d$ linear in $p$, and $g,m_*=o(\ell)$.
The $A<M$ guard follows from the displayed expectation
and $e_g+e_m=o(1)$. The combined metadata guard
also passes because its charge per coefficient is below
$2b(e_g+e_m)=o(1)$.
Thus this candidate is available for every large
palette component.

For the balanced phase $z=2^{d-\xi p}$ the selected
component's exact certificate is at most
\[
 bM^\theta\bigl(z+z^{-1}
                       +3\sqrt2(e_g+e_m)\bigr)
\]
at large lengths, because it is no greater than that of this
candidate. The formerly certified $\sqrt{(H+b)/b}$
charge on every occupied block is thereby replaced by
two smaller terms, whose combined scale is
$O(e_{\rm old}(2/3)^{3s/2})$.
This comparison holds component by component. The leading
coefficient, partition remainder costs and exact storage
allowance are the same as in proof.md.
