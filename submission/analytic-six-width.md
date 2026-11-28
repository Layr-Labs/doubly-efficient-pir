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
Also finish with literals when $448\le l\le451$.
These four lengths have bill below $(3799/1000)l^\theta$
by $451^{138}1000^{665}<3799^{665}$ and $3^{665}>2^{1054}$.
Apply the literal rule before selecting any head. Telescoping gives
$T\le (194799/50000)n^\theta$. For $n\ge384$, put
$q_*=p-\mathbf1_{v=6\text{ or }p\le9}
-\mathbf1_{p=6,\,v=6}$ using the initial $p,v$.
The initial group uses exponents at most $q_*$ and later
scales lie below $M/8$ or equal it. Upload adds at most
$2q_*$ to communication. Below 384 the masks are empty.

All layouts pay the local state allowance with $\beta=15063/200$.
Their choices and charges are given in phase-certificates.md
and finite-certificates.md.

## Padded cutoffs and price 194799/50000

For $p\ge38$ use the width-six rule below and the following
rule for $v\ge7$. Set $u=15235/16384,59071/65536,14411/16384,56469/65536,55437/65536$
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
|---:|---:|:---|---:|
|1|7|none|42160136|
|2|8|none|47824420|
|3|8|6|54309615|
|4|9|none|52819580|
|5|9|6|59440090|
|6|10|none|57709345|
|7|10|6|64450946|
|8|11|none|62981806|
|9|11|5|68542354|
|10|11|6|69652621|
|11|11|7 padded|70763733|

## Half-scale heads and cap 15063/200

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
$A=wZ/3^w,B=w+w/2^r+2^{-w}$, except the reserved formats below.
All head state overheads per $M$ are $(w+1)/2^{w+j}$
for moved slots or $2^{-j}$ for canonical coefficients.
With $f=\sum w/2^j-6$, compare their sum to $(6+f)/\beta$
if real, or add $f-a$ and compare to $(6+a)/\beta$ at the
row's lower endpoint $a$ if padded. All earlier heads are real.

The padded heads $R(k,s),S(s),V(s),W(s)$ have width fourteen at
$M/2$. Write $z$ for the eight raw bits above the six
lowest bits, with its first bit least significant.
Outside low-six zero every raw position is eligible.
On low-six zero the $R,S$ tag is $Jz$. Each listed decimal
row mask gives one parity, in order from the lowest tag bit.

| Head | Parity row masks of $J$ | Eligible tag set |
|:---|:---|:---|
|$R(2,s)$|225,178|0|
|$R(3,s)$|225,178,116|0|
|$S(s)$|1,2,132,200,80|0,11,22|

All three matrices have full row rank. For $V,W$, use the
linear embedding from five tag bits to the eight-bit word $z$
with independent columns $(229,43,232,74,246)$.
Write the source tag as $(x,y)$ with $x$ the two low bits
and $y$ the next three. Allow $x\ne3$, except omit
$(x,y)=(2,0),(2,4)$. This leaves 22 eligible words out of
256. In $W$ also omit $(x,y)=(2,1)$, leaving 21. Use the
relevant low-fourteen table to fill and index genuine positions in each original block. The full-phase shear
below changes this table by a low-six translation. The
capacities per $M$ are $7(1-(1-2^{-k})/64)$ for $R$,
$7(1-29/(32\cdot64))$ for $S$,
$7(1-234/(256\cdot64))$ for $V$, and
$7(1-235/(256\cdot64))$ for $W$. Set every remaining
virtual position to zero.

Each 64-slot low frequency group sums to 64 times the
Walsh coefficient of the raw low-six-zero slice. For
$R,S$, group these sums by cosets of the row span of $J$
within the eight corresponding frequency bits. A shift
$J^T\eta$ multiplies a raw term of tag $t$ by
$(-1)^{\eta\cdot t}$. In $R$ the sum is invariant and one
residue represents each coset. In $S$ write
$a=\eta\cdot11,b=\eta\cdot22$. The sums have form
$u_{ab}=H+(-1)^a U+(-1)^b V$. Keep the three values
$u_{00},u_{01},u_{10}$ and derive
$u_{11}=u_{10}+u_{01}-u_{00}$. Both tags are independent,
so the four sign pairs are equally frequent.

In $V$, the sum at each eight-bit frequency depends only
on the projection onto the five input tag coordinates of
the embedding. Write the projected frequency as $(a,b)$
with two bits for $a$ and three for $b$. For each fixed
higher frequency, twist the 32 sums $u_{ab}$ by
$(-1)^{a\cdot3}$. Their sum over $a$ at each $b$ is zero,
as raw tag $x=3$ never occurs. In the order $a=0,2,3,1$,
take the three prefix sums $e_0(b),e_1(b),e_2(b)$ of the
twisted values. Differences recover all four original
twisted values, with zero boundary sums. The middle
prefix, at $a=0,2$, isolates raw $x=2$ since the
contributing signs sum to zero on $x=0,1$ and $x=3$
is absent. This middle sequence has raw $y=0,4$ absent.
Its sum over each of the two $b$ classes with fixed
$b\cdot4$ is therefore zero, by adding or subtracting
the two zero Fourier coefficients and dividing by two.
In each class store its three prefix sums in increasing
$b$ order and recover a value by taking adjacent
differences with zero boundaries. Keep $e_0(b)$ and
$e_2(b)$ directly. This gives $8+6+8=22$ residues
per group of 256 low-frequency sums. Each of the two
ordinary streams is used on half of the $a$ values
at one auxiliary field per use. The middle stream is
used on half of them at average $3/2$ fields per use.
The average total is $7/4$ auxiliary fields per sum,
and the same average holds over the repeated signatures.

### Fixed auxiliary field codecs

Two residues in $0,\ldots,2^w$ for $w\ge2$ fit in
$2w+1$ bits with at most $w+2$ probes per decoded
residue. Use one shared flag followed by two $w$-bit
fields. For two ordinary residues below $2^w$, set
flag zero and use their ordinary bits. Otherwise
partition the ordinary range into four consecutive
intervals of size $2^{w-2}$. Write the two-bit interval
index of the unique ordinary value across the top
bits of the two fields, or use zero when both are
$2^w$. In the rest of each field put zero for $2^w$
and one plus its within-interval offset otherwise.
Read the flag and own field, and when flagged and
ordinary read the other field's top bit. Apply the codec to two consecutive
representatives of $R$ within each fixed block above
the low-fourteen bits. Use the order of the least
eight-bit representative of each coset of $J$'s row
span. There are $2^{8-k}$ such representatives, an
even number. The auxiliary state per omitted slot
is $29/2^{k+1}$, and one requested sum reads at most
16 bits.

For $V$, number the 22 residues from zero in stream
order, namely the first ordinary stream, the two
middle prefix streams, and the last ordinary stream.
Use these eleven pairs:
$$
(0,8),(1,14),(2,17),(3,10),(4,18),(5,11),
(6,16),(7,19),(9,15),(12,20),(13,21).
$$
Begin a repair by listing the required residues from
its prefix differences. For a pair with both fields
required, read all 29 bits once and decode both in
transient memory. Otherwise use the at-most-16-bit
decoder for its one required field. Across the 32
frequency signatures the total number of requested
auxiliary fields is 56. The pairs $(0,8),(3,10),(5,11),
(9,15),(12,20),(13,21)$ each have both fields requested
in exactly one signature. No other pair has both
requested. These counts follow by listing adjacent
prefix differences in the displayed orders. The
total bit cost is at most $16\cdot56-3\cdot6=878$,
or $878/32$ per omitted slot on average. State is
$11\cdot29/256=319/256$ bits per omitted slot.

For $W$, apply the same twists and prefix order as for $V$.
The extra omission of $(x,y)=(2,1)$ makes the middle
sequence's binary Fourier coefficients at $y=0,1,4$ zero.
Partition its eight positions $b$ by the two bits
$b\cdot1,b\cdot4$, calling the class
$i=(b\cdot1)+2(b\cdot4)$.
Each class contains two positions. The sum of the two
class sums in each fixed first-bit or fixed second-bit
class is zero. This follows by adding and subtracting the
zero Fourier coefficient at 0 and that bit's zero
coefficient, and dividing by 2 in the residue ring.
If $S_0$ is the sum in class zero, the four class sums are
$(-1)^{\operatorname{wt}(i)}S_0$. Store the value at the
smaller $b$ in each class and the shared residue $S_0$.
For the larger $b$, subtract the stored value from the
signed class sum. The two outer streams $e_0,e_2$ are as
before. This uses $8+4+1+8=21$ residues.

Number the first stream from 0 through 7, the four local
middle values from 8 through 11, the shared value 12, and
the last stream from 13 through 20. The first four packed
pairs are $(0,8),(1,9),(4,10),(5,11)$. Pair the remaining
twelve ordinary values in increasing order. Encode the
shared value in a separate 15-bit canonical field. State
per 256 slots is $10\cdot29+15=305$ bits. Over all 32
frequency signatures there are 56 field requests. The
shared value is requested in eight signatures, and each
of the four specified pairs has both fields requested in
one signature. No other pair has joint demand. These
counts follow from the same outer adjacent differences,
with one middle field at a smaller $b$ and two at a
larger $b$ whenever the middle stream contributes.
Thus the total auxiliary cost is at most
$16\cdot56-8-3\cdot4=876$ bits, or $876/32$ per
omitted slot on average.

For $S$, store the three residues in 43 bits. Use
a shared flag, then three ordinary 14-bit values in
the all-ordinary case. Otherwise use three payloads
of lengths 12, 12 and 13 and a five-bit header.
Partition the ordinary range into five consecutive
intervals of length 3277, truncating the last interval.
For an ordinary residue its payload is one plus its
within-interval offset and its label is the interval
number. For a sentinel $2^{14}$ its payload is zero.
Assign the sentinel labels to make the sum of all
three labels zero modulo five, taking all but the
first sentinel label zero if there are several.
Encode the first two labels with the preceding
two-field codec at $w=2$, in the five-bit header.
Its separate label recovery uses at most four bits.
Recover an ordinary third label by reading the full
header and using the modular sum. Therefore the first
three alias cases cost at most 17, 17 and 19 probes.
For $u_{11}$ read all 43 bits and derive its three
inputs in transient memory. This gives an average
of 24 auxiliary probes per omitted slot and state
$43/32$ bits per such slot.

### Repair and state charges

In the first $s$ of 65536 high banks, omit the
coefficient at low-six index zero of each 64-slot
group. Bank bits are disjoint from the fourteen low
bits. Store the auxiliary residues as defined above
and keep the primary width-fourteen omission label
for retained ranks. Outside these banks use ordinary
moved slots. The left and client use the corresponding
public raw map.

For rank five use check columns
$(24,25,26,27,28,29,16,17,18,19,20,21,22,23)$ for every
reserve. The dual parameter 8 gives the first-six
relation, so a selected omitted slot lies in a
low-six slice with at least two selected terms.
Read and retain the selected regular ranks first.
One of the 63 other slots is therefore already read.
Beyond the basic charge for the deleted field, add
$62\cdot14-14=854$ probes for the other ranks, plus
the auxiliary cost. With a rank-six check use
$63\cdot14-14=868$ instead. The mean supplements
for rank five are 870, 878, $14103/16$ and $7051/8$
for $R,S,V,W$.
The early rank-six choices use only $R,S$, with means
884 and 892. Charge the actual case-dependent bounds
in minimum-syndrome occupancy, so the right price
adds the mean supplement times $s/(64\cdot65536)$.
State saves at least 14 bits per deleted slot, offset
by the auxiliary allowance $A_s$ of $29/2^{k+1}$ for $R$,
$43/32$ for $S$, $319/256$ for $V$, or $305/256$ for $W$.
Its normalized
rebate per $M$ is $(s/65536)(14-A_s)/128$.

For the rank-five raw price, charge a uniform upper bound
over every translation. A primal low word $c$ whose first
six bits vanish has its corresponding raw subcube free
on those six bits. For its remaining eight low bits, let
$P$ be the image under $J$ of the subspace free on zeros
of $c$. Each translated subcube meets the eligible tags
in a fraction at most $m/|P|$, where for $V,W$ use the identity map on the eight
raw bits and the corresponding explicit allowed set, and $m$ is the largest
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
|$V(s)$|$(1,1):64$, $(16,2):14336$, $(256,22):16384$|
|$W(s)$|$(1,1):64$, $(16,2):14336$, $(256,21):16384$|

For reproduction, enumerate eight-bit words whose selected
check columns XOR to zero, find $P$ by spanning the
columns of $J$ on the zero coordinates, and count the
eligible tags on each coset. The total volume in each
row is 30784. The weighted eligible volumes after
multiplication by $m/|P|$ are 7744, 3904, 3392, 3264, and 3200.
Subtract half the difference from 4868992. The resulting
$Z$ values are 4857472, 4855552, 4855296, 4855232, and 4855200 for the
left numerator $14Z/3^{14}$. For rank six use its
ordinary unweighted numerator, with the corresponding
right repair cost.

### Sheared full-phase reserves

At $p\ge44$ use the repair formats with the following
index map. Write an original record index as $(u,z,h)$
with six low bits $u$, eight next bits $z$, and remaining
bits $h$. Set $T(u,z,h)=(u+Lh,z,h)$ over the binary field.
The linear map $L$ has fourteen consecutive nonzero
columns, in the lowest fourteen positions of $h$. For the
head take all seven nonzero linear combinations of the
three displayed six-bit basis words in coefficient order,
repeat that sequence twice and then use zero columns.

| Head | Shear basis | $Z_*$ |
|:---|:---|---:|
| $R(2,s)$ | 14,21,35 | 4821976 |
| $R(3,s)$ | 14,21,35 | 4814152 |
| $S(s)$ | 14,21,35 | 4813432 |
| $V(s)$ | 14,21,35 | 4812808 |
| $W(s)$ | 15,22,37 | 4812760 |

Apply the ordinary eligibility test to $T(u,z,h)$.
For each fixed $h$ the packed raw ordinal within the
block is the rank in the ordinary low-fourteen ordering
with its low-six zero marker translated to $Lh$. Use a
bounded table for each marker, in original index order.
Every whole block has the same eligible count, so combine
its arithmetic block number with that table rank.
The capacities and the real-length fill rule therefore
continue to hold.

Let $g=f\circ T$. Both $T$ and $T^T$ are involutions.
The Walsh coefficient $\widehat g(t)$ is $\widehat f(T^Tt)$.
Use the auxiliary rules above on the 64-slot groups of
$\widehat g$. The column map in frequency coordinates
leaves $u,z$ fixed and sends $h$ to $h+L^Tu$. In particular
the missing slot $u=0$ is fixed. Keep the ordinary labels
and all regular ranks in original index order. Keep the
same omitted slots and auxiliary stream addresses.
The sum stored for a missing position is for its
64 translated frequencies in the original array. The
state rebate is the same with these sums.

All 63 other fields in such a sum have nonzero $u$,
so each is an ordinary $14$-bit rank. Their original
higher indices lie in at most eight blocks, since $L$
has rank three. For a fixed original base block the set
of at most eight label addresses is the same for every
omitted position in that block. Process all selected
deletions in the base block together. The label for
the base block is already in the ordinary block bill.
Read the other at most seven labels once and keep them
in transient memory until that block's repairs finish.
For each repair read the 63 regular ranks, lift them
with the cached labels, and subtract their sum from
the appropriate auxiliary residue. Charge $868$
additional rank bits and the auxiliary fee per deletion,
since the ordinary term already includes 14 bits.
For a base block with any selected deletion charge at
most 98 extra bits for its other labels.

The rank-five check has a word with six initial zeros
and eight final ones, obtained from its column masks
by the functional with decimal word 24. Thus its
eight middle generator columns have rank at most
seven, also after applying any mask $y$. For each
original high block with omissions, its 256 omitted
slots therefore attain at most $2^7$ syndromes. Counting
over all $2^d$ equally sized cosets, the extra per-block
98 bits have total at most $98\cdot128$ across these
cosets per original block with omissions. This is at
most 49 bits per omitted slot in the average charge.
The mean supplement is now $917$ plus the auxiliary
fee, a rise of 63 over the unshifted rank-five formula.
Choose the least minimizing syndrome using both the
per-slot charges and the actual number of base blocks
with selected deletions. The minimum is at most the
average. The ordinary $2^5$ selected terms per touched
block and the original moved-slot occupancy bounds
apply in original coordinates.

For each candidate syndrome, count such base blocks by
projecting the syndrome onto the quotient by the span of
the eight masked middle columns. A high block is counted
if its high contribution lies in the resulting affine
fiber. Intersect with the public repaired-bank test. A
prefix inequality on 16 bits is a union of at most 16
disjoint fixed-prefix cylinders, so counting the high
blocks uses boundedly many binary rank and consistency
tests. The original omitted-position and auxiliary-signature
counts remain separate. This computation charges
$2^d\operatorname{poly}(\ell)$ bit work for all syndromes.

For a low primal word $c$, let $\rho(c)=m/|P|$ be
the largest eligible fraction of the eight-bit subcube
in the low-six-zero slice, using the projection or the
identity from the ordinary calculation. Allow every
eight-bit translation in computing this maximum.
Let $W_0(c)=(63+\rho(c))/64$ when the low six bits of
$c$ are zero, and $W_0(c)=1$ otherwise. The ordinary
low calculation gives $Z_0=32\sum_c 2^{14-|c|}W_0(c)$,
with the listed values above. Let $H$ be the
span of the displayed basis. Let $W_*(c)=(63+\rho(c))/64$ if $H$
together with the free lower-six coordinate vectors
spans all six bits, and $W_*(c)=1$ otherwise.
The low subcube is uniform in all six shifted bits
when that span is full and the free upper columns of
$L$ span $H$. The eight bits $z$ remain independent
of the shifted six. For any other upper mask use
$W_0(c)$, which applies at every fixed upper index.
The table reports $Z_*=32\sum_c2^{14-|c|}W_*(c)$.
To reproduce it, enumerate the 512 low kernel words,
span the indicated six-bit vectors and find $\rho$
by enumerating the 256 translates of the free eight
coordinates and counting eligible words. This applies
to every raw query translation.

For each of the seven nonzero linear functionals on $H$,
let $P_\eta$ be its nonzero column positions among the
fourteen upper columns. In each case $|P_\eta|=8$.
Loss of upper rank implies that one of these sets is
contained in the ones of the high word $c_H$. Use raw
weight
$$W_*(c)+\bigl(W_0(c)-W_*(c)\bigr)
           \sum_{\eta\ne0}\mathbf1_{P_\eta\subseteq\operatorname{supp}(c_H)}.$$
Its initial volume-weighted factor for each indicator
is $3^{-8}$. The resulting exact left numerator is
$Z_*+7(Z_0-Z_*)/6561$ for the corresponding head.
The weight has lower bound $63/64$. At early levels
use the unshifted eligibility and repair formula.

Use $d_0,t$ and the affine lines above. Try $e=-1,0,1$,
also $-2$ for canonical heads at $j=6,7$. At offsets 10 and 11
try $e=-3,-2,-1$. For canonical offsets 12 through 17 try $e=-4,-3,-2,-1$. For $j=1,w\ge13$ use $e=0,1$.
Use ordinary checks, with the rank-three width-six alternative
$(1,2,3,4,5,6)$ giving $Z=864$ and the width-three checks
$(1,1,1),(1,2,3)$ giving $(r,Z)=(1,28),(2,36)$.
The ordinary width-five rank-two check uses columns
$(1,1,2,2,3)$ and numerator $Z=264$.
The extra width-twelve and thirteen checks are below.
For $p\ge44$, $d_0\ge9$. The largest ordinary kernel has dimension nine with nonnegative offset. Canonical successors at offsets 12 through 17 have width at most five and $d_0+e\ge5$. The other canonical and ordinary heads satisfy $w-r\le d_0+e$ by their listed widths and offsets.
At $38\le p<44$ omit candidates with $d_0+e<w-r$.
At those six levels width fourteen, including $R,S$, also allows the rank-six
check $(3,18,19,23,24,25,28,30,32,37,47,52,53,58)$,
giving $Z=5120256$. Use its ordinary $A,B$ with the designated rank-six supplement.
The offsets 12 through 17 occur only at $p\ge44$. Other offsets are at most 11, so $q\ge27$ throughout. Also $d<q$ by $\xi<1/4$, and
$2^{d-\xi q}<8$ by the phase identity and displayed shifts.
Here $Z/3^w<3/2$.
Thus $(64/63)12(\sqrt3/2)^{27}<1$ gives the raw guard.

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
drop entries. The reserve notations always denote padded heads.
For $p\ge44$ use this chart with the full phase witnesses.

| Heads | $b$ | Pad | $10^7D$ |
|:---|---:|:---:|---:|
| (1,12) | 139323/524288 | no | 39315404 |
| (1,12),(4,4)^c | 89617/262144 | no | 41718006 |
| (1,12),(4,6); (1,12),(4,5)^c | 3/8 | yes, no | 43225667,42293454 |
| (1,12),(4,6)^c | 26963/65536 | no | 42876681 |
| (1,12),(4,6)^c,(6,2)^c | 220003/524288 | no | 43317775 |
| (1,13); (1,12),(4,6)^c | 1/2 | yes, no | 43645159,42153160 |
| (1,13) | 11655/16384 | no | 42291638 |
| (1,13),(4,3)^c | 50783/65536 | no | 44099357 |
| (1,13),(4,5); (1,13),(4,4)^c | 13/16 | yes, no | 45548519,44637692 |
| (1,13),(4,5)^c | 887913/1048576 | no | 45240828 |
| (1,13),(4,5)^c,(6,2)^c | 448571/524288 | no | 45680818 |
| (1,13),(4,6)^c; (1,13),(3,3) | 7/8 | yes, yes | 45977926,45977926 |
| (1,13),(4,6)^c | 465849/524288 | no | 45822430 |
| (1,13),(4,6)^c,(8,3)^c | 233711/262144 | no | 46023136 |
| (1,13),(4,6)^c,(6,1)^c | 937497/1048576 | no | 46070679 |
| (1,13),(4,6)^c,(7,3)^c | 115/128 | yes | 46182353 |
| (1,13),(4,6)^c,(7,3)^c | 471375/524288 | no | 46179542 |
| (1,13),(4,6)^c,(7,3)^c,(12,3)^c; (1,13),(4,6)^c,(7,3)^c | 3683/4096 | yes, no | 46208946,46176679 |
| (1,13),(4,6)^c,(7,3)^c,(12,3)^c | 235729/262144 | no | 46204988 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c | 921/1024 | yes | 46209786 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c | 235779/262144 | no | 46209585 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(16,1)^c | 58945/65536 | yes | 46210799 |
| W(6170); (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(16,1)^c | 471561/524288 | yes, no | 46210819,46210535 |
| W(6169); (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(16,1)^c | 943125/1048576 | yes, no | 46210829,46210237 |
| W(6167); (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(15,1)^c | 29473/32768 | yes, yes | 46210844,46210844 |
| W(6160); (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(14,1)^c | 14737/16384 | yes, yes | 46210900,46210900 |
| W(6140); (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(14,3)^c | 14739/16384 | yes, yes | 46211062,46211062 |
| V(6085); (1,13),(4,6)^c,(7,3)^c,(10,1)^c,(13,5)^c | 7373/8192 | yes, yes | 46211710,46211710 |
| S(5845); (1,13),(4,6)^c,(6,2)^c | 1845/2048 | yes, yes | 46213978,46213978 |
| R(3,5474); (1,13),(4,6)^c,(6,2)^c | 463/512 | yes, yes | 46218513,46218513 |
| R(2,3630); (1,13),(3,3) | 235/256 | yes, no | 46236653,45483539 |
| (1,14) | 1 | yes | 46309196 |

At $p=38,\ldots,43$ use the following separate chart with the
exact phase witnesses for those levels. The respective $d_0$ values
are $7,8,8,8,8,8$. The early table uses $G$ and denominator
$10^5$.

| Heads | $b$ | Pad | $10^5D$ |
|:---|---:|:---:|---:|
| (1,12) | 1107/4096 | no | 392926 |
| (1,12),(4,3)^c | 5/16 | no | 411423 |
| (1,12),(4,6) | 3/8 | yes | 430669 |
| (1,12),(4,6)^c | 13621/32768 | no | 428332 |
| (1,13) | 1/2 | yes | 436239 |
| (1,13) | 2945/4096 | no | 422491 |
| (1,13),(4,3)^c | 3197/4096 | no | 440558 |
| (1,13),(4,4)^c | 13/16 | no | 446376 |
| (1,13),(4,5)^c | 435/512 | no | 452110 |
| (1,13),(4,6)^c | 7/8 | yes | 459461 |
| (1,13),(4,6)^c | 3653/4096 | no | 457773 |
| (1,13),(4,6)^c,(6,1)^c | 3655/4096 | no | 461089 |
| (1,13),(4,6)^c,(7,3)^c | 115/128 | yes | 461731 |
| (1,13),(4,6)^c,(7,3)^c | 7367/8192 | no | 461729 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; S(6337) | 921/1024 | yes, yes | 462100,462100 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; S(6255) | 7369/8192 | no, yes | 462033,462107 |
| (1,13),(4,6)^c,(7,3)^c,(10,1)^c; R(3,6410); S(6173) | 3685/4096 | no, yes, yes | 461982,462113,462113 |
| (1,13),(4,6)^c,(7,3)^c,(11,3)^c; R(3,6325); S(6091) | 1843/2048 | yes, yes, yes | 462120,462120,462120 |
| (1,13),(4,6)^c,(7,3)^c,(11,3)^c; R(3,6155); S(5927) | 14745/16384 | no, yes, yes | 462090,462133,462133 |
| (1,13),(4,6)^c,(7,3)^c,(10,2)^c; R(3,6112); S(5886) | 461/512 | yes, yes, yes | 462136,462136,462136 |
| (1,13),(4,6)^c,(7,3)^c; R(3,5814) | 14795/16384 | no, yes | 460898,462159 |
| R(3,3984) | 463/512 | yes | 462298 |
| R(2,3630) | 233/256 | yes | 462366 |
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
The normalized state excess is
$\sum_{(j,w)}(h+1)/2^{h+j}$. It is at most $v/\beta$
in each row except $(p,v)=(6,7)$. In that row the
literal rule leaves the layout available only when
$l/M\ge452/64$, and its excess is at most
$(452/64)/\beta$, as shown in state-certificates.md.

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
