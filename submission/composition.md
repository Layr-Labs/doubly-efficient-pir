# A full record cube and one smaller suffix

At n>=65536 let ell=ceil(log2(n+1)), N=n−1 and M the
largest power of two at most floor(N/(11ell)). Set
q=log2 M,b=floor(N/M),r=N−bM. Then 11ell<=b<22ell and r<M.
For even b also try (2M,b/2), billing the actual head,
tail and enlarged mask pair at strict T under C.

Left stores n bits. Right stores bM+1 head bits, with
the extra bit funded by the raw marker, and a suffix of
at most r bits. Use one uniform mask pair x,y=x+i,
projecting low bits into components and using y=x for
literals. Shapes fix reply boundaries. The left includes
marker/literals; decode both parts with their local rules.
Each view is deterministic in the database and its mask.

## Whole-resource bounds

Let e_m=max(1,ceil(log2 m)) for m>0,e_0=1 and
G(e)=4(e+1)+10floor((e+2)/2). The baseline bounds are
T=1+2e_M+2+(3b+G(e_M))M^theta+A_T(r) and
C=2ell+1+(3b+2)M^theta+A_D(r), with suffix bounds
from proof.md or r for r<2. Try head ranks d0,d0+1,
where d0=floor((1−theta)log2 M). Let
L_d=floor((2^d−1)3^q/2^q),K_d=2^(q−d).
Price T_d=bL_d+(b+G(e_M)/2)K_d and
D_d=bL_d+(b+1)K_d. Minimize (T_d,D_d,d) with
D_d<=D_d0, retaining true suffix, uploads and marker.
Greedy raw counts are <=L_d, and full queries read K_d
fields, zero when deficient. At d0+1 the moment is
<2M^theta<M for q>=6, so nonzero selectors stay nonzero.

## A funded absent label for the head

If suffix reserve R(r) leaves r−R(r)>=q, choose the
smallest absent lambda in 0..M. Encode u−[u>lambda],
transform over Q=2^b−1, and store label (q+1 bits)
and M b-bit fields. A full query sends label and K_d
fields, applies the map to raw corrections, and inverts
the signed average and label map. Deficient queries
use the raw target. Head bill excluding marker and
uploads is b(L_d+K_d)+q+1, saving K_d−(q+1)>0 reply
bits for q>=6 and removing default field overhead.
Find the label by one scan with M+1 temporary flags.
Addressed setup is O(n ell^2); state remains <=n.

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

## Public column order and the q23 chart

At h=b<q<=18 start from zero or any column span. Grow it
greedily by maximum column coverage, ties in original order,
and move the first h positions forward. Permute words, columns,
E,F and stripe together. Low rank A yields 2^(h−A) fields
in each reached bin. Bill headers, fields, stripe and frames.

For q19..24 offer ranks4..7 with or without fixed prefix.
At q23 also verify and use the fixed rank-six columns at z56.
Generate E from zero submasks of nonzero codewords and omit
when the selected-column span lacks z. Price actual bins,
stripe, fields, masks and frames. Retain prior caps and small
cubes. At each common continuation remove any lexicographically
later triple whose C,R are both no smaller.

## Ranked compact bins

Take h=b+t, zero the low-zero stripe and read its
2^(q-h) words on the left. For retained length s<B=2^b
use the short absent-label code. Otherwise choose the
first b-bit label occurring <=a=floor(s/B)−[s=2^h]
times. Full-bin zero sum excludes the case where
all B labels occur 2^t times. At t=1 charge presence,
label and exceptional ordinal when present, reserve
bs+1+max(b,e) and debit <=b+e+1 for e ordinal bits.
At t>=2 store label, count width k and exceptional
positions with width B_c. Literal ranks use B_c=ce;
colex uses B_c=ceil(log2 binom(s,c)) and rank
sum_j binom(p_j,j), inverted by greedy subtraction.
Reserve bs+b+k+max_c(B_c−bc), debit b+k+max_c B_c.
Read exceptions as label and skip label and earlier
exceptions for ordinary addresses.

Try t<=7 on the stated small-width options and fixed
q23 generator. On a selected ranked q21..24 chart try
t8..11 with h<=q. Keep prior whole caps and real tail.
For colex the largest header is at a, and consecutive
ratio (s−c)/(B(c+1)) gives reservation maximum at
min(a,floor((s+1)/(B+1))). Ceil log preserves the peak.
Low rank bounds visits. Bill the largest reached
headers, fields, original stripe, frames and uploads.

## Exact span counts for larger cubes

At n=b*2^q use b6,8,10,12,15,16, q25..30, base rank through
base+2, both charts and t5..11 with 0<=q−b−t<=9. For each
column c distribute subset counts at V to V and V+span(c).
Deficient spans give the raw union. Pick smallest nonzero z
maximizing omissions. At high span W keep low spans V with
z in V+W. Their counts give actual bin sizes and charges.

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
