# Budgeted exact counts and local union certificates

Use prefix-rank-counts.md pivots, ranks and $h_* =\lfloor\sqrt p\rfloor$.
Easy bins have public counts. For other bins join all low columns
to the high-prefix span. If rank is below $d$, the bin is full in $E$:
count $2^q$, within-bin rank its low ordinal. Remove full bins.
Of the $B$ remaining above-threshold bins enumerate the first
$K=\min(B,\lfloor2^{\lfloor25p/32\rfloor}/2^q\rfloor)$ by prefix order.
Use raw-histogram.md low-ordinal rank tests to count. This costs
$2^{\lfloor25p/32\rfloor}\operatorname{poly}(\ell)$ per component.
For $B'=B-K>0$ send $p$-bit total then $B'$ exact $(q+1)$-bit
counts in prefix order, header $H'=p+(q+1)B'$. If $B'=0$,
$Z=|E|$ is public with no header. All choices precede database reads.

## Upper counts for the transmitted bins

For each transmitted bin let $R$ be the span
of the selected high-prefix columns and let
$k=d-\dim R$. A nonzero vector $v\in R^\perp$
is a possible witness for an offset in this
bin. Its allowed low offsets have zeros at
the low columns with nonzero inner product
against $v$. With $w_v$ such columns, the
repeated volume of the bin is
\[
       A_{\rm bin}=\sum_{v\in R^\perp\setminus\{0\}}2^{q-w_v}.
\]
Enumerate these vectors in a public basis of
$R^\perp$ with addresses charged. A low word
of weight $j$ has selected-column rank at
most $j$ in the quotient, so for $j\le k-2$
it is counted at least $2^{k-j}-1$ times.
Therefore the local distinct count is at most
\[
 Z_{\rm bin}^{+}
   =\min\left(2^q, A_{\rm bin}
        -\sum_{j=0}^{k-2}(2^{k-j}-2)\binom qj\right).
\]
Use an empty sum when $k<2$. This bound uses
no knowledge of the database or target. The
sum of exact easy, full and enumerated counts and
the transmitted-bin upper counts bounds
$Z=|E|$. In the transmitted-bin case let
$Z^+$ be the minimum of this sum and the
earlier $A-D_*$ bound from raw-histogram.md.
Then use the distinct format with raw
certificate $R_{\rm raw}=bZ^++H'$ when
$R_{\rm raw}\le bA$.
Otherwise use the repeated witness format
with its earlier $bA$ certificate.

When all counts are exact, use the distinct
format with raw certificate $bZ$. Otherwise
its certificate cannot exceed the earlier
hard-bin certificate because $Z^+\le A-D_*$
and $H'\le H_{\rm rank}$. Consequently a case
that previously used the hard-bin format
still passes its guard. In every case the
new public raw bill is no larger and
the prior duplicate-savings bound holds
at large dimensions.

At $p=27,d=6$, the previous pivot bound
gives $B\le64$. Here $q=15$ and
$\lfloor25p/32\rfloor=21$, so all at most
64 hard bins are enumerated under the budget.
This gives an exact public raw certificate
with no wire header for all full-rank
generators of these dimensions.

## Use of counts and charged work

Keep distinct field order, addresses, reads and two-field radix tags.
Use the header iff present. The client processes bin counts in order
and uses previous local rank positions, or counts needed ranks during
enumeration. Unused components take public totals or header totals.
Charge consumed bits and gaps as before.

At most $2^a$ bins and $2^d$ witnesses each give upper-count work
$O(2^{a+d}\operatorname{poly}(\ell))$, exponent $7/16+\xi<\theta$.
Easy/full counts retain $11/16+o(1)$. Enumeration
$25/32<\theta$ by $3^{16}>2^{25}$, and hard positions $\xi+9/16<\theta$.
Thus planning and positions over all public trials remain lower-order.
Keep states, query distribution and recovery unchanged.
