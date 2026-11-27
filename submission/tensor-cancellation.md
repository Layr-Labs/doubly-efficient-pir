# Exact cancellations in the mixed finite tensors

Add two finite candidates, each with one sixty-four-input
graph factor and either three or four four-input factors.
They use the mixed tensor identity of multi-factor-tensor.md,
with an exact calculation of its sufficient selector. The new four-input
factors below use ordinary Walsh transforms with a chirp on
one role. In particular the full selected spectra of the new
tensor have a missing-label property on both roles.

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
as functions on the four frequencies. This is the
chirp recovery of asymmetric-sixteen.md at this smaller
dimension, with first support consisting solely of binary
ordinal 3 and second support solely of ordinal 0.
Role zero stores $\widehat D$, and role one stores
$\widehat{\phi D}$. Use masks $r$ and $r+Ji$ for digit
target $i$. The selected frequencies are $r+3$ on
role zero and $r+Ji$ on role one.

Denote the two local contributions by $A_j,B_j$ and
the target functional by $E_j$ as in tensor-majority.md.
In either role's basis, every coefficient of $E_j$ is
a sign times the inverse of the factor size: it is
$\chi_s(i)/4$ for role zero and
$\phi(i)\chi_s(i)/4$ for role one at frequency $s$.
The coefficient of that role's own contribution is
twice the coefficient of $E_j$ at its selected position,
and zero elsewhere. This follows by the inverse Walsh
derivation of asymmetric-sixteen.md with numerator
$1-\phi$ or $2\delta_0$. For the graph factor use
sixty-four-record.md unchanged, including its target
shift and phase. Its contribution has ratio four to
$E_j$ on each of its selected frequencies and zero
elsewhere. These ratios hold over the odd residue ring,
including the target-dependent signs in $E_j$.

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
After $E_j=A_j+B_j$ is expanded, this assigns the
elementary tensor with a graph contribution of the same
role if at least one small factor belongs to that role.
With the opposite graph role it assigns the elementary
tensor if all small factors belong to the role in question.
These alternatives partition elementary tensors between the
two roles for every $s$. Their sum is $\bigotimes_j E_j$.

At a given tensor coordinate the product of the role's
$E_j$ coefficients is a unit. Divide the local polynomial
coefficient by that product. Let $t$ be the number of
selected small factors, and let $u=4$ if the graph
coordinate is selected, $u=0$ otherwise. The normalized
coefficient is then exactly
\[
        (1-(-1)^t)u+2^s\mathbf1_{t=s}(1-u).
\]
In particular if the graph coordinate is absent, send
only when all small coordinates are selected. If the
graph is selected, send only when $t$ is odd or $t=s$.
All excluded coefficients are identically zero over
every allowed odd ring. Each role can determine this
filter solely from its own selected coordinates.

For $s=3$ each selected graph position gives 28
small-coordinate selections: $3\cdot3^2$ with one
small selected and one with all three. Each of the
56 other graph positions gives one. Thus the sufficient selector has
size $280$ instead of 352. For $s=4$ the selected graph
positions each give $4\cdot3^3+4\cdot3+1=121$
small-coordinate selections, and each other graph position
gives one, for $1024$ in total. A selected coefficient can also vanish
after reduction, for example $-48$ at $b=1$. In both cases all such
supports are bitwise translates of the fixed reference
selector using singleton zero and the graph of
sixty-four-record.md. Supplying the entire reduced
selector suffices for exact recovery.

## Stored labels, state, and suffix

Try the factor orders and canonical and ranked formats of
multi-factor-tensor.md with these reduced selectors and
their own transforms. At full block width $h=p$ also try
a shortened $p$-bit label instead of the $p+1$-bit
label. Here $p=2s+6$, so $N=2^p$ ordinary coordinates.
Each local transform is Walsh with a possible chirp
multiplier of value one at coordinate zero. Hence on
both roles the tensor spectrum has full sum $ND_0$.
The $N$ possible labels $-1-t,-1+t$ for
$1\le t\le N/2$ are distinct when $b\ge p$ and
sum to $-N$ modulo $Q=2^b+1$. Since $D_0$ is an
original canonical digit other than $-1$ and $N$
is invertible, they cannot all occur in the spectrum.
Store the first missing candidate's ordinal in $p$ bits
and rank each coefficient by deleting its canonical value.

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

Use the concatenated per-factor target shifts for an
ordinary target, the embedded shift for a suffix target,
and zero for literal targets. Each role still receives
an individually uniform $p$-bit word. Its complete view
is a deterministic function of that word and its fixed
state. Sum or select the appropriate client recovery
from the fixed reply positions and the indicated identities.
The masks, concatenations and privacy argument apply
also to the nested suffix options already permitted by
those earlier branches.

The common charge for a trial is
\[
 W=\max(2P+2J+T_s,\ 2R+2J+D_s+2p),
\]
where $T_s,D_s$ are suffix probes and suffix replies
with uploads omitted. Ties use increasing $s$,
lexicographic factor orders, increasing $h$ with
shorter label tried first at full width, and the
listed suffix order including its own local ties.
All sizes of transforms and support lists are constants.
The client uses a constant number of fixed dyadic
sums and products on each set of $b$-bit residues.
Addressed setup, transfers, sorting and all local
online work follow multi-factor-tensor.md and cost
$O(n\ell)$ when these finite branches are used.
Their certificates are linear at large $n$, so the
sublinear main choice eventually wins.

## Explicit finite trials

With small factors low, $s=3,h=9$ gives eight blocks
of occupancy 35. At $n=40000$, $b=9,J=80$ and
the 2976-bit sixty-four suffix gives $(776,770)$
without uploads, hence $(T,C)=(6136,6090)$.
At $n=65536$ use $s=3,h=12,b=15,J=12$
and a 4072-bit sixty-four suffix with $h=6,b=63$
and 28-bit four-record tail, giving $(9500,9512)$.
For $s=4,h=14,J=14$ and no suffix the pairs at
$n=229404,245788$ are $(28728,28750)$ and
$(30776,30798)$, using $b=14,15$.

## Pack consecutive stored labels and reply thresholds

For the nonshortened ranked format at $1\le h<p$,
divide the $r=2^{p-h}$ consecutive blocks into label
groups of $g$ consecutive blocks, for every power of
two $g\le\min(r,2^{h-1})$. Each label is its ordinary
ordinal in $[0,2^h]$ after selecting the first missing
candidate. Pack each group into a positional integer
of radix $2^h+1$ and store it in exactly $hg+1$ bits.
The least block ordinal within the group is the least
significant digit. This fixed width suffices since
\[
   (2^h+1)^g=2^{hg}(1+2^{-h})^g
      \le 2^{hg}\exp(g2^{-h})<2^{hg+1}.
\]
The group of size one is the original stored representation.
There are $r/g$ groups and
$J_g=(hg+1)r/g$ metadata bits per role.

A role reads one whole group exactly when at least one
of its blocks is occupied, and decodes the labels for the
occupied blocks. Put $K_g$ for the number of such groups
on the reference selector. A shift XOR permutes the groups
and the blocks inside each group, so the count $K_g$ is
independent of the received mask. The ordinary probe bill
per role is $P_g=b\mathcal L+(hg+1)K_g$. Use prefix and
suffix allocation from above with $J_g$ in place of $J$ and
check the same digit width guard. Keep the original full
width options with either $p$ or $p+1$ label bits.

For a given ranked reply, write $g_j$ for the occupancy
of its $j$th occupied block, ordered by block ordinal.
The threshold count for this block ranges from zero to
$g_j$. Instead of rounding each count's bit width
separately, pack the counts in order by the mixed radices
$g_j+1$, first count least significant. Use exactly
$H=\lceil\log_2\prod_j(g_j+1)\rceil$ bits, calculated as
the bit length of $\prod_j(g_j+1)-1$. This is at most the
sum of the separate threshold widths. The client knows
the occupied block ordinals and occupancies from the
public selector and its masks. It decodes all thresholds
and then inverts the ranked frequency fields as before.
The ordinary reply bill per role is $b\mathcal L+H$.
For a full width ranked trial there is one occupied block
and this step uses the previous threshold width.

Charge every group read, address, fixed-width packet
buffer and arithmetic operation. Trial dimensions
are fixed, so the previous work bounds apply.
Allocation preserves the state caps and local views.
Retain all earlier trials, then try increasing group
size within each factor and block order on ties.

With $s=3,h=9$ and the small factors low, the eight
occupied blocks of size 35 fit a group of $g=8$, with
$J_g=73$, $K_g=1$ and $\lceil\log_2(36^8)\rceil=42$.
At $n=40000,b=9$ the 2990-bit sixty-four suffix at $h=6$
has a 34-bit four-record tail and $(T_s,D_s)=(784,778)$.
The joint pair is $(6116,6072)$, or $(5332,5294)$
at $n=37010$ with no suffix.

## Reindex selected frequencies before forming packed groups

The persistent frequency order can also use $Lv$ in place
of the original ordinal $v$, for a public invertible binary
linear map $L$. Keep the input digit order and both masks in
their original coordinates. During setup place coefficient
$v$ at position $Lv$ and find each omitted label in this order.
For a query, use the original selector and move each selected
position to its ordinal under $L$. An XOR shift still permutes
blocks, groups and within-block positions because
$L(v+w)=Lv+Lw$. Thus the fixed packed-group probe count and
reply threshold width can be computed from the reindexed
reference support. Emit positions in the new order, through
the same label and threshold packets. The client restores
each original frequency with $L^{-1}$ before applying its
original coefficient and sign. All transforms, maps, occupied
groups and reply lists have the same fixed-size bit-work
charges, including address formation. The decoder, masks,
state caps and complete local view argument continue as above.

In the following three added trials, number original bits
from zero, with the small factors in the low bits in their
usual factor order. To complete the linear map, prescribe
the high block bits as listed, least significant first.
Complete its basis by repeatedly appending the first unused
unit form that increases rank, and use those added forms in
that order as the low block bits. The high forms are
independent in every case. Try the listed three trials,
in that order after all preceding choices in ties.

For $s=3$, all 64 graph coordinates occur with the
zero small tuple, and the eight selected graph coordinates
occur with each of the 27 exactly-two-nonzero small tuples.
For $h=8$ put small-coordinate bits $(1,0,2,4)$ high
and use $g=2$. The occupied counts are 72, 32 and
eleven 16s: for first small value zero they are
72,16,16,32; each other first value adds three 16s.
Seven groups cost 119 probes and $J_g=136$.
The threshold width of $73\cdot33\cdot17^{11}$ is 57.
At $n=33040,b=8$ with no suffix this gives
$(4990,4890)$ versus the earlier $(5010,4892)$.

For $h=9$ instead put bits $(0,2,4)$ high and use
$g=8$. The all-zero high tuple has 88 selected positions,
the six other occupied tuples have 32, and the
all-one tuple is empty. The threshold width of
$89\cdot33^6$ is 37. At $n=40000$ with the same suffix
as above the pair becomes $(6116,6062)$.

For $s=4,h=9$ put the two first small-factor bits and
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
At $n=148096,b=9$ there is no suffix and the
two states are $n$, with $(T,C)=(19472,19318)$.

## Pack the five-small-factor majority tensor

An additional 1024-coordinate option uses five copies of the
four-coordinate Walsh chirp above on both roles. Use the same
five-factor majority allocation as in multi-factor-tensor.md,
now with those local functionals. If $t$ counts the selected
small coordinates, the local coefficient divided by the
underlying coefficient of the target tensor is
\[
        8\binom t3-48\binom t4+192\binom t5 .
\]
It is zero when $t<3$ and is respectively $8,-16,32$
when $t=3,4,5$. Thus the 106-position selector and shared
mask rule of the earlier majority tensor apply exactly.
Store the two Walsh-phase spectra as above. Since each
phase equals one on input coordinate zero, both full
spectrum sums are $1024D_0$. The shortened $p=10$ label,
proved above from this full sum, is therefore available.
For smaller blocks use the packed label groups and threshold
counts already defined here, with $p=10$ and support size 106.
Retain the original finite options and the same charged
prefix, suffix and reply algorithms, trying this choice
after the other fixed tensor shapes on ties.

Fix $h=9$, so the high bit is the top bit of the fifth
small factor. The lower four factors have 67 positions
with at least two selected, and 13 with at least three.
As in multi-factor-tensor.md the resulting occupancies are
80 and 26. Take $g=2$, so both labels fit in 19 bits and
both counts of radices 81 and 27 fit in 12 reply bits.
At $n=9254$ nine-bit digits fit with an empty suffix.
The states equal $n$ and the pair is
\[
     (T,C)=\big(2(954+19+19),2(954+12+19+10)\big)
          =(1984,1990).
\]
The previous width-nine label choice needs 40 literal
prefix bits to fit these digits, compared with 38 here.

At $n=10260$, the shortened full label gives $J=10$ and
an empty suffix with $b=10$. The single reply threshold
has seven bits. The two states equal $n$, and the pair is
\[
     (T,C)=\big(2(1060+10+10),2(1060+7+10+10)\big)
          =(2160,2174).
\]
The earlier five-factor full label needs 22 literal prefix
bits for these ten-bit digits. At $n=16384$ with $b=15$,
the same shortened format leaves a 1004-bit suffix.
The sixty-four-coordinate suffix with $h=6$ has 15-bit
digits and a nested 32-bit four-record suffix, for probes
and replies $(286,280)$ without uploads. The full trial has
$(T,C)=(3506,3514)$, compared with the prior explicit
$(3510,3516)$ on this shape.

## A fixed 12-lane characteristic-three trial

Try $n=1257728+t$ for $0\le t<2048$. Use eight
four-record factors on $M=2^{16}$ digits. Encode each 19-bit digit in twelve
base-three lanes and transform lane-wise in $\mathbb F_3$.
A coefficient is the radix integer in $[0,Q)$, $Q=3^{12}$.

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
142 344 373 72 452 150 88
271 202 187 38 478 159 492
```
This is an invertible binary linear relabeling. In each
512-key group start with eight 64-key blocks. Move one
key from every other block to receiver 0 on role zero
and 2 on role one. Their within-block ordinals in block
order, skipping the receiver, are
$(19,13,1,19,19,1,1)$ and $(18,16,0,18,16,18,16)$.
The receiver has length 71 and the others length 63.
Store by block then increasing relabeled key. The fixed
512-entry permutation gives rank addresses. Follow ranks
by labels, then literals.

With $s=Q-2^{19}=7153$, a subblock of length $l$
has $l+1$ disjoint candidates $[js,(j+1)s)$ for
$0\le j\le l$ inside $[0,Q)$. Delete the first
empty interval. Store each rank in 19 bits and
the deleted interval's ordinal in
$\lceil\log_2(l+1)\rceil$ bits. This uses $J=6272$
label bits per role. Store the first $J$ input bits
literally on role zero, the next $J$ on role one,
and encode the remaining $19M$ bits as ordinary
digits before the final $t$ literal bits on role zero.
The state lengths are $n$ and $n-t$.

Use zero shift for literal targets. In subblock order
send its ranks by key, then its count at or above $js$.
Append all local literals in input order. Use $\lceil\log_2(g+1)\rceil$
bits for a subblock with $g$ selected ranks. To invert
the deleted interval, add $s$ to the largest indicated
ranks in that subblock; ties cannot cross the threshold.
Charge one persistent label read per occupied subblock.
The client knows the mask and scans the indicated
reply in order, including all literal bits.

To reproduce the bills, for each role expand its
reference support from $u$ or $v$: a two-bit factor
equals zero precisely for a selected factor. Relabel
it as above. XOR each low nine-bit shift in turn and
count the occupancy $g$ of each subblock. Higher
shift bits only permute whole 512-blocks. Sum label
widths over $g>0$ and count-field widths over all
subblocks, using width zero for $g=0$. The maximum
label sums are 2692 and 2097, and the maximum count
sums 1517 and 1181. Thus
\[
 T=19(2923+2437)+2J+2692+2097+t=119173+t,
 \quad C\le19(2923+2437)+2J+1517+1181+32+t=117114+t.
\]
Use $W=119173+t$. Recover the requested bit by radix
conversion or directly from its literal field. Each uniform
mask marginal and deterministic local algorithm give
complete-view privacy. Charge packing, transforms, addresses and scans.
Only finitely many lengths can use this option.
