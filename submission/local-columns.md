## 58. Exact low-dimensional column replacements

After choosing the Sections 1–57 plan, consider
a selected two-bit component using a nested
32-coefficient layout, with $p<128$ and
$1\le d\le5$. Keep its designated coordinate
set $I$ and its generator columns there. Its
local parity space, nested subspaces, and
ordering rules therefore remain the same.
At other coordinates try changing the columns,
rather than just permuting them.

Start with the chosen code and its repeated
raw volume $A^-_{\rm old}$. In each of at most
two rounds, try replacing a single column
outside $I$ by any nonzero element of
$\mathbb F_2^d$ other than its current value.
Compute the exact new full
repeated volume and retain candidates only
if it is at most $A^-_{\rm old}$ and less than
$M$. The code is then injective and has a
proper raw union. Among those with a strict
decrease in the current weighted raw maximum,
choose the least such maximum and break ties
by coordinate index and then integer column
value. Stop if there is no strict decrease.

All trial counts use the subspace formula of
Section 54. In its masks, changing a single
column changes only the bit at that coordinate.
The full repeated volume is the sum of
$2^{\mathrm{wt}(F_U)}$ over all one-dimensional
subspaces $U$; there is just one nonzero
message in each. The weighted raw maximum is
the signed sum of the two truncated submask
counts. The state space of subspaces of the
message space is bounded at $d\le5$, so
all charged trial arithmetic, comparisons,
rank tests and addressing take a fixed
polynomial in the address width. Generate
the final exact offset list only for the
selected code, whose repeated volume is
bounded by the old volume.

Use the new code only if the old direct
upper had an exact actual lower witness as
in Section 54. For a fixed layout this holds
when a valid target outside the old union
exists, and for compact layouts use the exact
witness of Section 44 with the old selected
support. The new direct upper then keeps the
old Walsh term and replaces the raw maximum
with a strictly smaller one. Hence it strictly
decreases actual worst-case probes and
preserves or improves worst-case communication
with the same upload. Require also that the
new exact Walsh state length be no greater
than the old length. Compute both lengths with
the public selected-layout rules of Sections
48–49 and 52–53 on their respective codes.
Their fixed numbers of orientation counts
require only the previously charged rank
tables and public scans. The raw length is
unchanged. The code and representation
choice do not depend on the database or target.

The old rules for on-demand addresses and
layout construction apply with the newly
selected generator. Any compact selector
uses the same bit bound and counting formula.
The designated columns and parity space
are unchanged, and the full repeated volume
test ensures the raw scan bound. Since the
dimension is bounded, the positive-volume
sum needed for adaptive selectors is
$O(M)$ in these finite-width components.
The final protocol still has $O(n\log_2 n)$
setup. All public search work is charged
to the client and both servers. Its
polynomial bit cost and the previously
bounded component scans fit the online
$O(T(n)\log_2 n)$ bound. On a composed plan
apply the representation guard separately
to all executed parts. Section 51's
additive maxima preserve the component
comparisons. Correctness and perfect
privacy continue to hold by the same
punctured-flat and uniform-query proofs.
The direct bounds in terms of $N$ and
$n$, and all six structured envelopes,
remain valid.

## 59. Finite improvement at a power size

At $n=2^{23}$, the earlier selected
compact mode uses $p=22$ and $d=5$.
The fixed and rotated direct trial counts
in the ordinary family are as follows.
\[
\begin{array}{c|r|r}
 d&\text{fixed}&\text{rotated}\\\hline
 3&1238800&1228971\\
 4&657120&652206\\
 5&421584&419129\\
 6&453132&451905\\
 7&734524&733911
\end{array}
\]
The minimum earlier lower witnesses over
the binary, plain odd, paired and
eight-coefficient families are respectively
$478966$, $484272$, $442064$, and $425680$.
They are computed by the exact enumeration
of Section 55, with unpadded offsets and
each eligible record width. Thus the
dimension-five fixed trial passes both
guards and minimizes that family. Its
44-bit upload exceeds that of any earlier
plain alternative by at most four bits,
which the probe gap more than covers. The
rotated variant passes with the same
upload, 44 bits. Compact storage is used
and its power-size actual count is exactly
$419128$. The width disallows the length-24
prefix and the old trial range disallows
the length-16 parity prefix requiring
dimension at least 11. Later splits and
padded column-order trials leave power
sizes unchanged.

The shortened designated support is
$I=(1,2,3,4,11,13,14,15,20)$ in zero-based
coordinate order. The old generator columns
in increasing coordinate order are
\[
 (1,2,4,8,16,31,7,11,21,25,13,14,19,22,26,28,
   3,5,9,17,30,6).
\]
In the first replacement round the exact
minimum replaces column $16$, of value $3$,
by $10$. The repeated volume decreases from
$65600$ to $64064$, and the distinct raw
volume from $57192$ to $55782$. No second
replacement within the full volume guard
improves the new value. These comparisons
are obtained by testing the at most
$(22-9)(2^5-1)$ candidates in each round
with the signed sums in Section 54.
The old and new Walsh words both have
$g=4096$ chunks and an attainable compact
worst case by the independent power-size
quotient witness. Consequently the exact
probe count decreases from
$2(57192)+2+75(4096)-2458=419128$
to
$2(55782)+2+75(4096)-2458=416308$.
The upload remains 44 bits.

For the public state test, the three
retained level counts from Section 53
were $(60493913,58769852,43502962)$ and
become $(59467696,57642661,42619429)$.
These follow from the same exact suffix
counts on the changed generator. Including
the two-bit selector at every point outside
each raw union, the Walsh state decreases
from $1839913475$ to $1805473852$ bits.
The raw length is $2^{23}$ in both cases,
so both the probe and the persistent state
comparisons are strict at this example.
