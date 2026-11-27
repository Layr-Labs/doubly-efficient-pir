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

Gather bits $(0,2,4,6,8,10,12)$, then bit 14 for quads,
then unused bits in order, low first. Group consecutive
64-key packets in pairs or quads. XOR permutes words and
packet positions. The rank array follows the gather, then
the packed metadata, literals and suffix.

Store 19-bit ranks. Each displayed $J$ is a cap.
Try each integer $J$ from the total header and word
width through that cap. For each $J$ try $u=0$ and
$u=\min(J,\lfloor\tau(n)\rfloor)$ at top level; embedded
widths use only zero. Allocate
$J-u$ literal bits to role zero and $J$ to role one,
then digits and suffix. Require $t=n-19M-2J+u\ge0$.

On $v=t-z$ try literal, four-record, original $h=6$ sixty-four,
its two packed trials, and shortened $h=4$ asymmetric sixteen
in order, with their guards and suffixes.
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

### Width-sixteen metadata and selectors

Caps $(H,w,J)$ are $(156,6,3416),(251,9,2940)$.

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

Use lane_counts below. Every shift has the same
occupied word count; metadata bills are $A=B=H+wP$.

At width 16 also try quad budgets independently by role
from $\{2555,2564,2571,2582,2594,2692,2717,2728,2781,2799,2821,2834\}$,
with quad reserves and mixed allocation below.
At pair budgets 3228, 3241, or 3406, or listed quad budgets, with $z=0$
try the nine-factor child menu on $t$ (cap 16, lane 14).

Use $(L_j,A_j,B_j)$ per role and $R=19(L_0+L_1)+J_0+J_1-u$,
where $J_j=J$ in the original common-budget trials. Use
\[
T=R+A_0+A_1+T_s,\qquad C=R+B_0+B_1+32+D_s,\qquad
W=\max(T,C).
\]
Charge enumeration.

## Seven-factor lane option

For $312756\le n\le335000$ use $M=2^{14}$ digits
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
    return (sum(g),sum(bool(sum(g[i:i+q])) for i in range(0,len(g),q)))
```
### Omission labels

For a $k$-subset use $V=\lfloor 3^{12}/B\rfloor$ blocks of
$B=\lceil7153/k\rceil$ from zero. Delete full blocks except
the last selected, where delete its first $7153-(k-1)B$
positions. List tuples by balanced clique (larger first)
and tuple order. Pad direct labels to $p$ by the first tuple.
For slot length at most $l$ and $g$ cliques, $V-l=gb+c$
leaves at least $(g-c)\binom bk+c\binom{b+1}k$ untouched
$k$-tuples by convexity. Retain that many first vacancies.

Each escape uses one common tuple for the word, $k=2$
for pairs and 6 for quads. At word length bound $l$ use
$\lfloor(V-l-1)/(k-1)\rfloor$ cliques. Some clique has $k$
untouched blocks. Escape radices are 504 for pairs (128 keys) and
34980 for quads (256 keys).

| Bank | $N$ | $p,r,D$ | $k,g$ | $m,h,e$ | $V_s$ | $s,b$ | $H$ |
|---|---:|---|---|---|---:|---|---:|
| Seven pair |128|1297,54,54|2,8|2,4,2|90019|5,2|106|
| Seven pair narrow |128|15877,25,12|3,10|2,6,2|1140001|7,1|179|
| Seven quad |64|2938057,466,93|5,11|2,4,1|2715043|3,15|154|
| Eight pair |512|10711,60,30|3,12|2,6,2|5670001|4,1|156|
| Eight quad |256|20087797,469,12|5,7|2,4,1|17525005|10,4|251|
| Nine pair |2048|46633,58,58|3,6|2,8,2|550000023|6,1|223|
| Nine quad |1024|11293141,492,12|4,3|4,6,1|10550005|5,4|336|

Divide each word into $m$ consecutive packet groups
of equal packet count, the slots. Let $p$ be prime and
$\gamma$ its least primitive root (trial division).
Use the first $\lfloor r/D\rfloor$ cosets of the order-$D$
scalar subgroup, then zero if $r\equiv1\pmod D$.
Coset $a$ lists $\gamma^{a+j(p-1)/D}$ for $0\le j<D$.
Use degree at most $h-1$. Start with $h$ uniform
coefficients in $\mathbb F_p$. Each slot transition adds
$\operatorname{Tr}(b(1,s,\ldots,s^{h-1}))$ with $b$ uniform
in $\mathbb F_{p^e}$. For $e=1$ trace is identity. For $e=2$
use $Y^2-\eta$, least nonsquare $\eta$, and twice the constant
digit for trace. Choose $s$ uniformly among zero and the
first $(V_s-1)/D$ nonzero orbits of the scalar subgroup in the extension,
independently per step. List orbits by line $1$, then
$a+Y$ in increasing $a$ if $e=2$, then by scalar coset.
List members by the same exponents as for domain points.

For a nonzero Fourier frequency the polynomial in $s$
is nonzero. The trace pairing is nondegenerate since
a nonzero input times its inverse has trace $e$.
Averaging over $b$ leaves the root fraction. Thus the
step $J+R$ has uniform projection $J$ and
$0\le R\le\lambda I$, $\lambda=(h-1)/V_s$, by the root bound.
At $j\le h$ distinct points Vandermonde rank gives each
slot indicator mean $\alpha=(a/p)^j$. Let $u=1-\alpha$.
The centered indicators $f,g$ have norms $\sqrt{\alpha u}$
and $\langle f,g\rangle\ge-\alpha^2$. Their $R$ term is at
most $\lambda\alpha u$ and at least $-\lambda\alpha/2$,
using $\|R-\lambda I/2\|\le\lambda/2$ for the lower bound.
Set $v_j=1/2$ when $c_j>0$ below, and $v_j=u$ otherwise.
The signed moment correction per subset is bounded by
$\delta_j=\lambda\alpha v_j$ for two slots.
For four slots expand each transition. Each $J$-separated
singleton gives $\alpha$ and a connected block with $k$
occurrences of $R$ has absolute bound $\lambda^k\alpha u$
by centering both ends. The $k=1$ term can use the
one-sided bound above. This gives
$\delta_j=3\lambda\alpha^3v_j+\lambda^2\alpha^2(2u+u^2)+\lambda^3\alpha u$.

For $m$ slots let $X$ count joint hits and
$F(X)=1-\prod_{b\in U}\frac{(X-b)(X-b-1)}{b(b+1)}$.
It minorizes the hit indicator on nonnegative integers.
With $c_j=\Delta^jF(0)$ mean hit fraction is at least
$L=\sum_j\binom rj(c_j\alpha_j^m-|c_j|\delta_j)$.
Use $(a,U)$ in table order
$(400,\{4,8\}),(5390,\{1,4,7\}),(296989,\{4,8\})$,
$(3588,\{4,8,12\}),(2179672,\{4,9\})$,
$(16250,\{3,6,10,15\}),(4206125,\{6,11,17\})$.
Floor $N(1-L)$ to get $s$. Some seed hits at least $N-s$ words.

Precompose by a domain subgroup multiplier $v$, scaling
each initial coefficient of index $j$ by $v^j$ and each
direction by $v$, preserving all hits as sets of words.
Thus keep the all-zero direction tuple and otherwise
normalize the first nonzero direction to its orbit representative.
These tuples number $E_0=1+(V_s^{m-1}-1)/D$.
Order zero first, then first nonzero index, its orbit,
then later direction digits in low-first radix $V_s$
(zero, then orbit and member order). Pack initial
coefficients, multipliers (constant digit first), tuple ordinal,
low first. The seed radix is $G=p^{h+e(m-1)}E_0$.
Visit $(uj+17)\bmod G$, $0\le j<G$, with $u$ least
coprime to $G$ above $G/17$. Charge trials; take first
seed meeting the bound and first hit per covered word.

For escape radix $E$, bucket its labels consecutively
in groups of $b$. Keep the bucket of each missed word's
first valid label, then pad to $s$ with first unused buckets.
Rank the subset by $\sum_i\binom{x_i}{i}$ for increasing
bucket ordinals $x_i$, one-based $i$. Invert greedily from
the end. Pack the rank above seed radix $G$. Escape code
$r+bj+k$ uses sorted bucket index $j$ and label offset $k$.
Direct codes are $0,\ldots,r-1$. The width $w$ is 5 for
narrow pairs, 6 for other pairs, 9 for quads, and $r+bs\le2^w$.
Header width is $\operatorname{bitlen}[G\binom{\lceil E/b\rceil}{s}-1]$.
Pad to $J$ with unread zeros.

Send header and occupied words in word order, $B_j=A_j$.
For ordered deletion starts $a_i$ and lengths $\ell_i$, add
each $\ell_i$ when the rank is at least $a_i-\sum_{j<i}\ell_j$.

Try symmetric $(H,w,J)$ caps $(106,6,901),(179,5,901)$
and $(154,9,821)$. Use $Z=\{0,38,284,710,948\}+\{0,58\}$,
and also $Z+160$ for quads. Try all reserves plus 8.
At width 14 also either pair on zero, quad on one.
Use $J_0\in\{874,891,894\}$ for regular or $\{819,891,894\}$
for narrow, $J_1\in\{730,735,742,781,784,790,797,801,802\}$.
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
 T=R+\sum_j A_j+T_s,\quad C=R+\sum_j A_j+2d+D_s .
\]
Minimize $W$ at widths 14 and 16, ties by format
(pair, narrow pair, quad, mixed regular, mixed narrow), reserve, $u$,
decreasing $(J_0,J_1)$, then suffix trial order.

## Nine-factor lane option

For $4999840\le n\le6364328$, use the same lane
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
Caps $(H,w,J)$ are $(223,6,12684),(336,9,10111)$.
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

For eight factors $(L,P_{\rm pair},P_{\rm quad})$ are
$(2923,256,147)$ and $(2437,199,117)$ by role.
For seven and nine factors these triples per role
are $(895,69,44)$ and $(7642,782,470)$.

### Banked omission labels

For ordinary code $(p,b,d,A)$ with raw bound $A$, try $1\le h\le\min(p,b-1)$ and
$0\le a\le p-h$. Use banks of $G=2^a$ consecutive
blocks of $D=2^h$ frequencies, alphabet $[0,Q)$,
$Q=2^b+1$. Let $L_0=G$ and $L_{i+1}=\lfloor L_i(D-i)/(Q-i)\rfloor$
until $L_r=0$. Greedily choose the least unused label absent
from the most uncovered blocks. Each uncovered block
contains all $i$ previous labels and at most $D-i$ other
ones, giving the bound by averaging. Pad to $r$ with least
unused labels after coverage.

Try $1\le k\le r$. The first $k$ labels are primary.
Put $m=r-k$, $s=L_k$, $B=\operatorname{bitlen}(s)$,
$w=\operatorname{bitlen}(k-1)$, and $\operatorname{bitlen}(0)=0$.
A block containing all primary labels is exceptional.
For $i\le s$ exceptions store $i$ in $B$ bits and an ordinal
of width $H_i=\operatorname{bitlen}[\binom Qr\binom rk P\binom Gi A_i-1]$.
Rank the union, primary subset therein, secondary
permutation, exception set, and secondary code in that
order, low first. For sorted secondary labels use $P=1$,
$A_i=m^i$ ($m^0=1$), selecting first absent labels.

Also try greedy secondary order if $s\le1024$. Use $P=m!$,
$A_i=F_k(i)$, $F_r(e)=\mathbf1_{e=0}$ and
\[
 F_j(e)=\sum_{u=0}^{\lfloor e(D-j)/(Q-j)\rfloor}\binom eu F_{j+1}(u).
\]
After $j$ choices, the same averaging bound applies
to the actual $e$ survivors. Rank their next surviving
subset by size $u$, subset ordinal in the live order,
then suffix rank within $F_{j+1}(u)$. Repeat until empty.
This ranks all allowed traces; each removed block
uses that step's label. Rank permutations lexicographically.
Store $w$-bit sorted primary indices only for nonexceptions,
in order; each uses its first absent primary label.
Apply single-label deletion. Pad each bank to
$K=B+\max_{0\le i\le s}(H_i+w(G-i))$ bits. On each
occupied bank read and send its count and ordinal.
For selected nonexceptional blocks read and send their
indices, skipping exceptions in the array. Use array order
then selected ranks. Decode the header before parsing
indices. With $H=B+\max_{i\le s}H_i$ and prefix ranks $r_j$,
\[
 J=K2^{p-h-a},\quad V=b(A+2^{p-d})
 +H2^{p-d-h-a+r_{h+a}}+w2^{p-d-h+r_h}.
\]
Use ordinary occupancy and rank-drop rules. Charge
selection, addresses and decoding.
Try $(h,a,k)$ in order, sorted tier first.

## Fund ordinary components and code the remaining bits

For $n\le2^{25}$ try one or two rows in nonincreasing
width order, $13\le p_i\le21$, $6\le b_i\le20$. Use
extended component trials of finite-layout.md and their
eligible repaired, grouped and banked variants. Use the
component guards at $\ell=\lceil\log_2(n+1)\rceil$ without
a partition. Each row gives $(J_i,V_i)$ before uploads
and literal charges; canonical rows have $J_i=2^{p_i}$.

For $n\le2^{30}$ retain every eligible recorded extended
layout and companion. In order try zero, one or two row
positions for independent banked replacements. Within
each position use its own generator and trial order.
Require largest width at least 13 and $t\le2^{20}$.

Set $p=\max_i p_i$, $J=\sum_i J_i$, $V=\sum_i V_i$.
Assign a $J$-bit raw prefix to zero, then $b_i2^{p_i}$
input bits per component in order. With remaining length
$t\ge0$, try the width-sixteen ordinary child menu at zero
reserve and the existing seven-, eight- and nine-factor trials of width at
most $p$, with their old child menus and zero embedded
allowance. Raw and spectral parent states both have length
$n-t$. Appending child states gives $n$ and at most $n$.

Use uniform $p$-bit masks $x,x+a$ with $a$ the record
ordinal or child shift, zero for prefix targets. All
components answer using low original bits before relabeling.
Send ordinary replies in order, then prefix, then child.
The target's decoder uses the same projected masks.
Uniform marginals and fixed states give complete-view privacy.

With child bills $T',C'$ and width $d'$, use
$T=J+V+T'$, $C=J+V+C'-2d'+2p$; for the ordinary menu
use its non-upload reply bill in place of $C'-2d'$.
Compare $\max(T,C)$ after earlier tensors, breaking ties
by one row, two rows, recorded layout, then lexicographic
width and digit order and component trial order, or
recorded layout and replacement order, then child order.
Charge the polynomial product over
two menus. The guards preserve eventual bounds.
