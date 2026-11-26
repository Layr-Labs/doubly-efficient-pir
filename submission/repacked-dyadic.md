## 50. A tighter upper for the binary fallback

For a sufficiently large binary leaf of width $b$,
let $B$ be its exact padded raw maximum and $R$ its
nonempty Walsh residue count. The disjoint block
protocol of Section 19 has both probe and reply upper
\[
               B+(2-1/4200)R .
\]
To prove this, put $\rho=1/1024$. A Walsh-empty
branch has cost at most $B$, and a small-zero
exception branch costs at most $B+7R/4$.
For other queries use $z_1,z_2,p_1,p_2$ as in
Section 20. The sum of the two body zero counts
is at least $b/32$, each pair has probability
at least $1/(2M_\mathrm{pair})$ under uniform
extracted words, and $M_\mathrm{pair}=\binom{b-s}{2}$
with $s=2\lfloor b/4\rfloor$. Thus
\[
 p_1+p_2\ge
 \frac{\binom{z_1}{2}+\binom{z_2}{2}}{2M_\mathrm{pair}}
 \ge \rho-o(1).
\]
The second inequality uses convexity in the two
counts and $2M_\mathrm{pair}=b^2/4+O(b)$.

The primary coverage fraction is $p_1+o(1)$.
The two-layout coverage fraction is at least
$p_1+(1-4p_1)p_2-o(1)$ by the joint estimate of
Section 20, uniformly in the query. If $p_1\ge\rho$,
the primary coverage alone suffices. Otherwise
both terms together give coverage at least
$(1-4\rho)(p_1+p_2)-o(1)\ge\rho(1-4\rho)-o(1)$.
Each covered block replaces eight individual probe
or reply bits by at most seven. Its four covered
coefficients give a reduction of at least
$\rho(1-4\rho)R/4-o(R)>R/4200$
at sufficiently large widths. Raw padding can only
reduce the raw cost below $B$. This proves the
upper for all masked words and databases.

For a binary dyadic fallback, the attainable lower
witness $Q$ of Section 32 is at least the sum of
$B+(2-1/2000)R$ over sufficiently large leaves.
The remaining leaves contribute $O(1)$ to the
gap because their sizes decrease geometrically.
As in Section 32, the sum of the $R$ values
is at most $2N^\theta/(\sqrt3-1)$. Thus its
actual worst-case probes are bounded by $Q$ plus
\[
 \frac{2(1/2000-1/4200)}{\sqrt3-1}\,N^\theta+O(1),
\]
and the leading coefficient of this gap is below
$0.00072$. The same applies to a single binary
leaf, including a power-size fallback using
the witness of Section 21. The upload is fixed
and the gap also bounds replies.

Use this sharper gap in the analysis of the
fixed-length guard of Section 47, without changing
that guard. The fixed-length provisional modes
have exact witnesses at all sufficiently large
sizes, and the binary modes use the witnesses
just analyzed. If the $512$-coefficient trial
fails a guard, the provisional actual count is
therefore at most the trial upper plus the
sharper gap and $O(1)$ upload terms. If the
trial passes, its own upper applies. Its direct
crossing coefficient is already below $2.640$
by Section 47. Sharing of Section 48 preserves
these bounds. Hence Sections 1–49 have actual
worst probes below $2.641 N^\theta$
for every sufficiently large $n$.

## 51. Split with the full packed protocols

For a non-power size with $m=\lceil\log_2 n\rceil$,
let $h=2^{m-1}$ and $a=n-h$. Consider a split
between the first $h$ bits and the remaining $a$
bits. Use the complete Sections 1–49 plan
at the power-size head. Apply this section
recursively to the tail, with the singleton
convention of Section 24. If a split is declined,
use Sections 1–49 on that entire segment.
Unlike the earlier binary-only split, every
final segment can choose any of the guarded
odd-ring and packed modes. Each recursion
has only one smaller subproblem, since
the head has power-of-two size.

Compute the direct probe and reply upper
$V_h+V_a$ and the exact summed upload $J_h+J_a$.
Each part uses the corresponding earlier direct
upper and exact lengths for its public choice.
For comparison compute the earlier whole-size
plan and a lower witness $Q$ for both its worst
probes and its worst replies, with exact upload
$J$. The established public witnesses suffice:

* For a binary whole plan, use Section 32,
  including the routine of Section 21 for power
  leaves and their fixed dimension.
* For fixed record, pair or chunk modes, use
  the witnesses of Sections 27, 29, 35, 38,
  41 and 47, with the raw-only lower if a legal
  target outside the raw union is unavailable.
  At any nonempty fixed-length layout, mask zero
  realizes the raw maximum and all its fixed
  Walsh words. Sharing in Section 48 leaves
  those exact counts intact.
* In the compact modes, use Section 44 when
  its exact or duplicated witness conditions
  apply, or the raw-only lower if neither
  condition can be certified. The shared compact
  layout preserves each of these witnesses:
  all five quotients attainable per independent
  chunk suffice for the same worst-case
  assignment, and a duplicated pair of chunks
  can have identical assigned quotients because
  its ordered child cosets differ only by a
  common fixed highest coordinate. A selected
  noncompact variable-prefix layout alone may
  use the raw lower, which needs no convention
  about its short-word counts.

A raw-only lower uses mask zero and any legal
target, irrespective of whether the other reply
is empty. The comparison accepts the split
only if
\[
       V_h+V_a<Q,qquad
       J_h+J_a+V_h+V_a\le J+Q.
\]
Otherwise it retains the earlier plan. This strictly
reduces actual worst-case probes whenever it
chooses the split, and preserves or improves
worst-case communication. The exact split state
length at each role is the sum of its two part
lengths, with $n$ total bits on the raw role.
The Walsh state may increase for this strict
probe improvement, and remains $O(n)$ bits.

Within each final segment containing the target,
use its within-segment target index. For every
unrequested final segment of length $q>1$,
draw independently $\lceil\log_2 q\rceil$ fair
bits and reduce their integer value modulo $q$
to give the dummy index. It has full support,
which is the only property needed. A singleton
uses its only index. Run each selected segment
protocol on its assigned index using independent
local masks and local randomness. This includes
independent uniform masks across all binary
components. Send the concatenations as single
role queries and receive them as single replies.
The exact query widths and the parsing of each
component are known to the client from the public
plan and its local masks. The variable-prefix
records and adaptive quotient trees are
self-delimiting in the stated traversal order, with
the mode bits and the prescribed chunk count
at each nonempty component, so their boundaries
require no extra message bits. All other
components have fixed lengths given the local
masked indices, or have no query for a singleton.
Perfect correctness follows on the target's
part; the product of independent uniform
marginals for each role establishes complete
one-server view privacy of the composed views.
No role receives the selected part as metadata.
The split's actual worst-case probes are the sum of
the selected segment worst cases, and the same holds
separately for total communication. To realize the
sum for one resource, choose the real target in any
one segment at a maximizing index, independently
choose dummy indices realizing the other maxima,
and use independent databases and masks in the
disjoint segments. All of these branches are
possible. Additivity gives the matching upper.

The public planning of the recursive split, including
all guards, is $O(n^\theta\log_2 n)$ bit work.
Each new stage generates plans at its size and
the corresponding power head; the tail size
is less than half its parent. This also absorbs
any earlier geometric binary subplans.
Only the finally selected states are materialized.
On a split they have disjoint storage regions,
and the sum of segment lengths is $n$. Total
setup is $O(n\log_2 n)$ including global addresses.
The dummy sampling costs at most $O((\log_2 n)^3)$
bit operations even with ordinary binary modulus
and global addresses, since there are $O(\log_2 n)$
segments. The summed addressed
online work is $O(n^\theta\log_2 n)$.
The power-size head has size at least $n/2$,
and one can realize a head worst-case execution
independently with the global target in that
head. Hence a split still has worst probes
$\Theta(n^\theta)$ and the previous online
envelope in terms of $T(n)$ continues to hold.
The six structured bounds are unchanged, with
the sharper $2.641N^\theta$ eventual direct
bound from Section 50.

For a finite strict example take $n=2^{20}+1$.
The chosen head has exactly $75734$ worst
probes and replies by Sections 44 and 49,
with upload $38$. The singleton contributes
one probe and bit and zero upload. Thus the
split gives $75735$ probes and at most
$75773$ communication bits. Every earlier
whole-size branch has a public witness at
least $84854$, and upload at least $40$.
The record width is $p=20$, and the possible
families and their lower minima are
\[
\begin{array}{l|r}
\text{whole-size family}&\text{least witness}\\\hline
\text{binary, power head or unsplit}&84854\\
\text{padded pairs}&119561\\
\text{eight-coefficient chunks}&115465\\
\text{fixed or compact 32-coefficient chunks}&113827
\end{array}
\]
The larger prefix supports in Sections 37
and 45 require dimensions at least 11 and 19,
which are outside the trial range at $p=20$.
Section 46 does not apply below width 128.
Plain odd-radix is only available at power sizes.

Here are integer procedures for the table.
For the binary row enumerate the width-20
head offset unions at dimensions 4 through 7
by the greedy column recurrence and the
distinct-offset scan. Add $7(2^{20-d})/4$
to each head's union length. The four lower
values are $125184,84854,97182,149918$.
A power head realizes at least this lower
at its all-ones masked word. An unsplit
width-21 plan has at least this same lower.
The mask at target $h$ and all-ones $y$
keeps the entire top-zero raw union in range,
and its Walsh reply is at least twice the
head's stated lower contribution.
For pairs use the Section 29 prefixes with
$k=2,3,4$ and the admissible dimensions
3 through 7; the minimum occurs at
dimension five for $k=3$ or $4$. For
eight-coefficient layouts only $K=7$ is
eligible and dimensions 4 through 7 give
the minimum at dimension five. For the
ordinary 32-coefficient choices use no
fixed generator prefix and dimensions
3 through 7. At those five dimensions the
weighted raw counts are respectively
$4177,14913,37641,91565,178429$ and
the chunk counts are
$4096,2048,1024,512,256$.
The compact lower for each is the raw count
plus $2+75g-2\ell(g/2)$, also a valid
lower for a fixed 32-coefficient layout.
Here the lower-half mask condition holds
for every such dimension, so no raw-only
fallback is required. In each record
calculation the weighted raw count is
twice the number of offsets below $2^{19}$
plus one if offset $2^{19}$ is present.
This certifies both strict split guards at
the stated example, with at least 9119
fewer worst-case probes.
