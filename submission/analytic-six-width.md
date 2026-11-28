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

## Padded cutoffs and price 39/10

For $p\ge54$ use the width-six rule below and the following
rule for $v\ge7$. Set $u=234,226,220,214,210$ at widths
7 through 11. If $y\ge u/256$, finish in one padded width-$(v+1)$
head, with public zero suffix and ordinary moved-slot ranks.
Its excess including the virtual overhang, divided by $M$,
is at most $1-u/256+(v+2)/2^{v+1}<(v+u/256)/63$ in each row.
The left stores only genuine bits. Below the padded cutoff,
use one head, except append width six at $M/8$ when $v\ge10$
and $y\ge3/4$, or width five there when $v=11$ and
$5/8\le y<3/4$. Those heads use moved-slot ranks. The width-five
check has columns $(1,1,2,3,3)$, giving $Z=264,r=2$.
The excess is at most $(v+1)M/2^v+6M/(8\cdot32)<vM/63$
throughout these rows, including the cases with no successor.

For nonpadded heads use phase $t$ and $d_0$ as below. For
a head of width $w$ at $M/2^j$, and dimension $d_0+e$,
the numerator line is
$2^e(2/3)^j A_w t+2^{-j-e}B_w$.
Minimize separately over $e=1,0$ for the first head
and $e=0,-1$ for the successor. Add one candidate at
width nine with $e=0$, columns $(1,2,5,6,7,9,10,13,14)$,
$Z=21792,r=4$. At width ten add $e=1$, columns
$(1,1,2,2,3,4,5,6,7,7)$, $Z=60048,r=3$.
The range $q=p-j\ge51$, $d_0-1\ge10$ (since $3^{27}<2^{43}$) and
$2^{d-\xi q}\le2$ give admissible dimensions and raw volume.

Write $G$ as below. With upper remainder $b$, consumed
remainder $f$, use lower drop $D=(G(v+b)-G(b-f)-1)/10^5$
for $b>f$, by concavity. For padded rows take
$D=G(v+u/256)/10^5$. The first table gives $10^5D$
and the largest upward coefficient ceiling in units $10^{-5}$
at $t=1/4,1$ and all line crossings within each head.
Use the smaller numerator in each head before applying convexity.
The padded table uses $H=3\sqrt{A_{v+1}B_{v+1}/2}$.
Every ceiling is below $(39/10)(10^5 D)$.

| $v$ | Successor | $10^5D$ | Ceiling |
|---:|---:|---:|---:|
|7|none|422059|1642460|
|8|none|473962|1847922|
|9|none|524522|2043062|
|10|none|577093|2243579|
|11|none|629817|2445854|
|10|6|646563|2506794|
|11|5|685422|2670760|
|11|6|695809|2709067|

| Padded from $v$ | $10^5D$ | Ceiling |
|---:|---:|---:|
|7|515186|1847922|
|8|564557|2056895|
|9|613206|2254805|
|10|660864|2445854|
|11|708008|2646057|

At $p<54$ retain the original layout. Below $6\cdot2^{54}$
its groups pay $3937/1000$ until below $6\cdot2^{53}$,
then $397/100$ with surcharge $2^{39}+256$ before upload.
Relative to $39/10$ the total price gap is less than
$(83/20)((37/1000)3^{27}+(33/1000)(7/4)3^{26})<4\cdot2^{39}$.
Telescoping and one upload yield $5\cdot2^{39}+256+2\ell$.
The other envelopes follow by the same boundary prices.

## Width six and cap 63

At $p\ge54,v=6$, use the table below for $0\le y<15/16$.
A row starts at the previous row's upper endpoint (initially zero)
and ends before $b$. A successor $(j,w)$ consumes $wM/2^j$
bits with ordinary moved-slot ranks. Consume each listed successor
in order; the rest is the new remainder. In the first head pack
the first $s$ of 128 equal consecutive frequency banks. Elsewhere
use moved-slot ranks. In packed 64-slot blocks use six-bit ranks
and the least missing label from $[0,64]$. Pack labels in groups
of eleven across bank boundaries. A final incomplete group uses
individual canonical labels and adds fewer than ten state bits.

For label width $w=6$ (also $w=7$ below), a group uses $11w+1$
bits. Header zero stores eleven ordinary $w$-bit fields. Header
one uses a mode bit. With exactly one escape label $2^w$, use
mode zero and a five-bit escape-location code. Assign all ten
weight-two words to positions other than position 5 in lexicographic
order of their pairs of set coordinates, and the zero word to
position 5. The ten fields store their ordinary labels in position
order except that the escape position, if different from 5, holds
position 5's label. A nonpivot target tests its two code bits for
escape and otherwise reads its field. Position 5 reads the code
and locates its own label. With two or more escapes use mode one,
eleven flags and at most nine ordinary fields. Pack positions
0–4 forward and 10–5 backward from the payload ends. The target
reads its flag and the earlier flags on its side if ordinary.
The position-wise bounds are $(10,10,11,12,13,14,13,12,11,10,10)$
at width six, one higher each at width seven. They sum to 126
and 137 respectively. A canonical label costs no more to emit
than these probe allowances.

Use width-six checks $(1,1,2,2,3,3)$ and $(1,2,3,4,5,6)$,
with $(r,Z)=(2,756),(3,864)$. In all heads $A=wZ/3^w$.
At width six use
$B=6+(1-s/128)(6/2^r+1/64)+(s/128)126/(11\cdot2^r)$.
Count a label once per occupied block, which contains at least
$2^r$ selected terms. The average charge per packed position
is at most $126/11$ including the incomplete tail. To minimize
the public syndrome weight, scan frequency bits high to low,
tracking the bank and block index modulo eleven (update
$a\mapsto 2a+b\pmod {11}$ on block bits) and the tail interval
alongside the affine syndrome. This adds only constantly many
states per syndrome. The existing masks and correction apply.

Use $d_0=\lfloor\xi p\rfloor$, $t=4^{d_0}3^p/4^p\in[1/4,1]$
and the affine numerator lines above. For the first head minimize
over both ranks with $e=1,0$; for each successor use $e=0,-1$
and ordinary checks plus the alternative checks of widths nine
and ten and these additional rows, when applicable.

| $w$ | $r$ | $Z$ | Columns |
|---:|---:|---:|:---|
|7|2|2232|1,1,1,2,2,3,3|
|12|5|566272|1,3,10,12,14,17,19,21,24,26,28,30|
|13|4|1609632|1,2,3,4,5,6,7,9,10,11,13,14,15|

Here $q=p-j\ge47$ and $d_0-1\ge10$; each kernel fits.
The multiplier $2^{d-\xi q}<4$ since $7\xi<2$, so the
raw-incidence guard follows from $(3/2)4(\sqrt3/2)^{47}<1$.

For these rows write $f=\sum w/2^j$ over successors, and
$J=7/64+\sum(w+1)/2^{w+j}$. The listed $s$ is
$\max(0,1+\lfloor(704\cdot128/10)(J-(6+f)/63)\rfloor)$.
It ensures $J-10s/(704\cdot128)+2^{-50}<(6+f)/63$,
including the packet tail. Use $G(x)=\lfloor10^5x^{527/665}\rfloor$,
with exact integer power comparisons. At the row's upper endpoint,
$10^5D=G(6+b)-G(b-f)-1$ bounds the power drop from below.
The final column bounds $10^5$ times the largest combined bill
at $1/4,1$ and all within-head line crossings. The affine-square
convexity test above gives coefficient $39/10$ throughout each row.

| Successors $(j,w)$ | $b$ | $s$ | $10^5D$ | Ceiling |
|:---|---:|---:|---:|---:|
|none|5/16|128|390887|1524243|
|(5,10)|13/32|86|420408|1635955|
|(5,13)|7/16|70|430998|1661870|
|(5,14)|1/2|66|429664|1671618|
|(4,8)|9/16|76|433020|1687853|
|(4,9)|5/8|58|436368|1697345|
|(4,10)|11/16|45|439710|1710769|
|(4,11)|3/4|33|443046|1723911|
|(4,12)|13/16|22|446376|1737389|
|(4,13)|7/8|13|449699|1753638|
|(4,14)|119/128|3|453717|1768596|
|(4,14),(7,7)|15/16|0|461988|1799622|

For $y\ge15/16$ finish with one width-seven head on $7M$
virtual bits. If $y<121/128$, reserve raw records with low
seven bits zero. Fill $7(127/128)M$ available bit positions
in order, with zeros in all unused positions. The sum of each
128-slot low frequency block is zero in the ring by character
orthogonality on those seven bits. Use moved-slot ranks but
omit slot zero's canonical representation in the first 61 of
256 high banks. Recover it if selected as the negative sum of
the 127 other lifted ranks. Its block label is already charged.
The extra allowance per selected omitted slot is $127\cdot7-8=881$.
The public minimum weighted syndrome bounds the charge by
$B=1009/128+881\cdot61/(128\cdot256)$ by averaging. Normalized
overhang and extra state are at most $451/4096<(6+15/16)/63$.

At $y\ge121/128$ use public trailing zeros and eleven-label
groups at width seven. The right charge is $B=7+137/(11\cdot8)$,
given eight-term occupancy; count as above. State excess
including overhang and tail is at most
$7/128+78/(11\cdot128)+2^{-50}<(6+121/128)/63$.
Both padded cases keep $A_7=1848/243$, charging all virtual raw
positions. Their standard rounded-balance bills are at most
1805252 and 1711238 in units $10^{-5}$ at drops 464127 and
464541 in those units, below the same coefficient.
Store only real bits on the left. Public rank and select in
the period-128 reserve or a suffix comparison map genuine
targets and erasure positions and let the client restore zeros.
The virtual Walsh identity and common mask privacy are unchanged.
Bounded group and repair operations retain all work orders.

Terminal surplus over slope $1/63$ is less than
$(7/384-1/63)6\cdot2^{54}+(1/8)6\cdot2^{50}=(82/21)2^{48}<2^{50}$.
Thus the common large-input cap is $\lfloor n/63\rfloor+2^{50}$.
