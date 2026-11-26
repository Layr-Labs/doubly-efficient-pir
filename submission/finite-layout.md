# A finite coded option with literal raw state

Use the same notation and odd plus modulus as in proof.md.
Try this option only for $\ell\ge20$. Compute $B$ as the
least integer at least three with $4^B3^\ell\ge4^\ell$,
and set
\[
 a=\min\left(n,\left\lceil\frac{2n}{2^B}\right\rceil
                      +2^{\lceil3\ell/4\rceil}\right).
\]
The first $a$ bits are a raw prefix. Partition the rest
by the ordinary rule in proof.md with minimum width $B$
in place of $R$. There may also be a raw suffix.
Role zero holds the $n$ original bits in order.
Its answers contain the ordinary raw replies, then the
literal prefix, then the literal suffix.

On a component with $p\ge\lceil3\ell/4\rceil$ use
frequency blocks of length $D=2^B$ and restrict the
lowest $B$ generator columns to the first $c=\lfloor B/2\rfloor$
message coordinates in code generation. Use the same
conditional expected raw witness volume, dimension
bracket and tie rules as in proof.md. Smaller components
use the unrestricted code and canonical fields. In a
block of $D$ coefficients choose the least missing label
from $[0,D]$. Such a label exists because there are
$D+1$ candidates. Since $b\ge B$, the candidate set is
inside $[0,2^b]$. Store the label in $B+1$ bits and the
ranked coefficients in $b$-bit fields. Each component's
coefficients come before its label array in role one's
state. All bases and strides are public.

For a prefix or suffix target use the dummy target shift.
Every ordinary target uses its component-local record ordinal
as the target shift. A full-rank query in a block component
returns one label per occupied block, then the selected
ranked coefficients. Recover the canonical coefficients
using the same deletion inverse and block Gray order as
in proof.md, with $h=B$. The server reads the $B+1$-bit
label directly, and transmits it in that width. The rank-drop
rule, odd-ring identity and raw correction decoding are
unchanged. The client uses the directly returned bit if
it requested the prefix or suffix. Reply lengths depend
only on the chosen public layout and the local mask.
The two mask marginals and deterministic answers give
the same complete-view privacy argument.

## Exact size, public guards and finite cost

The elementary inequalities $1/5<\xi<1/4$ follow from
$2^3<3^2$ and $3^5<2^8$. Thus when $\ell\ge20$,
\[
 5\le B=\lceil\xi\ell\rceil\le\xi\ell+1<\ell/2.
\]
For a restricted component, $p\ge3\ell/4$ gives
$d\ge\xi p-1/2\ge\xi\ell/2+1/2\ge c$ because
$\xi\ell/4>1$. Also $B\le p$. The expectation bound on
the raw repeated list is multiplied by
\[
 \kappa_B=1+2^{-\lfloor B/2\rfloor}(4/3)^B
          \le 1+256/243 < 21/10 .
\]
Indeed the excess decreases by a factor $8/9$ when $B$
increases by two, and the larger of the values at five
and six is the one at five. Hence $A<M$ since
$A\le\kappa_B\sqrt2 M^\theta$ and $M^\xi>2^3$ at $p\ge15$.
The unrestricted rank check also holds. At full rank
every occupied frequency block contains at least
$2^{B-c}$ selected terms, by the low-coordinate rank
bound. In particular $p-d\ge B-c$ since the all-ones
mask is full rank. All these tests are public.

On role one the accumulated exact overhead beyond
$bM$ bits per ordinary component is
\[
  \sum_{\text{block components}} (B+1)M/2^B
      +\sum_{\text{canonical components}} M
  \ \le\ \frac{2n}{2^B}+2^{\lceil3\ell/4\rceil}.
\]
The first term uses $M\le bM/B$ and $B+1\le 2B$.
The second uses the strictly decreasing distinct powers
with $p<\lceil3\ell/4\rceil$. The prefix budget is at
least this overhead whenever $a<n$, so role one stores
at most $n$ bits and both roles store at most $2n$ bits
in total. If $a=n$, all data can be returned as a
raw prefix with empty role-one state. In fact for
$\ell\ge20$ the proposed prefix is less than $n$:
$2^\ell\le3n$, $2^B\ge n^\xi$, and
$2^{\lceil3\ell/4\rceil}<5n^{3/4}$ imply the
unclipped prefix is at most $8n^\theta<n$.
The last inequality follows from $n\ge2^{19}$ and
$n^\xi>8$.

The integer upper bound $W$ in proof.md counts the
entire prefix, suffix and upload. In a block component
the spectral per-term charge in $W$ is at most
$b+(B+1)/2^{B-c}\le (23/20)b$, using $B\ge5$.
The total component charge in $W$ is therefore at most
\[
 bM^\theta\left(\kappa_B z+(23/20)/z\right)<4bM^\theta
\]
by convexity on $[1/\sqrt2,\sqrt2]$ and the bound
$\kappa_B<21/10$. A canonical component's charge is
also below $4bM^\theta$, using $b+1\le(6/5)b$.
At each partition step the unpartitioned length drops
by at least the factor $1/B$ and all widths satisfy
$b<2B<\ell$. Thus the sum of the component bounds is
at most $4n^\theta\ell^\xi/(1-B^{-\theta})<6n^\theta\ell^\xi$,
since $B\ge5$, $\theta>3/4$ and $5^{3/4}>3$.
The remaining unpartitioned suffix has fewer than $32B$
bits. Together with the $2\ell$ upload this is below
$18\ell<n^\theta\ell^\xi$, since $n/\ell\ge2^{19}/20>18^2$
and $\theta>1/2$. Including the prefix,
\[
                    W<15n^\theta\ell^\xi \quad (\ell\ge20).
\]
At $\ell<20$ raw-only cost $n$ obeys
$n<16n^\theta\ell^\xi$, because
$n/\ell<2^{19}/19<16^4$ and $\xi<1/4$.
These estimates give a uniform bound once the public
selection takes the least certificate among the options.

Conversely this option's certificate is
$\Omega(n^\theta\ell^\xi)$ as $n\to\infty$. The prefix
is $o(n)$, so the first ordinary component has
$bM=n-o(n)$ and $b\ge B=\Theta(\ell)$. Its contribution
to $W$ includes at least $b2^{p-d}\ge bM^\theta/\sqrt2$.
The main palette option will therefore have the strictly
smaller certificate eventually. This fact preserves its
asymptotic setup and online bounds.

## Charged setup of this option

Use the same addressed code generation and exact public
selection as in proof.md. Copy the original database to
role zero. Compute the ordinary Walsh transforms modulo
$2^b+1$ by the direct addressed butterflies. There are
$pM/2$ butterflies per component, with $O(\ell)$ bits
per address and $O(b)$ bits per residue. This option uses
$P=O(n\ell)$ bit operations including the public setup:
$M\le bM/B$, $p=O(\ell)$, and $B=\Theta(\ell)$.

For each spectral block initialize $D+1$ transient flags.
Scan the $D$ canonical coefficients, mark each observed
candidate label and scan the flags to get the least absent
one. Write the label and a second scan's ranked $b$-bit
fields. This takes $O(D\ell)$ per block, including all
addressed bit transfers, initialization and flag accesses.
The flags and canonical temporary arrays are discarded.
Online per-term work is $O(\ell)$, including full addresses,
literal transfers, block order, and canonical recovery.
Code regeneration, exact layout selection and the radix
buckets have the lower-order charges of proof.md. In
particular this finite option does not require persistent
public query tables or an uncharged setup computation.

## Public search for tighter finite layouts

Retain the layout above as one candidate. Write $B_0$ for
its minimum record width. Also try each integer
$B_0\le B\le\min(2B_0,\lfloor\ell/2\rfloor-1)$.
Let $a_0$ be the prefix formula above with this $B$.
For each $0\le j\le\ell$ start at
$a=\lfloor ja_0/\ell\rfloor$. Partition $n-a$ using
minimum width $B$ at each trial.

Write $d_*$ for the original balanced dimension. In each
component try canonical codes at dimensions
$d_* -1,d_*,d_*+1$ within $[1,p-1]$. For
$p\ge\lceil3\ell/4\rceil$ also try
$h\in\{B,b\}$ with $h\le p$. In each such trial
take the same three dimensions and allow
\[
 c=\min(d,c_0),\qquad
 c_0\in\{\lfloor h/2\rfloor,\lfloor(2h+1)/3\rfloor,
                               \lfloor(3h+2)/4\rfloor\}.
\]
Require $1\le c\le d$ and $p-d\ge h-c$ in a
block trial. For every trial generate the code at its
trial dimension by the conditional expectation of
proof.md and require $A<M$. The canonical trial at
$d_*$ always passes, so every component has a choice.
A block trial stores the least missing label from
$[0,2^h]$ in $h+1$ bits. This range is valid since
$h\le b$ and has one more label than the block length.
All encoding, addresses, ordering and decoding above
apply with $h$ in place of the original $B$.

Let $V=bA+V_{\rm charge}$ be the component certificate,
with $q_{\rm label}=h+1$ in a block trial. Let $J$ be
the exact overhead above $bM$ bits on role one. It is $M$
for a canonical trial and $(h+1)M/2^h$ for a block
trial. Starting from each seed prefix run two searches.
In the first choose the least tuple $(V,J,h,c,d)$
independently per component, with $h=c=0$ for canonical.
In the second choose the least $(J,V,h,c,d)$.
If $s_f$ is the residual suffix length, record the
layout as eligible precisely when
\[
 S_1=n-a-s_f+\sum J\le n.
\]
The next trial prefix is
$\max(0,\min(a_0,\sum J-s_f))$ regardless of eligibility.
Stop at a repeated consecutive prefix or after six
evaluations for that seed and choice rule. Use increasing
$B$, increasing $j$, first choice rule before second,
and evaluation order to break ties among recorded search
layouts. The original fixed finite layout comes before
all search layouts in the finite tie order.

Every eligible trial has the same exact storage,
view privacy and recovery arguments as the fixed layout.
The uniform upper bound follows by including the fixed
layout in the minimization. Uniformly across search
layouts, $a\le a_0=o(n)$ because $B\ge B_0$, and
$B=\Theta(\ell)$. The first component has
$bM=n-o(n)$ since its remainder is below $M\le n/B$.
Each allowed dimension satisfies $d=\xi p+O(1)$,
so $b2^{p-d}=\Omega(n^\theta\ell^\xi)$ uniformly.
Hence every eligible search layout has this lower
bound on its certificate and the main palette still
wins eventually. There are polynomially many trials
in $\ell$, each costing $2^d\operatorname{poly}(\ell)$
for its code searches and public arithmetic. This is
lower order both in setup and in every participant's
online work, since $\xi<\theta<1$. Only the selected
layout incurs database-dependent work.

For example at $n=10^6$, $\ell=20$ and $B_0=5$.
Starting the first search at $j=0$ with $B=9$ gives
the prefix sequence $0,1120,1088$. At the third trial
the suffix is empty. The greedy column rule gives these
integer component parameters and charges.

| $p$ | $b$ | $d$ | $h$ | $c$ | $A$ | $J$ | $V$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 15 | 4 | 15 | 4 | 2816 | 32 | 103712 |
| 10 | 15 | 3 | 0 | 0 | 152 | 1024 | 4328 |
| 5 | 16 | 1 | 0 | 0 | 1 | 32 | 288 |

The overhead sums to the prefix length, so this layout
passes $S_1\le n$ at equality. Including the upload gives
$W=1088+32+103712+4328+288=109448$.

## Guarded exact count of the raw offset union

Additionally run the two searches above with the same
widths, seeds and guards using the following component
certificate in place of repeated volume. These refined
search layouts follow all preceding finite candidates in
the tie order. Their own order is the same width, seed,
rule and evaluation order.

For the fixed code let the $p$ generator columns
be $u_0,\ldots,u_{p-1}\in\mathbb F_2^d$. A raw
offset $x$ lies in $E$ precisely when the columns
selected by the one bits of $x$ fail to span the
whole message space. For each column prefix keep a
table of proper subspaces, keyed by their canonical
row-reduced bases, with counts of subset masks
having those spans. Initially the zero subspace has
count one. On the next column, add the count of each
current subspace once to the unchanged subspace and
once to the span after adjoining the column. The two
updates both apply if the spaces coincide. Discard
updates to the full space because further columns
cannot reduce the rank. This recurrence counts every
subset mask once and by induction the sum of the
terminal counts is $|E|$.

After any insertion that would exceed $2^{3d}$ proper
subspaces in a stage, abandon the count and use
$A_{\rm cert}=A$. Otherwise take $A_{\rm cert}=|E|$.
Store only the old and new stage tables in transient
memory. A binary trie with $d^2$ key bits, using
fixed padded row slots, implements lookup, insertion
and traversal in $\operatorname{poly}(\ell)$ bit
operations per update, including canonical elimination,
addressed counts of at most $p+1$ bits, and pointers of
width $O(\ell)$. The cap therefore gives at most
$2^{3d}\operatorname{poly}(\ell)$ bit operations per
trial. This is lower order in the joint bounds because
$3\xi<\theta$ follows from $\theta>3/4$.

Use $V=bA_{\rm cert}+V_{\rm charge}$ in the refined
search and in its certificate. Retain the original $A<M$
code guard, since it certifies injectivity independent of
the count procedure. The server already deduplicates the
raw witness list before making data reads or forming the
reply. The traversal and sorting cost still use $A$,
and this refinement does not change any decoding or
query distribution. Both prior finite searches remain
eligible, which preserves their upper bounds. The
spectral contribution to the uniform lower bound for
every such layout is unchanged, so the same eventual
main-mode argument applies.

At $n=10^6$ the refined probe-first trial with $B=9$,
$j=0$ again reaches prefix length 1088 with no suffix.
Its three dimensions $(p,b)$ are unchanged, and its
three rows $(d,h,c,A_{\rm cert},J,V)$ are
$(4,15,4,2336,32,96512)$, $(3,0,0,120,1024,3848)$,
and $(2,0,0,8,32,264)$. The guarded count finishes
on all three components. Both states have length
$n$, and the certificate is
$1088+32+96512+3848+264=101744$.

## Extended search across ordinary component sizes

Include two more searches for every $\ell\ge8$, after
all other finite candidates in the tie order. Compute
$B_0$ by the same integer rule, even when the fixed
fallback is unavailable, and use the width interval
\[
 \max(3,\lfloor B_0/2\rfloor)
 \quad\le B\le\min(3B_0,\lfloor\ell/2\rfloor).
\]
For each $B$ use the same clipped prefix budget, seeds,
six-evaluation rule, component order, priority rules,
feedback and eligibility test. Use the guarded raw-union
certificate above for each trial that passes $A<M$.

For every ordinary component, canonical trials now
include each integer $d\in[d_*-2,d_*+2]\cap[1,p-1]$.
For the same dimensions try every block width
$1\le h\le\min(p,b)$ and every integer
$1\le c\le\min(h,d)$ with $p-d\ge h-c$. There is
no minimum $p$ for block trials beyond the ordinary
partition's $p\ge5$. Its least missing label still
fits in $h+1$ bits, and it still permits deletion
coding into $b$ bits. Exact state and protocol rules
remain as for the corresponding finite layouts.
An empty partition has $w=0$, with the remaining
original bits in the literal prefix and suffix.

These loops add at most polynomially many code and
union-count trials in $\ell$, with $d=\xi p+O(1)$.
The previous candidates continue to certify the
uniform upper bound. Uniformly in this new interval
$B=\Theta(\ell)$ and $a_0\le\lceil2n/2^B\rceil
+2^{\lceil3\ell/4\rceil}=o(n)$ at large lengths.
The first ordinary component then has $bM=n-o(n)$,
$b\ge B$, and the spectral charge gives
$W=\Omega(n^\theta\ell^\xi)$. Thus the extra layouts
cannot affect eventual choice of the main palette.

At $n=10000$ the extended probe-first search with
$B=6$, $j=0$ first visits prefixes $0,18$. At the second
prefix the raw suffix is 62. The integer code and
counter give the following columns.

| $p$ | $b$ | $d$ | $h$ | $c$ | $A_{\rm cert}$ | $J$ | $V$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 9 | 3 | 9 | 3 | 120 | 20 | 2252 |
| 6 | 11 | 2 | 6 | 2 | 10 | 7 | 293 |

Then $S_1=10000-18-62+27=9947$ and
$W=18+62+20+2252+293=2645$.

At $n=10^8$ and $B=8$, the same zero seed first gives
prefixes $0,49842,49916,49990$. The trial at 49990 has
suffix 26 and the following records.

| $p$ | $b$ | $d$ | $h$ | $c$ | $A_{\rm cert}$ | $J$ | $V$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 23 | 11 | 5 | 11 | 4 | 81268 | 49152 | 3802108 |
| 19 | 14 | 5 | 14 | 5 | 18820 | 480 | 493336 |
| 15 | 10 | 4 | 10 | 4 | 1536 | 352 | 36192 |
| 9 | 14 | 3 | 9 | 3 | 84 | 10 | 2082 |
| 5 | 13 | 2 | 5 | 2 | 8 | 6 | 214 |

The spectral state is 99999984 bits. The probe and
communication certificate including prefixes, suffix
and upload is 4383994 bits.
