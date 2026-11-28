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
rule for $v\ge7$. Set $u=233,225,219,213,209$ at widths
7 through 11. If $y\ge u/256$, finish in one padded width-$(v+1)$
head, with public zero suffix and ordinary moved-slot ranks.
Its excess including the virtual overhang, divided by $M$,
is at most $1-u/256+(v+2)/2^{v+1}<(v+u/256)/62$ in each row.
The left stores only genuine bits. Below the padded cutoff,
use one head, except append width six at $M/8$ when $v\ge10$
and $y\ge3/4$, or width five there when $v=11$ and
$5/8\le y<3/4$. Those heads use moved-slot ranks. The width-five
check has columns $(1,1,2,3,3)$, giving $Z=264,r=2$.
The excess is at most $(v+1)M/2^v+6M/(8\cdot32)<vM/62$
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
|7|none|422173|1642460|
|8|none|474084|1847922|
|9|none|524650|2043062|
|10|none|577093|2243579|
|11|none|629817|2445854|
|10|6|646891|2506794|
|11|5|685422|2670760|
|11|6|696164|2709067|

| Padded from $v$ | $10^5D$ | Ceiling |
|---:|---:|---:|
|7|514985|1847922|
|8|564361|2056895|
|9|613014|2254805|
|10|660675|2445854|
|11|707822|2646057|

At $p<54$ retain the original layout. Below $6\cdot2^{54}$
its groups pay $3937/1000$ until below $6\cdot2^{53}$,
then $397/100$ with surcharge $2^{39}+256$ before upload.
Relative to $39/10$ the total price gap is less than
$(83/20)((37/1000)3^{27}+(33/1000)(7/4)3^{26})<4\cdot2^{39}$.
Telescoping and one upload yield $5\cdot2^{39}+256+2\ell$.
The other envelopes follow by the same boundary prices.

## Width-six sextets and cap 62

For $p\ge54$ and first width six use the rule below, with $M=2^p$
and $n_{\rm rem}=(6+y)M$. Use the preceding rule at other first widths. Below $p=54$ revert to the original six-width rule.

For $y<7/16$ use only width six and pack all its banks. For
$7/16\le y<15/16$ append width $w=\lfloor16y\rfloor$ at $M/16$,
and pack the first $s$ of 64 equal contiguous banks of the first
head. The successor uses the ordinary moved-slot layout.
As before count a label once per occupied low block.
In a packed block all 64 coefficients are six-bit ranks using
the least missing label in $[0,64]$. Group the packed labels
in consecutive sextets of 37 bits. Header zero gives six six-bit
fields. Header one gives six flags for label 64. Place the regular
fields of positions 0 through 2 forward and 5 through 3 backward
in the remaining 30 bits. The two streams fit because at least
one flag is set. Each position uses at most $(8,9,10,10,9,8)$
probes, including the header and relevant flags. The incomplete
final sextet consists of individual seven-bit labels. This adds
at most five bits in total and each incomplete label costs at most
the corresponding full-sextet bound. Emit canonical seven-bit
coefficients only in the moved slots of ordinary banks; packed
blocks emit their labels and ranks as before.

Choose the width-six binary kernel of the rank-two check with
columns $(1,1,2,2,3,3)$ or the rank-three check with columns
$(1,2,3,4,5,6)$, interpreting integers as binary vectors.
The dual weight enumerators are $1+3z^4$ and $1+4z^3+3z^4$,
so the raw coefficients from the same weighted dual formula
are $A_2=56/9,A_3=64/9$. Every occupied low block has at
least $2^r$ selected coefficients for check rank $r$.
Let $\gamma=s/64$. The averaged right charge is bounded by
$B_r=6+(1-\gamma)(6/2^r+1/64)+\gamma 9/2^r$.
Indeed the mean sextet weight is nine, and the remaining
prefix weights can be bounded by seven. Minimize the public
syndrome charge using the existing affine count, scanning
frequency bits from high to low and tracking the syndrome,
bank membership, the index of the low block modulo six
(update $a\mapsto 2a+b\bmod6$ on a block bit $b$), and the
public end of complete sextets. This is a constant number of
extra states per syndrome and the same order of online work.
Use the selected syndrome and the same two masks and correction.

Put $d_0=\lfloor\xi p\rfloor$ and $t=4^{d_0}3^p/4^p$.
The first head pays the smaller of the rank-two bill at $d_0+1$
and the rank-three bill at $d_0$. In units of $M^\theta$ this is
$\min(2A_2t+B_2/2,A_3t+B_3)/\sqrt t$.
The successor, if present, pays
$\min(at+b,at/2+2b)/\sqrt t$ with
$a=(2/3)^4 A_w,b=B_w/16$, using $d_0$ or $d_0-1$.
These dimensions contain the requisite kernels by the preceding bound.
The normalized raw-incidence multiplier $2^{d-\xi q}$ is at
most two for both heads ($q=p$ or $p-4$); the usual raw-incidence
guard therefore holds with $q\ge50$.

Write $G(x)=\lfloor10^5x^{527/665}\rfloor$ as before.
The table lists upward rounded bills in units $10^{-5}$ in
increasing order of $t$ at $1/4,1$ and the interior breaks
$(B_3-B_2/2)/(2A_2-A_3)$ and, when present, $2b/a$.
On each intervening interval $(at+b)^2-C^2D^2t$ is convex
for the applicable affine numerator. Thus endpoint comparisons
against $C D$ suffice, with $C=39/10$.
The lower drop $D$ is $(437414-51938)/10^5$ for the singleton,
and $P/10^5-1/9$ for a successor, using the same monotonicity
of the fixed-length drop and $P=G(6+(w+1)/16)$.

| $w$ | $s$ | $P$ | Endpoint bill ceilings |
|---:|---:|---:|:---|
| none | 64 | 437414 | 1447223,1483334,1423612 |
| 7 | 47 | 440776 | 1601362,1648839,1626377,1587711 |
| 8 | 34 | 444132 | 1608587,1660555,1636081,1602554 |
| 9 | 24 | 447480 | 1619605,1675047,1649900,1619431 |
| 10 | 16 | 450822 | 1629982,1693162,1678097,1634496 |
| 11 | 10 | 454158 | 1643694,1708472,1691155,1651724 |
| 12 | 4 | 457488 | 1658277,1725088,1707040,1669822 |
| 13 | 0 | 460811 | 1674222,1746058,1733187,1688111 |
| 14 | 0 | 464127 | 1695013,1766508,1752464,1708902 |

For $y\ge15/16$ finish with one width-seven head on $7M$
virtual bits. At $y<121/128$ reserve the raw records with
low seven index bits zero and fill real bits in order in the
others. There are $7(127/128)M$ available bits. All remaining
positions are public zero. Each full low frequency block sums
to zero in the coefficient ring: summing over all 128 low
frequency indices cancels each raw index except those with low
bits zero. Use the ordinary width-seven moved-slot codec except
omit the canonical field in the first 14 of 64 equal high
banks. Recover it when selected by reading the other 127 ranks
and lifting with the block's already charged omission label.
The additional allowance per such slot is at most $127\cdot7-8=881$.
Use the public minimum weighted syndrome; count moved terms in
the first 14 banks by the same affine calculation. The averaged
right allowance is $1009/128+881\cdot14/(128\cdot64)$.

At $y\ge121/128$ pad by a public zero suffix. Use full
width-seven rank blocks and 29-bit quartets of labels. Header zero
gives four seven-bit fields. Header one gives four flags for
128 and at most three regular fields from the two ends in the
24 remaining bits. With two positions on each side the four
label bounds are $9,10,10,9$. Thus $B=131/16$ with the width-seven
rank-three low check; every block has at least eight selected
terms. Both padded cases have the original $A_7=1848/243$,
charging all virtual raw probes in that estimate. The old
balanced singleton bound $\sqrt{(9/2)A_7B}$ gives upward
ceilings 1792465 and 1673901 in units $10^{-5}$ against lower
drops $464127/10^5$ and $464541/10^5$, respectively.
Both pay $C$. Store only real bits on the left. Public rank
and select for the period-128 reserve, and a suffix comparison
for trailing zeros, give the real bit addresses and allow
the client to restore skipped zeros. The masks and Walsh
correction apply to the virtual indices of genuine targets.
Bounded local conversion and repair preserve the stated
preprocessing and work orders.

The fully packed first head has excess at most $37M/384+5$.
For a pair of length $fM$ with $f=6+w/16$, old normalized excess
$J=7/64+(w+1)/2^{w+4}$ falls by $5s/(384\cdot64)$, up to $5/M$.
The table uses $s=\max(0,1+\lfloor64(384/5)(J-f/62)\rfloor)$;
each row satisfies $J-5s/(384\cdot64)+2^{-51}<f/62$,
and $5/M<2^{-51}$. The singleton satisfies
$37/384+2^{-51}<6/62$. The two padded alternatives have
normalized overhang plus excess at most $57/512$, below
$(6+15/16)/62$. Other first widths satisfy the preceding state tests. Terminal surplus is less than
$(7/384-1/62)6\cdot2^{54}+(1/8)6\cdot2^{50}=(118/31)2^{48}<2^{50}$.
Integer state therefore obeys the common large-input cap
$\lfloor n/62\rfloor+2^{50}$.
