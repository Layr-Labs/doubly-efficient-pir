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
$T\le (38964/10000)n^\theta$. For $n\ge384$, put
$q_*=p-\mathbf1_{v=6\text{ or }p\le9}
-\mathbf1_{p=6,\,v=6}$ using the initial $p,v$.
The initial group uses exponents at most $q_*$ and later
scales lie below $M/8$ or equal it. Upload adds at most
$2q_*$ to communication. Below 384 the masks are empty.

All layouts pay the local state allowance with $\beta=223/3$.
Their choices and charges are given in phase-certificates.md
and finite-certificates.md.

## Padded cutoffs and price 38964/10000

For $p\ge38$ use the width-six rule below and the following
rule for $v\ge7$. Set $u=30425/32768,29485/32768,14383/16384,28173/32768,27651/32768$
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

Write $G$ as below. With upper remainder $b$, consumed
remainder $f$, use lower drop $D=(G(v+b)-G(b-f)-1)/10^5$
for $b>f$, by concavity. For padding use $D=G$ of the lower
real endpoint divided by $10^5$, including the padded pair. The layout rows below give the exact drop numerators.
Use phase-certificates.md for the explicit selected probe and reply
witnesses. For the single padded head the probe charge uses
$H=3\sqrt{A_{v+1}B_{v+1}/2}$ before division by the drop.

| Row | $v$ | Successor | $10^5D$ |
|---:|---:|---:|---:|
|1|7|none|421640|
|2|8|none|478244|
|3|8|6|543198|
|4|9|none|528195|
|5|9|6|594523|
|6|10|none|577093|
|7|10|6|644652|
|8|11|none|629817|
|9|11|5|685422|
|10|11|6|696525|
|11|11|7 padded|707637|

## Half-scale heads and cap 223/3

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

$R(k,s)$ is a padded width-fourteen head at $M/2$.
Reserve records with low six index bits zero unless the next
$k$ bits are all zero. Fill actual data in order in allowable
positions. Capacity is $7M(1-(1-2^{-k})/64)$.
Every 64-slot low frequency block's sum equals 64 times the
high Walsh coefficient of the eligible low-zero raw slice.
It depends on no frequency bits at the $k$ fixed raw positions.
In the first $s$ of 65536 high banks, omit the coefficient at
low-six index zero in each such group and store its sum once
per distinct projection dropping those $k$ bits. The bank bits
are disjoint from them. Keep the primary width-fourteen omission
label for the retained ranks in every affected block; its
available alphabet and local access are unchanged. Outside the
banks use ordinary moved slots. Conditional sums and alias
indices are computed at setup from the ordinary transform.

To recover a selected omitted coefficient, use its 15-bit
sum and the other 63 ranks in its low-six group. The primary
label is already charged. For the rank-five check below,
the dual word with parameter 8 is supported on the first
six columns. The masked low-six rank is at most five, so any
nonempty coset slice there has at least two terms. For a
selected omission, read and retain the selected regular
ranks in that group before the repair. At least one of the
63 ranks is already read. Beyond the deleted slot's
14-bit base charge, add $15+62\cdot14-14=869$ probes.
For the rank-six check in $R$ add 883 as usual. Charge these
weights in syndrome selection and average over cosets:
add respectively $869s/(64\cdot65536)$ or
$883s/(64\cdot65536)$ to the right price. Deleted fields save 14 or more bits per group, offset by a 15-bit sum
for each $2^k$ groups. The ordinary normalized state overhead
therefore falls by $(s/65536)(14-15/2^k)/128$.
The public left and client map uses the period $2^{6+k}$ reserve.
Standard Walsh recovery applies over the filled virtual head.
Per group, all extra local work is bounded in the fixed widths.

$S(s)$ keeps the same low-six omissions but allows the
next five raw bits $0,8,16$ at low-six zero. Its capacity is
$7M(1-29/(32\cdot64))$. For each fixed frequency projection
dropping those five bits, write $a,b$ for frequency bits
4 and 3 of that five-bit word. The low-six sums have form
$u_{ab}=H_a+(-1)^bV$. The raw tags $0,16$ supply $H_a$,
and tag 8 supplies the signed term. The other three
frequency bits do not occur. Store $u_{00},u_{01},u_{10}$
and recover $u_{11}=u_{10}+u_{01}-u_{00}$.
The bank bits are disjoint from the five alias bits.
There are $45/32$ bits of auxiliary state per omitted
slot, so replace $15/2^k$ by $45/32$ in the state rebate.
Add 30 probes to the corresponding $R$ repair weight
only at $(a,b)=(1,1)$. This case is one quarter of the
omitted positions, giving mean supplements $1753/2$
for rank five and $1781/2$ for rank six.

For $R$ with rank five, discount known-zero raw reads.
For a low word $c$ with first six bits zero, let $a$ be the
number of zeros in its next $k$ bits. Its erasure subcube,
under any translation, has fraction at least
$2^{-6}(1-2^{-a})$ in the reserved region. Use weight
$1-2^{-6}(1-2^{-a})$ for this word and one for others.
With fixed low columns, use conditional means on the
weighted sum of nonzero-word subcube volumes, using the same Walsh scores.
The normalized left numerator is $14Z_k/3^{14}$, where $Z_k$ is 32 times
the sum of weighted low subcube volumes on the primal kernel,
including zero for the upper bound. For $k=2,3$, take rank
five columns starting $24,25,26,27,28,29$ then respectively
$22,23$ or $21,22,23$, then the remaining columns of
$16,\ldots,29$ in ascending order. The two $Z_k$ are
4859648 and 4857536. The left enumerates the full union,
skips known zeros and uses the usual correction. The
enumerated volume is at most $64/63$ times the weighted sum.


For rank-five $S$, take columns
$(24,25,26,27,28,29,19,20,21,22,23,16,17,18)$.
Parameter 8 still gives the first-six relation. With
$c$ zero on that prefix, let $F$ be its free next bits.
The largest compatible count of raw tags is
$1+|F\cap\{3,4\}|$: a nonzero fixed pattern permits at most
one tag, while the all-zero one permits zero and the free
singletons. The skipped fraction is at least
$[1-(1+|F\cap\{3,4\}|)/2^{|F|}]/64$.
The same weighted conditional-mean rule gives $Z=4857056$.

Use $d_0,t$ and the affine lines above. Try $e=-1,0,1$,
also $-2$ for canonical heads at $j=6,7$. At offsets 10 and 11
try $e=-3,-2,-1$. For canonical offsets 12 and 13 try $e=-4,-3,-2,-1$. For $j=1,w\ge13$ use $e=0,1$.
Use ordinary checks, with the rank-three width-six alternative
$(1,2,3,4,5,6)$ giving $Z=864$ and the width-three checks
$(1,1,1),(1,2,3)$ giving $(r,Z)=(1,28),(2,36)$.
The extra width-twelve and thirteen checks are below.
For $p\ge44$, $d_0\ge9$. The largest ordinary kernel has dimension nine with nonnegative offset. Canonical successors at offsets 12 and 13 have width at most five and $d_0+e\ge5$. The other canonical and ordinary heads satisfy $w-r\le d_0+e$ by their listed widths and offsets.
At $38\le p<44$ omit candidates with $d_0+e<w-r$.
At those six levels width fourteen, including $R,S$, also allows the rank-six
check $(3,18,19,23,24,25,28,30,32,37,47,52,53,58)$,
giving $Z=5120256$. Use its ordinary $A,B$ with the designated rank-six supplement.
The offsets 12 and 13 occur only at $p\ge44$. Other offsets are at most 11, so $q\ge27$ throughout. Also $d<q$ by $\xi<1/4$, and
$2^{d-\xi q}<8$ by the phase identity and displayed shifts.
Here $Z/3^w<3/2$.
Thus $(64/63)12(\sqrt3/2)^{27}<1$ gives the raw guard.

| $w$ | $r$ | $Z$ | Alternative columns |
|---:|---:|---:|:---|
|12|5|566272|1,3,10,12,14,17,19,21,24,26,28,30|
|13|4|1609632|1,2,3,4,5,6,7,9,10,11,13,14,15|

Let $G(x)=\lfloor10^5x^{527/665}\rfloor$ by integer powers.
Use $D=(G(6+b)-G(b-f)-1)/10^5$ for real rows and
$D=G(6+a)/10^5$ for padded ones. Each layout satisfies
its state allowance. Use the common tuple for its row
and phase in phase-certificates.md.

Semicolons separate alternatives, with corresponding padding and
drop entries. The notation $S(s)$ always denotes a padded head.
For $p\ge44$ use this chart with the full phase witnesses.

| Heads | $b$ | Pad | $10^5D$ |
|:---|---:|:---:|---:|
| (1,12) | 4425/16384 | no | 392936 |
| (1,12),(4,4)^c | 5675/16384 | no | 416839 |
| (1,12),(4,5)^c | 6213/16384 | no | 422571 |
| (1,12),(4,6)^c | 6811/16384 | no | 428329 |
| (1,13); (1,12),(4,6)^c | 1/2 | yes, no | 436240,421530 |
| (1,13) | 5891/8192 | no | 422485 |
| (1,13),(4,3)^c | 799/1024 | no | 440576 |
| (1,13),(4,4)^c | 13/16 | no | 446376 |
| (1,13),(4,5)^c | 435/512 | no | 452110 |
| (1,13),(4,6)^c | 7/8 | yes | 459461 |
| (1,13),(4,6)^c | 14613/16384 | no | 457765 |
| (1,13),(4,6)^c,(6,1)^c | 7335/8192 | no | 460448 |
| (1,13),(4,6)^c,(7,3)^c | 115/128 | yes | 461893 |
| (1,13),(4,6)^c,(7,3)^c | 14733/16384 | no | 461747 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c | 921/1024 | yes | 462097 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c | 29475/32768 | no | 462048 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(13,1)^c | 7369/8192 | yes | 462112 |
| S(5398); (1,13),(4,6)^c,(7,3)^c,(12,5)^c | 3685/4096 | yes, yes | 462113,462113 |
| S(5315); (1,13),(4,6)^c,(7,3)^c,(10,2)^c | 461/512 | yes, yes | 462120,462120 |
| R(3,5007); (1,13),(4,6)^c,(7,3)^c | 14795/16384 | yes, no | 462159,460898 |
| R(3,3167) | 463/512 | yes | 462298 |
| R(2,2683) | 233/256 | yes | 462366 |
| (1,14) | 1 | yes | 462677 |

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
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; S(5562) | 921/1024 | yes, yes | 462100,462100 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; S(5480) | 7369/8192 | no, yes | 462033,462107 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; R(3,5606); S(5398) | 3685/4096 | no, yes, yes | 461982,462113,462113 |
| (1,13),(4,6)^c,(7,3)^c,(11,3)^c; R(3,5521); S(5315) | 1843/2048 | yes, yes, yes | 462120,462120,462120 |
| (1,13),(4,6)^c,(7,3)^c,(11,3)^c; R(3,5350); S(5150) | 14745/16384 | no, yes, yes | 462090,462133,462133 |
| (1,13),(4,6)^c,(7,3)^c,(10,2)^c; R(3,5307); S(5109) | 461/512 | yes, yes, yes | 462136,462136,462136 |
| (1,13),(4,6)^c,(7,3)^c; R(3,5007) | 14795/16384 | no, yes | 460898,462159 |
| R(3,3167) | 463/512 | yes | 462298 |
| R(2,2683) | 233/256 | yes | 462366 |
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
