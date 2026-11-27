# Budgeted exact counts and local union certificates

Use the public pivot order, bin ranks and threshold
$h_* = \lfloor\sqrt p\rfloor$ of prefix-rank-counts.md.
Every easy bin still has a public exact count.
For each other bin, test the span obtained by
adding all low columns to the high-prefix span. If that span
has rank below $d$, the entire bin is in $E$.
Its count is $2^q$ and every within-bin rank
is its low ordinal. Set these full bins aside.
Let $B$ be the number of remaining bins with
quotient dimension above the threshold. Take the first
\[
 K=\min\bigl(B,\lfloor 2^{\lfloor25p/32\rfloor}/2^q\rfloor\bigr)
\]
such bins in increasing prefix order. Compute
their exact counts by enumerating their low
ordinal choices and checking the restricted
generator rank, as in raw-histogram.md.
Call these bins enumerated. The enumeration
cost is at most $2^{\lfloor25p/32\rfloor}\operatorname{poly}(\ell)$
per component, and the selection depends only
on the public generator and dimensions.

Let $B'=B-K$ be the number of transmitted bins.
When $B'>0$, send the $p$-bit total followed by
the $B'$ exact bin counts in increasing prefix
order, using $q+1$ bits per count. Its header is
$H'=p+(q+1)B'$. If $B'=0$ the public exact
counts sum to the exact total $Z=|E|$ and the
reply sends no header. All roles know the set
of transmitted bin prefixes before receiving
or reading any database values.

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

The server returns the same distinct field
order, with the header above when present.
Raw data reads, original addresses, and
the two-field radix tags are unchanged.
The client obtains all bin counts, publicly
for easy, full and enumerated bins and from
the header for transmitted bins. It processes
the counts in order, and uses the earlier
within-bin position rule for its requested
fields. It can also count the needed ranks
during enumeration in an enumerated bin.
For an unused component the total is public
when all bins are exact and otherwise comes
from the first header field. All consumed
bits and gap operations retain their charges.

There are $2^a$ bins and at most $2^d$ witnesses
per bin. The extra upper-count computation
is $O(2^{a+d}\operatorname{poly}(\ell))$.
Its exponent $7/16+\xi$ is below $\theta$.
The easy and full counts have at most the earlier exponent
$11/16+o(1)$. The bounded enumerations have
exponent $25/32<\theta$ by $3^{16}>2^{25}$.
Together with the hard position bound
$\xi+9/16<\theta$, all public planning
and client positioning add only lower-order
work to the stated joint resource bounds,
summing over the public component trials.
The original state format, database-independent
query distribution and recovery identity
are unchanged.
