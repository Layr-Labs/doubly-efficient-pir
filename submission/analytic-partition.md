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

In every $2^v$-frequency block, store slot zero canonically.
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
$\Delta=2\cdot3^v2^vU^2-9vZ(v2^v+v2^{v-r}+1)10^6$.
The last column bounds the plain canonical head's
$H_0=3\sqrt{v(v+1)/2}$ in the same units.

| $v$ | $s$ | $R$ | $Z$ | $U$ | $\Delta$ | $1000H_0$ upper |
|--:|--:|--:|--:|--:|--:|--:|
|8|569|10183|6912|18480|97144012800|18001|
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

For $v\ge8$, $(v+1)/(v2^v)\le9/2048<1/227$.
Plain remainder excess is at most $l/8<2^{50}$.
Right and aggregate excess thus fit $\lfloor n/227\rfloor+2^{50}$;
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
low blocks, and direct processing for bounded smaller
lengths. The planner and affine counts use
$O(2^d\operatorname{poly}(\ell))$ per head. Raw enumeration,
addressing and decoding use proof.md's charged operations.
The lengths shrink by a factor at least eight. This gives
the same joint setup, client and server work bounds.
