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

## Triple label packets and cap 60

Replace the width-six layout rule above at $p\ge54$.
Use these groups according to the first remainder $y$.

| $y$ | Heads after the first width six | Packed banks |
|:--|:--|:--|
|$[0,1/2)$|None|All|
|$[1/2,7/8)$|Offset 4, width $w=\lfloor16y\rfloor$|Table A|
|$[7/8,15/16)$|Offset 3, width 7|17 of 64|
|$[15/16,1)$|Offset 3 width 7, then offset 7 width $w=\lfloor128(y-7/8)\rfloor$|Table B|

All successors use original moved-slot ranks. The last
successor has $q\ge47$. Its low rank is at most nine
except width 15. Then $B/A>1$ and $47\xi>9.5$ give
$d\ge10$ from balance. For other widths $B/A>1/2$
gives $d\ge9$. The raw guard holds since $3(\sqrt3/2)^{47}<1$.
For first widths above six use the preceding original
groups, with pair pricing at $p=54,55$. Below $p=54$
use the original six-width layout.

In a packed prefix of $s/64$ of the blocks, use the earlier
full 64-rank block and pack labels in one prefix stream
of 19-bit triples.
Header zero holds three consecutive six-bit fields.
Header one gives three flags for 64, with ordinary
positions 0,1 packed from the left and 2 from the right
of the remaining payload. There are at most two fields.
For a requested label read its header and flag, then
one earlier flag if necessary for position 1, then its
six-bit field if ordinary. Maximum probes are 8,9,8;
send a seven-bit label. Tail labels of an incomplete
triple use seven bits each. Setup carries at most two
labels through the packed conversion.

Every occupied block has at least four selected terms.
Use its label-probe bound divided by four as the
per-term charge, plus the earlier moved-slot charge
outside the prefix. Count exact weighted cosets by
a table of syndrome and $\lfloor u/64\rfloor\bmod3$ for
frequency $u$.
Process each frequency bit, XOR its column into the
syndrome when set and add its power-of-two contribution
to the residue (zero on the six low bits). Enumerate
the fixed high banks and count any incomplete blocks
with fixed block indices. Minimize the weights exactly.
Average packed charge gives $B=97/12$ there (mean label
charge $25/3$ per block); the incomplete labels cost
less. Thus with fraction $s/64$ use
$B_1=481/64+(s/64)(97/12-481/64)$; keep $A=56/9$.
The DP adds $O(2^d\operatorname{poly}(\ell))$ work.

The singleton ceiling is $1504438/10^5$ and its lower
drop is $(440776-57736)/10^5$ at $y=1/2$ by integer
powers at $527/665<\theta$. For other rows let $P$ be the
floor of $10^5$ times the upper initial length to that
exponent. Every final remainder is at most one unit
of its last scale, except the shortened $(6,7)$ pair,
whose remainder is at most $M/16$. The drops use
$P/10^5-1/9$ for pairs and $P/10^5-214/10000$ for triples,
where $2187(214/10000)^2>1$.

For each added head at offset $j$ use its phase square
multiplier $m=(4/3)^j4^\delta$ for $\delta=d'-d$ relative to
the first head. Clip the first $z^2$ interval by
$[B'/(2A'm),2B'/(A'm)]$. The coefficient ratios lie
between $4/5$ and $5/4$, allowing $\delta=-1,0$ at
offset 3 or 4 and $-2,-1$ at 7. Add
$A'(2/3)^j2^\delta$ to $a$ and $B'2^{-j-\delta}$ to $c$.
The tables give upper ceilings $U$ in units $10^{-5}$
over all clipped endpoints of $(ax+c)^2/x$ after
taking square roots.

| A successor at offset 4 | $s$ | $P$ | $U$ |
|---:|---:|---:|---:|
|8|20|444132|1670136|
|9|8|447480|1681729|
|10|0|450822|1699322|
|11|0|454158|1719244|
|12|0|457488|1740515|
|13|0|460811|1764961|
|Short $(6,7)$ pair|17|464127|1767528|

| B third width | $s$ | $P$ | $U$ |
|---:|---:|---:|---:|
|8|12|464541|1800415|
|9|10|464955|1802857|
|10|9|465369|1806057|
|11|8|465783|1808993|
|12|7|466197|1812131|
|13|6|466611|1815412|
|14|5|467024|1818420|
|15|5|467438|1822506|

Each $U/10^5$ is below $1573/400$ times its lower
drop. The singleton also passes this test. Convexity
preserves each price. At $p\ge56$ use the strongest
price. Levels 54 and 55 also fit the older paired price,
so they retain its allowance on the last remainder.
Below 54 the original six-width charges apply.

Packing saves $s/(64\cdot96)$ extra bits per first-head
record, up to two bits of final partial labels per head.
For each row with total consumed length $fM$, write
$J M$ for original uncompressed excess. The listed
$s=\max(0,1+\lfloor64\cdot96(J-f/60)\rfloor)$ gives
$J-s/(64\cdot96)<f/60$. Denominators divide $15\cdot2^{22}$,
so slack pays the at most $2^{1-p}$ residual debit.
The singleton costs at most $19/192+2^{1-p}<6/60$.
Other initial widths have budget below $7/60$ as before.
The final remainder surplus is less than
$(7/384-1/60)6\cdot2^{54}+(1/8)6\cdot2^{50}=(18/5)2^{48}<2^{50}$.
Apply the final large-input comparison under
$\lfloor n/60\rfloor+2^{50}$.
