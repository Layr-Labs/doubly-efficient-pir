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
$r+3,r+Ji$ respectively. The target $E_j$ has coefficients $\chi_s(i)/4$ and
$\phi(i)\chi_s(i)/4$. Contributions $A_j,B_j$ have twice the target coefficient
at their selected frequency and zero elsewhere.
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
zero and the fixed graph. All excluded coefficients vanish.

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
Its uploads fit the low $p$ bits. The two states have
$n$ and at most $n$ bits.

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
The map is linear and invertible. In every 512-key
group move a key per 64-key nonreceiver to its receiver. Donor ordinals in block
order are $(19,13,1,19,19,1,1)$ and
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

For the last $t$ bits try literal, four-record, original
$h=6$ sixty-four, its two packed trials, and shortened
$h=4$ asymmetric sixteen, retaining guards and suffixes.
Use the first minimum in this list.
Also try $(p,J',b_{\min},L,P,R)=(10,10,10,106,10,7)$
for the shortened five-factor tensor and
$(12,136,8,280,119,57)$ for the reindexed graph
tensor at $h=8,g=2$. $P,R$ are per-role metadata charges. Take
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
$T_s,D_s$. Use a nonnegative remainder. Suffix states are $t$ and
at most $t$ bits.
Use $Z=\{0,46,354,1462,1500,1926,2164\}+\{0,278\}$.
For quads add $Z+944$. Also shift all reserves by
16 for pairs or 24 for quads. At each reserve take
the first minimum $T_s$ in the menu. Exclude suffix uploads,
covered by the main masks.

Append suffix states to obtain $n$ and
$n+u-t+S_{s,1}\le n+\tau(n)$ bits. Embed the target
suffix shift in the low $p$ mask bits, or six for
the base menu and inner tails. Each component uses
low bits of the original mask before relabeling.
Both roles answer every component.

Send ranks by packet and key, metadata, literals and
suffix replies. Use zero shift for literals.

### Mixed packet labels

Use indices $(a,j)$ for high group and slot. With
receiver $r=2\cdot\mathrm{role}$ and $(j_0,d)$ equal to
$(2,12)$ or $(6,16)$ by role, the mixed pair at $a$ is
$((a\mathbin{\mathrm{xor}}d,j_0),(a,r))$. Each other
slot pairs high indices differing in bit 3, lower first.
For quads join pairs along the high-index XOR $e$,
with $e=32,64$ by role. Order pairs by least high
group (receiver for mixed), words by kind, least
anchor group, then slot. Use 384 short and 128 mixed pairs in two banks,
or all 256 quads in one bank. $(H,w,J)$ is $(334,6,3416)$ or
$(477,9,2940)$. High XOR permutes the word supports.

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
    H,w = (477,9) if e else (334,6)
    A = B = 0
    for x in range(512):
        g = [0]*1024
        for k in keys:
            g[8*(k>>9)+slot[(k^x)&511]] += 1
        a = H+w*sum(any(g[j] for j in word) for word in words)
        b = (prod((t+1)*(t+2)//2 for t in g)-1).bit_length()
        A,B = max(A,a),max(B,min(a,b))
    return len(keys),A,B
```
Pass a fresh list of the 256 displayed scalar digits.
At minimum $J$ and $z=0$ compare the nine-factor child
trials on $t$, with mask cap 16 and only width 14 as a
shorter lane. Use their states, bills and low original masks.

Use the computed $(L_j,A_j,B_j)$ for role $j$.
With $R=19(L_0+L_1)+2J-u$, choose the branch using
\[
T=R+A_0+A_1+T_s,\qquad C=R+B_0+B_1+32+D_s,\qquad
W=\max(T,C).
\]
Use the computed maxima and charge public enumeration.
## Seven-factor lane option

For $312898\le n\le335000$ use the lane identity on
$M=2^{14}$ digits, with this allocation and $v=1-K^{\otimes7}u$.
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
positions of the later one. Order by clique and endpoints. For $p=1024$ the clique sizes are
$14^4,15^4,16^2$ (exponents denote multiplicities).
For $p=1297,1753$ use 8 or 6 balanced cliques, larger
first, and repeat the first edge once at the end.
A packet of length at most $l$ touches at most $l$
blocks. For 1024, subtract the $l$ largest clique
marginals $h-1,\ldots,0$ from 1024. For the primes
the untouched blocks give at least
$g\binom b2+c b$ vacancies for $148-l=gb+c$, $0\le c<g$,
where $g$ is the clique count. For $l=63,64,71$ these
bounds are 320,312,259 (1024), 410,400,333 (1297),
and 560,546,456 (1753). Use the first such vacancies.

For escapes, fix the packet length bounds in each
bank as in the table. For bounds $a,b$ in a consecutive
pair, repartition into $147-a-b$ balanced cliques,
larger first. At least $148-a-b$ blocks are untouched,
so two share a clique. Their edge is a common vacancy.
The radices for $64+64$, $63+63$, $63+71$ are 504,448,770.

In a direct round of field size $p$ use $q$ affine
maps, one per packet. Put $A=p(p-1)$. For the
prime fields use the least primitive root, found by
power enumeration; 1297 and 1753 are prime by trial
division. At 1024 use $X^{10}+X^3+1$; the powers
341,93,33 of $X$ give 237,713,620 and power 1023
gives one, so its powers exhaust the nonzero elements.

Use a stabilizer subgroup of size $D$ at radius $r$.
For a prime field and single radius take the largest
divisor $D$ of $p-1$ with $r$ equal to 0 or 1 modulo $D$.
For entries $p/(r_0,r_1)$ take the largest such divisor
for which both radii meet this condition, and form
a separate domain for each public profile.
Use the first $\lfloor r/D\rfloor$ cosets of the order-$D$
multiplier subgroup, in minimum element order, adding
zero for a remainder. At 1024 maximize $D=2^j d$ over
$2^j\mid r$, $e\mid\gcd(j,10)$ and
$d\mid 2^e-1$ dividing $r/2^j$ or $r/2^j-1$, ties
by largest $j,e$. Let $V$ span the first $j/e$ greedy
independent elements over $\mathbb F_{2^e}$ in bit order.
The order-$d$ multiplier subgroup has nonzero
quotient orbits of length $d$ since $(c-1)^{-1}$
preserves $V$ for $c\ne1$. Use the first
$\lfloor r/D\rfloor$ nonzero quotient orbits and add
the zero coset for a remainder. Order cosets and
orbits by minima. Order points by ordinal.

For independent uniform maps and vacancy counts $a_i$,
the number $X$ of valid positions satisfies
\[
 E=r\prod_i(a_i/p),\quad
 F=r(r-1)\prod_i(a_i(a_i-1)/A).
\]
Here $E=EX$ and $F=EX(X-1)$ by uniform distinct images
of distinct points. With $k=\max(1,\lceil F/E\rceil)$,
the hit indicator dominates $(2kX-X(X-1))/(k(k+1))$.
Precomposition by stabilizer multipliers and translations
(in $V$ at 1024, zero in prime fields) preserves all offers.
Use first-map slopes with exponents below $(p-1)/d$
($d=D$ in prime fields) and least intercepts modulo
$aV$ for slope $a$ at 1024. Each representative
covers $D$ maps with equal images of every domain.
Fix maps in packet order by the first meeting the
unconditional weighted coverage bound, with unit
weights unless specified below. For conditional moments
replace $r$ by the surviving position count and multiply
over unfixed maps. At the final map use actual coverage.
Averaging guarantees the choices. Use the first hit.

In table order run $(p,r)$. Write $c=(2kE-F)/(k(k+1))$.
For uniform banks replace remainder $N'$ by
$\lfloor N'(1-c)\rfloor$. In the eight-quad bank,
use profile 0 on the 192 short words (four 63s) and
profile 1 on the 64 mixed words (table lengths).
Compute $c_{gj}$ with the profile's vacancies and
radius $r_g$ in that round.
In round $j$ each live word of profile $g$ has weight
$w_{gj}=\prod_{i>j}(1-c_{gi})$. Remove words of total
weight at least the sum of $w_{gj}c_{gj}$ over live words.
The remaining weighted sum is at most the previous sum
with weights $(1-c_{gj})w_{gj}$. Iterating through
final unit weights gives remainder at most
$\lfloor192\prod_j(1-c_{0j})+64\prod_j(1-c_{1j})\rfloor=12$.

| Bank | Lengths | $N$ | $p/r$ | $s$ | $H$ |
|---|---|---:|---|---:|---:|
| Seven pair |64 each|128|1024/31,1297/27|6|126|
| Seven quad |64 each|64|1753/293,1024/208|4|225|
| Seven long quad |64 each|64|1024/682,1024/341|1|162|
| Eight short |63 each|384|1024/16,1297/19,1024/16,1024/8|5|188|
| Eight mixed |63,71|128|1024/22,1024/22,1024/16|4|146|
| Eight quad |63,71,63,71|256|1753/(169,193),1753/(162,114),1753/(169,192)|12|477|
| Nine pair |64 each|2048|1024/8,1024/8,1297/9,1024/8,1297/9,1024/8,1024/8|12|381|
| Nine quad |64 each|1024|1297/72,1297/65,1753/74,1753/73,1753/74,1753/74,1297/73|14|814|

Use $w=6$ for pairs, 9 for quads, 10 for long quads.
Set $Q$ to the largest radius sum over a profile. Direct words use
their profile's preceding radii plus position, leaving
any excess codes below $Q$ unused. Set $c_0=2^w-Q$,
$B=\lceil s/c_0\rceil$. Escape groups have $c_0$
slots; use $Q$ plus local index. Store $B-1$ group
starts (or $N$), adding zero-based indices to rank
the subset. Count cuts at or below the word ordinal.
For each escape store the first common label per pair,
padding to $s$ words. Use the bank's fixed radix
list $(p_i)$ even for all-short mixed quads.
Rank subsets by $\sum_i\binom{x_i}{i}$, $x_1<\cdots<x_l$,
inverting greedily from the end. Order maps by slope
exponent then intercept ordinal. Pack maps, cuts and digits
low first with map radices $A/D,A,\ldots,A$ per round.
Pad with unread zeros to $J$ bits. Header width is
\[
 \operatorname{bitlen}\left[
 \prod_{\rm rounds}(A^q/D)\binom{N+B-1}{B-1}(\prod_i p_i)^s-1
 \right].
\]
Charge setup and decoding.

Omission starts $a,b$ give rank cuts $a,b-3577$.
For $g$ ranks count $c_1\ge c_2$ at or above the cuts. Pack $c_1(c_1+1)/2+c_2$ in radix
$(g+1)(g+2)/2$ in packet order. Add 3577 to the largest
$c_1$ ranks and 3576 to the largest $c_2$.
If shorter than counts, send the probed headers and
occupied words in bank and word order. The client knows mode and boundaries from public
mask occupancies and inverts the omissions directly.

Try symmetric $(H,w,J)$ caps $(126,6,901)$, $(225,9,821)$
and $(162,10,821)$. Long quads use the regular quad
gather and reserves. Require $t\ge0$.
Use $Z=\{0,38,284,710,948\}+\{0,58\}$, and also
$Z+160$ for quads. Also try all reserves plus 8.
Also try role zero pair and role one quad at width 14,
with $J_0=894,J_1=801$ and the union of their reserves.
Use each role's gather order and lane_counts. Here
$u=0$ or $\min(J_1,\lfloor\tau(n)\rfloor)$ (only zero
when embedded). Store literals of lengths $J_1-u,J_0$,
respectively, and set $t=n-19M-J_0-J_1+u\ge0$.
States still have lengths $n,n+u-t+S_{s,1}$.

At widths 14 and 18 use lane_counts.
Set $A_j=H_j+w_jP_j$ and
$R=19(L_0+L_1)+J_0+J_1-u$, with $J_j=J$ in symmetric
trials. Use
\[
 T=R+\sum_j A_j+T_s,\quad C=R+\sum_j\min(B_j,A_j)+2d+D_s .
\]
Minimize $W$ at widths 14 and 16, ties by format
(pair, quad, mixed, long quad), reserve, $u$,
decreasing $J$, then suffix trial order.

## Nine-factor lane option

For $5000796\le n\le6364328$, use the same lane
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
For pairs and quads use $(H,w,J)$ caps $(381,6,12684)$
and $(814,9,10111)$. Use the format's group size in
lane_counts and require $t\ge0$.

Use $Z=\{0,42,2586,6852\}+\{0,1372\}$. For quads
add $Z+5122$ and shift all these reserves by 24 as well.
On $t-z$ try the old suffix, all admissible shorter-lane
trials before child minimization, and extended
finite-layout.md plans with their column-repaired and grouped companions
in column-repair.md, pair-column-repair.md and
grouped-finite-labels.md, with $d'\le18$ mask bits.
Use lane children's own $T',C'$. For an extended plan
use $T'=W'-2d'$, $C'=W'$. Keep child states and set
$T_s=z+T'$, $D_s=z+C'-2d'$.
Embed the child shift into low $d'$ original mask bits.
Both roles answer all components.
Minimize $W$, ties by suffix kind (old, 14, 16, extended),
outer format (pair first), $z$, $u$, decreasing $J$,
then child trial order.

### Exact arithmetic check values

Eight-factor $(L,A_{\rm pair},A_{\rm quad},B_{\rm pair},B_{\rm quad})$:
$(2923,1954,1917,1954,1917)$ and $(2437,1594,1800,1594,1670)$.

Either role has these packet occupancy histograms.

| Factors | Packet histogram | Pairs, quads |
|---|---|---:|
| 7 | 0:141 4:45 8:42 12:18 16:9 19:1 | 69,44 |
| 9 | 0:2838 2:162 4:432 6:162 8:364 10:54 11:9 12:37 15:1 16:36 32:1 | 782,470 |

The sums are 895 and 7642, with count widths 597 and 5786.
