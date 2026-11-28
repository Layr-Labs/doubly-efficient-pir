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
rule for $v\ge7$. Set $u=237,229,224,219,215$ at widths
7 through 11. If $y\ge u/256$, finish in one padded width-$(v+1)$
head, with public zero suffix and ordinary moved-slot ranks.
Its excess including the virtual overhang, divided by $M$,
is at most $1-u/256+(v+2)/2^{v+1}<(v+u/256)/71$ in each row.
The left stores only genuine bits. Below the padded cutoff,
use one head, except append width six at $M/8$ when $v\in\{8,9,10,11\}$
and $y\ge3/4$, restricting this to $y<13/16$ at $v=11$.
At $v=11$ use width five for $5/8\le y<3/4$
and a padded width-seven last head for $13/16\le y<u/256$.
The padded pair finishes the real suffix and has normalized
excess at most $1/16+12/2048+8/1024<(11+13/16)/71$.
These heads use moved-slot ranks. The width-five
check has columns $(1,1,2,3,3)$, giving $Z=264,r=2$.
The excess is at most $(v+1)M/2^v+6M/(8\cdot32)<vM/71$
in the nonpadded rows, including those with no successor.

Except for the single padded heads, use phase $t$ and $d_0$ as below. For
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
for $b>f$, by concavity. For padding use $D=G$ of the lower
real endpoint divided by $10^5$, including the padded pair. The first table gives $10^5D$
and the largest upward coefficient ceiling in units $10^{-5}$
at $t=1/4,1$ and all line crossings within each head.
Use the smaller numerator in each head before applying convexity.
The padded table uses $H=3\sqrt{A_{v+1}B_{v+1}/2}$.
Every ceiling is below $(3897/1000)(10^5 D)$.

| $v$ | Successor | $10^5D$ | Ceiling |
|---:|---:|---:|---:|
|7|none|421719|1642460|
|8|none|478244|1847922|
|8|6|543555|2111206|
|9|none|528195|2043062|
|9|6|594730|2306296|
|10|none|577093|2243579|
|11|none|629817|2445854|
|10|6|644987|2506794|
|11|5|685422|2670760|
|11|6|696525|2709067|
|11|7 padded|707637|2744837|

| Padded from $v$ | $10^5D$ | Ceiling |
|---:|---:|---:|
|7|515791|1847922|
|8|565147|2056895|
|9|613976|2254805|
|10|661808|2445854|
|11|708935|2646057|

At $p<54$ retain the original layout. Below $6\cdot2^{54}$
its groups pay $3937/1000$ until below $6\cdot2^{53}$,
then $397/100$ with surcharge $2^{39}+256$ before upload.
Relative to $3897/1000$ the total price gap is less than
$(83/20)((40/1000)3^{27}+(33/1000)(7/4)3^{26})<4\cdot2^{39}$.
Telescoping and one upload yield $5\cdot2^{39}+256+2\ell$.
The other envelopes follow by the same boundary prices.

## Half-scale heads and cap 71

For $v=6,p\ge54$ use the following chart. Its row starts at
the preceding upper endpoint (initially zero) and ends before $b$.
A head $(j,w)$ has width $w$ and virtual length $wM/2^j$.
A semicolon separates two alternative layouts of the same
consumed length. Choose the smaller combined public bill.
Consume real bits in head order and recurse on the real remainder.
On padded rows the last head finishes the remaining bits with
public trailing zeros; only its virtual length is larger.
The left skips public zero erasures and the client restores them.
The right charges the full virtual head. Masks apply at virtual
indices and bounded padding preserves privacy and work orders.

Use moved-slot ranks except in the packed width-six roots.
In their 128 equal consecutive banks, use the first $128-s$
for packet size six and last $s$ for eleven in the width-thirteen
successor row; use four then six in the width-fourteen row.
For packet size $g$, normalized label length is $(6+1/g)/64$.
In these roots replace the ordinary overhead $7/64$ by the
weighted packet lengths and allow $2^{-49}$ for incomplete
packets. The other heads contribute $(w+1)/2^{w+j}$ each.
Their sum is below $(6+f)/71$ for $f=\sum w/2^j-6$.
In a padded row add $f-a$ at lower endpoint $a$ and compare
against $(6+a)/71$. There $f\ge b$, with all earlier heads real.

| Heads $(j,w)$ | $b$ | Pad | $s$ | $10^5D$ | Ceiling |
|:---|---:|:---:|---:|---:|---:|
|(1,12)|19/64|no|0|391627|1524767|
|(1,12),(5,9)|5/16|no|0|424253|1651703|
|(1,12),(4,6)|3/8|yes|0|430669|1676735|
|(1,12),(3,3)|411/1024|no|0|429860|1675031|
|(1,12),(3,3),(6,2)|207/512|yes|0|435467|1695332|
|(1,12),(4,7)|53/128|yes|0|435625|1697420|
|(1,13)|1/2|yes|0|436152|1639567|
|(1,13)|3/4|no|0|420824|1639567|
|(1,13),(4,5)|13/16|yes|0|454158|1769399|
|(0,6),(4,13); (1,13),(4,5)|435/512|no|56|452110|1760106|
|(1,13),(3,3)|7/8|yes|0|459461|1790130|
|(0,6),(4,14); (1,13),(3,3)|29/32|no|87|456054|1762487|
|(1,14)|1|yes|0|462470|1756821|

Use $d_0=\lfloor\xi p\rfloor$, $t=4^{d_0}3^p/4^p\in[1/4,1]$
and the affine numerator lines above, minimizing independently
over the listed checks and $e=-1,0,1$ ($-2,-1,0$ at $j=6$).
Use the original ordinary check for each width, with the
alternatives below, and the width-five check above.
At width two use $(0,0),(1,1),(1,2)$ with $(r,Z)$
respectively $(0,9),(1,10),(2,16)$. At width three use $(1,1,1)$ with $(r,Z)=(1,28)$ and
$(1,2,3)$ with $(r,Z)=(2,36)$. At width six the two
checks are $(1,1,2,2,3,3)$ and $(1,2,3,4,5,6)$,
with $(r,Z)=(2,756),(3,864)$.

| $w$ | $r$ | $Z$ | Alternative columns |
|---:|---:|---:|:---|
|12|5|566272|1,3,10,12,14,17,19,21,24,26,28,30|
|13|4|1609632|1,2,3,4,5,6,7,9,10,11,13,14,15|

Here $q=p-j\ge48$, $d_0-2\ge9$, all kernels fit, and
$2^{d-\xi q}<8$ by $\xi<1/4$. Since $Z/3^w<2$,
the raw guard follows from $16(\sqrt3/2)^{48}<1$.
Use $B=w+w/2^r+2^{-w}$ except for the two packed roots,
where $B=6+((1-s/128)P+(s/128)Q)/2^r$ with label probe
means $(P,Q)=(9,126/11)$ or $(17/2,9)$ respectively.
Let $G(x)=\lfloor10^5x^{527/665}\rfloor$ from integer powers.
The lower-drop numerator is $10^5D=G(6+b)-G(b-f)-1$
without padding, and $G(6+a)$ with padding.
The table gives the maximal upward ceiling over $1/4,1$
and all within-head line crossings after minimizing. In an
interval between such crossings each alternative has an affine
sum. Subdivide at their intersection if interior and include
that point in the maximum of the smaller bill. Convexity of the affine-square difference as above then gives
coefficient $3897/1000$ on every row.

### Packed label fields

Each packed 64-slot block uses full six-bit ranks with
the least omission label from $[0,64]$. For $g=4,6$ store
$6g+1$ bits. A zero header gives $g$ fields. Otherwise read
$g$ positional escape flags as needed and store at most $g-1$
ordinary fields from the two ends, with $g/2$ positions per
side and $5g$ available bits. The charge for a position at
distance $k$ from its side's end is at most $8+k$.
Thus average bounds are $17/2$ and $9$.
Store groups of eleven labels in 67 bits across bank boundaries. Header
zero gives eleven ordinary six-bit fields. Header one uses
a mode bit. With exactly one escape label 64 use mode zero
and a five-bit escape-location code. Assign the ten weight-two
words to positions other than position 5 in lexicographic
order of the pairs of set bits; position 5 uses the zero word.
The ten regular fields store their own labels, with the escape's
field holding position 5's label when they differ. A nonpivot
reader tests its two code bits for escape, then reads its field
if ordinary. Position 5 reads the whole code to locate its field
or return an escape. For two or more escapes use mode one with
eleven flags. Pack the at most nine fields from opposite ends,
positions 0–4 forward and 10–5 backward. Read the target flag,
then preceding flags on that side as needed to locate an ordinary
field. Bounds are $(10,10,11,12,13,14,13,12,11,10,10)$ and sum
to 126. Every bound covers a seven-bit label on the wire.
Incomplete final groups use individual canonical labels and
add fewer than fifteen bits across both packed intervals.

Count each label once per occupied block of at least $2^r$
terms, and average. The public minimizing affine counter tracks
bank membership, binary block index modulo $\operatorname{lcm}(4,6,11)$
and the complete-group intervals. Subtract each stream's origin
before reducing modulo $g$. This adds constantly many states.
Both masks and Walsh correction are as before.

Let $\eta=7/384-1/71$. If a $p=53$ group occurs it is
unique. At first width at least seven its excess is at most
$(8/128+7/(8\cdot64))M<7M/71$ and remainder is below $M$.
At width six a singleton has surplus at most $6\eta M$ and
remainder below $3M/4$. A pair has surplus at most
$(27/4)\eta M$ and remainder below $M/8$.
The remaining ranked suffix costs at most $\eta$ times its length
in surplus and the final plain part at most $(1/8)6\cdot2^{50}$.
Thus with or without a level-53 group the combined bound is
at most $(26663/27264)2^{50}$ or $(539/568)2^{50}$ respectively.
The common large-input cap is $\lfloor n/71\rfloor+2^{50}$.
