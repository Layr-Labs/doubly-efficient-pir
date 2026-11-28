# Six-width balanced option

Add a complete option that takes the largest $M=2^p$ with
$6M\le l$ on each remaining length $l\ge6\cdot2^{50}$.
The head has $v=\lfloor l/M\rfloor\in[6,11]$ and real
remainder $yM$, $0\le y<1$. Use the rank and moved-slot
format of analytic-partition.md's $v>8$ rows at all six
widths. Fix height $h=v$. For 6 use dual columns
$(1,1,2,2,3,3)$ (three nonzero words all of weight 4).
For 7 use columns $1,\ldots,7$ (seven weight-four words).
For 8--11 use the existing duals.

The raw coefficient is $A=vZ/3^v$ and the right
coefficient $B=v+v/2^r+2^{-v}$, where $r$ is the dual rank.
The same dimension balance, signed correction, packed
Walsh setup and local mask projections apply. Here
$1/2<B/A<2$ and $Z/3^v<3/2$. Thus $d\ge10\ge v-r$,
$d<p$ and raw volume is below $M$, as in the ranked proof.
The normalized head upper bound remains
$H=3\sqrt{AB/2}$.

Let $F(x)=\lfloor10000x^{42/53}\rfloor$, an integer via
$F(x)^{53}\le 10000^{53}x^{42}<(F(x)+1)^{53}$.
Since $3^{53}>2^{84}$, $42/53<\theta$. Rows display
an upper $U$ for $1000H$ and $S=F(v+1)$, $T=F(v+3/4)$.

| $v$ | $r$ | $Z$ | $U$ | $S$ | $T$ |
|---:|---:|---:|---:|---:|---:|
|6|2|756|14507|46741|45413|
|7|3|2376|16425|51958|50667|
|8|3|6912|18480|57041|55782|
|9|3|20304|20569|62008|60777|
|10|4|62784|22549|66873|65666|
|11|4|183168|24459|71647|70461|

These give $U/1000<(397/100)(S/10000-1)$ by multiplication.
Concavity supplies the drop $(v+1)^\theta-1$ at $y=1$.
The stronger comparison
$U/1000<(3937/1000)(T/10000-4/5)$ applies at $y<3/4$,
since $(3/4)^{19}<(4/5)^{24}$. Thus these short-remainder
heads already pass at $3937/1000$.

At $p\ge53,y\ge3/4$ pair the head with the next one.
Its scale is $M/8$ and width $w=\lfloor8y\rfloor\in\{6,7\}$.
Write $\beta=B/A$, $\gamma=B'/A'$, $\delta=d'-d$.
Then $z'=\lambda z$, with $\lambda^2=(64/27)4^\delta$.
The balance intervals and $4/5<\gamma/\beta<5/4$ give
$1/5<\lambda^2<5$, so only $\delta=-1,0$ occur.
At $x=z^2$ the clipped endpoints are
$\max(\beta/2,\gamma/(2\lambda^2))$ and
$\min(2\beta,2\gamma/\lambda^2)$.
The coefficients are $a=A+A'(8/27)2^\delta$ and
$c=B+B'2^{-\delta}/8$, including the factor $(1/8)^\theta$
for the smaller head. Evaluate $(ax+c)^2/x$ at both ends.
The table gives upper thousand-unit ceilings for $\delta=-1$.
For $\delta=0$ the endpoint bounds occur in reverse order.

| $v$ | $w$ | $F(v+(w+1)/8)$ | First | Second |
|---:|---:|---:|---:|---:|
|6|6|46078|16518|17149|
|6|7|46741|17017|17526|
|7|6|51314|18278|19057|
|7|7|51958|18703|19416|
|8|6|56412|20219|21113|
|8|7|57041|20671|21475|
|9|6|61393|22196|23203|
|9|7|62008|22672|23568|
|10|6|66270|24052|25181|
|10|7|66873|24467|25535|
|11|6|71055|25852|27091|
|11|7|71647|26296|27449|

With $P$ the third column, both ceilings are less than
$3937(P/10000-77/400)$ in each row. The power drop is
at least $P/10000-77/400$ by concavity at $y=(w+1)/8$
and $27(77/400)^2>1$. Convexity gives the complete phase
intervals. The last allowed bill is $3937(71647/10000-77/400)=27449.5514$, above 27449.

Charge disjoint pairs and singletons until $l<6\cdot2^{53}$.
Continue the same layout using the single-head price $397/100$
until $l<6\cdot2^{50}$, then the balanced plain option.
The plain surcharge is below $2^{39}$ since
$6^\theta<83/20$ from $3^{80}<2^{127}$ and
$6^{127}20^{160}<83^{160}$, and
$(33/8-397/100)(83/20)3^{25}<2^{39}$.
The additional price difference at $6\cdot2^{53}$ is
less than $2^{40}$ since $3\sqrt3<26/5$ and
$(397/100-3937/1000)(83/20)(26/5)3^{25}<2^{40}$.
This gives price $3937/1000$ with $2^{41}+256+2\ell$,
and the separate $397/100$ with $2^{39}+256+2\ell$.

Ranked state surplus is at most $7n/384<n/54$.
The plain tail adds less than $2^{50}$. Compare complete $W$ with the earlier balanced selector,
retaining its result on ties and its $n/252$ cap when chosen. All state
additions also fit the earlier $n/8$ allowance. The same
uniform packed work and privacy apply to both options.

## Padded cutoffs and price 3897/1000

For $p\ge54$ use the width-six rule below and the following
rule for $v\ge7$. Set $u=238,230,225,220,216$ at widths
7 through 11. If $y\ge u/256$, finish in one padded width-$(v+1)$
head, with public zero suffix and ordinary moved-slot ranks.
Its excess including the virtual overhang, divided by $M$,
is at most $1-u/256+(v+2)/2^{v+1}<(v+u/256)/73$ in each row.
The left stores only genuine bits. Below the padded cutoff,
use one head, except append width six at $M/8$ when $v\in\{8,9,10,11\}$
and $y\ge3/4$, restricting this to $y<13/16$ at $v=11$.
At $v=11$ use width five for $5/8\le y<3/4$
and a padded width-seven last head for $13/16\le y<u/256$.
The padded pair finishes the real suffix and has normalized
excess at most $1/16+12/2048+8/1024<(11+13/16)/73$.
These heads use moved-slot ranks. The width-five
check has columns $(1,1,2,3,3)$, giving $Z=264,r=2$.
The excess is at most $(v+1)M/2^v+6M/(8\cdot32)<vM/73$
in the nonpadded rows, including those with no successor.

Except for the single balanced padded heads, take the greatest
integer $d_0$ with $4^{d_0}3^p\le4^p$. Thus
$d_0=\lfloor\xi p\rfloor$ and
$t=4^{d_0}3^p/4^p\in(1/4,1]$ by maximality.
For a head at $q=p-j$ set $d=d_0+e$. The combined charge
$A_w(3/2)^q2^d+B_w2^{q-d}$ divided by $M^\theta=3^{p/2}$
is
$$
 \frac{2^e(2/3)^jA_wt+2^{-j-e}B_w}{\sqrt t},
$$
since $\sqrt t=2^{d_0-\xi p}$. The same identity holds for
a reply price with its own $B_w$. Also
$2^{d-\xi q}=2^{e+\xi j}\sqrt t$.
Minimize separately over $e=1,0$ for the first head
and $e=0,-1$ for the successor. Add one candidate at
width nine with $e=0$, columns $(1,2,5,6,7,9,10,13,14)$,
$Z=21792,r=4$. At width ten add $e=1$, columns
$(1,1,2,2,3,4,5,6,7,7)$, $Z=60048,r=3$.
Here $q\ge51$, $d_0-1\ge10$ by $3^{27}<2^{43}$, and $d<q$
by $\xi<1/4$. The phase identity gives $2^{d-\xi q}\le2$
for the stated shifts, so $3(\sqrt3/2)^{51}<1$ certifies volume.

Write $G$ as below. With upper remainder $b$, consumed
remainder $f$, use lower drop $D=(G(v+b)-G(b-f)-1)/10^5$
for $b>f$, by concavity. For padding use $D=G$ of the lower
real endpoint divided by $10^5$, including the padded pair. The first table gives $10^5D$
and the largest upward coefficient ceiling in units $10^{-5}$
at $t=1/4,1$ and all line crossings within each head.
Use the smaller numerator in each head before applying convexity.
The padded table uses $H=3\sqrt{A_{v+1}B_{v+1}/2}$.
Every ceiling is below $(3897/1000)(10^5 D)$.

| $v$ | Successor | $10^5D$ | Ceiling |
|---:|---:|---:|---:|
|7|none|421605|1642460|
|8|none|478244|1847922|
|8|6|543291|2111206|
|9|none|528195|2043062|
|9|6|594448|2306296|
|10|none|577093|2243579|
|11|none|629817|2445854|
|10|6|644683|2506794|
|11|5|685422|2670760|
|11|6|696525|2709067|
|11|7 padded|707637|2744837|

| Padded from $v$ | $10^5D$ | Ceiling |
|---:|---:|---:|
|7|515992|1847922|
|8|565344|2056895|
|9|614169|2254805|
|10|661996|2445854|
|11|709120|2646057|

At $p<54$ retain the original layout. Below $6\cdot2^{54}$
its groups pay $3937/1000$ until below $6\cdot2^{53}$,
then $397/100$ with surcharge $2^{39}+256$ before upload.
Relative to $3897/1000$ the total price gap is less than
$(83/20)((40/1000)3^{27}+(33/1000)(7/4)3^{26})<4\cdot2^{39}$.
Telescoping and one upload yield $5\cdot2^{39}+256+2\ell$.
The other envelopes follow by the same boundary prices.

## Half-scale heads and cap 73

At $v=6,p\ge54$ use the following rows, starting at the preceding
upper endpoint (initially zero) and ending before $b$.
A head $(j,w)$ has width $w$ at scale $M/2^j$. Consume in head
order. A padded last head takes all remaining real bits, with
public zeros at virtual vacancies. The left skips zero positions
and the client restores them. The right charges all virtual positions.
The two masks apply at genuine virtual indices. All maps are public,
with bounded expansion and the earlier work and privacy bounds.

Superscript $c$ means store all coefficients canonically at $w+1$
bits. Use rank-zero low check ($w$ independent low columns), so
$A=w,B=w+1$. Other heads use the moved-slot format with
$A=wZ/3^w,B=w+w/2^r+2^{-w}$, except $R(k,s)$ below.
All head state overheads per $M$ are $(w+1)/2^{w+j}$
for moved slots or $2^{-j}$ for canonical coefficients.
With $f=\sum w/2^j-6$, compare their sum to $(6+f)/73$
if real, or add $f-a$ and compare to $(6+a)/73$ at the
row's lower endpoint $a$ if padded. All earlier heads are real.

$R(k,s)$ is a padded width-fourteen head at $M/2$.
Reserve records with low six index bits zero unless the next
$k$ bits are all zero. Fill actual data in order in allowable
positions. Capacity is $7M(1-(1-2^{-k})/64)$.
Every 64-slot low frequency block's sum equals 64 times the
high Walsh coefficient of the eligible low-zero raw slice.
It depends on no frequency bits at the $k$ fixed raw positions.
In the first $s$ of 1024 high banks, omit the coefficient at
low-six index zero in each such group and store its sum once
per distinct projection dropping those $k$ bits. The bank bits
are disjoint from them. Keep the primary width-fourteen omission
label for the retained ranks in every affected block; its
available alphabet and local access are unchanged. Outside the
banks use ordinary moved slots. Conditional sums and alias
indices are computed at setup from the ordinary transform.

To recover a selected omitted coefficient, read the 15-bit sum
and other 63 ranks in its low-six group, and subtract their lifted
values. All these ranks use the already charged primary label.
The canonical result costs at most this allowance to send.
Thus add $883s/(64\cdot1024)$ to $B_{14}$ and use minimum weighted
syndrome by counting affected banks and low-six zeros. The deleted
fields save at least 14 bits per group, offset by one 15-bit sum
for each $2^k$ groups. The ordinary normalized state overhead
therefore falls by $(s/1024)(14-15/2^k)/128$.
The public left and client map uses the period $2^{6+k}$ reserve.
Standard Walsh recovery applies over the filled virtual head.
Per group, all extra local work is bounded in the fixed widths.

Use $d_0,t$ and the affine lines above. Minimize over $e=-1,0,1$,
also $-2$ for canonical heads at $j\ge5$.
Use ordinary checks, with the rank-three width-six alternative
$(1,2,3,4,5,6)$ giving $Z=864$ and the width-three checks
$(1,1,1),(1,2,3)$ giving $(r,Z)=(1,28),(2,36)$.
The extra width-twelve and thirteen checks are below.
Each kernel fits $d_0-2\ge9$; $q=p-j\ge47$ and $d<q$ by $\xi<1/4$.
Here $2^{d-\xi q}<8$ since $\xi<1/4$ and $j\le7$,
and $Z/3^w<3/2$, so $12(\sqrt3/2)^{47}<1$ gives the raw guard.

| $w$ | $r$ | $Z$ | Alternative columns |
|---:|---:|---:|:---|
|12|5|566272|1,3,10,12,14,17,19,21,24,26,28,30|
|13|4|1609632|1,2,3,4,5,6,7,9,10,11,13,14,15|

Let $G(x)=\lfloor10^5x^{527/665}\rfloor$ by integer powers.
Use $D=(G(6+b)-G(b-f)-1)/10^5$ for real rows and
$D=G(6+a)/10^5$ for padded ones. The last column bounds
$10^5$ times the sum of the minimized head bills divided by $D$.
When there are two alternatives, compute each sum divided
by its own $D$ and take the smaller. Both layouts satisfy the
state cap, so either selection does. Evaluate endpoints at
$1/4,1$, within-head line crossings and the crossings of the
two normalized affine sums within each cell. The same convexity
test gives price $3897/1000$, since each ceiling is below 389700.

The short notation $P$ means $(1,13),(4,6)^c,(7,3)^c$.
A semicolon gives a real layout then a padded one.

| Heads | $b$ | Pad | $10^5D$ | Ceiling |
|:---|---:|:---:|:---|---:|
|(1,12)|19/64|no|391627|389342|
|(1,12),(5,9)|5/16|no|424253|389321|
|(1,12),(4,6)|3/8|yes|430669|389333|
|(1,12),(4,6)^c|53/128|no|428496|389461|
|(1,13)|1/2|yes|436152|375917|
|(1,13)|3/4|no|420824|389609|
|(1,13),(4,5)|13/16|yes|454158|389600|
|(1,13),(4,5)^c|435/512|no|452110|389570|
|(1,13),(4,6)^c|7/8|yes|459461|388195|
|(1,13),(4,6)^c|3655/4096|no|457709|389681|
|P|115/128|yes|461731|389653|
|P|3682/4096|no|461843|389558|
|P; R(3,76)|3685/4096|both|461628,462081|389546|
|P; R(3,68)|3691/4096|both|461280,462120|389223|
|R(3,52)|463/512|yes|462198|389215|
|R(2,21)|29/32|yes|462366|383669|
|(1,14)|1|yes|462470|379878|

Let $\eta=7/384-1/73$. If a $p=53$ group occurs it is
unique. At first width at least seven its excess is below
$7M/73$ and remainder below $M$. At width six a singleton
has surplus at most $6\eta M$ and remainder below $3M/4$.
A pair has surplus at most $(27/4)\eta M$ and remainder below
$M/8$. Remaining ranked surplus costs at most $\eta$ times
its length and the small plain part at most $(1/8)6\cdot2^{50}$.
The totals with or without a level-53 group are bounded by
$(28009/28032)2^{50}$ or $(565/584)2^{50}$. Thus common
large-input excess is at most $\lfloor n/73\rfloor+2^{50}$.
