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
Try the two label formats below for $n\le1350000$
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

Use intervals $[js,(j+1)s)$ of width $s=7153$.
Take $0\le j<74$ for short or mixed packets and
$0\le j<72$ for individual long packets. Use the first
vacant individual long label or pair labels below.
Store ranks in 19 bits. Require $t=n-19M-2J\ge0$.
Allocate $J$ literal input bits to each role, then the
ordinary digits and the tail.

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
Minimize $T_s$, old choices first, then $p$ increasing.
Exclude all suffix uploads from these two bills since
the original 16-bit masks already cover them.

Append the suffix states, giving $n$ and $n-t+S_{s,1}$
bits, totalling $2n-t+S_{s,1}$. For a suffix target
embed the chosen shift in the low $p$ bits of the mask
difference, or in the low six bits for the base menu
and for the inner tail of either tensor option. Each
component takes the low bits of its original local
mask before any other relabeling. Both roles always
answer each component. Discard unused replies.

Send ranks by packet then key. Count those at or above
each compressed cut $js$. Pack counts in packet order
with radices $g+1$ for public occupancies $g$, least
significant first, in the bit length of their product
minus one. Append literals and suffix replies. Decode
the counts and add $s$ to the indicated largest ranks.
Ties cannot cross the cut. Use zero shift for literals.

### Encode pairs of short packets

Pair high indices differing in bit 3 within each short slot.
The individual-long row has 448 pairs. Take the first
eleven vacant labels among 74 in each short packet
with at most 63 keys. For uniform $av+w=c$ in
$\mathbb F_{79}$ with $a\ne0$, the number $X$ of
solutions in an $11$ by $11$ box has mean $121/79$. In the second
moment the identical tuples contribute $E X$. The
$12100$ ordered pairs with both coordinates different
each satisfy one permitted equation; all other distinct
tuples cannot agree. Thus $E X^2=121/79+12100/(78\cdot79)$.
For integer $X\ge0$, $1_{X>0}\ge(5X-X^2)/6$, giving
coverage at least $6413/9243$ for each box.

For individual long labels, greedily maximize coverage
for four rounds, ties by ordinal. Residual short-pair
counts are at most 137,41,12,3. Store $74i+v$ for first
cover $i<3$, or $222+j$ for escape entry $j$. An escape
holds first label $v$ for equation four, or $74+k$
indexing an explicit pair $74v+w$. Choose first
feasible labels, recovering the second by $c-av$. Use
pair-order tables. Pad four
equation ordinals, twelve radix-77 escapes and three
radix-5476 explicit pairs to widths 51,76,38. Read
165 common bits and eight per occupied pair. Individual
long labels cost seven bits, giving $J=4645$.

### Pair long packets with a short slot

A mixed long packet has at least three vacancies
among 74 candidates.
Pair long group $a$ with short slot 2 in group $a$ XOR 12
on role zero, and slot 6 in group $a$ XOR 16 on role one.
Pair the other six short slots as above. This gives 384
short pairs and 128 mixed pairs.

For a mixed pair use eleven short and three long vacancies.
A uniform permitted equation has $E X=33/79$ and
$E[X(X-1)]=660/6162$, by counting distinct tuples with
both coordinates different. Since $1_{X>0}\ge X-\binom X2$,
at least $374/1027$ of equations cover each mixed pair.
Choose six equations shared by both types. Let $A$ count
short pairs missed by the first three, and $B$ sum short
pairs missed by four and mixed pairs missed by six.
For independent uniform equations, $5A+9B$ has expectation
at most $5\cdot384r^3+9(384r^4+128u^6)<162$ for
$r=2830/9243,u=653/1027$. Fix each equation to the
first minimizer of the conditional bound among 6162. Use the bound
by multiplying each remaining count by its miss fraction
to the power of the remaining rounds for that term.
Averaging over the next equation never increases this
potential. Thus $5A+9B\le161$, $A\le32,B\le17$.

Short words use the same ordinals with radix-91 escapes.
All explicit pairs share one radix-5476 table. Mixed
words use $74i+v$ for first cover $i<6$, or $444+j$
for explicit entry $j$. Derive covered $w=c-av$ as before.
Choose labels and entries in
fixed order. Store six maps in 76 bits and $A$ in six.
Then pack escapes and explicit pairs in 220 bits, using
$A$ to parse the escape width. The maximum sum of the
bit lengths of $91^a-1$ and $5476^{\lfloor(161-5a)/9\rfloor}-1$
over $0\le a\le32$ is 220. Read 302 common bits,
eight per occupied short pair and nine per mixed pair.

| Layout | $J$ | Max label probes 0,1 |
|---|---:|---:|
| Mixed pairs | 4526 | 2533,2043 |
| Individual long labels | 4645 | 2445,1940 |

The selector computes its constants by this exhaustive
integer algorithm. Each array entry counts selected keys
in one packet after low XOR. High XOR permutes groups
and both pair types. The final three columns
charge the mixed labels, individual labels and reply
counts separately.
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

def charges(u, role):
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
    maxima = [0,0,0]
    for x in range(512):
        g = [0]*1024
        for k in keys:
            g[8*(k>>9)+slot[(k^x)&511]] += 1
        short = sum(bool(g[8*a+j] or g[8*(a^8)+j])
                    for a in range(128) if not a&8
                    for j in range(8) if j != r)
        long = sum(bool(g[8*a+r]) for a in range(128))
        alone = sum(bool(g[8*a+j0] or g[8*(a^8)+j0])
                    for a in range(128) if not a&8)
        mixed = sum(bool(g[8*a+r] or g[8*(a^d)+j0])
                    for a in range(128))
        costs = (302+8*(short-alone)+9*mixed,165+8*short+7*long,
                 (prod(t+1 for t in g)-1).bit_length())
        maxima = [max(v,w) for v,w in zip(maxima,costs)]
    return (len(keys),*maxima)
```
Pass a fresh list of the 256 displayed scalar digits.
The returns for roles 0 and 1 are
`(2923,2533,2445,1229)` and `(2437,2043,1940,970)`.
Fixed public enumeration costs a constant number of
operations in this bounded window and is charged.

With sum of label maxima $L$,
use $T=101840+2J+L+T_s$ and
$C\le101840+2J+2231+D_s$. Use $W=T$ and choose its
minimum among eligible rows, mixed on ties.
The first mixed length is 1254236, with states $n,n$
and $(T,C)$ bounded by $(115468,113123)$.

Recover from the chosen component. Charge label
arithmetic, transforms, full addresses and scans.
Each local trace remains deterministic in its uniform
mask and state. Only these finite lengths use the option.

## Seven-factor lane option

For $313448\le n\le335000$ try the same lane identity
on seven factors. Its $2^{14}$ ordinary digits have
19 bits. Use this $u$ and $v=1-K^{\otimes7}u$.
```text
0000000100000000000000000001012000000000010000120002100100100200
0000000000100201010000120002100000010120000210000010020021000022
```
Gather original bits $(3,5,7,9,11,13,1,0,2,4,6,8,10,12)$
in low-to-high order. Make consecutive 64-key packets
and pair consecutive packets. XOR permutes packets and
pairs. The public certificate below uses the scalar
allocation transformation defined above.
```python
def counts14(u, role):
    u = allocate(u, role)
    g = [0]*256
    for x in range(16384):
        k = sum((not (x >> (2*j) & 3)) << j for j in range(7))
        a = sum((x >> (2*j) & 1) << (j+1) for j in range(7))
        g[a+(x>>1&1)] += bool(u[k])
    return (sum(g),sum(bool(g[i]+g[i+1]) for i in range(0,256,2)),
            (prod((a+1)*(a+2)//2 for a in g)-1).bit_length())
```
Both roles return $(895,69,597)$.

Omit length 7153 using a pair of intervals of respective
lengths 3577 and 3576. The first 65 candidates are
consecutive gaps of length 7153 split into adjacent
intervals. Append six groups of length 10730 each. In
one group place consecutive pieces $A,B,C,D$ of lengths
3577,3576,3576,1. Offer $A\cup B$, $A\cup C$ and
$B\cup C\cup D$, splitting any contiguous gap as above.
All fit since $65\cdot7153+6\cdot10730=529325<3^{12}$.
A packet entry hits at most one candidate outside the
six groups. In each group, $m$ entries hit at most $m+1$
candidates because none belongs to all three. Thus 64
keys hit at most 70 of the 83 labels.

Take thirteen vacancies per packet and use the affine
equation method over $\mathbb F_{83}$. The first and
second factorial moments are $169/83$ and
$(13\cdot12)^2/(82\cdot83)$. The bound $(5X-X^2)/6$
gives coverage at least $7774/10209$. Choose the best
equation each of three rounds, with remaining counts
at most 30,7,1. Store the three ordinals in 39 bits and
one explicit residual pair in radix $83^2$ in 13 bits,
zero-padded. Each pair uses $83i+v$ for its first
equation $i$, or 249 for the explicit pair, in eight bits.
Choose first feasible labels. Thus $J=1076$ and each role
reads 52 common bits and eight per occupied pair.

Delete both intervals before ranking. Their starts $a,b$
become cuts $a,b-3577$. For each packet send counts
$c_1,c_2$ at or above the cuts, with $0\le c_2\le c_1\le g$ for
$g$ selected ranks. Encode $c_1(c_1+1)/2+c_2$ in
radix $(g+1)(g+2)/2$, packing in packet order as before.
Add 3577 to the largest $c_1$ ranks and 3576 to the
largest $c_2$. This also handles adjacent intervals.

Use the same two literal segments of size $J$ and the
suffix menu, with $t=n-19\cdot16384-2J$. Use 14-bit
shares with the same component shift embeddings and
charge their 28 bits. The bounds are $T=37398+T_s$,
$C\le37384+D_s$, with $W=T$, and states $n$ and
$n-t+S_{s,1}$. Charge searches, packaging, scans and full
addresses. Correctness and complete-view privacy use
the same rank inversion, uniform masks and tensor lift.
At 313448 the suffix is empty and both states are $n$.
At 313572 the 124-bit suffix costs $(68,66)$, so
$(T,C)$ is bounded by $(37466,37450)$.
