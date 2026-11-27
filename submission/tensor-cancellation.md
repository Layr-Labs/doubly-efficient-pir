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

Use the same two mask words as the four-record protocol
in each factor, with the target's two bits as shift.
Normalize local contributions $A_j,B_j$ by the target
functional in the respective local coordinate system.
Ratios are two on the selected singleton and zero
elsewhere, since all target coefficients are units. The singleton is $x_j$ on role zero and 3 XOR
swapped $y_j$ on role one by the four-record signs.

Let the selected-factor set be indexed by its eight-bit
ordinal. Concatenate these rows for the first role's normalized
coefficients $u$ in that order.
```text
0000000100000000000000000001000000000000010000000000100000000012
0000000000000010000001001000000200100000000001020001000200020221
0000000000001000001000000000010200000001001000020100000200020221
0100000000010002000000120002022100001002000202210002022112212112
```

Interpolate the unique multiaffine polynomial $P$ on
the grid $\{0,2\}^8$ taking these values. Its evaluation
on $1-z$ for $z\in\{0,2\}^8$ is $K^{\otimes8}u$,
with $K=(({-1},{-1}),(0,1))$ over $\mathbb F_3$.
Indeed interpolation at 1 averages the two values,
and evaluation at $-1$ is evaluation at 2.
Take $v=1-K^{\otimes8}u$ for the second role.
Lift these scalar polynomials to tensors, replacing
each variable by its local contribution and each
constant factor by $E_j$. The lifts sum to the target
tensor by multiaffinity and $A_j+B_j=E_j$. After expansion
in the corresponding transforms the sum therefore
recovers each target lane. Each role reads exactly
the positions whose ratio-pattern scalar is nonzero.
The two supports are XOR translates of the zero-singleton
reference with sizes 2923 and 2437.

### Lane packing and charged bills

Gather bits $(12,8,6,4,2,0)$ on role zero and
$(10,8,6,4,2,0)$ on role one as the low six bits,
in the indicated least-to-most order. Gather remaining
bits above in increasing order. For each set bit of
the high seven-bit group index, XOR its corresponding
mask into the low nine bits, least significant first:
```text
337 419 131 38 195 60 401
413 344 135 63 271 89 140
```
This is an invertible binary linear relabeling. In each
512-key group start with eight 64-key blocks. Move one
key from every other block to receiver 0 on role zero
and 2 on role one. Their within-block ordinals in block
order, skipping the receiver, are
$(19,13,1,19,19,1,1)$ and $(49,17,17,49,17,51,17)$.
The receiver has length 71 and the others length 63.
Store by block then increasing relabeled key. The fixed
512-entry permutation gives rank addresses. Follow ranks
by labels, then literals.

With $s=Q-2^{19}=7153$, use the disjoint candidates
$[js,(j+1)s)$, with $j$ through 73 on short packets
and through 71 on individual long packets. Choose all labels
as below, using the first vacant individual long label. Store
each resulting rank in 19 bits. Set $t=n-19M-2J$
and require $t\ge0$ for the row's metadata width $J$.
Store the first $J$ input bits
literally on role zero, the next $J$ on role one,
and encode the next $19M$ bits as ordinary digits.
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

Use zero shift for literal targets. Send all ranks in
packet then key order. For each occupied packet with
$g$ selected ranks count those at or above $js$. Pack those
counts in packet order with radices $g+1$, the first
least significant. The field width is the bit length
of the product of radices minus one. Append that
field, local literals and suffix replies. The client
knows the mask, enumerates the same occupancies, and
decodes the packed counts by division with remainder.
Add $s$ to the largest indicated ranks in each packet;
ties cannot cross the threshold. Read the common tables
and each occupied label word as priced below.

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

In each of four rounds choose the equation covering the
most uncovered pairs, ties by ordinal. At each round
the uncovered count is at most the floor of the previous
count times $2830/9243$. Starting at 448 the limits
are 137, 41, 12 and 3. For a pair first covered by
equation $i<3$, its eight-bit word is $74i+v$ for the
first feasible pair $(v,w)$ in that equation. Its
other label is $c-av$. Words $222+j$ refer to the
$j$th escape entry. Escapes correspond in packet-pair
order to the at most twelve pairs left after three
rounds. For a pair covered in round four the escape
entry is the first feasible $v$ for that equation.
Use entries $74+k$ for the at most three otherwise
uncovered pairs, indexing a second table in the same
order. The latter table stores explicit pairs of
vacant labels, encoded as $74v+w$. Take the first
vacancies when writing explicit pairs.

With zero padding, pack the four equation ordinals in
radix 6162 in 51 bits, the twelve escape entries in
radix 77 in 76 bits, and the three explicit pairs in
radix 5476 in 38 bits. A role reads all 165 common
bits and eight bits per occupied short pair. The scans
for equations and vacant tuples are charged to setup.
In the individual-long row read seven bits per occupied
long packet, giving $J=4645$.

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

Short codes use the previous direct and escape ordinals.
The short escape table now uses radix 91, with a value
$74+j$ indexing a shared explicit-pair table. Each mixed
pair uses $74i+v$ for its first covering map $i<6$, taking
$v$ from the short packet and deriving the long label.
Use $444+j$ to index an explicit pair if all six miss.
Choose tuples and table order lexically. Mixed words fit
nine bits, short words eight. Read the common area once.
It stores six maps in 76 bits, $A$ in six bits, then the
short escape table and explicit-pair table in a padded
220-bit field, with the former's width determined by $A$.
Indeed the maximum over $0\le a\le32$ of the bit lengths
of $91^a-1$ and $5476^{\lfloor(161-5a)/9\rfloor}-1$
summed for each $a$ is 220. In total $J=4526$ and read
302 common bits, eight per occupied short pair and nine
per occupied mixed pair.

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

def charges(u, role):
    if role:
        for j in range(8):
            for k in range(256):
                if not k >> j & 1:
                    u[k] = (-u[k]-u[k | (1 << j)]) % 3
        u = [(1-z) % 3 for z in u]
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
At length 1254236 both states are $n$ and
$T=115468$, $C\le113123$. At length 1257728 the
individual row uses $t=3254$ with $(T_s,D_s)=(852,846)$
for $T=116367$, $C\le114207$.

At $n=1287514$ the individual row uses $t=33040$.
The reindexed tensor has $b=8$ and $t'=0$, so
$(T_s,D_s)=(4990,4866)$ and $(T,C)=(120505,118227)$
as upper bounds, with $n$ bits per role. At $n=1300000$
the mixed row gives $(122284,119809)$ and states $n,n$.

Recover from the chosen component. Charge label
arithmetic, transforms, full addresses and scans.
Each local trace remains deterministic in its uniform
mask and state. Only these finite lengths use the option.
