# A full record cube and one smaller suffix

For n<65536 use proof.md. Otherwise let ell=ceil(log2(n+1)),
N=n−1,b_1=11ell,m_1=floor(N/b_1). Take M=2^q the largest power
of two <=m_1, b_*=floor(N/M), r=N−b_*M. Then M<=m_1<2M,
r<M and 11ell<=b_*<22ell since N/(11ell)<m_1+1<=2M.
If b_* is even consider 2M records of width b_*/2>2ell,
q+1<=ell. Compare own-q (T_d+2q+2,D_d+2q), charging header
and full uploads. Keep a strict T decrease within prior C.
The fixed-volume head leaves marker and suffix unchanged.

The input partitions into b_*M head bits, one raw marker and
r suffix bits. The left stores the whole input. Default right
head uses modulus 2^b_*+1 and the proof.md Walsh-order codec.
Its key width <=ell<=b_*/2 and its state uses b_*M+1 bits.
The actual marker funds the added slot and stays literal on
the left. Append the local suffix state of at most r bits
for r>=2. For r<2 keep suffix on left as literal. Each server
fits n and both together 2n. Public shape fixes boundaries
independently of values. The funded gate uses leftover space.

Fixed-volume suffix counts are below one quarter of the
baseline head count. The variable cut checks fewer than M. Both masks thus
project to the suffix. Draw uniform full head x and put y=x+i
with i the zero-extended word index in its component, or y=x
for a literal target. Each role replies under its own low mask
projections. Left also sends marker and literal tail. Use
public lengths and right-mask rank tests for packet boundaries.
Recover with the local raw or signed decoder and extract the
desired bit, or select its literal position. The x-to-y map
is a permutation, so each full server view is deterministic
from the input and that role's uniform mask. Privacy and
correctness hold in one round.

## Whole-resource bounds

Set \(e_m=\max(1,\lceil\log_2 m\rceil)\) for positive \(m\)
and \(e_0=1\). Put \(G(e)=4(e+1)+10\lfloor(e+2)/2\rfloor\).
Let \(A_T(r)\) be the local probe bound and \(A_D(r)\) its
reply-only bound excluding uploads from proof.md at \(r\ge2\).
For \(r<2\) use \(A_T(r)=A_D(r)=r\). At the baseline rank,
there are at most \(M^\theta\) raw and \(2M^\theta\) right
fields in the head.
With one head header, its marker probe and the separate
tail terms, charge
\[
 T_{\rm split}(n) =
 1+2e_M+2+(3b_*+G(e_M))M^\theta+A_T(r).
\]
For communication, charge one pair of uploads and all
raw, Walsh, marker and suffix fields:
\[
 C_{\rm split}(n) =
 2\ell+1+(3b_*+2)M^\theta+A_D(r).
\]
The extra suffix count header is in \(A_T(r)\); the header
is read locally and is not a transmitted field. These are
the coarse whole bounds used before integer head pricing.

The protocol charges a tighter integer head price and can
raise its rank when both objectives allow it. Let
\(d_0=\lfloor(1-\theta)q\rfloor\), computed by the
integer guard \(4^{d_0}3^q\le4^q\) and maximality. For
\(d\in\{d_0,d_0+1\}\) define
\[
 L_d=\left\lfloor(2^d-1)3^q/2^q\right\rfloor,\quad
 K_d=2^{q-d},\quad
 T_d=b_*L_d+(b_*+G(e_M)/2)K_d,\quad
 D_d=b_*L_d+(b_*+1)K_d .
\]
Choose the lexicographically least \((T_d,D_d,d)\) among
the two candidates satisfying \(D_d\le D_{d_0}\).
Thus its \(T_d\le T_{d_0}\) and \(D_d\le D_{d_0}\).
Only the head uses this rank rule. Its ordinary public
greedy algorithm minimizes the same conditional raw moment
at the selected dimension. The integer raw count is at
most \(L_d\). The right character list has exactly \(K_d\)
fields on a full-rank mask and zero on a deficient mask.
The decoder and uniform query marginals are the same as
for the baseline head. The record encoding also stays
applicable with this rank since it encodes the whole
canonical spectrum before queries.

For d0+1 the raw moment is <2M^theta since
2^(d0+1)<=2*2^((1−theta)q). At q>=6, 2M^theta<M by
(2/sqrt3)^6=64/27>2. A nonzero parameter with zero word
would contribute all M raw masks, so each chart has rank d.
At d0, L_d0<M^theta by subtracting one in L and K_d0<2M^theta
by rounding. Thus T_d0,D_d0 are strictly below the coarse
head terms. Substitute the selected T_d,D_d and keep true
suffix, header and marker costs. The earlier multi-block
comparison remains valid for all n>=65536.

## A funded absent label for the head

Let R(r) be the actual persistent right suffix length, equal to
b_t m_t+1 for a nonempty encoded word prefix and zero otherwise.
At the selected b,M=2^q,d, use the alternative only if r−R(r)>=q.
Choose the smallest absent lambda among 0..M, possible since
M<2^b. Set Q=2^b−1. Map a present value u to u−[u>lambda] in
[0,Q), with inverse z+[z>=lambda]. Walsh-transform these images
modulo Q and store the q+1-bit label followed by M fields of b bits. With R(r) this fits n=bM+1+r.
The left stores every actual raw bit. The suffix follows the head.

A full query reads and sends the label and K_d addressed fields.
Use the label on raw correction words, invert the signed average
in the odd ring, and apply the inverse map. For deficient queries
the raw target suffices and there is no head packet. Each mask
is still uniform with the same public reply boundaries. The label
depends only on the database and is charged.

The head bill excluding marker and uploads is b(L_d+K_d)+q+1.
For q>=6, d<=(1−theta)q+1<=q/2, so K_d>=2^(q/2)>q+1.
The reply saves K_d−(q+1) bits and the probe gain also removes
the default header and addressed lookup charges. Find the label
by scanning M+1 flags marked in one raw pass. The O(ell)-bit
addresses, relabeling and charged transform fit O(n ell^2) setup.
Discard temporary flags. The same online bit bounds and full-view
proof stay valid.

## Joint exact head choice

At both old shapes try d0,d0+1. The funded Mersenne prices are
(b(L_d+K_d)+q+1,b(L_d+K_d)+q+1+2q); default (T_d+2q+2,D_d+2q).
The prices include header probes and both uploads. Test own
funding and n-bit state. Visit baseline then doubled shapes.
Keep strict T under incoming wire cap. Volume, marker and
suffix stay fixed. At q>=6, 2M^theta<M gives both injectivities.

## Head cubes with the exact bit volume

Let V=b0 M0, M0>=256,b0>=11 ell,r<M0. Try j6..ell with 2^j
dividing V, width V/2^j in [2 ell,44 ell], either base rank.
Earlier shapes qualify. Each cube has at least M0/4 records,
so suffixes with width>=4 project masks. Price each j's funding
and uploads with same marker and suffix. Visit increasing (j,d).
Keep strict T within prior full C. O(ell) comparisons use
poly(ell) bits; encode selected state.

## Exact translated-union prices

Try max(1,d0−1)<=d<=d0+3 on prior shapes. Require
(2^d−1)3^q<2^(2q), K_d=2^(q−d)>q+1 for recovery and labels.
Sort and deduplicate nonzero word complement submasks into E.
The greedy moment lists <=8M^theta entries per offer; O(ell)
shapes and five ranks cost O(n^theta poly(ell)) bit work.
Process serially with no database probes or persistent scratch.
Replace b L_d by b|E| including on incumbent. Keep physical
gate, actual suffix, strict T and prior full C.

## Joint head and suffix prices with a variable raw cut

Keep the exact-union incumbent. At q>=6, M=2^q and
b_max=floor((n−1)/M), try b_max−4..b_max in [2ell,44ell].
Head has bM bits, then one real marker and r=n−bM−1 bits.
Apply prior ranks and reprice actual suffix width, format,
state R(r) and t records. Require t<M for mask projections
and r−R(r)>=q for funding. Right fits n. Public shape and
the same uniform mask pair govern local reads and replies.

For no complete suffix records both prices equal r. Else
width b_t, e_t=max(1,ceil(log2 t)), exact unions E_j and
K_j=2^(j−floor((1−theta)j)) on true suffix cubes give
\[
 B_T=r-b_t t+2e_t+2+\sum_j(b_t|E_j|+(b_t+G(e_t)/2)K_j),
 \qquad
 B_D=r-b_t t+\sum_j(b_t|E_j|+(b_t+1)K_j).
\]
These include literal tail, and B_T charges the shared
header. Established local bounds yield B_T<=A_T,B_D<=A_D.
Reprice the incumbent with the same charges. Compare strict
whole T under its complete C cap, including both uploads.
All widths and local price scans use O(n^theta poly(ell))
bit work and no persistent database probes.

## Using the local rank offers in every suffix

Offer proof.md's ranks in every actual suffix. Physical R(r)
and funding are rank-independent for a fixed offer. Reprice
the old cut, then all cuts under pre-upgrade whole C. Keep
strict T; O(ell) scans preserve bit work, layout and privacy.

## Jointly pricing the suffix width and funded head

At fixed cut try prior and standalone suffix widths if r>=2,
direct otherwise. Require t<M and R=b_t t+1 for t>0, else zero.
Reapply r−R>=q, M=2^q. Charge head, marker, fields, metadata,
tail and both full uploads. Project masks and use true offset.
Keep strict T under prior C and n right bits. O(ell) widths.

## Using the singleton layout in a selected suffix

At the prior width and masks, apply the singleton rule and use
the actual shorter suffix array in the head funding gate.
The preceding complete ceilings apply.

## Using the single sum in a selected suffix

A two-word direct sum releases b_t−1 right bits, or b_t for
an entire nontrivial prefix. Recheck funding at actual size.

For the coarse baseline split comparison charge uploads <=2ell.
The older width-b1 multi-block prices are
T_p=b1+2e_m1+2+(5/2)(3b1+G(e_m1))m1^theta and
C_p=2ell+b1+(5/2)(3b1+2)m1^theta. Since b_*<2b1 and M<=m1,
the head variable part is at most twice the coefficient without
5/2, saving at least (33/2)ell m1^theta before suffix charges.

For r>=2 use ell_t=ceil(log2(r+1)), 2ell_t<=b_t<=11ell_t,
m_t<=r/b_t and G(e_mt)<=9ell_t+14<=16ell_t. Each suffix
variable term is <=(5/2)(3b_t+G(e_mt))m_t^theta
<=(55/2)(11ell)^(1/4)m1^theta<=(33/4)ell m1^theta.
Use theta>3/4,r<M<=m1 and 11*10^4<=81ell^3 at ell>=17.
At r<2 there is no variable term. Added suffix overhead is
at most 13ell+2 in probes and 11ell replies. Head header fits
the prior bound. With marker and prior 11ell tail charge,
overheads rise by at most 2ell+3 and 1, both below the
remaining variable saving (33/4)ell m1^theta.

All cut widths are O(ell). Local codecs and transforms on
actual pieces and singleton copies cost O(n ell^2) setup,
tightened by the streamed proof. Scheduling is poly(ell),
plan and addressed online work O(n^theta poly(ell)). Charge
both full uploads and the actual probes and fields.

## Optional compact odd-ring layout under the exact role caps

At n>=65536 try b8,9,10 and actual q<=22 cubes. Direct cubes
have zero right state. Coded cubes use greedy d0 or admissible
d0+1 with prefix (1,2,4,8,16,32,64,128,179,188,93,118).
The first eight columns are systematic; verify completion rank.

Zero the low-zero stripe for the transform mod 2^b+1. Set
h=min(b,q). Summing low characters yields zero over a full bin.
If all labels 0..2^h−1 occur, they sum to 2^(h−1)(2^h−1), nonzero
in the ring, so one is absent. E is the union of masks disjoint
from nonzero codewords. Use the smallest nonzero z in the
fewest selected-column spans of E. Omit f when its span lacks
z. Rank zero uses z=0 and no omissions. Store ceil(log2(s+1))
absent-label bits and s b-bit ranks for s retained fields.
Empty bins use zero bits.

Left returns the stripe and original words at x XOR f for f in E. Deficient
y uses the raw target. A full y selects K=2^(q−d) fields.
Its average gives signed terms i XOR (a AND y), with signs
from the selector's dot product with z. Correct noncentral terms
using left x XOR (y AND NOT a), zeroing stripe contributions.
Use the literal stripe if it contains the target.

At low rank A charge the largest K/2^(h−A) headers and bK
field probes. Right state is b(2^q−|F|) plus stored headers.
Pack k<=2^(b−1) fields with c sentinel ordinals in
c+1+c ceil(log2 k)+b(k−c)<=bk+1 bits, padded to bk+1.
Charge literal bits and both full masks, projected to smaller
cubes. Use the local target difference or zero for a direct
target. Try the three priorities under exact whole C,R caps.
Each state fits n. Ranges are bounded; full views and bit work apply.

## Additional fixed odd-ring record widths

For n>=65536 add widths6,7,11..15 at quotient bit length
<=23. Use real dyadic cubes, literal residual and the three
local priorities. At q1..18 offer conditional-mean ranks
through min(6,q), plus the fixed four-coordinate prefix
at q>=12 and rank>=4. Reprice assignments, raw fields,
stripe, omissions, labels, frames and largest masks.

Process cubes in descending q. Start T,C at the tail, R at
zero. First coded cube pays full uploads, later cubes use
projections. Keep nondominated prefix triples within prior
caps at each position and same first-cube flag. Continuations
agree there and increments are nonnegative. Include the
incumbent, minimize (T,C,R) and require R<=n. Widths and q<=22
are bounded. Signed recovery and uniform masks apply below.

## Public reordering of compact low coordinates

At h=b<q<=18 start with any column span or zero. Greedily
add an outside column maximizing positions in the enlarged
span, ties by original order. Move first h positions forward.
Permute words, columns, E,F together. Regroup F and zero the
new stripe. Low rank A guarantees 2^(h-A) points in each reached
bin. Charge exact headers, fields, stripe, frames and whole caps.

## Compact options through dimension twenty-four

Allow largest q23/24 with direct or either chart. Use full
ranks4..7 at q19..24 with or without the fixed prefix. Price
actual sets, stripes, bins, fields, frames and uploads.
Retain smaller cubes. Sort price triples lexicographically
and discard a triple when a preceding entry has no greater
C,R, using the prefix minimum of R over C. Apply at each
common continuation flag and position. Keep prior whole caps.

## Fixed q23 generator

Offer the fixed q23 rank-six columns at z56 after a full-rank
check. The raw set is the zero-submask union of nonzero words.
Omit a frequency exactly when its selected-column span lacks 56.
Count actual retained fields by literal spans in ranked bins.
Charge stripe, fields, headers, frames and full mask projections.

## Compact bins with exceptional occurrences

Try h=b+t<=q, t1..4 at bounded widths and q. Zero the
low-zero stripe for the right transform and read its 2^(q-h)
original words on the left. Below M=2^b retained fields use
the shortened missing-label code. Otherwise for s fields pick
the least frequent b-bit label. Count c<=floor(s/M) in a partial
bin. Full bins have c<2^t: a perfectly balanced bin sums to 2^t
mod M+1 and the stripe makes the sum zero.

For t=1 store presence, label and exceptional ordinal if
present. For e bits per ordinal reserve bs+1+max(b,e) and
debit at most b+e+1. At t>=2 let a cap c and k encode its
count. Store label, count and c increasing e-bit ordinals.
Reserve bs+b+k+a(e-b), debit b+k+ae, with e>=b. The public
retained counts determine both. Exceptional ordinals return
the label. Ordinary ranks skip the label and earlier ordinals.
Use low rank to bound touched bins. Include largest such headers,
addressed fields, original stripe, raw corrections, packets
and actual uploads under the whole caps.

## One exact subset rank for exceptional positions

Use colex rank sum_j binomial(p_j,j) in [0,binomial(s,c)).
Pascal's identity gives the ranges. Greedily subtract the
largest possible binomial to invert. For rank width B_c and
count width k reserve bs+b+k+max_c(B_c−bc), with maximum
header b+k+max_c B_c. Subtract earlier exceptions for ordinary
addresses. Charge exact caps, true stripe, frames and uploads.

## Taller ranked bins through dimension twenty-four

Offer t5..7 with h<=q<=20. Full-bin zero sum gives at most
2^t−1 exceptional occurrences. Partial bins use the floor bound.
In q21..24 offer t2..7 with h<=q for established charts
including fixed q23. Charge actual rank, slots, largest reached
headers, stripe, raw and spectral fields, frames, uploads and tail.
Retain earlier choices and complete caps.

For selected ranked q21..24 try t8..11 with h=b+t<=q,
same chart, width and real suffix. Charge the changed stripe.
Keep masks and other pieces. Require a smaller lexicographic
triple within original component caps. At s>=B=2^b, cap k<=s/2,
largest rank header is c=k. The consecutive ratio
(s−c)/(B(c+1)) of binomial(s,c)/B^c gives reservation peak
c=min(k,floor((s+1)/(B+1))). Ceil log preserves the peak
as bc is integer. Short bins keep their absent-label header.
Charge exact reached headers, fields and frames.

## Exact span counts for larger single compact cubes

At n=b*2^q use b6,8,10,12,15,16, q25..30, base rank through
base+2, both charts and h=b+t with t5..11, 0<=q-h<=9.
Start subset counts at zero span; each column c contributes
each old V count to V and V+span(c). Deficient spans give
the raw union. Choose the smallest nonzero z maximizing
absent-span counts. Given high span W retain low V iff z
lies in V+W. Multiplicities give true bins. Charge slots,
reached headers, fields, frames, true stripe and both q-bit
masks under whole caps. Use actual raw and omitted sets.

## Large compact head with an actual raw tail

Offer the largest fitting cube in the same width menu plus
a nonempty literal suffix, always read and returned by the
left server storing n bits. Tail targets use zero difference
with full uniform masks. Keep whole caps.

## Fixed jointly priced rank-six charts in dimensions 25 through 27

The five span-joint-columns.txt rows specify q, rank, nonzero z,
raw and omission counts and ordered columns. Verify rank and
both counts by the subset-span recurrence. Use exact heights,
slots, masks, stripe, fields, frames and suffix under whole caps.

## Wider full ranked heads through dimension 35

Try widths15,16,18,20, q31..35, t11 and 0..9 high coordinates.
Use base rank through min(8,base+2), conditional-mean and
prefixed charts, and the largest fitting head with a true tail.
At q25..35, rank<=9 may count the raw union as 2^q minus full
spans. Selector weight w_a updates by w_a(2−[a·c=1]); the score
is constant plus half its Walsh transform, preserving numeric
ties, charts and addresses. Pay real slots, stripe, headers,
packets, both uniform masks and tail within previous caps.

## Full input and a coded short remainder

Use compact-balanced-bin.md for the full-input alternative:
balanced full bins use the unused subset-rank prefix and cost
the charged parser with no stripe. Compare actual complete prices.

Also offer the actual smaller remainder in widths6,8,10,12,15
with its dyadic cubes through q20 and literal residual. Each
piece uses a prior direct or compact mode. Pay every raw and
stripe word, field, header and frame. Concatenate right states.
Project both full uniform masks and extend the target difference
for the selected smaller piece. Keep signed or direct recovery.

Keep nondominated additive suffix triples at each prefix
with common continuations and nonnegative increments.
Keep the old plan available. Compare complete T,C to it and
require R<=n. Max state is n and total <=2n. Bounded prefix,
height and width offers use compact-balanced-bin.md.
