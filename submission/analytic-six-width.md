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
The plain tail adds less than $2^{50}$. At $n\ge2^{80}$
this option fits $\lfloor n/54\rfloor+2^{50}$.
Compare complete $W$ with the earlier balanced selector,
retaining its result on ties. Its $n/252$ state cap still
applies whenever it is chosen. The common cap is $n/54$
plus the terminal allowance at large lengths. All state
additions also fit the earlier $n/8$ allowance. The same
uniform packed work and privacy apply to both options.

## Third phase for the highest pair

Also $C=1573/400$ with $5\cdot2^{39}+256+2\ell$. For $p\ge56$ the singleton and
pair tests above pass at $C$ except pair $(11,7)$.
Write $y'=8y-7$. For $y'<3/4$ its drop exceeds
$715045/100000-77/500$: concavity at $y=31/32$,
$\lfloor10^5(11+31/32)^{527/665}\rfloor=715045$ and
$(3/4)^\theta<4/5$. This pays $27449/1000$.

For $y'\ge3/4$ add the next head, at $M/64$ with width
$w'=\lfloor8y'\rfloor=6$ or 7. Let $\delta_1,\delta_2$
be the consecutive dimension differences, each $-1,0$.
Then $z''=\mu z$, $\mu=(64/27)2^{\delta_1+\delta_2}$.
Clip the paired interval by
$[B''/(2A''\mu^2),2B''/(A''\mu^2)]$.
Add $A''\mu/27$ and $B''/(27\mu)$ to $a,c$.
Below are both endpoint ceilings in units $10^{-5}$,
with $P=\lfloor10^5(11+7/8+(w'+1)/64)^{527/665}\rfloor$.

| $w'$ | $P$ | $(-1,-1)$ | $(-1,0)$ | $(0,-1)$ | $(0,0)$ |
|---:|---:|---:|---:|---:|:---:|
|6|715784|2734588,2797180|2680221,2734588|2797180,2680221|–|
|7|716524|2703770,2803132|2687124,2703770|2803132,2687124|–|

Use integer powers for $P$, with $3^{665}>2^{1054}$.
The lower drop is $P/10^5-1/27$. Each ceiling divided
by $10^5$ is below $C$ times the drop, with minimum
slack $91301/270000000$. Charge distinct such triples,
pairs and singletons. For $l<6\cdot2^{56}$ keep the earlier
price and no-upload allowance $2^{41}+256$.
The extra difference is below $2^{39}$ since
$(3937/1000-C)(83/20)3^{28}<2^{39}$. Add one upload.

## Mixed packs for state cap 56

Use the last grouping as a layout rule while $p\ge56$.
If a group starts at width six and is a singleton or a
pair $(6,6)$, use the following mixed format on each of
its heads. In all other groups use the original format.
Below this gate use the original six-width remainder.

In the first five of sixteen top-frequency banks, use
64 six-bit ranks per block, omitting the first absent
residue among $0,\ldots,64$. Pack pairs of labels in
13 bits. Header zero holds two ordinary six-bit labels.
Header one gives two flags for label 64 and one six-bit
field for the remaining ordinary label, if any. Read the
header and target flag when needed, then at most six
field bits, for at most eight probes. Send a seven-bit
canonical label. Each packed bank has complete pairs
since its block count is even. Outside these banks keep
the moved-slot ranks and their six-bit labels. Setup
uses bounded label carries and the packed lookup.

Full rank selects at least four fields in each occupied
64-slot block. Per selected term charge two extra bits
in the packed banks, and $6/4$ outside plus one for a
moved slot. Compute the weights by fixing bank bits
and, for outside moved slots, all six low bits.
Choose the least minimum-weight syndrome. Averaging
gives right coefficient $(5/16)8+(11/16)(481/64)=7851/1024$.
The raw coefficient $56/9$ is unchanged. Use the same
balanced dimension with this new $B$. The rank correction
and four-term occupancy still apply. The public layout,
unchanged mask projections and fixed local execution
preserve recovery, privacy and work bounds.

The new singleton with $y<3/4$ has upper $14652/1000$
by $H=3\sqrt{AB/2}$. It is below $(1573/400)(45413/10000-4/5)$.
For $(6,6)$ recompute the two clipped endpoints with this
$B$ in both heads. The upper thousandths at $\delta=-1$ are
16684, 17320, and reverse at zero. Both are below
$1000(1573/400)(46078/10000-77/400)$.
All other group prices remain valid. Thus the modified
layout retains every six-width price by telescoping,
applying each old no-upload allowance on the final remainder.

Mixed excess per record is $(7-5/32)/64=219/2048$,
or $73/4096$ per input bit, below $1/56$.
An unchanged $(6,7)$ pair spends $7/64+(8/128)/8=15/128$,
below its consumed length $(55/8)/56$ in budget units.
A group starting at width at least seven spends at most
$1/16+7/(64\cdot8)+7/(64\cdot64)<7/56$ per $M$.
The terminal surplus beyond $l/56$ is less than
$(7/384-1/56)6\cdot2^{56}+(1/8)6\cdot2^{50}=(25/7)2^{48}<2^{50}$.
At $n\ge2^{80}$ the final comparison uses the earlier
balanced option and this modified option under
$\lfloor n/56\rfloor+2^{50}$, keeping the same cost bounds.

## Four-label groups and cap 61

Replace the width-six layout rule while $p\ge54$. For
$y<7/16$ use the first head alone with all banks packed.
For $7/16\le y<7/8$ append a ranked head at $M/16$, with
width $w=\lfloor16y\rfloor$ from the listed codes.
For $7/8\le y<243/256$ append width seven at $M/8$.
Use the packed proportions below. At $y\ge243/256$ use
a single width-seven ranked head of virtual length $7M$.
All real bits keep their indices and the virtual suffix
is public zero. The left stores only real bits and omits
known zeros from its reply, which the client reinstates
in erasure order. The right charges its full virtual
transform and labels. This ends the remainder.
The real-to-virtual length ratio is bounded, so setup
and charged work retain their earlier bounds. The two
root masks, local projections and Walsh correction
still work for every genuine target.

In packed banks use full rank blocks and group four
labels in 25 bits. Header zero gives four six-bit fields.
Header one gives four flags for label 64, then positions
0,1 packed forward and 3,2 backward if ordinary. At most
three fields fit in the twenty-bit payload. A label
requires its header and flag when applicable, at most
one earlier flag on its side, and six field bits.
The respective bounds are 8,9,9,8. Send seven bits.
Each selected bank has complete groups since $p\ge54$.
Read the label once per occupied block of at least four terms.
Count affine term weights by the two block-position bits
as well as the bank and moved-slot equations. Averaging
gives packed $B=65/8$ and ordinary $481/64$; interpolate
at density $s/64$. The raw coefficient remains $56/9$.
Use the same bounded setup lookup and correction.

Write $G(x)=\lfloor10^5x^{527/665}\rfloor$, verified by integer
powers. The singleton has upper bill $1508311/10^5$ at
lower drop $(437414-51938)/10^5$ using $y=7/16$.
The padded width-seven bill is below $1642460/10^5$
at lower drop $464748/10^5$ using the actual length.
For the pairs use the same rational clipped phase
multipliers at offsets three and four. The ratios of
the balanced $B/A$ values lie between $4/5$ and $5/4$.
The table gives both endpoints at shift $-1$ in units
$10^{-5}$ and reverse at zero. $P$ is $G$ of the
upper initial normalized length.

| Successor | $s$ | $P$ | First | Second |
|:---|---:|---:|---:|---:|
|Offset 4, width 7|43|440776|1664957|1671252|
|Offset 4, width 8|28|444132|1663415|1678964|
|Offset 4, width 9|17|447480|1669582|1690809|
|Offset 4, width 10|8|450822|1699999|1707050|
|Offset 4, width 11|1|454158|1706697|1720214|
|Offset 4, width 12|0|457488|1724235|1740515|
|Offset 4, width 13|0|460811|1757037|1764961|
|Offset 3, width 7|25|464748|1727088|1776136|

The lower drops are $P/10^5-1/9$ at offset four,
and $(464748-12733)/10^5$ at offset three from the
remainder bound $19/256$. By the integer comparisons
every endpoint and the singleton cases pay $1573/400$.
For first widths above six retain the old groups,
using paired pricing at levels 54 and 55. Below 54
use the original six-width layout. Thus the same
telescoping and terminal prices apply for all envelopes.

Fully packed excess is $25/256$ per record, below $6/61$.
Per pair of normalized real length $f$, let $J$ be its
old moved-slot state excess. Packing saves $3s/(256\cdot64)$,
and each listed $s=\max(0,\lceil(256\cdot64/3)(J-f/61)\rceil)$
pays the pair under $f/61$. The padded row pays maximum
$1/16+13/256$ including overhang, below $(6+243/256)/61$.
Other initial widths have budget below $7/61$ as before.
Terminal surplus above slope $1/61$ is less than
$(7/384-1/61)6\cdot2^{54}+(1/8)6\cdot2^{50}=(226/61)2^{48}<2^{50}$.
Use the common large-input cap $\lfloor n/61\rfloor+2^{50}$.
