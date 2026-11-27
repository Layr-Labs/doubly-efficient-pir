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
Try the label format below for $n\le1350000$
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

Use the two-interval omissions below, storing each rank
in 19 bits. Require $t=n-19M-2J\ge0$. Allocate $J$
literal bits to each role, then digits and suffix.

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
Also try reserving $46,354,1462,1500,1926,2164$ literal bits,
split evenly, and apply the same suffix menu to the
nonnegative remainder. Charge those bits once in $T_s,D_s$.
Pad the first suffix state to $t$; the second is at most $t$.
For each reservation including zero take the first
minimum $T_s$ in the stated menu. Exclude suffix uploads,
covered by the main masks.

Append the suffix states, giving $n$ and $n-t+S_{s,1}$
bits, totalling $2n-t+S_{s,1}$. For a suffix target
embed the chosen shift in the low $p$ bits of the mask
difference, or in the low six bits for the base menu
and for the inner tail of either tensor option. Each
component takes the low bits of its original local
mask before any other relabeling. Both roles always
answer each component. Discard unused replies.

Send ranks by packet then key and triangular counts as
below. Append literals and suffix replies. Use zero
shift for literal targets.

### Mixed pair labels

Pair long group $a$ with short slot 2 in group $a$ XOR 12
on role zero, and slot 6 in group $a$ XOR 16 on role one.
Within each remaining short slot pair high indices
differing in bit 3. This gives 384 short and 128 mixed pairs.
Put the short coordinate first in a mixed pair. Order by
group $a$, then slot, using the long group for a mixed
pair. Use one bank per pair type. The table gives
$J=491+6\cdot512=3563$.

Count each low XOR as below. High XOR permutes both pair types.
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
    maxima = [0,0]
    for x in range(512):
        g = [0]*1024
        for k in keys:
            g[8*(k>>9)+slot[(k^x)&511]] += 1
        short = sum(bool(g[8*a+j] or g[8*(a^8)+j])
                    for a in range(128) if not a&8
                    for j in range(8) if j not in (r,j0))
        mixed = sum(bool(g[8*a+r] or g[8*(a^d)+j0])
                    for a in range(128))
        costs = (491+6*(short+mixed),
                 (prod((t+1)*(t+2)//2 for t in g)-1).bit_length())
        maxima = [max(v,w) for v,w in zip(maxima,costs)]
    return (len(keys),*maxima)
```
Pass a fresh list of the 256 displayed scalar digits.
Use the computed return $(L_j,A_j,B_j)$ for role $j$.
With $R=19(L_0+L_1)+2J$, choose the branch using
\[
T=R+A_0+A_1+T_s,\qquad C=R+B_0+B_1+32+D_s,\qquad
W=\max(T,C).
\]
Use the computed maxima and charge public enumeration.
At 1252310 both states are $n$. Each trace is deterministic
in its uniform mask and fixed state.

## Seven-factor lane option

For $313164\le n\le335000$ try the same lane identity
on seven factors. Its $2^{14}$ ordinary digits have
19 bits. Use this $u$ and $v=1-K^{\otimes7}u$.
```text
0000000100000000000000000001012000000000010000120002100100100200
0000000000100201010000120002100000010120000210000010020021000022
```
Gather $(3,5,7,9,11,13,1,0,2,4,6,8,10,12)$.
Pair consecutive 64-key packets. XOR permutes them.
```python
def lane_counts(u, role, order):
    u = allocate(u, role)
    h = len(order)//2
    g = [0]*(1 << (2*h-6))
    for x in range(1 << (2*h)):
        k = sum((not (x >> (2*j) & 3)) << j for j in range(h))
        a = sum((x >> j & 1) << i for i,j in enumerate(order))
        g[a>>6] += bool(u[k])
    return (sum(g),sum(bool(g[i]+g[i+1]) for i in range(0,len(g),2)),
            (prod((a+1)*(a+2)//2 for a in g)-1).bit_length())
```
For a packet factor with $f_j$ free bits let $b_j$ indicate
zero fixed bits, and $a_j=2^{f_j}-b_j$. Count $\sum_{k:u_k\ne0}\prod_{j:k_j=0}a_j\prod_{j:k_j=1}b_j$
by independent leaf completions and counts pairs with
positive combined occupancy.

### Omission labels for all three widths

Use $p=137$ candidates, each deleting 7153 in intervals
of lengths 3577,3576. Use 11 contiguous gaps split in
two, then 42 disjoint groups of length 10730. In each
place successive pieces $A,B,C,D$ of lengths 3577,3576,
3576,1. Allow $A\cup B,A\cup C,B\cup C\cup D$, splitting
contiguous gaps as above. Total length is $529343<3^{12}$.
In a group, $m>0$ entries forbid at most $m+1$ candidates
since no value belongs to all three; outside it each
forbids at most one. Thus for length $l$ take the first
$137-l-42$ vacant labels.

Let $A_0=p(p-1)$. For radius $r$ set
$d_r=\max(\gcd(r,p-1),\gcd(r-1,p-1))$, $q_r=(p-1)/d_r$.
Take the first $r/d_r$ cosets of the multiplicative
subgroup generated by $3^{q_r}$ if $d_r\mid r$.
Otherwise take zero and the first $(r-1)/d_r$ cosets.
List cosets by least generator exponent, then increasing
exponent within each; append zero last. The number 3
generates $\mathbb F_{137}^*$ since its powers 68 and 8
are 136 and 122. The $r$-point domain is invariant under
this subgroup. Offer $(f(i),g(i))$ there.
For independent uniform nonconstant affine maps and an
$a$ by $b$ vacancy box, the valid-offer count $X$ has
\[
 E X=rab/p^2,\qquad
 E X(X-1)=r(r-1)a(a-1)b(b-1)/A_0^2 .
\]
Distinct input indices have distinct uniform images
on each side. For positive integer $k$ the hit indicator
dominates $((2k+1)X-X^2)/(k(k+1))$. Precompose both maps by a subgroup multiplier to preserve
all offers. Restrict the first slope to $3^j$ for $j<q_r$:
its domain image is unchanged and each representative
has $d_r$ preimages. Choose the first $f$ maximizing the
summed conditional bound, using $rb/p,r(r-1)b(b-1)/A_0$
with $r$ replaced by the number of vacant first images.
Choose the first $g$ attaining maximum actual coverage.
Averaging twice gives at least the displayed lower bound
in each round. Choose the first valid $i$.

Use widths $r_i$ in table order and $k=1$ for all
these rounds. Apply $\lfloor N(1-c)\rfloor$ to each
remainder with $c=(2k E X-E X(X-1))/(k(k+1))$.
After $m$ rounds at most $s$ pairs remain. A last round
uses identity $f$ and the best $g$ on all $p$ labels.
Its bound uses $r=p,k'$ and leaves at most $e$ misses.

| Bank | $a,b$ | $N$ | $r_i$ | $k'$ | $s,e$ | Header |
|---|---|---:|---|---:|---|---:|
| Seven |31,31|128|17,17,16,11|7|6,0|166|
| Eight short |32,32|384|9,13,13,12,13|8|15,1|286|
| Eight mixed |32,24|128|13,18,13,17|6|10,0|205|
| Nine |31,31|2048|8,9,9,8,8,9,9|7|91,6|1082|

Put $Q=\sum_i r_i$, $c_0=64-Q$, $B=\lceil s/c_0\rceil$.
A six-bit direct word for domain position $i$ in round
$j$ is $\sum_{k<j}r_k+i$. List the remaining pairs in pair order,
in groups of $c_0$ except possibly the last. An escape
word is $Q+i$ for the index within its group. Record
$B-1$ cuts, each the first pair ordinal of the next
group, or $N$ if absent. These are weakly increasing;
adding the zero-based cut index gives a subset of size
$B-1$ in $[0,N+B-1)$. Use its combinatorial rank. The
decoder counts cuts at or below its pair ordinal to
get the group, and hence its global escape ordinal $j$.

Mark the final-round misses in the padded $s$ escapes.
Rank the marked subset first by cardinality and then by
combinatorial rank. In escape order store one first
label for a hit or both labels for a miss, reaching
at most $s+e$ radix-$p$ digits with zero padding. At
ordinal $j$ skip $j$ digits and one extra per earlier
mark. Read the first label, then use the last $g$ if
unmarked or the next digit otherwise. Rank subsets
$\{x_1<\cdots<x_l\}$ by $\sum_i\binom{x_i}{i}$, and
invert by taking largest indices greedily from the end.

Map slope $3^j$ and intercept $b$ have ordinal $jp+b$.
Use radix $A_0/d_r$ for first maps and $A_0$ otherwise.
Pack maps then cuts, marks and digits, low first. The
header width is the bit length of
\[
 (A_0^{2m+1}/\prod_i d_{r_i})\binom{N+B-1}{B-1}
 \left(\sum_{j=0}^e\binom{s}{j}\right)p^{s+e}-1 .
\]
Read each header and the words of occupied pairs.
All these finite computations and addresses are charged.

Delete both intervals before ranking. Their starts $a,b$
become cuts $a,b-3577$. For each packet send counts
$c_1,c_2$ at or above the cuts, with $0\le c_2\le c_1\le g$ for
$g$ selected ranks. Encode $c_1(c_1+1)/2+c_2$ in
radix $(g+1)(g+2)/2$, packing in packet order as before.
Add 3577 to the largest $c_1$ ranks and 3576 to the
largest $c_2$. Adjacent intervals give equal cuts.

Use $J=166+6\cdot128=934$ and two literal prefixes.
Try suffix reservations $38,284,710,948$ in addition to the
unreserved menu, with $t=n-19\cdot16384-2J$. Use 14-bit shares with the same embeddings and states.
For this and the nine-factor option compute $(L_j,P_j,B_j)$
from lane_counts and $R=19(L_0+L_1)+2J$. For header $H$,
word width $w$ and mask width $d$, use
\[
 T=R+2H+w(P_0+P_1)+T_s,\quad C=R+B_0+B_1+2d+D_s .
\]
In each width minimize $W=\max(T,C)$ across reservations,
ties by reservation size. Use this rule also at width 16.
Here $(H,w,d)=(166,6,14)$.

## Nine-factor lane option

For $5007476\le n\le6364328$, use the same lane
identity on nine factors and $2^{18}$ 19-bit digits.
Take $u_j=\lfloor z/3^j\rfloor\bmod3$ for $0\le j<512$,
with $v=1-K^{\otimes9}u$ and $z$ the concatenated hex below:
~~~text
94556960ac981f1e329fc88a22718356f02427b27f251418db57557328797d0eab
2aafa0f0a510f8b58e5d4e1bd43e4039c6562381e4bbbfb811e8b444afdbdf2ba3
3e637a1384d1f077e342d93a92d2c59a75c0ddede3d9e2b02c27c363534b5661ae
a14c1
~~~
Gather $(0,2,4,6,8,10,12)$ then unused bits in order.
Use the seven-factor packets and pairs in one bank. XOR
permutes pairs. Use $J=1082+6\cdot2048=13370$ and
$(H,w,d)=(1082,6,18)$ in the computed bills.

For $t=n-5007476$ and each feasible reservation
$z\in(0,42,2586,6852)$, try the old suffix and both
shorter lane plans at $t-z$, under their guards.
Use each child's states and bills $(T',C')$ with
$T_s=z+T'$ and $D_s=z+C'-2d'$ for mask width $d'$.
Use the low $d'$ original mask bits and embed the child
shift there. Both roles always answer both components,
deterministically in their uniform masks and fixed states.
Minimize combined $W$, old suffix then widths 14 and 16,
breaking further ties by increasing $z$.

### Exact arithmetic check values

In the eight-factor loop, blocks of 128 successive low
shifts give $(A,B)$ maxima as follows, with $L$ from the
nonzero scalar weights $\sum_{k:u_k\ne0}3^{8-|k|}$.

| Role | $L$ | $0$–$127$ | $128$–$255$ | $256$–$383$ | $384$–$511$ |
|---|---:|---|---|---|---|
| 0 | 2923 | 2099,2111 | 2105,2109 | 2105,2108 | 2111,2110 |
| 1 | 2437 | 1745,1666 | 1751,1668 | 1751,1670 | 1751,1669 |

For either role the packet-size histograms (occupancy :
multiplicity) and occupied-pair counts are

| Factors | Packet histogram | Pairs |
|---|---|---:|
| 7 | 0:141 4:45 8:42 12:18 16:9 19:1 | 69 |
| 9 | 0:2838 2:162 4:432 6:162 8:364 10:54 11:9 12:37 15:1 16:36 32:1 | 782 |

Summing occupancy times multiplicity gives 895 or 7642.
Raising each triangular radix to its multiplicity and
taking the bit length of the product minus one gives
597 or 5786 bits. These tables record exhaustive arithmetic
on the displayed allocations. The proof of $T,C\le W$
uses the computed sizes, so the final minimum does not
assume the tabulated numbers.
