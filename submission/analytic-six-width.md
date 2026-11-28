# Six-width ranked partition

At remaining length $l\ge6\cdot2^{6}$ take the largest $M=2^p$
with $6M\le l$. Write $l=(v+y)M$ with $v\in[6,11]$ integral,
$0\le y<1$. Use width-specific groups below.
Use analytic-partition.md's ordinary moved-slot format and
the code height equal to width at levels at least 38. Width six has check columns
$(1,1,2,2,3,3)$, width seven has $1,\ldots,7$; their
weighted numerators are 756 and 2376. Other ordinary checks
come from that file. For a width-$w$ head write
$A=wZ/3^w$, $B=w+w/2^r+2^{-w}$, where $r$ is check rank.
As before the balanced one-head bill is bounded by
$H=3\sqrt{AB/2}$ in units of its scale raised to $\theta$.

When $l<384$, finish with literals from role zero. This
adds no excess state. Its bill is at most $(7/2)l^\theta$
by $383^{138}2^{665}<7^{665}$ and $3^{665}>2^{1054}$.
Use the six-width plan at every length. Telescoping gives
$T\le (389636/100000)n^\theta$. For $n\ge384$, put
$q_*=p-\mathbf1_{v=6\text{ or }p\le9}
-\mathbf1_{p=6,\,v=6}$ using the initial $p,v$.
The initial group uses exponents at most $q_*$ and later
scales lie below $M/8$ or equal it. Upload adds at most
$2q_*$ to communication. Below 384 the masks are empty.

All layouts pay the local state allowance with $\beta=7443/100$.
Their choices and charges are given in phase-certificates.md
and finite-certificates.md.

## Padded cutoffs and price 389636/100000

For $p\ge38$ use the width-six rule below and the following
rule for $v\ge7$. Set $u=60859/65536,14745/16384,57543/65536,28179/32768,13829/16384$
at widths 7 through 11. If $y\ge u$, finish in one padded width-$(v+1)$
head, with public zero suffix and ordinary moved-slot ranks.
Its excess including the virtual overhang, divided by $M$,
is at most $1-u+(v+2)/2^{v+1}<(v+u)/\beta$ in each row.
The left stores only genuine bits. Below the padded cutoff,
use one head, except append width six at $M/8$ when $v\in\{8,9,10,11\}$
and $y\ge3/4$, restricting this to $y<13/16$ at $v=11$.
At $v=11$ use width five for $5/8\le y<3/4$
and a padded width-seven last head for $13/16\le y<u$.
The padded pair finishes the real suffix and has normalized
excess at most $1/16+12/2048+8/1024<(11+13/16)/\beta$.
Use canonical coefficients for the width-five or width-six successor
when $v$ is 10 or 11, and moved-slot ranks for all other heads in
this chart. Canonical coefficients use the zero low check, so the low
generator columns are independent and the check rank is zero. The resulting state slacks, calculated from
the codec in each layout, appear in state-certificates.md.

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
Offer $e=1,0$ for the first head and $e=0,-1$ for the
successor, as selected in phase-certificates.md. Add one candidate at
width nine with $e=0$, columns $(1,2,5,6,7,9,10,13,14)$,
$Z=21792,r=4$. At width ten add $e=1$, columns
$(1,1,2,2,3,4,5,6,7,7)$, $Z=60048,r=3$.
Here $d_0\ge7$, $q=p-j\ge35$, and $2^{d-\xi q}\le2$.
The first head's low kernel has dimension at most seven. A moved-slot
successor's kernel has dimension at most four, and a canonical
successor's at most six. Every successor uses $d=d_0+e\ge6$.
For single padded heads $3/4\le B/A<2$ and
$2^{7-38\xi}<\sqrt{3/8}$ by $8\cdot3^{37}<2^{62}$.
The rounded balance therefore gives $d\ge8$, sufficient
for all the padded kernels, and $2^{d-\xi q}<2$.

Put $G_7(x)=\lfloor10^7 x^{527/665}\rfloor$, computed by
integer powers. With upper remainder $b$ and consumed
remainder $f$, use lower drop
$D=(G_7(v+b)-G_7(b-f)-1)/10^7$ for real rows.
For the padded pair use $G_7$ of the lower real endpoint
divided by $10^7$. The single padded head keeps
$G$ of its real lower endpoint divided by $10^5$,
where $G(x)=\lfloor10^5 x^{527/665}\rfloor$.
The layout rows below give the exact drop numerators.
Use phase-certificates.md for the common price witnesses.

| Row | $v$ | Successor | $10^7D$ |
|---:|---:|---:|---:|
|1|7|none|42163707|
|2|8|none|47824420|
|3|8|6|54318923|
|4|9|none|52819580|
|5|9|6|59451183|
|6|10|none|57709345|
|7|10|6|64463953|
|8|11|none|62981806|
|9|11|5|68542354|
|10|11|6|69652621|
|11|11|7 padded|70763733|

## Half-scale heads and cap 7443/100

At $v=6,p\ge38$ use the following rows, starting at the preceding
upper endpoint (initially zero) and ending before $b$.
A head $(j,w)$ has width $w$ at scale $M/2^j$. Consume in head
order. A padded last head takes all remaining real bits, with
public zeros at virtual vacancies. The left skips zero positions
and the client restores them. The right charges all virtual positions.
The two masks apply at genuine virtual indices. All maps are public,
with bounded expansion and the earlier work and privacy bounds.

Superscript $c$ means store all coefficients canonically at $w+1$
bits. Use the rank-zero low check ($w$ independent low generator columns), so
$A=w,B=w+1$. Other heads use the moved-slot format with
$A=wZ/3^w,B=w+w/2^r+2^{-w}$, except $R(k,s)$ below.
All head state overheads per $M$ are $(w+1)/2^{w+j}$
for moved slots or $2^{-j}$ for canonical coefficients.
With $f=\sum w/2^j-6$, compare their sum to $(6+f)/\beta$
if real, or add $f-a$ and compare to $(6+a)/\beta$ at the
row's lower endpoint $a$ if padded. All earlier heads are real.

$R(k,s)$ and $S(s)$ are padded width-fourteen heads at $M/2$.
Write $z$ for the eight raw bits directly above the six lowest
bits, viewed as a binary word with first bit least significant.
The tag is $Jz$, where each listed decimal row mask gives one
parity of $z$. The first row supplies the least significant tag
bit. Outside low-six zero every raw position is eligible. At
low-six zero use the following eligible tags.

| Head | Parity row masks of $J$ | Eligible tag set |
|:---|:---|:---|
|$R(2,s)$|225,178|0|
|$R(3,s)$|225,178,116|0|
|$S(s)$|1,2,132,200,80|0,11,22|

Every $J$ has full row rank. The capacity is
$7M(1-(1-2^{-k})/64)$ for $R(k,s)$ and
$7M(1-29/(32\cdot64))$ for $S(s)$. Fill genuine input bits in
order at eligible positions and leave the remaining virtual
bits zero. The map repeats a fixed $2^{14}$-record pattern,
with constant-sized rank and select tables for one period.

The sum of each 64-slot low frequency group is 64 times the
Walsh coefficient of the eligible low-zero raw slice.
Let $W$ be the row span of $J$ on the eight corresponding
frequency bits. Group these sums by cosets of $W$ within
those eight bits, with all remaining frequency bits fixed.
For an arbitrary base frequency representative $u$, the
shift $u+J^T\eta$ multiplies every raw term of tag $t$ by
$(-1)^{\eta\cdot t}$. Thus for $R$ each sum is constant
within that projection. For $S$, write
$a=\eta\cdot 11$ and $b=\eta\cdot 22$ for the two binary
dot products. The sums have the form
$u_{ab}=H+(-1)^aU+(-1)^bV$, where the three summands come
from the three eligible tags. Store $u_{00},u_{01},u_{10}$,
and recover $u_{11}=u_{10}+u_{01}-u_{00}$. The two tag
vectors are independent, so each sign pair is one fourth
of every projection.

In the first $s$ of 65536 high banks, omit the coefficient
at low-six index zero in each such group. The high bank
bits are disjoint from the fourteen low bits. Store the
one or three sums per projection as just described.
Keep the primary width-fourteen omission label for the
retained ranks in every affected block, with the same
alphabet and access routine. Outside the banks use
ordinary moved slots. Setup computes the sums and alias
indices from the ordinary transform.

For rank five use check columns
$(24,25,26,27,28,29,16,17,18,19,20,21,22,23)$ for every
reserved head. The dual parameter 8 gives the first-six
relation. Every selected omitted slot lies in a low-six
coset slice with at least two terms. Read and retain the
selected regular ranks first. One of the 63 other slots
is therefore already read. A repair adds
$15+62\cdot14-14=869$ probes beyond its basic slot.
The rank-six alternative adds 883. For $S$, the three-value
case adds another 30 probes on one quarter of omitted
slots, so the mean supplements are $1753/2$ and $1781/2$.
Choose a syndrome with minimum weighted occupancy as
before. The extra right price is the mean supplement
times $s/(64\cdot65536)$. State saves at least 14 bits
per deleted slot, offset by $15/2^k$ auxiliary bits for
$R$ or $45/32$ for $S$. The normalized state rebate is
$(s/65536)(14-15/2^k)/128$ for $R$ and
$(s/65536)(14-45/32)/128$ for $S$.

For the rank-five raw price, charge a uniform upper bound
over every translation. A primal low word $c$ whose first
six bits vanish has its corresponding raw subcube free
on those six bits. For its remaining eight low bits, let
$P$ be the image under $J$ of the subspace free on zeros
of $c$. Each translated subcube meets the eligible tags
in a fraction at most $m/|P|$, where $m$ is the largest
number of eligible tags on any coset of $P$. Thus its
raw volume is reduced by at least $(1-m/|P|)/64$.
Other words receive weight one. Conditional means minimize
the weighted sum of the nonzero-word subcube volumes.
With this low reserve alone, the unweighted union
enumeration is at most $64/63$ times the weighted sum.
The left skips known zeros.

Here is the exact low-word arithmetic. Over all 512 words
of the low kernel, the sum of $32\cdot2^{14-|c|}$ is
4868992. For the 16 words with first six bits zero,
group $2^{14-|c|}$ by the pair $(|P|,m)$ as follows.

| Head | $(\lvert P\rvert,m)$ and volume |
|:---|:---|
|$R(2,s)$|$(1,1):64$, $(4,1):30720$|
|$R(3,s)$|$(1,1):64$, $(8,1):30720$|
|$S(s)$|$(1,1):64$, $(8,1):9216$, $(16,2):5120$, $(32,3):16384$|

For reproduction, enumerate eight-bit words whose selected
check columns XOR to zero, find $P$ by spanning the
columns of $J$ on the zero coordinates, and count the
eligible tags on each coset. The total volume in each
row is 30784. The weighted eligible volumes after
multiplication by $m/|P|$ are 7744, 3904, and 3392.
Subtract half the difference from 4868992. The resulting
$Z$ values are 4857472, 4855552, and 4855296 for the
left numerator $14Z/3^{14}$. For rank six use its
ordinary unweighted numerator, with the corresponding
right repair cost.

### Additional known zeros in five full-phase layouts

For the five heads listed below at $p\ge44$, impose a second
reserve. Here $q=p-1\ge43$. Let $z'$ be the next 29 raw index
bits above the low fourteen, in increasing order of bit
position, and set the tag to $Lz'$. Use the listed $k'$-row
matrix and exclude $b'$ tags. For $S(5478)$ exclude
$0,7714,9749$. For the other rows exclude $0,\ldots,b'-1$. The second condition
is independent of the low-fourteen eligibility test. Thus
if the old capacity is $CM$, the new one is
$CM(1-\delta)$ where $\delta=b'/2^{k'}$. Each row's upper
length is at most this new capacity. This condition only
removes raw terms, so the original repair identities and
bank addressing continue to apply. All additional virtual
overhang was already charged in the state formula.

| Head and bank count | $k'$ | $b'$ | Raw volume credit |
|:---|---:|---:|:---|
|$S(5478)$|14|3|198404946391410/1124440102746243072|
|$S(5437)$|15|5|577938627685/4627325525704704|
|$S(5396)$|14|1|390929918627/6940988288557056|
|$R(3,5091)$|14|3|390929918627/2313662762852352|
|$R(2,2782)$|13|9|136349333729/128536820158464|

The columns of $L$ are encoded as binary words in the
following public order. The first $k'$ columns are a basis.
For $u\ne0$ in the tag space write $P_u$ for the positions
where the word $u^T L$ has a one, and put
$\Gamma=\sum_{u\ne0}3^{-\lvert P_u\rvert}$.

| $k'$ | Columns of $L$ | $\Gamma$ |
|---:|:---|:---|
|13|1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8191,127,911,3251,5461,1769,6317,2631,2964,7460,5645,3486,6677,4593,6407,1102|9730869023/282429536481|
|14|1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16383,127,1927,6553,10922,13517,6836,11036,5594,13864,3725,10049,15470,1294,1532|65428772189/847288609443|
|15|1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32767,255,3855,13107,21845,5801,31894,18746,11995,25667,24861,23769,25261,15793|51254085407/282429536481|

If the columns in the free positions of a raw subcube
span the tag space, exactly fraction $\delta$ of its high
positions is excluded under every translation. Otherwise
use the upper retained fraction one. A pointwise upper
weight on the retained fraction is
$$w_H(c)=1-\delta+\delta\sum_{u\ne0}
                 \mathbf1_{P_u\subseteq\operatorname{supp}(c)}.$$
Indeed loss of rank implies that a nonzero functional
vanishes on every free column. Multiply this weight by
the earlier low weight, since the two eligibility tests
occupy disjoint coordinate sets. In the initial random
column mean, weighting by each bit's subcube volume gives
one-probability $1/3$. Thus the extra factor in the
normalized left numerator is $1-\delta+\delta\Gamma$;
the table gives the credit $\delta(1-\Gamma)$ except for
the refined three-tag row below. To
recompute $\Gamma$, enumerate the nonzero $k'$-bit words
and count the columns on which their dot product is one.
No early level uses the second reserve.

For $S(5478)$ tighten the pointwise weight using the
three excluded tags $B=\{0,7714,9749\}$. Write
$\widehat{1_B}(u)=\sum_{b\in B}(-1)^{u\cdot b}$.
On a translate of the free-column span the removed fraction
is at least
$$2^{-k'}\left(b'-\sum_{u\ne0:P_u\subseteq\operatorname{supp}(c)}
                          |\widehat{1_B}(u)|\right).$$
This follows by expanding the indicator in binary characters.
Each character averages to zero unless it annihilates the
free span. Replace the preceding weight's coefficient
$\delta$ in its sum by $2^{-k'}|\widehat{1_B}(u)|$.
The same independent volume factors and Walsh conditional
scores apply. For the listed rank-fourteen matrix,
$\sum_{u\ne0}|\widehat{1_B}(u)|3^{29-\lvert P_u\rvert}
=7486185703239$. The refined credit is
$(3-7486185703239/3^{29})/2^{14}$, as shown in the table.

For addresses, count allowed high words before a given
word by walking its 29-bit prefix. For any prefix and
excluded tag, the remaining columns give either zero
solutions or a power of two from their rank and
consistency. Subtract these counts from the number of
unconstrained completions. Combine the resulting high
rank with the fixed low-fourteen period and the ordinary
higher-bit group index. To invert, descend the same
prefix tree by the number of eligible completions of each
branch. All these rank tests are on bounded matrices.
Packed setup streams the positions with a bounded-bit
counter for the extra tag test. Both roles charge $O(\ell)$
per addressed online conversion.

Use $d_0,t$ and the affine lines above. Try $e=-1,0,1$,
also $-2$ for canonical heads at $j=6,7$. At offsets 10 and 11
try $e=-3,-2,-1$. For canonical offsets 12 through 14 try $e=-4,-3,-2,-1$. For $j=1,w\ge13$ use $e=0,1$.
Use ordinary checks, with the rank-three width-six alternative
$(1,2,3,4,5,6)$ giving $Z=864$ and the width-three checks
$(1,1,1),(1,2,3)$ giving $(r,Z)=(1,28),(2,36)$.
The extra width-twelve and thirteen checks are below.
For $p\ge44$, $d_0\ge9$. The largest ordinary kernel has dimension nine with nonnegative offset. Canonical successors at offsets 12 through 14 have width at most five and $d_0+e\ge5$. The other canonical and ordinary heads satisfy $w-r\le d_0+e$ by their listed widths and offsets.
At $38\le p<44$ omit candidates with $d_0+e<w-r$.
At those six levels width fourteen, including $R,S$, also allows the rank-six
check $(3,18,19,23,24,25,28,30,32,37,47,52,53,58)$,
giving $Z=5120256$. Use its ordinary $A,B$ with the designated rank-six supplement.
The offsets 12 through 14 occur only at $p\ge44$. Other offsets are at most 11, so $q\ge27$ throughout. Also $d<q$ by $\xi<1/4$, and
$2^{d-\xi q}<8$ by the phase identity and displayed shifts.
Here $Z/3^w<3/2$.
Thus $(64/63)(512/511)12(\sqrt3/2)^{27}<1$ gives the raw guard.

| $w$ | $r$ | $Z$ | Alternative columns |
|---:|---:|---:|:---|
|12|5|566272|1,3,10,12,14,17,19,21,24,26,28,30|
|13|4|1609632|1,2,3,4,5,6,7,9,10,11,13,14,15|

For the full width-six chart use $G_7$ and
$D=(G_7(6+b)-G_7(b-f)-1)/10^7$ for real layouts and
$D=G_7(6+a)/10^7$ for padded layouts. The early chart below
keeps the same formulas with $G$ and denominator $10^5$.
Each layout satisfies its state allowance. Select the common
tuple from phase-certificates.md.

Semicolons separate alternatives, with corresponding padding and
drop entries. The notation $S(s)$ always denotes a padded head.
For $p\ge44$ use this chart with the full phase witnesses.

| Heads | $b$ | Pad | $10^7D$ |
|:---|---:|:---:|---:|
| (1,12) | 17699/65536 | no | 39293761 |
| (1,12),(4,4)^c | 5675/16384 | no | 41683978 |
| (1,12),(4,5)^c | 6213/16384 | no | 42257247 |
| (1,12),(4,6)^c | 6811/16384 | no | 42833005 |
| (1,13); (1,12),(4,6)^c | 1/2 | yes, no | 43624081,42153160 |
| (1,13) | 5891/8192 | no | 42248522 |
| (1,13),(4,3)^c | 51135/65536 | no | 44057825 |
| (1,13),(4,4)^c | 13/16 | no | 44637692 |
| (1,13),(4,5)^c | 435/512 | no | 45211089 |
| (1,13),(4,6)^c | 7/8 | yes | 45946183 |
| (1,13),(4,6)^c | 14613/16384 | no | 45776636 |
| (1,13),(4,6)^c,(6,1)^c | 58679/65536 | no | 46045229 |
| (1,13),(4,6)^c,(7,3)^c | 115/128 | yes | 46189274 |
| (1,13),(4,6)^c,(7,3)^c | 58931/65536 | no | 46175309 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c | 921/1024 | yes | 46209685 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c | 58949/65536 | no | 46205686 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(13,1)^c | 7369/8192 | yes | 46211143 |
| S(5478); (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(14,3)^c | 14739/16384 | yes, yes | 46211386,46211386 |
| S(5437); (1,13),(4,6)^c,(7,3)^c,(10,1)^c | 3685/4096 | yes, no | 46211710,46198316 |
| S(5396); (1,13),(4,6)^c,(7,3)^c,(10,2)^c | 461/512 | yes, yes | 46212034,46212034 |
| R(3,5091); (1,13),(4,6)^c,(7,3)^c | 14795/16384 | yes, no | 46215921,46089859 |
| R(3,3250) | 463/512 | yes | 46229851 |
| R(2,2782) | 233/256 | yes | 46236653 |
| (1,14) | 1 | yes | 46267747 |

At $p=38,\ldots,43$ use the following separate chart with the
exact phase witnesses for those levels. The respective $d_0$ values
are $7,8,8,8,8,8$. Both charts use the same floor calculation for
$D$.

| Heads | $b$ | Pad | $10^5D$ |
|:---|---:|:---:|---:|
| (1,12) | 1107/4096 | no | 392926 |
| (1,12),(4,3)^c | 5/16 | no | 411423 |
| (1,12),(4,6) | 3/8 | yes | 430669 |
| (1,12),(4,6)^c | 851/2048 | no | 428347 |
| (1,13) | 1/2 | yes | 436230 |
| (1,13) | 2945/4096 | no | 422491 |
| (1,13),(4,3)^c | 3197/4096 | no | 440558 |
| (1,13),(4,4)^c | 13/16 | no | 446376 |
| (1,13),(4,5)^c | 435/512 | no | 452110 |
| (1,13),(4,6)^c | 7/8 | yes | 459461 |
| (1,13),(4,6)^c | 3653/4096 | no | 457773 |
| (1,13),(4,6)^c,(6,1)^c | 3655/4096 | no | 461089 |
| (1,13),(4,6)^c,(7,3)^c | 115/128 | yes | 461731 |
| (1,13),(4,6)^c,(7,3)^c | 7367/8192 | no | 461729 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; S(5643) | 921/1024 | yes, yes | 462100,462100 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; S(5560) | 7369/8192 | no, yes | 462033,462107 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; R(3,5690); S(5478) | 3685/4096 | no, yes, yes | 461982,462113,462113 |
| (1,13),(4,6)^c,(7,3)^c,(11,3)^c; R(3,5604); S(5396) | 1843/2048 | yes, yes, yes | 462120,462120,462120 |
| (1,13),(4,6)^c,(7,3)^c,(11,3)^c; R(3,5433); S(5231) | 14745/16384 | no, yes, yes | 462090,462133,462133 |
| (1,13),(4,6)^c,(7,3)^c,(10,2)^c; R(3,5390); S(5190) | 461/512 | yes, yes, yes | 462136,462136,462136 |
| (1,13),(4,6)^c,(7,3)^c; R(3,5091) | 14795/16384 | no, yes | 460898,462159 |
| R(3,3250) | 463/512 | yes | 462298 |
| R(2,2782) | 233/256 | yes | 462366 |
| (1,14) | 1 | yes | 462677 |

## Exact raw-set counts at levels 6 through 37

Write $w_j$ for a width-$w$ head at scale $M/2^j$.
All these heads are ordinary and real. Each group
consumes $vM$ bits and leaves $yM$.

| Level range | $v=6$ | $v=7$ | $v=8$ | $v=9$ | $v=10$ | $v=11$ |
|:---|:---|:---|:---|:---|:---|:---|
|6|24_2|14_1|16_1|18_1|20_1|22_1|
|7–9|12_1|14_1|16_1|18_1|20_1|22_1|
|10–13|8_1,8_2|7_0|8_0|9_0|10_0|7_0,8_1|
|14–19|8_1,8_2|7_0|8_0|9_0|10_0|9_0,8_2|
|20–21|8_1,8_2|7_0|8_0|9_0|10_0|10_0,8_3|
|22–24|12_1|7_0|8_0|9_0|10_0|10_0,8_3|
|25–37|12_1|7_0|8_0|9_0|10_0|11_0|

Use the check of low height $h=\min(w,p-j)$ and the listed
rank from finite-certificates.md, including when $h<w$.

| Low height $h$ | Check-column choices |
|---:|:---|
|4|$(1,2,2,3)$ or $(1,2,4,7)$|
|5|$(1,2,3,4,5)$ or $(1,2,4,8,15)$|
|6|$(1,1,2,2,3,3)$ or $(1,2,3,4,5,6)$|
|7|$(1,2,3,4,5,6,7)$ or $(1,2,4,7,9,12,15)$|
|8|$(1,1,2,3,4,5,6,7)$ or $(4,5,6,7,12,13,14,15)$|
|9|$(1,1,2,2,3,4,5,6,7)$, $(1,2,5,6,7,9,10,13,14)$ or $(2,3,6,8,9,13,16,27,28)$|
|10|$(1,2,3,4,5,6,7,9,10,11)$ or $(3,4,8,10,13,15,16,17,22,23)$|
|11|$(5,6,7,8,9,10,11,12,13,14,15)$ or $(1,2,9,11,13,14,16,18,20,23,24)$|
|12|$(4,5,6,7,8,9,10,11,12,13,14,15)$, $(1,3,10,12,14,17,19,21,24,26,28,30)$ or $(15,18,24,25,26,27,30,37,40,43,52,56)$|

Take $q=p-j$, $h=\min(w,q)$, and
$\max(1,h-r)\le d\le\min(8,q-1)$. The low check uses
length $h$ and the generator starts with $h$ low columns.
Alter the ordinary moved-slot codec when $h<w$. In each
$2^h$ block move the zero slot to a $w+1$-bit field.
Choose the least label in $[0,2^h-1]$ missing among the
$2^h-1$ other values. It occupies $h$ bits. Remove that
residue from the other slots' alphabet to store $w$-bit
ranks as usual. Each touched low block has at least $2^r$
terms since its selected low rank is at most $h-r$.
Taking the coset of minimum moved-slot occupancy adds
at most $2^{-h}$ bits per term for those slots on average,
so $B=w+h/2^r+2^{-h}$. Total state overhead per block
is $h+1$ bits. This needs no new correction formula.
Make the first $h$ columns a generator of the orthogonal
kernel of the rank-$r$ check row space $D$, with zero rows
appended to give $d$ rows. For selection $S$ of low columns
their rank is $a=|S|-\dim(D\cap\mathbb F_2^S)$, since
this intersection is the relation space among the selected
columns. For each selection of $j$ further columns, initially
uniform and independent, their images in the quotient by
the selected low span are independent uniform vectors in
dimension $m=d-a$. They fail to span with probability
$g_m(j)=1-\prod_{i=0}^{m-1}(1-2^{i-j})$ for $j\ge m$,
and probability one for $j<m$. In particular $g_0(j)=0$.
The product counts full row rank by adding the rows in order.

The raw index set consists precisely of selections that fail
to span the full dimension, since these admit a nonzero
functional vanishing on all selected columns. Its initial
expected cardinality is therefore
$$L=\sum_{S\subseteq[h]}\sum_{j=0}^{q-h}
       \binom{q-h}{j}g_{d-a}(j).$$
Choose each high column by minimizing the conditional
expected cardinality, breaking ties lexicographically.
To compute that mean, tally the subsets of assigned columns
by their span. Starting with the empty subset, each counted
subset with span $V$ contributes once to $V$ and once to
$\operatorname{span}(V,b)$ on adding column $b$. With $h$
columns still random, the contribution per subset of rank $a$
is $\sum_{j=0}^h\binom hj g_{d-a}(j)$. The previous mean is
the average over choices of the next column, so the resulting
raw set has at most $\lfloor L\rfloor$ members. Require
$\lfloor L\rfloor<2^q$, which also ensures full generator
rank. Public choice and enumeration depend on bounded
$p,d$ and fixed check columns and can be recomputed in
setup, online work and decoding as needed. Their bit work
has a uniform finite bound across this tier.

Use the check and dimension in finite-certificates.md and charge $w\lfloor L\rfloor+B2^{q-d}$. The moved-slot price
uses the low generator rank $h-r$. The shared masks,
addresses and reconstruction apply with these generators.
In every layout the normalized state excess
$\sum_{(j,w)}(h+1)/2^{h+j}\le v/\beta$.

Concavity gives a drop at least
$(G(v+1)-100001)M^\theta/10^5$. Here are the integer
drop numerators and upward price ceilings in units $10^{-5}$,
maximized over $10\le p\le37$. For reproduction, count
$D$ words supported in each $S$, subtract the base-two
logarithm of that count from $|S|$, and evaluate the rational
sum for $L$. For total group bill $J$ and drop numerator
$D_v$ the ceiling is the least integer $c$ such that
$c^2 D_v^2 3^p\ge 10^{20}J^2$.

| $v$ | $D_v$ | Ceiling |
|---:|---:|---:|
|6|367437|369808|
|7|419614|365208|
|8|470451|362315|
|9|520126|360358|
|10|568780|366774|
|11|616523|354657|

At levels 6 through 9 the maximum ceilings across widths
are respectively 222261, 261559, 230510 and 313780.
