# Exact cancellations in the mixed finite tensors

Combine a graph factor with three or four Walsh chirps.

## Local ratios and masked selectors

For a four-input factor use $G=\mathbb F_2\times\mathbb F_2$,
$\phi(x,z)=(-1)^{xz}$, and the bit swap $J$.
The unnormalized transform gives $\widehat\phi=2\phi$.
For the Walsh conjugate $K$ of multiplication by $\phi$,
$K(2\delta_0)=\phi$, hence
\[
            (1-\phi)+K(2\delta_0)=1
\]
as in asymmetric-sixteen.md. Store $\widehat D$ and
$\widehat{\phi D}$. With queries $r,r+Ji$, select
$r+3,r+Ji$ respectively. The target $E_j$ has coefficients $\chi_s(i)/4$ and
$\phi(i)\chi_s(i)/4$. Contributions $A_j,B_j$ have twice the target coefficient
at their selected frequency and zero elsewhere.
The graph factor uses its sixty-four-record.md shifts
and phase, with ratio four on the graph and zero outside.

## Delete coordinates with zero coefficient

Write $s=3$ or 4 for the number of four-input factors,
and let $L$ be the graph factor. For either role denote
its own contribution by $X_j$ (thus $X_j=A_j$ or $B_j$).
Use
\[
 \left(\bigotimes_{j=1}^s E_j
       -\bigotimes_{j=1}^s(E_j-X_j)\right)\otimes X_L
     +\left(\bigotimes_{j=1}^s X_j\right)\otimes(E_L-X_L).
\]
Expand $E_j=A_j+B_j$. This role gets its graph factor
with at least one of its small contributions, or the opposite
graph factor with all its small contributions.
The two roles partition $\bigotimes_j E_j$.

At each coordinate divide by the unit product of the
role's $E_j$ coefficients. With $t$ selected small
factors and $u=4$ for a selected graph coordinate
($0$ otherwise), the normalized coefficient is
\[
        (1-(-1)^t)u+2^s\mathbf1_{t=s}(1-u).
\]
Read full small hits off the graph and odd or full
hits on it. The counts are $8(3\cdot3^2+1)+56=280$
and $8(4\cdot3^3+4\cdot3+1)+56=1024$. Supports are
local XOR shifts of singleton zero and the fixed graph.

## Stored labels, state, and suffix

Try the orders and formats of multi-factor-tensor.md
with the reduced selectors. Here $p=2s+6,N=2^p$.
At $h=p$ try a shortened label. Phase values one at
zero give spectrum sums $ND_0$. The $N$ candidates
$-1\pm t$, $1\le t\le N/2$, are distinct for $b\ge p$
and sum to $-N$ modulo $Q=2^b+1$. Since $D_0\ne-1$ and $N$ is a unit, use the first
absent candidate's $p$-bit ordinal and delete its value.

For label width $a$ the overhead per role is
$J=a2^{p-h}$. Positive reference block occupancies
$(g_1,\ldots,g_B)$ are preserved as a multiset by XOR.
With support size $\mathcal L$, the per-role charges are
\[
      P=b\mathcal L+aB,\qquad
      R=b\mathcal L+\sum_{j=1}^B\lceil\log_2(g_j+1)\rceil .
\]
Use exactly the same rank sequence and threshold count
as in multi-factor-tensor.md. The canonical choice has
$J=N$ and $P=R=(b+1)\mathcal L$.
Take $b=\lfloor(n-2J)/N\rfloor\ge\max(1,h)$
($h=0$ canonical). Allocate $J$ literal bits per role,
then $Nb$ tensor bits. For $n-2J-Nb$ suffix bits
try the available literal, four-record, sixteen-record,
sixty-four-record, original 1024-record and
multi-factor-tensor.md options. Their uploads fit low
$p$ bits. States are $n$ and at most $n$ bits.

Use the component shift or zero for literals. Uniform
local masks and fixed states determine the traces.

Each trial has certificate
\[
 W=\max(2P+2J+T_s,\ 2R+2J+D_s+2p),
\]
where $T_s,D_s$ are suffix probes and suffix replies
with uploads omitted. Ties use increasing $s$,
lexicographic factor orders, increasing $h$ with
shorter label tried first at full width, and the
listed suffix order including its own local ties.
Fixed sizes cost $O(n\ell)$ work by multi-factor-tensor.md.

## Pack consecutive stored labels and reply thresholds

For nonshortened $1\le h<p$, group the $r=2^{p-h}$
blocks consecutively in powers of two $g\le\min(r,2^{h-1})$.
Pack their omission labels with radix $2^h+1$, least
block least significant, in $hg+1$ bits since
$(1+2^{-h})^g\le\exp(g2^{-h})<2$.
The original labels are $g=1$. Overhead is
$J_g=(hg+1)r/g$ per role. Read each group hit by the
selector once, then decode its labels. An XOR shift
permutes groups, so their count $K_g$ is public from
the reference selector. The per-role bill is
$P_g=b\mathcal L+(hg+1)K_g$. Use the old allocation
and width guard with $J_g$. Keep both full-width labels.

Pack thresholds of occupied blocks in block order,
radices $g_j+1$ for occupancies $g_j$, first least
significant. Their width is the bit length of
$\prod_j(g_j+1)-1$, at most the sum of separate
widths. The client knows occupancies from its masks,
decodes the counts and inverts ranks. Per-role reply
is $b\mathcal L$ plus this width. Full width has one
count and keeps its old width. Charge addresses, reads, buffers and arithmetic.
State and views follow the original allocation. Retain earlier trials,
then increasing group size in each order on ties.

## Reindex selected frequencies before forming packed groups

Store frequency $v$ at $Lv$ for public invertible
binary $L$. Its linearity makes shifted supports
permute blocks and groups. Invert $L$ in decoding and
charge both maps and full addresses.

Number bits from zero with small factors low. List
high forms least significant first. Complete them by the
first unused independent unit forms, in low-bit order.
Try the following three layouts after earlier trials.

For $s=3$, all 64 graph coordinates occur with the
zero small tuple, and the eight selected graph coordinates
occur with each of the 27 exactly-two-nonzero small tuples.
For $h=8$ put small-coordinate bits $(1,0,2,4)$ high
and use $g=2$. The occupied counts are 72, 32 and
eleven 16s: for first small value zero they are
72,16,16,32; each other first value adds three 16s.
Seven groups cost 119 probes and $J_g=136$.
The threshold width of $73\cdot33\cdot17^{11}$ is 57.

For $h=9$ instead put bits $(0,2,4)$ high and use
$g=8$. The count histogram is one 88, six 32s and one zero.
The threshold width of $89\cdot33^6$ is 37. For $s=4,h=9$ put the two first small-factor bits and
graph forms $(9,2,4)$ high, with $g=1,J_g=320$.
The eight graph points have four images, two per
image, and the full graph domain has eight per image.
First small value zero gives four 80s ($2\cdot36+8$)
and four 8s from the zero tuple. Each other value
gives four 56s ($2\cdot28$). The 200 label probes
are per role; $81^4 9^4 57^{12}$ needs 109 bits.

## Pack the five-small-factor majority tensor

Use five copies of the four-coordinate Walsh chirp and
the majority allocation of multi-factor-tensor.md. For $t$
selected factors its normalized coefficient is
$8\binom t3-48\binom t4+192\binom t5$, zero if $t<3$
and $8,-16,32$ otherwise. Thus the same 106 positions and
shared masks suffice. Both phase spectra sum to $1024D_0$,
allowing the shortened $p=10$ label. Keep packed labels
at smaller widths and the old prefix, suffix and rank
rules. Try this after the other fixed tensors on ties.

## A fixed 12-lane characteristic-three trial

Use eight four-record factors on $M=2^{16}$ digits.
Encode each 19-bit digit in twelve F3 lanes. The
coefficient radix alphabet is $[0,Q)$, $Q=3^{12}$.
Try this lane for $n\le1586000$ when it fits.

### Lane selectors and recovery

Use each four-record mask pair on its target factor.
The selected singleton is $x_j$ on role zero and 3 XOR
swapped $y_j$ on role one. Normalize contributions by
the unit target coefficients, giving two on that
singleton and zero elsewhere.

Let the selected-factor set be indexed by its eight-bit
ordinal. Concatenate these rows for the first role's normalized
coefficients $u$ in that order.
```text
0000000100000000000000000001000000000000010000000000100000000012
0000000000000010000001001000000200100000000001020001000200020221
0000000000001000001000000000010200000001001000020100000200020221
0100000000010002000000120002022100001002000202210002022112212112
```

Interpolate $P$ on $\{0,2\}^8$ with values $u$.
Under $z\mapsto1-z$ its values are $K^{\otimes8}u$,
$K=((-1,-1),(0,1))$ over $\mathbb F_3$: at 1 take
the mean, and $-1=2$. Set $v=1-K^{\otimes8}u$.
Lift by replacing variables by local contributions and
constants by $E_j$. Multiaffinity and $A_j+B_j=E_j$
give their sum as the target tensor. Read nonzero
pattern positions, local XOR shifts of the references.

### Lane packing and charged bills

Use low bits $(12,8,6,4,2,0)$ or $(10,8,6,4,2,0)$
by role, then unused bits in order, all low-to-high.
XOR each active high bit's mask into the low nine,
with high bits ordered low-to-high.
```text
337 419 131 38 195 60 401
413 344 135 63 271 89 140
```
In each 512-key group move one key per nonreceiver
to its receiver. Donor ordinals are zero-based within their original 64-key slots.
In slot order they are $(19,13,1,19,19,1,1)$ and
$(49,17,17,49,17,51,17)$. Store blocks (71 or 63 keys)
by increasing key, using this public permutation.
Then store metadata and literals.

Store 19-bit ranks. Each displayed $J$ is a cap.
Try each integer $J$ from the total header and word
width through that cap. For each $J$ try $u=0$ and
$u=\min(J,\lfloor\tau(n)\rfloor)$ at top level; embedded
widths use only zero. Allocate
$J-u$ literal bits to role zero and $J$ to role one,
then digits and suffix. Require $t=n-19M-2J+u\ge0$.

For child length $v=t-z$ try literal, four-record, original
$h=6$ sixty-four, its two packed trials, and shortened
$h=4$ asymmetric sixteen in order, with their guards and suffixes.
Keep these plans in list order.
Also try $(p,J',b_{\min},L,P,R)=(10,10,10,106,10,7)$
for the shortened five-factor tensor and
$(12,136,8,280,119,57)$ for the reindexed graph
tensor at $h=8,g=2$. $P,R$ are per-role metadata charges. Take
$b=\lfloor(v-2J')/2^p\rfloor$ and require $b\ge b_{\min}$.
Use $J'$ literal bits per role, then $2^p$ digits, then
$t'=v-2J'-2^p b$ bits using all first-menu trials.
For each, if its bills and second state are $(T',D',S')$, use
\[
 T_s=2(bL+P+J')+T',\qquad D_s=2(bL+R+J')+D',
 \qquad S_{s,1}=2^p b+2J'+S'.
\]
Child states are $v$ and $S_{s,1}\le v$.
Reserve the first even $z\le t$ suffix bits, first
half on zero. Then store the child on $t-z$ and $z/2$
unread zeros per role. Add $z$ to child state lengths
and both bills.
Use $Z=\{0,46,354,1462,1500,1926,2164\}+\{0,278\}$.
For quads add $Z+944$. Add all reserves shifted by
16 for pairs or 24 for quads. Keep all suffix trials
at each reserve. Main masks cover suffix uploads.

Append suffix states to obtain $n$ and
$n+u-t+S_{s,1}\le n+\tau(n)$ bits. Embed the suffix shift in the low $p$ original mask
bits, or six for base and inner tails, before relabeling.
Both answer every component.

Send ranks by packet and key, then metadata, literals
and suffix replies. Literals use zero shift.

### Mixed packet labels

Use indices $(a,j)$ for high group and slot. With
receiver $r=2\cdot\mathrm{role}$ and $(j_0,d)$ equal to
$(2,12)$ or $(6,16)$ by role, the mixed pair at $a$ is
$((a\mathbin{\mathrm{xor}}d,j_0),(a,r))$. Other slots pair along bit 3, lower first.
Pairs use 384 short and 128 mixed words in two banks.
Quads use one bank. Role zero joins each pair to its
high XOR 32 mate. Role one joins short pairs across
zero-based short slots with triples $(0,4,2),(1,2,64),(3,5,96)$:
slot $i$ at $a$ joins slot $j$ at $a$ XOR $e$,
for each triple $(i,j,e)$ and $a$ with bit 3 zero.
Its mixed pairs join along XOR 16.
Order short words first. For pairs and role-zero
quads use increasing least anchor, then slot; for
role-one short quads use triple order then anchor.
Mixed words use increasing least receiver anchor.
Within a word list the base pair then its mate.
High XOR permutes words and positions.
Caps $(H,w,J)$ are $(334,6,3416)$ for pairs and
$(267,9,2940)$ for quads.

~~~python
from math import prod

def allocate(u, role):
    if role:
        for j in range(len(u).bit_length()-1):
            for k in range(len(u)):
                if not k >> j & 1:
                    u[k] = (-u[k]-u[k | (1 << j)]) % 3
        u = [(1-z) % 3 for z in u]
    return u
~~~

For each role enumerate reference keys with $u[k]\ne0$
after allocation, where bit $j$ of $k$ tests whether the original
key's two-bit factor $j$ is zero (low factor first).
Apply the gather and shear. For each low shift $0\le x<512$,
XOR $x$ into the low nine bits before donor reassignment.
Count the occupied words $P$ and selected counts $g_i$
per packet. Maximize $H+wP$ for $A$ and, for pairs,
$\min(H+wP,\operatorname{bitlen}(\prod_i[(g_i+1)(g_i+2)/2]-1))$
for $B$, multiplying triangular radices per packet.
For these quads use $B=A$.

At width 16 also try quad budgets independently by role
from $\{2571,2582,2594,2692,2717,2728,2781,2799,2821,2834\}$,
with quad reserves and mixed allocation below.
At physical pair or listed quad budgets and $z=0$
try the nine-factor child menu on $t$ (cap 16, lane 14).

Use $(L_j,A_j,B_j)$ per role and $R=19(L_0+L_1)+J_0+J_1-u$,
where $J_j=J$ in the original common-budget trials. Use
\[
T=R+A_0+A_1+T_s,\qquad C=R+B_0+B_1+32+D_s,\qquad
W=\max(T,C).
\]
Charge enumeration.

## Seven-factor lane option

For $312766\le n\le335000$ use $M=2^{14}$ digits
and this lane allocation, with $v=1-K^{\otimes7}u$.
```text
0000000100000000000000000001012000000000010000120002100100100200
0000000000100201010000120002100000010120000210000010020021000022
```
Gather $(3,5,7,9,11,13,1,0,2,4,6,8,10,12)$.
For quads move bit 2 to index 7. Group consecutive 64-key packets; XOR
permutes the groups.
```python
def lane_counts(u, role, order, q=2):
    u = allocate(u, role)
    h = len(order)//2
    g = [0]*(1 << (2*h-6))
    for x in range(1 << (2*h)):
        k = sum((not (x >> (2*j) & 3)) << j for j in range(h))
        a = sum((x >> j & 1) << i for i,j in enumerate(order))
        g[a>>6] += bool(u[k])
    return (sum(g),sum(bool(sum(g[i:i+q])) for i in range(0,len(g),q)),
            (prod((a+1)*(a+2)//2 for a in g)-1).bit_length())
```
### Omission labels

Use 148 blocks of 3577 from zero in $[0,3^{12})$.
An edge deletes the earlier block and 3576 initial
positions of the later one. Order by clique and endpoints.
At 1024 use clique sizes $14^4,15^4,16^2$.
At 541,1297,1753 use 18,8,6 balanced cliques and
pad by the first edge. Order larger cliques first.
At most $l$ blocks are touched. For 1024 subtract the
$l$ largest clique marginals $h-1,\ldots,0$ from 1024.
For length $l$ and $g$ balanced cliques use $g\binom b2+cb$ with
$148-l=gb+c$, $0\le c<g$. At $l=63,64,71$ the
bounds are 320,312,259 (1024), 410,400,333 (1297),
560,546,456 (1753). At 64 use 156 (541).

For escapes with consecutive packet lengths bounded
by $a,b$ from the table, use $147-a-b$ balanced cliques.
Two untouched blocks share one. Edge radices are
504,448,770 for $64+64$, $63+63$, $63+71$.

Nine quads use 222 blocks of 2385, last deletion
2383, and triples within eight balanced cliques.
Seven and eight quads share one five-subset per
consecutive packet pair. Use 371 blocks of 1431,
last deletion 1429, with respectively nine and ten balanced cliques.
List labels by clique and tuple, larger cliques first, padding
to $p$ by repeating the first tuple.
With $V$ blocks, $g$ cliques, $k$ deletions and an upper
bound $l$ on elements in a slot, the vacancy floor is
$(g-c)\binom bk+c\binom{b+1}k$ for $V-l=gb+c$.
In every round keep the first guaranteed vacancies.

Each quad escape uses one six-subset for its word.
Use 445 blocks of 1193, last deletion 1188, and
$\lfloor(444-l)/5\rfloor$ balanced cliques for word
length bound $l$. Some clique has six untouched blocks.
Order as above. Radices are 34980 at $l=256$ and 52140
at $l=268$, the latter for both eight-quad profiles.

Affine rounds use one map per slot, $A=p(p-1)$.
Check primes by trial division, use least primitive
roots. At 1024 use $X^{10}+X^3+1$, whose powers of $X$
exhaust nonzero residues.

For prime $p$ take the largest $D\mid p-1$ with
$r\equiv0,1\pmod D$. Use the first $\lfloor r/D\rfloor$
cosets of the order-$D$ multiplier subgroup by minimum,
plus zero for a remainder. At 1024 maximize $D=2^jd$
over $2^j\mid r$, $e\mid\gcd(j,10)$ and
$d\mid 2^e-1$ dividing $r/2^j$ or $r/2^j-1$, ties
by largest $j,e$. Let $V$ span the first $j/e$ greedy
independent elements over $\mathbb F_{2^e}$ in bit order.
Nonzero quotient orbits have length $d$ since
$(c-1)^{-1}$ preserves $V$ for $c\ne1$. Use the first
$\lfloor r/D\rfloor$ nonzero quotient orbits and add
the zero coset for a remainder. Order cosets and orbits by minima, points by ordinal.

For independent uniform maps and vacancy counts $a_i$,
the valid position count $X$ has moments
\[
 E=r\prod_i(a_i/p),\quad
 F=r(r-1)\prod_i(a_i(a_i-1)/A).
\]
Uniform distinct images give $E=EX$, $F=EX(X-1)$. With $k=\max(1,\lceil F/E\rceil)$,
the hit indicator dominates $(2kX-X(X-1))/(k(k+1))$.
Precomposition by stabilizer multipliers and translations
(in $V$ for binary, zero for prime) preserves all offers.
Use first-map slopes with exponents below $(p-1)/d$
($d=D$ in prime fields) and least intercepts modulo
$aV$ for slope $a$ in binary fields. Each representative
covers $D$ maps with equal images of every domain.
Fix maps in slot order by the first maintaining
the weighted coverage bound (unit weights by default).
Conditional moments use surviving positions for $r$
and products over unfixed maps. The last map uses
actual coverage. Averaging ensures a map. Use the first hit.

Run the affine rounds $(p,r)$ in order.
With $c=(2kE-F)/(k(k+1))$, replace the live count $N'$
by at most $\lfloor N'(1-c)\rfloor$.

| Bank | Lengths | $N$ | $p/r$ | $s$ | $H$ |
|---|---|---:|---|---:|---:|
| Seven pair |64 each|128|541/20,541/21,541/20|3|123|
| Seven quad |64 each|64|6947147/492 (walk)|2|159|
| Eight short |63 each|384|1024/16,1297/19,1024/16,1024/8|5|188|
| Eight mixed |63,71|128|1024/22,1024/22,1024/16|4|146|
| Eight quad |63,71,63,71|256|4425017/482 (walk)|5|267|
| Nine pair |64 each|2048|1024/8,1024/8,1297/9,1024/8,1297/9,1024/8,1024/8|12|381|
| Nine quad |64 each|1024|25523/487 (walk)|5|347|

For walks use two slots for seven and eight quads,
four for nine quads. Use domain $1,\ldots,r$ and degree $h-1$.
Start with $h$ uniform base-field coefficients.
Each slot transition adds $\operatorname{Tr}(b(1,s,\ldots,s^{h-1}))$
with $b$ uniform in $\mathbb F_{p^e}$ and $s$ uniform among
its first $V_s$ elements in base-field digit order, independently.
For $e=1$ trace is identity. For $e=2$ use $Y^2-\eta$,
least nonsquare $\eta$, trace twice the constant coefficient.
Averaging over $b$ annihilates nonzero trace characters.
The step is $J+R$ for uniform projection $J$ and
$\|R\|_2\le(h-1)/V_s=\lambda$ by the root bound.
Write $\alpha_j=(a/p)^j$ for $a$ retained vacancies.
Vandermonde interpolation gives this probability of
a slot accepting $j\le h$ fixed distinct points.
For two slots, centered indicators give error at most
$\delta_j=\lambda\alpha_j(1-\alpha_j)$ from $\alpha_j^2$.
For four slots, expand $J+R$ at the three transitions.
A term with $k$ copies of $R$ has $4-k$ blocks bounded
by $\alpha_j$ each using two endpoint norms $\sqrt{\alpha_j}$
and interior indicator norms at most one.
Thus $\delta_j=\alpha_j((\alpha_j+\lambda)^3-\alpha_j^3)$
bounds the error from $\alpha_j^4$.

For $m$ slots let $X$ count joint hits and
$F(X)=1-\prod_{b\in U}\frac{(X-b)(X-b-1)}{b(b+1)}$.
It minorizes the hit indicator on nonnegative integers.
With $c_j=\Delta^jF(0)$ mean hit fraction is at least
$L=\sum_j\binom rj(c_j\alpha_j^m-|c_j|\delta_j)$.
Use $(h,e,V_s,a,U)=(4,1,6550000,726570,\{4,9\})$
for seven quads and $(8,2,320000000,8778,\{3,7,11,16\})$
for nine quads. For eight quads use $(h,e,V_s)=(6,2,2600000000)$,
with $(a,U)=(478170,\{3,7,12\})$ on 192 short words
(four 63s) and $(398475,\{2,5,9\})$ on 64 mixed words.
Floor the sum of the profile counts times $1-L$ to
obtain the table's $s$. Some seed hits at least $N-s$ words.
Choose the first such seed in order $(uj+17)\bmod G$
over $0\le j<G=p^h(V_sp^e)^{m-1}$, with $u$ least coprime
to $G$ above $G/17$. Pack initial coefficient digits, then
each pair $(s,b)$ in radices $V_s,p^e$, low first.
Within each field element the constant digit comes first.
Charge trials. Use first hits.

Use word width $w=6$ for pairs and $9$ for quads.
In affine rounds direct codes are preceding radii plus
zero-based position. With radius sum $Q$, use escape
codes $Q$ plus local index in $B=\lceil s/(2^w-Q)\rceil$ groups.
Pad $B-1$ group starts by $N$, and add zero-based offsets
to rank the sorted starts by the subset rank
$\sum_i\binom{x_i}{i}$ (one-based $i$).
Greedy inversion from the end recovers cuts; count cuts
at or below the word. Store first common escape labels
per slot, padding to $s$ words in radices $(p_i)$.
Pack affine maps, cuts, labels low first; map radices
$A/D,A,\ldots,A$ per round use slope exponent and intercept
order. For product $G$ the width is
$\operatorname{bitlen}[G\binom{N+B-1}{B-1}(\prod_i p_i)^s-1]$.

For walks partition the escape radix $E$ into consecutive
buckets of length $b=10,6,5$ for seven, eight, nine factors.
Keep the bucket of each escaped word's first valid label.
Pad to $s$ with first unused buckets. The subset rank
has radix $\binom{\lceil E/b\rceil}{s}$.
Pack that rank above seed radix $G$. Escape code $r+bj+k$ uses the sorted bucket index $j$
and label offset $k$; $r+bs=512$.
Direct codes are $0,\ldots,r-1$. Width is
$\operatorname{bitlen}[G\binom{\lceil E/b\rceil}{s}-1]$.
Pad to $J$ with unread zeros.

Cuts are $a,b-3577$ for starts $a,b$. For $g$ ranks
pack the counts $c_1\ge c_2$ at or above the cuts as
$c_1(c_1+1)/2+c_2$ in radix $(g+1)(g+2)/2$, packet order.
Add 3577 to the largest $c_1$ ranks, 3576 to the largest
$c_2$. Send headers and occupied words in bank/word order
if shorter. Public occupancies fix boundaries and mode.
Seven-, eight- and nine-factor quads always send
header and words, so $B_j=A_j$. At starts $a_i$ and
lengths $\ell_i$, add each $\ell_i$ if the packed rank
is at least $a_i-\sum_{j<i}\ell_j$.

Try symmetric $(H,w,J)$ caps $(123,6,901)$ and
$(159,9,821)$. Require $t\ge0$.
Use $Z=\{0,38,284,710,948\}+\{0,58\}$, and also
$Z+160$ for quads. Also try all reserves plus 8.
At width 14 also pair on zero, quad on one. Take
$J_0\in\{891,894\}$, $J_1\in\{735,742,781,784,790,797,801,802\}$.
Use both reserve sets.
Gather by role. For mixed allocation at either width,
use $u=0$ or $\min(J_1,\lfloor\tau(n)\rfloor)$ (zero
if embedded), literals $J_1-u,J_0$ and
$t=n-19M-J_0-J_1+u\ge0$. The states are
$n,n+u-t+S_{s,1}$.

At widths 14 and 18 use lane_counts and $A_j=H_j+w_jP_j$.
Let $d=\log_2 M$. Set
$R=19(L_0+L_1)+J_0+J_1-u$, with $J_j=J$ in symmetric
trials. Use
\[
 T=R+\sum_j A_j+T_s,\quad C=R+\sum_j\min(B_j,A_j)+2d+D_s .
\]
Minimize $W$ at widths 14 and 16, ties by format
(pair, quad, mixed), reserve, $u$,
decreasing $(J_0,J_1)$, then suffix trial order.

## Nine-factor lane option

For $4999862\le n\le6364328$, use the same lane
identity on nine factors and $2^{18}$ 19-bit digits.
Take $u_j=\lfloor z/3^j\rfloor\bmod3$ for $0\le j<512$,
with $v=1-K^{\otimes9}u$ and $z$ the concatenated hex below:
~~~text
94556960ac981f1e329fc88a22718356f02427b27f251418db57557328797d0eab
2aafa0f0a510f8b58e5d4e1bd43e4039c6562381e4bbbfb811e8b444afdbdf2ba3
3e637a1384d1f077e342d93a92d2c59a75c0ddede3d9e2b02c27c363534b5661ae
a14c1
~~~
Gather $(0,2,4,6,8,10,12)$, then bit 14 for quads
only, then unused bits in order. Group consecutive
64-key packets in pairs or quads, permuted by XOR.
Caps $(H,w,J)$ are $(381,6,12684),(347,9,10111)$.
Use $q=2,4$ in lane_counts.

Use $Z=\{0,42,2586,6852\}+\{0,1372\}$; for quads
add $Z+5122$ then add all reserves shifted by 24.
On $t-z$ try ordinary and shorter-lane trials and
finite-layout.md extended plans with column-repair.md,
pair-column-repair.md and grouped-finite-labels.md
companions, with $d'\le18$.
Use child $T',C'$ (extended $W'-2d',W'$). Apply the
reserve state rule, $T_s=z+T'$,
$D_s=z+C'-2d'$, embed shifts in low $d'$ original mask
bits and have both roles answer all components.
Minimize $W$, ties by suffix kind (old, 14, 16, extended),
outer format (pair first), $z$, $u$, decreasing $J$,
then child trial order.

### Exact arithmetic check values

Eight-factor $(L,A_{\rm pair},A_{\rm quad},B_{\rm pair},B_{\rm quad})$:
$(2923,1954,1707,1954,1707)$ and $(2437,1594,1473,1594,1473)$.

For seven and nine factors the per-role $(L,P,B)$
for pairs are $(895,69,597),(7642,782,5786)$.
Quads have $P=44,470$.
