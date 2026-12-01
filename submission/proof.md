# Local exact-state Walsh component

Below the switch and in selected heads/suffixes use
this codec. Each uniform mask has a deterministic reply. Set \(\ell=\lceil\log_2(n+1)\rceil\).
The incumbent width is \(2\ell\) below 65536, else
\(11\ell\). Select \(b\) by the shape rules.
Put \(B=2^b,Q=B+1,m=\lfloor(n-1)/b\rfloor\).
The first bm bits give m words in [0,B); the residual
s=n−bm satisfies 1<=s<=b. Split the words by the descending
set bits of m and use F2^q for each length 2^q. Boundaries
and offsets are public.

## Packed right state

Compute unnormalized Walsh residues mod Q in each block;
concatenate in block/index order, with sentinel B=2^b.
The singleton exception below has its own direct field.

Left stores n original bits. Right reserves bm+1 for
m>0 (empty at m=0), concatenating Walsh residues mod Q.
Flag zero gives b-bit fields. Flag one gives gamma count
k>0 of length g=2rho−1,rho=floor(log2 k)+1. Put
e=max(1,ceil(log2 m)). Pad after gamma if k=m. Gamma writes rho−1 zero bits,
then rho bits of k most-significant first.
For 0<k<m use bitmap and rho-bit prefixes each e-slot
group except first if g+m+rho floor((m−1)/e)<=kb.
Else h=max(1,ceil(log2(m/k))), B0=ceil(m/2^h).
Use 2^h-key buckets and rho-bit prefixes at boundaries.
A sentinel record has h key bits and h−1 closer-prefix
thresholds for midpoint search (zero at root). Bucket
interval (a,z) starts at (−1,k_i) and uses floor((a+z)/2);
each child replaces one endpoint. Store key bits most
significant first. Sort by bucket and key. Ordinary fields follow, with fixed padding.
Since rho<=e,h+rho<=e+1,B0<=k, metadata costs
g+(B0−1)rho+(2h−1)k<=2ek<=bk. All-sentinel g<=2k.

Open flag/count once for at most 2e+2 probes. Flag zero uses
indexed fields; all-sentinel uses no body. Dense mode checks bit
j and computes the smaller-key count with directory and the
partial group, then reads ordinary payload at j minus that count.
Its cost is bounded by b+e+rho. In bucket mode read counts at
the two boundaries (known at edges) for at most 2rho probes.
Use midpoint pivots in the local sentinel array. Match returns
sentinel; otherwise read payload at j minus smaller-key count.

Track a real endpoint's matched query prefix s and the
two endpoints' shared prefix r. The pivot bit after r
identifies its closer endpoint. Test its threshold prefix
against s, compare at equality, and update endpoints and
prefixes. Both lengths only increase; replay.py gives
the addressed midpoint rules.

Each prefix advances at most h times. Each of at most
rho_i=min(rho,h+1) pivots costs five other probes.
Thus field cost <=b+2rho+2h+5rho_i<=b+2(e+1)+5floor((e+2)/2).
Work is poly(ell) per field and each state fits n.

## Generator and messages

Let \(\theta=(\log_2 3)/2\), \(\xi=1-\theta\).
The baseline rank \(d_0=\lfloor\xi q\rfloor\) is the largest
integer with \(4^{d_0}3^q\le4^q\). Select rank d below.
Greedily fix columns of \(c:F_2^d\to F_2^q\) by minimizing
the conditional mean of \(M=\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))}\).
Future uniform columns contribute mean 3/2 each. Break ties
by least column. Then \(M\le(2^d-1)(3/2)^q\), at most
\(2^{\theta q}\) at baseline rank. Use the unique map at d=0.

Public E is the sorted union of zero-coordinate submasks
of c(a) over nonzero a. Geometry is data-independent.

Draw uniform x at maximum block dimension (zero if none).
For a word target i send x and y=x+i, extending i by zeros.
For trailing targets send x to both. Blocks use their low q
bits. Role zero reads x_q+E in public order and the s tail bits.
Role one computes the rank of
\(a\mapsto y_q\odot c(a)\) on each block.
If its rank is below \(d\), send no block residue.
Otherwise send the selected Walsh residues of
\[
 S_y=\{u:u\cdot(y_q\odot c(a))=0\text{ for all }a\}
\]
in public traversal order, in \(b+1\) bits each for the
ordinary codec. The final singleton rule defines its direct field.

## Public local rank and width selection

For local words in standalone or suffix blocks, offer ranks
max(0,d0−1)..min(q,d0+3) with (2^d−1)3^q<2^(2q). The
greedy repeated count is below 2^q, excluding a zero
word for any nonzero selector, and at most 8(2^q)^theta.
Generate the distinct E_d within that work scale. Full
masked rank reads K_d=2^(q−d) fields, deficiency none.
Use ordinary block charges b|E_d|+(b+G(e)/2)K_d and
b|E_d|+(b+1)K_d, where G(e)=4(e+1)+10floor((e+2)/2).
Keep strict probe gains under the baseline reply, with
shared count header and tail charged once. Rank zero is
alone at q=0; direct singleton state is below. The
distinct dyadic dimensions sum to O(n^theta poly(ell))
selection work, without persistent rank data.

For standalone length s offer widths 2ell_s..min(s,44ell_s),
ell_s=ceil(log2(s+1)). Compute m=floor((s−1)/b), its exact
block ranks, key header and tail s−bm. When m>0 bill two
floor(log2 m)-bit masks. Otherwise send the raw state with
empty masks and right reply. Switch only at strict probes
under full prior communication. Choices depend only on s;
widths meet the packed-state guard, and the O(ell_s) offers
keep O(s^theta poly(ell_s)) selection work.

## Direct singleton and two-word fields

For m odd the final singleton Walsh coefficient equals its
original b-bit word, so store and send it directly with b
probes. In the singleton-only option, encode the preceding
m'=m-(m mod 2) fields first, reserving bm'+1 if nonempty.
The count width becomes max(1,ceil(log2 m')) for m'>0.
The singleton replaces older b+G(e)/2 probe and b+1 reply
costs. Keep the chosen ranks, mask projections and literal
tail. The total right state is bm+1 for m>=2, b for m=1,
and zero for m=0.

When the dimension-one block exists, rank one beats rank
zero: its candidate raw moment 3<4, with one raw word and
one spectral field, giving 2b+G(e)/2 probes and 2b+1 reply
bits versus 2b+G(e),2b+2. Query mask 0 is deficient and
uses the raw target. Mask 1 selects only DC, the two-word
sum mod 2^b+1. Store and read only that b+1-bit sum;
the difference frequency is never addressed. Recovery
uses the same raw correction and signed odd-ring average.

With both options, let m_2=m-(m mod 4). Pack its preceding
prefix as before, followed by the sum when present and
the singleton when present. The exact reserve is
bm_2+[m_2>0]+(b+1)[m mod 4>=2]+b[m mod 2=1].
The sum's charged block costs at most 2b+1 probes and
the same reply bits. The shorter prefix weakly lowers
shared header width. Public offsets determine all field
starts, and deterministic setup copies or adds words
within the same charged bounds.

## Correctness and complete views

For a trailing bit use the direct copy. In a deficient target
block some nonzero parameter obeys \(y_q\odot c(a)=0\);
thus \(y_q\in E\) and the raw reply contains \(f(x_q+y_q)=f(i)\).
For full rank let \(K=2^{q-d}=|S_y|\). Character orthogonality
on the binary subspace gives, in \(\mathbb Z/Q\),
\[
 K^{-1}\sum_{u\in S_y}(-1)^{i\cdot u}\widehat f(u)
 =\sum_{a\in F_2^d} f(i+y_q\odot c(a)).
\]
The identity holds since the sum of a nontrivial sign character
is zero by pairing with one element where it has sign minus
one, and the orthogonal complement of \(S_y\) is the image of
the rank-\(d\) map. The odd modulus makes \(K\) invertible.
For \(a\ne0\), the corresponding raw relative offset is
\(y_q\odot(1+c(a))\in E\).
Subtract these terms to recover the original word, then its
requested bit. For a fixed target the right mask is a
permutation of the uniform left mask. Each role's full view is
a deterministic function of public \(n\), its stored state and
its one mask. Thus the whole view distribution is target
independent, even for a fixed database.

## Worst-case work

At baseline ranks the right subspace has at most \(2\cdot2^{\theta q}\) fields.
The raw list has at most \(2^{\theta q}\) words. Since the block
dimensions are distinct, \(\sum 2^{\theta q}\le
m^\theta/(1-2^{-\theta})< (5/2)m^\theta\) for \(m>0\).
The two roles use at most
\(b+2e+2+(3b+4(e+1)+10\lfloor(e+2)/2\rfloor)(5/2)m^\theta\) probes. The trailing
bits cost at most \(b\), and header probes contribute the one
additive \(2e+2\) term. Communication is at most
\(2\ell+b+(3b+2)(5/2)m^\theta\) bits, including uploads.
The selected local ranks preserve both price bounds by
their exact per-block comparisons. For \(m=0\) the reply
is the trailing database. Both asymptotic
bounds are \(O(n^\theta\ell^{1-\theta})\).

## Probe comparison with width \(2\ell\)

For \(n\ge65536\) put \(N=n-1\) and let \(m_0,m_1\) denote
the word counts at width \(2\ell,11\ell\), with corresponding
key widths \(e_0,e_1\). Then \(m_1\le m_0\), \(e_1\le e_0\),
\(m_0\ge256\), \(e_0\ge\ell/2\), and
\[
 \frac{m_1}{m_0}\le\frac{2N}{11(N-2\ell)}\le\frac{11}{60}.
\]
For \(\ell\ge17\), \(2^{\ell-1}-1\) exceeds
\(2\ell(2^{\lfloor\ell/2\rfloor}+1)\) and \(121(2\ell)\).
Check 17 and 18. Over two increments the left grows
by at least four and both right sides by less than three.
Flooring gives the word count and ratio bounds.

Write \(G(j)=4(j+1)+10\lfloor(j+2)/2\rfloor\). It is
nondecreasing and \(G(e_0)\ge9e_0+9\ge(9/2)\ell\).
Therefore
\[
 33\ell+G(e_1)\le\frac{25}{7}(6\ell+G(e_0)).
\]
Both \(2^{19}<3^{12}\) and
\(11^{19}15^{24}<60^{19}4^{24}\) are exact integer inequalities,
so \(19/24<\theta\) and \((m_1/m_0)^\theta<4/15\).
The variable probe ratio is below \(20/21\). Its saving
\((5/4)\ell m_0^\theta>9\ell\) covers the additive increase.
The displayed wire bound still applies with \(b=O(\ell)\).

## Charged bit work

Setup streams input, scratch and output on a fixed number
of sequential bit tapes with a finite alphabet. Charge each
bit read, write and head step. Input transfer and addressed
state writes cost O(n*ell) at O(ell) per bit.

At Walsh stage j, stream the first half of each interval
of 2^(j+1) words to scratch. Pair its reread with the
second half; emit mod-Q sums and buffer differences,
then append the latter. Reuse buffers and interchange
source and destination after each stage. The two ripple
passes plus all rewinds cost O(b+1) per pair.

Binary counters maintain public interval lengths and fixed
widths, scanning and resetting only each carry prefix.
Across H increments a bit i moves O(ceil(H/2^i)) times.
For a 2^j interval the j-bit reset is O(j+1)=O(2^j).
There are no random butterfly addresses. Including all
head movement costs O(N(b+1)) per stage, so all
transforms cost O(sum_q q*2^q*(b+1))=O(n*ell).
See setup.md for the charged streams.

Scan sentinel keys and ordinary payload in order. Dense
bitmap and directory take O(n) bits. Prefix ranks cost
O(m*ell) and bucket trees O(k*ell^2), including keys and
boundary addresses. O(m*ell^2) conservative directory
work fits O(n*ell) by b>=2ell. Charge both state writes.

For the online public generator, after \(j\) columns let
\(u_a=2^{j-\mathrm{wt}(c_{<j}(a))}\) for \(a\ne0\) and \(u_0=0\).
Put \(M_j=\sum_a u_a\). For column \(v\), the next partial
moment is \((3M_j+\widehat u(v))/2\), because one more column
multiplies \(u_a\) by two for \(a\cdot v=0\) and by one otherwise.
The suffix expectations are common to all choices. Compute
the entire binary Walsh transform of \(u\) and choose the
least column minimizing its entry. Each transform uses
\(O((d+1)2^d)\) integer additions and subtractions. The
addressed arrays and integers have \(O(\ell)\)-bit addresses
and entries. All \(q\) stages cost
\(q(d+1)2^d\operatorname{poly}(\ell)\) bit operations, within
\(2^{\theta q}\operatorname{poly}(\ell)\).
Generate and sort the raw offsets with charged comparison
sorting. Binary elimination and traversal of an affine basis
enumerate the selected right frequencies in
\(2^{\theta q}\operatorname{poly}(\ell)\) bit work.
The left uses public word addresses. The right opens its
directory or sentinel header and charges each field lookup.
The client regenerates the order, looks up raw replies by
binary search, and charges each residue or correction term
using O(ell)-bit arithmetic and addresses. Both roles and
client use O(n^theta poly(ell)) bit work, as in bounds-proof.md.

## Published work and mathematical novelty

The first paper uses Hasse finite differences. The second
uses valence-formula cone deltas. Here binary rank charts
and odd-ring Walsh sums recover from translated raw records.
The q58/59 prefix saves are 8 and 7 at equal C,R. At q60
use binary pair moments and odd-selector omissions.
[Henzinger and Ragavan](https://eprint.iacr.org/2025/2008)
[Henzinger and Ragavan](https://arxiv.org/abs/2611.11859)

## Finite medium bin guards

Regenerate E as the nonzero-row zero-submask union and F
as the union for rows oddly paired with z. The stripe-free
tight prefix stores 2^q−|F| fields. Require the actual
predecessor and full quote. Use full right mask on zero
data; count reached headers and all selected fields.
Choose left mask to minimize raw and stripe overlap.
Direct cubes pay their actual bits. Require strict T,
weak C,R, except R<=n at n917504 and n12582912.

For grouped bins, publicly permute b columns to the low
positions, moving both roles, masks and geometry together.
For length L<=B=2^b store the absent label in bit_length(L)
bits and b-bit ranks except its omitted label. Empty bins
cost nothing. With low rank A, a full query visits at most
K/2^(b-A) groups. Charge the largest such headers, raw
reads, K fields and full wire.

Wrong-parity rare sets avoid selected fields and their
fixed ones avoid omissions. Invert disjoint subcubes with
<=3^popcount(c)+1 residues for c zeros. Shift omitted DC
if needed and charge label0 with the position header. Use BALANCED_RARE at
q21/22 height12 and outlier frequency15; use high-parity
1024-rare inversion at q23 b8..12 and q24 b8..10.
Exact grouped debit maximizes the signed Walsh average
of public widths over full-rank high masks. In a rank
loss, at most half the groups occur. Apply the sorted
width cap as well.

### Refined and wider rank-six cubes

At q23/24 b8..12 regenerate refined columns, syndrome
and coordinate order. For grouped predecessors combine
all low mask bits with the maximizing high mask for
the exact floor; q24 b11/12 instead uses selected colex
and zero data. At q25 b8/10/12/15/16 and q26 b10/12
check selected height b+11 joint colex, except q25 b8
uses its width15 q24 height24 head. Use all-zero raw
and field floors except q26 b10, whose 1024-rare
spectrum attains 16918975. Require strict T, weak C
and R<=n.

### Dimension-27 charts and high-parity rare spectra

Offer b8,10,12 at q27. Width8 uses the all-zero raw and
field floor of the actual q26 width16 colex predecessor.
At widths10 and12 verify the selected q27 joint chart.
Let the rare-spectrum row have low part w and high part v.
Keep the same fixed ones for both rare cosets, and toggle
one varying pivot with w-bit one when v dot g is one for
high frequency group g. Each bin's 1024 rare zeros then
avoid the true query parity and the omissions. Its special
value enforces zero sum as before.

The high inverse is supported at 0 (half-sum of the low
inverses) and v (half-difference), with one template for
v=0. Both stripe entries vanish. The character sums agree
or are opposite. Numerators at 0 are the DC adjustment
plus 0 or ±scale*1024, and at v are 0 or ±scale*1024.
Check each divided residue is a legal digit. The old replay reads all queried retained fields and reached
headers with a left mask avoiding overlap.

Require strict lower probe cap and weak entire communication,
with right state <=n. At q27 width10 the old witnessed floor
30157931 becomes 29931950. All uniform bounds persist.

### Funded and colex cubes through dimension 54

Use b9/11/13/14/15/16 at q27 and b9..16 at q28..32.
For b9/11/13/14 through q30 and b9/10 at q31, the prior rank6 head has
dimension q−3 and width 8b−2 at q27 or 8b−1 thereafter.
Its suffix width and length exponent are (124,25) at
q27/28 and (254,q−3) at q29..31, with length
2^exponent−1. Require the actual selected funded quote.
Zero data and full right mask read all selected fields
and distinct left raw words, attaining the head lower
bound width*(exact_raw_count(q−3,6)+2^(q−9)).

Other widths match the actual joint colex chart index0
at q27 or greedy unprefixed rank6 at q28 and rank7 at
q29/30, height b+11. Use the zero-data demand except
b10 at q28..30. The rare spectrum uses high words
58/76/332. Full low span precludes all-ones projection
of any raw offset, keeping left raw and stripe disjoint.
The attained floors are 55851307/96121525/163560475.
The grouped selector checks strict T, weak C and R<=n;
all six growth envelopes persist.
At q31 use grouped rank7, K=2^24. Charge K/2^(b-A)
headers for probes and 2^(31-b) for state, each <=b+1.
All worst-case field frames contribute to wire.
At q31 b11..16 require stripe-free colex rank7, z61,
height b+11. Use canonical prefix at b11..14 and plain
colex at b15/16. Q31_RARE uses high parity and puts
1024 rare values in each bin at label0. Charge actual
count/position headers, raw and fields, with no stripe.
New wire ties, probes decrease and R<=n. Keep funded b9/10.
At q32 b9..11 match rank7 width 2b at q31: zero data
gives 2b*(10427872+2^24). At b12..16 match q32 height
b+11 rank7 z70, canonical through b14. Q32_RARE places
1024 rare values. Use Q32_CHARTS and low ranks for caps.
At q33..36 b9..12 match width 2b one dimension below;
otherwise match same-width stripe-free t=min(11,p-w),
including taller q36 b16. Zero data gives
w*(raw+2^(p-rank)). Predecessor rank is 7 for q33 and
q34 b9..12, else 8. At q34 b13, q35 b13/14 and q36
b13..15 instead match funded two-word mode and its
head raw and field floor. Grouped rank8 uses z182:
append 212 at q34, use fixed q35 columns, and at q36
use Q36_WIDTH9 or extend q35 by 51 at b10 and 182
elsewhere. Count proper spans for E and z-avoiding
spans for F.


At q37..40 b9..12 match the selected taller width-2b
head one dimension below. At q40 b9 instead require the
selected funded two-word mode and its raw/field head floor.
For b13..16 match the two full heads and complete quote.
Zero-data floors add. Use Q37..39 rank8 z182 geometry.
At q40..43 use unprefixed rank9, selected z and low masks.
At q41..54 match the selected earlier head or exact two-word
incumbent. Their zero-data raw and b-bit fields give the floor.

At q37 b9, q38 b9/10 and q39..42 b10 set h=b+2.
At b9 use t=3 in q39/41, t=2 in q40, t=6 in q42/43.
At q43 use t=3 at b10 and t=2 at b11.
At q44 use rank10 z511, exact compressed spans and Q44_LOW.
Use t=3 at b9 and t=2 at b10.
At q45 use the same rank and syndrome with Q45_LOW.
Use t=4 at b9 and t=2 at b10,11. At b13 the predecessor
can use the rank-ten through45 full width26 q44 head.
At q46 use Q46_LOW, same chart family and syndrome.
Use t=9,3,2 at b9,10,11, respectively.
At q47 select b10..16 with Q47_LOW. Use t=4 at b10
and t=2 at b11/12. At b14 match the full q46 width28
rank-ten through47 head.
At q48 use Q48_LOW for b10..16 with t=5,3,2 at b10,11,12.
At q49 use Q49_LOW for b11..16 with t=3,2,2 at b11,12,13.
At b15 match rank-ten through49 width30 q48.
At q50 use Q50_LOW, b11..16, t=9/2/2 at b11/12/13.
At q51 use rank11 z1023 and Q51_LOW at b10..16, t=7/6/2
at b10/11/12. Count by the existing width33 q51 head.
At b16 match full width32 q50 rank11.
At q52..53 use Q52_LOW at b11..16, t=6/2/2 at b11/12/13.
At q54 use Q54_LOW at b11..16, t=9/6/2 at b11/12/13.
Count by the width q-18 rank11 head.
Put h=b+t and use the balanced combinadic codec.
At q37 charge bL+17 state and 44 probes. Else c<2^t,
with <=t count bits and position rank width
<=hc-floor(log2(c!)). At retained length L
reserve bL+b+t+max_c(tc-floor(log2(c!))) bits and
debit b+t+max_c(hc-floor(log2(c!))) header probes.
The full balanced escape costs b+t+2 header bits plus
bL body and fits both bounds since t>=2. Short bins
use the absent label. Offsets depend only on public L.
Low rank A bounds visits by K/2^(h-A).
Other widths use h=b and ordinary grouped bins.
Keep the same field frames.
