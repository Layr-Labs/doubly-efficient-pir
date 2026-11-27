# A finite coded option with literal raw state

Use the same notation and odd plus modulus as in proof.md.
Try this option for $\ell\ge17$. Compute $B$ as the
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

The exact integer inequalities $3^{200}<2^{317}$ and
$3^{12}>2^{19}$ give
\[
 \frac15<\frac{83}{400}<\xi<\frac5{24},\qquad
 \theta>\frac{19}{24}.
\]
For $17\le\ell\le19$ this gives $B=4$ and
$p\ge\lceil3\ell/4\rceil\ge13$ in restricted cubes.
In this range $c=2\le d$ since $d\ge\xi p-1/2>2$.
For $\ell\ge20$, $B\ge5$ and
$B\le\xi\ell+1<\ell/2$. Now
$d\ge\xi p-1/2\ge\xi\ell/2+1/2\ge c$ because
$\xi\ell/4>1$. In both ranges $B\le p$ in
restricted cubes. The expectation multiplier is
\[
 \kappa_B=1+2^{-\lfloor B/2\rfloor}(4/3)^B .
\]
It equals $1+64/81$ at four and is at most
$1+256/243$ for $B\ge5$. Indeed its excess above
one decreases by a factor $8/9$ when $B$ increases
by two, and the larger of the values at five and
six is the one at five. Since $A\le\kappa_B\sqrt2
M^\theta$ and $M^\xi>2^{13/5}>4$ in either range,
$A<M$. Canonical components use the unrestricted
rank proof. At full rank every occupied frequency
block contains at least $2^{B-c}$ selected terms.
In particular $p-d\ge B-c$, since the all-ones
mask has full rank.

On role one the accumulated exact overhead beyond
$bM$ bits per ordinary component is
\[
  \sum_{\text{block components}} (B+1)M/2^B
      +\sum_{\text{canonical components}} M
  \ \le\ \frac{2n}{2^B}+2^{\lceil3\ell/4\rceil}.
\]
The first term uses $M\le bM/B$ and $B+1\le 2B$.
The second uses the strictly decreasing distinct powers
with $p<\lceil3\ell/4\rceil$. The prefix budget covers
this overhead, so role one stores at most $n$ bits
and both roles store at most $2n$ bits in total.
For the prefix size, $2^\ell\le2n$ and $2^B\ge n^\xi$
give
\[
 a\le 2n^\theta+1+2^{3/2}n^{3/4}.
\]
For $\ell\ge17$, $n\ge2^{16}$ and
$\theta-3/4>1/24$ give
$2^{3/2}n^{3/4}<2^{5/6}n^\theta<(9/5)n^\theta$.
Also $n^\theta>100$. Thus $a<(381/100)n^\theta<n$.
For $\ell\ge25$ the stronger $n\ge2^{24}$
gives $2^{3/2}n^{3/4}<\sqrt2\,n^\theta
<(142/100)n^\theta$, hence $a<(343/100)n^\theta$.

The spectral per-term charge in a block component is
at most $b+(B+1)/2^{B-c}\le b\lambda_B$, with
$\lambda_4=21/16$, $\lambda_5=23/20$, and
$\lambda_B=55/48$ for $B\ge6$. For the latter,
the ratio of the extra charge to $b$ is at most
$7/48$ at six and at seven, and decreases when
$B$ increases by two. Also $\kappa_B\le1+2048/2187$
at $B\ge6$, by the same two-step decay and
checking six and seven. The component charge in
$W$ is at most
\[
 bM^\theta(\kappa_B z+\lambda_B/z),
 \qquad z=2^{d-\xi p}\in[1/\sqrt2,\sqrt2].
\]
Convexity reduces this factor to the two endpoints.
It is below $173/50$ at four, $93/25$ at five,
and $71/20$ at $B\ge6$. To verify the comparisons
put both endpoints over $\sqrt2$ and square the
positive numerators. Canonical charges satisfy
the same bounds with multiplier one and
$\lambda=1+1/b$.

The remainder after a partition step is strictly
less than $M$, so its fraction of the old length
$bM+\text{remainder}$ is below $1/(b+1)\le1/(B+1)$.
Since $b\le2B-1$, the component sum is bounded by
the corresponding endpoint bound times
\[
 \frac{n^\theta(2B-1)^\xi}{1-(B+1)^{-\theta}}.
\]
The raw suffix and two upload words cost less than
$32B+2\ell$.

For $17\le\ell\le24$ the following table gives
rational upper bounds $v$ on $((2B-1)/\ell)^\xi$,
$P$ on the prefix charge, and $Q$ on the suffix
and upload charge. The last two columns are in
units of $n^\theta\ell^\xi$.

| $\ell$ | $B$ | $1000v$ | $100P$ | $1000Q$ |
|---:|---:|---:|---:|---:|
| 17 | 4 | 832 | 140 | 14 |
| 18 | 4 | 823 | 160 | 8 |
| 19 | 4 | 813 | 183 | 5 |
| 20 | 5 | 848 | 105 | 4 |
| 21 | 5 | 839 | 120 | 2 |
| 22 | 5 | 831 | 137 | 2 |
| 23 | 5 | 824 | 156 | 1 |
| 24 | 5 | 816 | 134 | 1 |

The width entries satisfy
$v^{400}\ell^{83}>(2B-1)^{83}$.
For the prefix use the numerator bound
$2n/2^B+1+2^{\lceil3\ell/4\rceil}$. Its ratio
to $n^\theta\ell^\xi$ is a positive sum of
exponentials in $\log_2 n$, so by convexity the
maximum over the interval is at $n=2^{\ell-1}$
or $n=2^\ell$. At both respective endpoint
exponents $k=\ell-1,\ell$, the table satisfies
\[
 \left(\frac{2^{k+1-B}+1+2^{\lceil3\ell/4\rceil}}{P}\right)^{24}
       < \ell^5\,2^{19k},
\]
which suffices since $\theta>19/24$.
For the last column the corresponding test is
$((32B+2\ell)/Q)^{24}<\ell^5 2^{19(\ell-1)}$.
These are all finite integer inequalities after
clearing denominators. The bounds
$5^{19}7^{24}>25^{24}$ and $6^{19}>4^{24}$
give $1-(B+1)^{-\theta}>18/25$ at four
and $>3/4$ at five. The sum of endpoint
bound times $v$ divided by this denominator
lower bound, then $P+Q$, is less than
$23/4$ in each row.

For $\ell\ge25$, $B\ge6$ and
$(2B-1)/\ell<137/300$ imply
$((2B-1)/\ell)^\xi<43/50$.
The inequality $7^{19}11^{24}>50^{24}$ gives
$(B+1)^{-\theta}<11/50$. The prefix bound divided
by $\ell^\xi>19/10$ contributes at most $343/190$
in the same units. The suffix and upload together
are below $13\ell$ since $B<\ell/3$. Their ratio
to $n^\theta\ell^\xi$ is below $1/100$, using
$n/\ell\ge 2^{24}/25$, $\theta>3/4$ and
$(2^{24}/25)^3>1300^4$. The sum
\[
 \frac{71}{20}\frac{43}{39}+\frac{343}{190}
                   +\frac1{100}<\frac{23}4
\]
bounds the total. Finally, for $\ell<17$ use
the literal cost and
\[
 \frac{n}{n^\theta\ell^\xi}
     =(n/\ell)^\xi
     \le (2^{16}/16)^{5/24}
     =2^{5/2}<23/4.
\]
Here $2^\ell/\ell$ increases for integer $\ell\ge2$.
Taking the minimum gives the uniform bound
$\max(T,C)\le\min(n,(23/4)n^\theta\ell^\xi)$.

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
counter give the following component charges.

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

The optional refinement in column-repair.md adds a
repaired companion to each eligible extended layout.
It keeps that layout's state and feedback arithmetic.
