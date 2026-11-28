# Balanced ranked partition

At remaining length $l\ge2^{53}$ take the largest $M=2^p$
with $8M\le l$. Set $v=\lfloor l/M\rfloor\in[8,15]$ and consume
$vM$ bits. Thus $p\ge50$ and remainder $<M$. Zero stores the raw
digits. One transforms the $v$-bit digits by the unnormalized
Walsh transform modulo $Q=2^v+1$. Use a rank-$r$ dual code of
length $v$ with these binary columns (ranges are inclusive).

| $v$ | $r$ | Dual columns | Nonzero weight multiplicities $w:m_w$ |
|--:|--:|:--|:--|
|8|3|1,1,2,3,4,5,6,7|4:3, 5:4|
|9|3|1,1,2,2,3,4,5,6,7|4:1, 5:4, 6:2|
|10|4|6 through 15|4:2, 5:8, 6:4, 8:1|
|11|4|5 through 15|5:6, 6:6, 7:2, 8:1|
|12|4|4 through 15|6:12, 8:3|
|13|5|16 through 28|5:3, 6:12, 7:12, 8:3, 13:1|
|14|5|16 through 29|6:7, 7:16, 8:7, 14:1|
|15|5|16 through 30|7:15, 8:15, 15:1|

For each nonzero $u<2^r$ its weight is the number of listed
columns $a$ with odd $u\cdot a$. This yields the displayed
multiplicities by pairing the column parities. No word is
zero except zero. Put $Z=3^v+\sum_w m_w3^{v-w}$ and
$A=vZ/3^v$. For instance $Z_8=3^8+3·3^4+4·3^3=6912$. Fix the first $v$ columns of the evaluation to
the dual's orthogonal code, of dimension $v-r$, embedded
in dimension $d$. Extend in coordinate order by proof.md's
conditional means. The raw singleton sum is at most
$2^d(3/2)^p Z/3^v$: expanding $2^{1-x}=(3/2)(1+(-1)^x/3)$
and averaging on the orthogonal code retains only the dual
characters. Excluding the zero message only lowers the sum.

For $v>8$ store slot zero canonically in each $2^v$-frequency block.
Use the first missing residue among $0,\ldots,2^v-1$ in its
other $2^v-1$ slots as a $v$-bit label and store the remaining
ranks at $v$ bits each. Extra state is $(v+1)M/2^v$.
For full masked rank, select an affine syndrome under the rows
$y\odot c(e_j)$ minimizing the count of slot-zero frequencies,
least syndrome on ties. Count by elimination with the $v$ low
bits fixed to zero. With $K=2^{p-d}$, the count is at most
$K/2^v$ by averaging the equal disjoint cosets. Each occupied
block has at least $2^r$ terms because its low column rank is
at most $v-r$. Probes and replies cost at most $BK$ where
$B=v+v/2^r+2^{-v}$. Send ranks, labels and ordinary fields
in public order.

At $v=8$ omit the least missing residue from all 256 slots.
Store the 256 eight-bit ranks. Pack each eight consecutive
omission labels in 65 bits, with complete groups since $p\ge50$.
Header zero holds eight ordinary eight-bit fields in order.
Header one marks at least one label 256, then eight flags.
Pack ordinary fields of positions 0--3 forward from the
remaining payload's start, and 7--4 backward from its end.
The payload fits because at most seven labels are ordinary.
Read header, then on header one the target flag and earlier
flags on its side if ordinary, then the selected field.
Worst label probes by position are $(10,11,12,13,13,12,11,10)$.
Return the label in nine bits. Charge that probe bound per
occupied block, or at most one eighth of it per term by
the same eight-term occupancy. Choose the syndrome
minimizing summed term weights by fixing the three group
position bits in the affine counts. The mean weight is
$23/2$ across positions, so $B=8+(23/2)/8=151/16$.
Extra right bits per input bit are $65/(8\cdot256\cdot8)$.

Character orthogonality gives the target digit after subtracting
the signed raw corrections: the selected spectral sum weighted
by $(-1)^{u\cdot i}$, divided by $K$, equals
$\sum_w (-1)^{w\cdot\zeta}D_{i+y\odot c(w)}$ for target $i$
and chosen syndrome $\zeta$. The client regenerates $\zeta$
from $y$. The left reads the same raw erasure union as proof.md.
Deficient masks use the ordinary direct raw response. Use the
maximum-width root mask with low projections, shifting only the
targeted component. Both full local query words are uniform,
and fixed-state local execution preserves complete-view privacy.

Choose the least nonnegative $d$ with
$2A4^d3^p\ge B4^p$. In the table $1/2<B/A<2$.
Thus $d\ge10\ge v-r$ since $p\ge50$ and $\xi>1/5$.
With $z=2^{d-\xi p}$, the rounded range is
$\sqrt{B/(2A)}\le z<\sqrt{2B/A}$.
It gives raw volume $<M$ since $Z/3^v<3/2$, $z<2$,
and $3(\sqrt3/2)^{50}<1$. The code is injective, and the
combined head charge is at most $H M^\theta$ with
$H=(3/\sqrt2)\sqrt{AB}$ by convexity at those endpoints.

## Eight width inequalities

Below $s/100\le(v+1)^\theta$. For $v<15$ the integer $R$ is
$\lfloor 10^4(v+1)^{19}100^{24}/s^{24}\rfloor>10^4$ and
$3^{12}>2^{19}$. At $v=15$ use $16^\theta=9$.
For each row $U/1000$ bounds $H$ as certified by the
positive numerator
$\Delta=2\cdot3^v2^vU^2-9vZ(2^v B)10^6$.
The last column bounds the plain canonical head's
$H_0=3\sqrt{v(v+1)/2}$ in the same units.

| $v$ | $s$ | $R$ | $Z$ | $U$ | $\Delta$ | $1000H_0$ upper |
|--:|--:|--:|--:|--:|--:|--:|
|8|569|10183|6912|18919|8851825152|18001|
|9|618|10381|20304|20569|43611789312|20125|
|10|667|10172|62784|22549|5206034737152|22249|
|11|715|10025|183168|24459|16617696694272|24373|
|12|761|10272|540432|26461|99984906842112|26496|
|13|807|10267|1649728|28488|1012981857988608|28619|
|14|853|10068|4868992|30430|9365515396300800|30741|
|15|900|exact|14480128|32461|23634644042760192|32864|

For each row $U<1000(2029/500)(s/100-1)$, with the
smallest slack 3 at width 15: $32464-32461=3$.
The plain upper column
is below $1000(33/8)(s/100-1)$ by at least 136.
For normalized remainder $0\le y<1$, concavity gives
$(v+y)^\theta-y^\theta\ge(v+1)^\theta-1$.
Thus the ranked head costs at most $2029/500$ times
the decrease in the remaining length raised to $\theta$.

Below $2^{53}$ use the plain balanced version of the
canonical partition (finite-layout.md), with $A=v$, $B=v+1$
in the same dimension rule. Its volume fits since
$(3/2)(\sqrt3/2)^5<1$. Below 256 bits finish with literals
on zero. The plain column gives coefficient $33/8$.
The terminal coefficient difference $67/1000<1/12$ costs
less than $2^{39}$ since $\theta<4/5$ and
$2^{53\theta}<(3/2)2^{42}$. Telescoping and charging the
literals and upload gives $W\le (2029/500)n^\theta+2^{39}+256+2\ell$.

For $v=8$ the overhead ratio is $65/16384<1/252$.
For $v\ge9$ it is $(v+1)/(v2^v)\le10/4608<1/252$.
Plain remainder excess is at most $l/8<2^{50}$.
Right and aggregate excess thus fit $\lfloor n/252\rfloor+2^{50}$;
they also fit $n/8$ by the per-head allowance. At $n\ge2^{80}$
compare all complete candidates inside the tighter state cap,
including raw-only and this ranked partition. Its cost also
fits every earlier declared power bound and $33/8$ there,
since $(33/8-2029/500)n^\theta>2^{39}$.
Below the gate compare without this cap and offer the
balanced plain partition too. Both $b_0,r_0$ bounds remain
eventual since they diverge.

Ranks, labels and arithmetic have bounded widths. Use the
packed transform and setup lookup on complete consecutive
low blocks and fixed label groups, and direct processing for bounded smaller
lengths. The planner and affine counts use
$O(2^d\operatorname{poly}(\ell))$ per head. Raw enumeration,
addressing and decoding use proof.md's charged operations.
The lengths shrink by a factor at least eight. This gives
the same joint setup, client and server work bounds.

## Charge successive rounding phases together

The same selected layout also has price $C=809/200$ with
additive term $2^{40}+256+2\ell$. Analyze ranked steps with
$p\ge54$. For $v\le14$, each existing upper $U$ is below
$1000C(s/100-1)$. For $v=15,y<7/8$, the lower drop is
$(127/8)^\theta-(7/8)^\theta>9(9937/10000)-9/10$,
using $(9937/10000)^5<(127/128)^4$, $\theta<4/5$,
and $(7/8)^{19}<(9/10)^{24}$. This suffices for $U=32461$.

For $v=15,y\ge7/8$, pair with the next step, at $p-4$ and
$v'=\lfloor16y\rfloor=14$ or 15. Write $\beta=B/A$ and
$\beta'=B'/A'$ for the two rows. If $\delta=d'-d$ then
$z'=\lambda z$, $\lambda=(16/9)2^\delta$. The balance
ranges and $9/10<\beta'/\beta<11/10$ give
$9/40<\lambda^2<22/5$, leaving $\delta=-1,0$ only.
Use
\[
 L=\max(\beta/2,\beta'/(2\lambda^2)),\qquad
 U=\min(2\beta,2\beta'/\lambda^2).
\]
The two-step cost divided by $M^\theta$ is bounded by
$a z+c/z$, where $a=A+A'\lambda/9$, $c=B+B'/(9\lambda)$.
At $x=L,U$ the squared bound is $(ax+c)^2/x$.
The following ceilings in units $1/1000$ follow by squaring
and cross multiplication at those rational endpoints.

| $v'$ | $\delta$ | At $L$ | At $U$ |
|---:|---:|---:|---:|
|14|-1|34821|35736|
|14|0|35736|34821|
|15|-1|35016|35951|
|15|0|35951|35016|

Convexity in $z$ fills the clipped intervals. For $v'=14$,
the pair's power drop is at least $9(255/256)-1/9$, by
concavity at $y=15/16$ and $(255/256)^\theta\ge255/256$.
For $v'=15$ the lower drop is $9-1/9$, at $y=1$.
The respective maxima 35736 and 35951 lie below $1000C$
times these bounds. Charge disjoint such pairs, so telescoping
covers every step until $l<2^{57}$. The residue uses the
earlier $2029/500$ price and its $2^{39}+256$ allowance
before upload. Here $\theta<127/160$ by $3^{80}<2^{127}$,
so $2^{57\theta}<(6/5)2^{45}$ by $(6/5)^4>2$.
The price difference $13/1000$ costs less than $2^{39}$ more.
This proves the new price for the same layout, alongside the
old bound and the same state cap.

## Charge the largest two widths with a third phase

The same layout also has price $C=1617/400$ and additive
$2^{41}+256+2\ell$. Analyze $p\ge58$. The existing singleton
tests and the pair ending at $v'=14$ pass at this price.
For the pair with both widths 15, write $y'=16y-15$.
If $y'<3/4$, its power drop exceeds $9(1023/1024)-4/45$
by concavity and $(3/4)^{19}<(4/5)^{24}$. Thus 35951/1000
is within price. Otherwise append the third step at $p-8$,
of width $v''=\lfloor16y'\rfloor\in[12,15]$.

Let $\delta_1=d'-d,\delta_2=d''-d'$, each $-1$ or zero by
the same balance test, since rows 12--15 have
$9/10<(B''/A'')/(B'/A')<11/10$. Put $\lambda_1=(16/9)2^{\delta_1}$,
$\lambda_2=\lambda_1(16/9)2^{\delta_2}$. Intersect the
old $[L,U]$ for $z^2$ with
$[B''/(2A''\lambda_2^2),2B''/(A''\lambda_2^2)]$.
Add $A''\lambda_2/81$ and $B''/(81\lambda_2)$ to the paired
$a,c$. The entries are endpoint ceilings in units $1/1000$,
evaluating $(ax+c)^2/x$ for the updated coefficients.
An empty intersection has a dash.

| $v''$ | $(-1,-1)$ | $(-1,0)$ | $(0,-1)$ | $(0,0)$ |
|---:|---:|---:|---:|:---:|
|12|34566,36260|35331,34566|36260,35331|–|
|13|34690,36285|35357,34690|36285,35357|–|
|14|34678,36308|35380,34678|36308,35380|–|
|15|34684,36331|35404,34684|36331,35404|–|

The triple leaves less than $M/256$. With fixed three
digit widths, concavity puts the worst power drop at the
upper length $M(16-(15-v'')/256)$. Use
$D=9(1-(15-v'')/4096)-1/81$ as a lower bound.
Each table entry is below $1000CD$ by direct rational
comparison, with smallest unscaled slack $43/27000$.
Use disjoint triples, pairs and singletons, until $l<2^{61}$.
The inherited paired bound supplies $2^{40}+256$ before
upload on that remainder. The price difference is $1/400$.
Since $61\theta<97/2$ and $2^{1/2}<3/2$, this difference
costs less than $2^{40}$, giving the stated additive bound.
