# Exact cancellations in the mixed finite tensors

Use one graph factor and three or four four-input
Walsh chirps with the mixed tensor allocation.

## Local ratios and masked selectors

For a four-input factor use $G=\mathbb F_2\times\mathbb F_2$,
$\phi(x,z)=(-1)^{xz}$, and the bit swap $J$.
Its unnormalized Walsh transform satisfies
$\widehat\phi=2\phi$ by summing over $z$ first.
Let $K$ be Walsh conjugation of multiplication by $\phi$.
Then $K(2\delta_0)=\phi$. Thus
\[
            (1-\phi)+K(2\delta_0)=1
\]
as in asymmetric-sixteen.md. Store $\widehat D$ and
$\widehat{\phi D}$. With queries $r,r+Ji$, select
$r+3,r+Ji$ respectively. In these bases the target
$E_j$ has coefficients $\chi_s(i)/4$ and
$\phi(i)\chi_s(i)/4$. The local contributions $A_j,B_j$
have twice the target coefficient at their selected
frequency, zero elsewhere, from $1-\phi$ and $2\delta_0$.
The sixty-four-record.md graph factor uses its stated
shifts and phase, with ratio four on the graph and zero
elsewhere. All are identities over the odd ring.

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
Expand $E_j=A_j+B_j$. Assign to this role the tensors
having its graph contribution and at least one of its
small contributions, or the opposite graph contribution
and all its small contributions. This partitions the
expansion of $\bigotimes_j E_j$ between the roles.

At a given tensor coordinate the product of the role's
$E_j$ coefficients is a unit. Divide the local polynomial
coefficient by that product. Let $t$ be the number of
selected small factors, and let $u=4$ if the graph
coordinate is selected, $u=0$ otherwise. The normalized
coefficient is then exactly
\[
        (1-(-1)^t)u+2^s\mathbf1_{t=s}(1-u).
\]
Send all-small hits at unselected graph coordinates.
At each selected graph coordinate send odd or full
small hit counts. For $s=3$ this gives
$8(3\cdot3^2+1)+56=280$ positions, and for $s=4$ it
gives $8(4\cdot3^3+4\cdot3+1)+56=1024$. Each support
is the local XOR shift of the reference with singleton
zero and the fixed graph. The excluded coefficients
are zero in every allowed odd ring.

## Stored labels, state, and suffix

Try the orders and formats of multi-factor-tensor.md
with the reduced selectors. Here $p=2s+6,N=2^p$.
At $h=p$ try a shortened label. Phase values one at
zero give spectrum sums $ND_0$. The $N$ candidates
$-1\pm t$, $1\le t\le N/2$, are distinct for $b\ge p$
and sum to $-N$ modulo $Q=2^b+1$. Since $D_0\ne-1$
and $N$ is a unit, some candidate is absent. Use its
first ordinal in $p$ bits and delete its value.

For any ranked trial write $a$ for the label width and
$J=a2^{p-h}$ for the exact overhead per server. Find
positive block occupancies $(g_1,\ldots,g_B)$ from
the reference support. Their multiset is preserved
under bitwise translation. With $\mathcal L$ the
reduced support size, the per-role ordinary charges are
\[
      P=b\mathcal L+aB,\qquad
      R=b\mathcal L+\sum_{j=1}^B\lceil\log_2(g_j+1)\rceil .
\]
Use exactly the same rank sequence and threshold count
as in multi-factor-tensor.md. The canonical choice has
$J=N$ and $P=R=(b+1)\mathcal L$.
Take $b=\lfloor(n-2J)/N\rfloor$ with
$b\ge\max(1,h)$, where $h=0$ signifies canonical.
Allocate a literal prefix of $J$ bits to each role and
use the prescribed tensor state for the $Nb$ ordinary
bits. The suffix $n-2J-Nb$ can use any available
literal, four-record, sixteen-record, sixty-four-record,
original 1024-record, or multi-factor-tensor.md option.
All its uploads fit in the low bits of the new $p$-bit
words. Both total states stay at most $n$ bits, with
role zero exactly $n$.

Use the target component's shift, or zero for a
literal. Local traces depend only on uniform shares
and fixed states. Recover from the requested component.

The common charge for a trial is
\[
 W=\max(2P+2J+T_s,\ 2R+2J+D_s+2p),
\]
where $T_s,D_s$ are suffix probes and suffix replies
with uploads omitted. Ties use increasing $s$,
lexicographic factor orders, increasing $h$ with
shorter label tried first at full width, and the
listed suffix order including its own local ties.
Fixed tensor sizes give addressed work $O(n\ell)$ by
multi-factor-tensor.md. Their linear certificates
eventually lose to the sublinear main plan.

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
count and keeps its old width. Charge full addresses,
group reads, buffers, and arithmetic. State and views
follow the original allocation. Retain earlier trials,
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
$g=8$. The all-zero high tuple has 88 selected positions,
the six other occupied tuples have 32, and the
all-one tuple is empty. The threshold width of
$89\cdot33^6$ is 37. For $s=4,h=9$ put the two first small-factor bits and
graph forms $(9,2,4)$ high, with $g=1,J_g=320$.
The eight graph points have four images, two per
image, and the full graph domain has eight per image.
With first small value zero there are 36 nonzero
choices from the odd one/three small factors. The
zero tuple adds eight entries in each of the eight
graph bins. This gives four 80s and four 8s.
Each other first value contributes four 56s,
from 28 choices of the remaining small tuple.
There are 200 label probes per role and the
threshold product $81^4 9^4 57^{12}$ needs 109 bits.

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
Try the label format below for $n\le1440000$
when their metadata and digits fit.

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
The map is invertible and linear. In every 512-key
group move one key from each 64-key nonreceiver to
receiver 0 or 2 respectively. Donor ordinals in block
order are $(19,13,1,19,19,1,1)$ and
$(49,17,17,49,17,51,17)$. Store blocks (71 or 63 keys)
by increasing key, using this public permutation.
Follow ranks by metadata and literals.

Store each rank below in 19 bits. In all three lane
widths try $u=0$ and $u=\min(J,\lfloor\tau(n)\rfloor)$
at top level; embedded widths use only zero. Allocate
$J-u$ literal bits to role zero and $J$ to role one,
then digits and suffix. Require $t=n-19M-2J+u\ge0$.

For the last $t$ bits try literal, four-record, the
original $h=6$ sixty-four-record trial, its two packed
trials, and the shortened $h=4$ asymmetric-sixteen.md
trial. Use their guards and nested suffix options.
Minimize within this base menu in its listed order.
Each suffix threshold charge fits the label charge.
Also try two tensor tails specified above. Use parameters
$(p,J',b_{\min},L,P,R)=(10,10,10,106,10,7)$ for the
five-factor shortened label, and $(12,136,8,280,119,57)$
for the reindexed three-small-factor and graph trial
with $h=8,g=2$. Here $P,R$ price labels and counts per role. Take
$b=\lfloor(t-2J')/2^p\rfloor$ and require $b\ge b_{\min}$.
Use $J'$ literal bits per role, then $2^p$ digits, then
$t'=t-2J'-2^p b$ bits handled by the first suffix menu.
If its bills and second state are $(T',D',S')$, use
\[
 T_s=2(bL+P+J')+T',\qquad D_s=2(bL+R+J')+D',
 \qquad S_{s,1}=2^p b+2J'+S'.
\]
The first state is $t$ and $S_{s,1}\le t$.
Split reservations evenly and charge each bit once in
$T_s,D_s$. Apply the menu to the nonnegative remainder.
Pad the first suffix state to $t$; the second is at most $t$.
Use $Z=\{0,46,354,1462,1500,1926,2164\}+\{0,278\}$.
For quads add all $Z+944$. At each reservation take
the first minimum $T_s$ in the menu. Exclude suffix uploads,
covered by the main masks.

Append suffix states to give $n$ and $n+u-t+S_{s,1}$
bits; $S_{s,1}\le t$ and $u\le\tau(n)$ give the state cap. For a suffix target
embed the chosen shift in the low $p$ bits of the mask
difference, or in the low six bits for the base menu
and for the inner tail of either tensor option. Each
component takes the low bits of its original local
mask before any other relabeling. Both roles always
answer each component. Discard unused replies.

Send ranks by packet then key and triangular counts as
below. Append literals and suffix replies. Use zero
shift for literal targets.

### Mixed packet labels

Use indices $(a,j)$ for high group and slot. With
receiver $r=2\cdot\mathrm{role}$ and $(j_0,d)$ equal to
$(2,12)$ or $(6,16)$ by role, the mixed pair at $a$ is
$((a\mathbin{\mathrm{xor}}d,j_0),(a,r))$. Each other
slot pairs high indices differing in bit 3, lower first.
For quads join pairs along the high-index XOR $e$,
with $e=32,64$ by role. Order constituent pairs by
their least high group, using the receiver index for
mixed pairs. Order words by kind, then least anchor
group and slot. Use 384 short and 128 mixed pairs in two banks,
or all 256 quads in one bank. $(H,w,J)$ is $(352,6,3424)$ or
$(648,9,2952)$. High XOR permutes the word supports.

```python
from math import prod

def allocate(u, role):
    if role:
        for j in range(len(u).bit_length()-1):
            for k in range(len(u)):
                if not k >> j & 1:
                    u[k] = (-u[k]-u[k | (1 << j)]) % 3
        u = [(1-z) % 3 for z in u]
    return u

def charges(u, role, q):
    u = allocate(u, role)
    low = [10 if role else 12, 8, 6, 4, 2, 0]
    order = low + [j for j in range(16) if j not in low]
    shear = ([337,419,131,38,195,60,401],
             [413,344,135,63,271,89,140])[role]
    keys = []
    for a in range(65536):
        k = sum((not (a >> (2*j) & 3)) << j for j in range(8))
        if u[k]:
            x = sum((a >> j & 1) << i for i,j in enumerate(order))
            for j,z in enumerate(shear):
                if x >> (9+j) & 1:
                    x ^= z
            keys.append(x)
    r = 2*role
    j0,d = ((2,12),(6,16))[role]
    donors = iter(([19,13,1,19,19,1,1],
                   [49,17,17,49,17,51,17])[role])
    slot = [j//64 for j in range(512)]
    for j in range(8):
        if j != r:
            slot[64*j+next(donors)] = r
    e = (32,64)[role] if q == 4 else 0
    offsets = (0,e) if e else (0,)
    words = [
        [8*(a^c^b)+j for c in offsets for b in (0,8)]
        for a in range(128) if not a & (8|e)
        for j in range(8) if j not in (r,j0)
    ] + [
        [v for c in offsets for v in (8*(a^c^d)+j0,8*(a^c)+r)]
        for a in range(128) if not a & e
    ]
    H,w = (648,9) if e else (352,6)
    A = B = 0
    for x in range(512):
        g = [0]*1024
        for k in keys:
            g[8*(k>>9)+slot[(k^x)&511]] += 1
        A = max(A,H+w*sum(any(g[j] for j in word) for word in words))
        B = max(B,(prod((t+1)*(t+2)//2 for t in g)-1).bit_length())
    return len(keys),A,B
```
Pass a fresh list of the 256 displayed scalar digits.
Use each format's computed $(L_j,A_j,B_j)$ for role $j$.
With $R=19(L_0+L_1)+2J-u$, choose the branch using
\[
T=R+A_0+A_1+T_s,\qquad C=R+B_0+B_1+32+D_s,\qquad
W=\max(T,C).
\]
Use the computed maxima and charge public enumeration.
The starts 1252032 and 1251088 have both states $n$.

## Seven-factor lane option

For $312946\le n\le335000$ try the same lane identity
on seven factors. Its $2^{14}$ ordinary digits have
19 bits. Use this $u$ and $v=1-K^{\otimes7}u$.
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
### Omission labels for all three widths

In $[0,3^{12})$ take 148 consecutive blocks of 3577,
starting at zero. Group them in cliques of sizes
$13,15,16,17,17,17,17,18,18$. Each edge deletes the
earlier block and the first 3576 values of the later
one. List the $p=1153$ edges by clique then endpoints.
A packet touching $l$ blocks forbids at most the sum
of the $l$ largest marginals $h-1,\ldots,0$ over clique
sizes $h$. Thus lengths 63,64,71 have at least 360,351,292
vacancies. Use the first that many in direct rounds.
Two packets touch at most 134 blocks, so two untouched
blocks share one of the nine cliques. Their edge is a
common vacancy in the full sets.

For a word use $q=2$ packets or $q=4$ in quad banks.
Let $A_0=p(p-1)$, $d_r=\max(\gcd(r,p-1),\gcd(r-1,p-1))$.
Use the first $\lfloor r/d_r\rfloor$ cosets of the subgroup
generated by $5^{(p-1)/d_r}$, adjoining zero last if
$d_r\nmid r$. List cosets by least exponent and each
coset by increasing exponent. The generator powers
576 and 384 are 1152 and 650. Offer the images of
each position under $q$ nonconstant affine maps.
For independent uniform maps and vacancy counts $a_j$,
the hit count $X$ has
\[
 EX=r\prod_j(a_j/p),\qquad
 EX(X-1)=r(r-1)\prod_j(a_j(a_j-1)/A_0).
\]
Distinct positions have uniform distinct images in
each coordinate. For integer $k>0$ the hit indicator
dominates $(2kX-X(X-1))/(k(k+1))$. Precomposing every
map by a subgroup multiplier preserves the tuples.
Restrict the first slope to $5^j$, $0\le j<(p-1)/d_r$,
with equal multiplicity and unchanged domain images.
Fix maps in packet order by the first meeting the
unconditional total lower bound. Compute conditional
moments using the surviving positions in place of $r$
and products over unfixed maps. At the last map use
actual coverage. Averaging guarantees each choice.
Choose the first valid position.

In table order use $(r,k)$ and replace the current
remainder $N'$ by $\lfloor N'(1-c)\rfloor$, for $c=(2k E X-E X(X-1))/(k(k+1))$.
After $m$ rounds at most $s$ words remain.

| Bank | Vacancy counts | $N$ | $(r,k)$ | $s$ | Header |
|---|---|---:|---|---:|---:|
| Seven pair |351,351|128|(28,3),(30,3)|6|137|
| Seven quad |351 four times|64|(288,3),(192,2)|5|249|
| Eight short |360,360|384|(9,1),(16,2),(16,2),(18,2)|5|199|
| Eight mixed |360,292|128|(19,2),(19,2),(21,2)|4|153|
| Eight quad |360,292,360,292|256|97,97,96,106,103 all $k=1$|13|648|
| Nine pair |351,351|2048|(9,1) four times, (8,1) three times|11|396|
| Nine quad |351 four times|1024|73,72,73,73,73,72,66 all with $k=1$|18|907|

Let $w=6$ for pairs or 9 for quads, $Q=\sum_i r_i$,
$c_0=2^w-Q$, $B=\lceil s/c_0\rceil$. Direct words
use round offsets $\sum_{k<j}r_k$ plus the position.
List escapes in word order in groups of capacity
$c_0$. Encode each by $Q$ plus its local index.
For each of the $B-1$ following groups store the
first word ordinal, or $N$ if absent. Add zero-based
cut indices to get a combination in $[0,N+B-1)$.
The number of cuts at or below the queried word
ordinal gives its group and hence global escape index.
For each escape, store the first common vacant label
per consecutive packet pair, using $qs/2$ padded
radix-$p$ digits. Both packets use their pair's digit.
Rank combinations by $\sum_i\binom{x_i}{i}$ for
$x_1<\cdots<x_l$, inverting greedily from the end.
Slope $5^j$ and intercept $b$ have ordinal $jp+b$.
Pack maps, cuts and digits low first, with map radix
$A_0/d_r$ for each first map, $A_0$ otherwise.
Read the header and occupied words. Its width is
\[
 \operatorname{bitlen}\left[
 (A_0^{qm}/\prod_i d_{r_i})\binom{N+B-1}{B-1}p^{qs/2}-1
 \right].
\]
Charge the finite setup and decoding.

Delete both intervals before ranking. Their starts $a,b$
become cuts $a,b-3577$. For each packet send counts
$c_1,c_2$ at or above the cuts, with $0\le c_2\le c_1\le g$ for
$g$ selected ranks. Encode $c_1(c_1+1)/2+c_2$ in
radix $(g+1)(g+2)/2$, packing in packet order as before.
Add 3577 to the largest $c_1$ ranks and 3576 to the
largest $c_2$. Adjacent intervals give equal cuts.

Use $(H,w,J)$ of $(137,6,905)$ or $(249,9,825)$.
Set $t=n-19\cdot2^{14}-2J+u$ and require $t\ge0$.
Use $Z=\{0,38,284,710,948\}+\{0,58\}$, and also
$Z+160$ for quads. Use 14-bit shares as above.
For this and the nine-factor option compute $(L_j,P_j,B_j)$
from lane_counts and $R=19(L_0+L_1)+2J-u$. For header $H$,
word width $w$ and mask width $d$, use
\[
 T=R+2H+w(P_0+P_1)+T_s,\quad C=R+B_0+B_1+2d+D_s .
\]
In each width minimize $W=\max(T,C)$ across choices,
pairs first then increasing reservation and $u$. Use this rule
also at width 16 with its computed bills.

## Nine-factor lane option

For $5000982\le n\le6364328$, use the same lane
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
Use one bank with $(H,w,J)$ equal to $(396,6,12684)$
or $(907,9,10123)$, where $J=H+wN$. Try each format
when $t=n-19\cdot2^{18}-2J+u\ge0$. Use its group size
in lane_counts.

Let $Z=\{0,42,2586,6852\}+\{0,1372\}$ (set sum).
For quads also add all $Z+5122$. At each feasible
reservation $z$ try the old suffix and both shorter
lane plans at $t-z$ under their guards, with every
feasible child format and reservation. Also try the
eligible extended finite-layout.md plans on $t-z$
and their column-repaired and grouped companions
in column-repair.md, pair-column-repair.md and
grouped-finite-labels.md. For each such plan with $d'\le18$ mask bits
its certificate $W'$ includes $2d'$ upload bits, so use
$T'=W'-2d'$, $C'=W'$, and its original states.
Use each child's states and bills $(T',C')$ with
$T_s=z+T'$ and $D_s=z+C'-2d'$ for mask width $d'$.
Use the low $d'$ original mask bits and embed the child
shift there. Both roles always answer both components,
deterministically in their uniform masks and fixed states.
Minimize $W$, ties by suffix kind (old, 14, 16, extended),
outer format (pair first), $z$, $u$, child trial order.

### Exact arithmetic check values

Eight-factor $(L,A_{\rm pair},A_{\rm quad},B)$ maxima: $(2923,1972,2088,2111)$ and $(2437,1612,1971,1670)$.
In consecutive blocks of 128 low shifts the quad word
maxima are $(157,158,158,160)$ and $(146,147,146,147)$.

For either role the packet-size histograms (occupancy :
multiplicity) and group counts are

| Factors | Packet histogram | Pairs, quads |
|---|---|---:|
| 7 | 0:141 4:45 8:42 12:18 16:9 19:1 | 69,44 |
| 9 | 0:2838 2:162 4:432 6:162 8:364 10:54 11:9 12:37 15:1 16:36 32:1 | 782,470 |

Summing occupancy times multiplicity gives 895 or 7642.
Raising each triangular radix to its multiplicity and
taking the bit length of the product minus one gives
597 or 5786 bits. The selector uses computed sizes.
