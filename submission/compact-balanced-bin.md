# A raw full bin marked in unused subset-rank bits

Put B=2^b, h=b+t, N=2^h, b,t>=2. Full bin cap is 2^t−1.
If no label qualifies all B labels occur 2^t times, no sentinel.
Store the raw bin in bN bits. Use b label bits, t count bits.
At label 0, count 3 put the top two rank bits first. For N>=16,
(1−1/N)(1−2/N)>3/4 gives
2^(3h−3)<binomial(N,3)<N^3/6<3*2^(3h−4)<2^(3h−2).
Width is 3h−2, with unused 11 giving raw marker (0,3,11).
Read b+t+2 marker bits plus b per field.
Old reserve >=bN+b+2t by the count-one h-bit colex rank
and b-bit payload deletion. Preserve existing offsets.

At q31..35 and b=15,16,18,20, if 0<=q−b−11<=9,
try existing charts at max(2,q−b−9)<=t<=11. Transform
full input. Keep raw/spectral recovery and both uniform masks.
Deduct b*2^(q−b−t) stripe bits from T,C and pay actual
lower raw bits. Keep bins, omissions, headers and all caps.

## Canonical prefix bins

For a selected full-input head with L fields, set B=2^b,
m=[L=2^(b+t)] and cmax=floor(L/B)-m. Short L<B uses the old
code. Use the canonical marker if no label qualifies.

Write A_0=m and A_(c+1)=B(A_c+B binom(L,c)).
At c give label/position-colex pairs consecutive integers
from A_c, with the label major. Header lengths are d+bc,
where d=ceil(log2(A_cmax+B binom(L,cmax)))-b cmax.
The marker, if present, is zero at length d. Descendants
of prior prefixes occupy exactly the initial A_c slots
at the next length. The final ceiling guarantees every
earlier length fits, since extending all descendants
preserves their Kraft measure. Thus the code is prefix-free.
Read d bits, test the marker and current count interval;
read b more bits only on failure and stop by cmax.
Divide the interval offset into label and colex rank.

Open each reached header once and debit at most d+b cmax.
Omit the selected label's payload. Both ordinary and raw formats
reserve bL+d bits. Shapes fix starting offsets; empty bins cost
zero. Use the new header if reservation and debit weakly improve
and one strictly improves. Charge the largest reached debits,
raw offsets, spectral fields, frames, both masks and the true tail.
All added choices and arithmetic sizes are bounded.

### Heights and widths

For q31..35 selected full-input plans try t12..15, h<=q.
Keep chart, omissions, masks and suffix. Debit the largest
2^(q-d-h+r) headers for low rank r. No head stripe. Require
strict T at equal C under R. Also offer widths11..14,17,19,21..24
with q-b<=20 and <=2^18 actual tail bits. Reuse the existing
charts, ranks and codec at h=b+min(11,q-b). Charge two q-bit masks, head reads and a probe/reply per tail
bit. Tail targets use zero displacement. Right state is the
head array. Strict T under C,R.

At q36..39 try widths16..24, q-b<=20, rank<=8, the same
height and literal tail under prior caps. Subset-span counts
cover q36..40, d<=8. For eight higher ranks recurse by span
and prefix length. Zero keeps the span. One adds its column.
Full span gives zero. Too few remaining columns count all
completions. Use the one dual subcube at deficit one. At two
subtract twice the common intersection from three singles.
Use greedy columns and count all reads.

### Through39 layouts

At q36..39, rank<=8 and 2^18<tail within its cap, try five
widths and direct/coded suffix cubes through q20. With one
width17,19,21,23 use 2..7 true dyadic cubes if at least two
q>=21, largest q36..39 and q-b<=20. Code the largest. Use
full heads at q>=b+2 or smaller raw/compact pieces. With
two widths take largest b0=17,19,21,23 cube at q0=36..39,
then largest distinct b1=15..24 cube of its remainder,
25<=q1<=q0 and qj-bj<=20. Use literal tail<=2^18 or five
coded widths through q20 within its larger cap. Project
both masks and charge largest uploads once. Pay fields,
headers, stripes, frames, actual right pieces and tail.
Keep nondominated complete continuations, strict T under
C,R. Raw array and signed rings persist. For a selected
short-tail head try t12..min(15,q-b) with unchanged fields,
masks, frames and tail; debit largest reached headers,
strict T at equal C under R.

### Near-pure full heads through dimension forty-three

At q40..43, b20..27 and q-b<=20, offer the full stripe-free
head and <=2^18 literal tail bits. Add ordinary exact rank nine
to ranks <=8 with their nonzero z. Pay both masks, all fields,
headers, frames and tail. Require strict T under whole C,R.

For q39..41 and ranks 9..11, count the same raw union by
canonical spans, grouping columns along large zero hyperplanes
only for counting. At dual deficit three use seven line
subcubes minus twice the seven plane intersections plus eight
times their common intersection. A positive final dual
dimension 1,2,3 contributes respectively 1,3-2,7-14+8,
while a zero-dimensional dual contributes zero.

### Through43 suffix and dyadic layouts

At q40..43 and 2^18<tail within cap, use five suffix widths
through q20 plus raw bits. At b21,23,25,27 also try 2..7 true
dyadic cubes, two q>=21, largest q40..43 and q-b<=20.
Code the largest, retain raw/compact and full rank9 at q>=40.
Project both masks and deduct only replaced uploads. Pay true
fields, stripes, headers, frames, state and tail. Keep signed
rings and full views, strict T within C,R.

### Rank-ten layouts

At q44..49 use b=q-18, rank10,z511,t11, <=2^18 true tail.
Count high spans and low choices, with zero subcubes of a·z=1.
At deficit three use four singles minus six pairs plus three
common intersections. For one/two selectors use direct counts
and otherwise exact span recursion. At q44/45 width26/27
and 2^18<tail within its cap, try five coded suffix widths
through q20 plus raw bits. Same-width dyadic options use
at least two q>=21 and 2..7 pieces. Code largest at rank10 and smaller with
raw/compact modes. Project both masks, paying largest uploads
once. Pay all fields, headers, stripes, frames, state and
tail. Signed rings persist. Strict whole T within C,R.

### Rank-eleven full heads

At q49..54 try b=q-18, rank11,z1023,t11, actual tail<=2^18.
Intersect dual coset a·z=1 with chosen high annihilators.
At each low coordinate skip or intersect. Empty gives zero,
surviving at the end gives one omission. At sizes1,2,4 use
exact short unions. Low slab counts surviving zero subcubes.
Permute only for counts. Use actual fields, reached headers,
masks, frames, right slots and tail within whole caps.

### Ranks and heights

At q53 reprice selected rank11 with z779 and h=b+13.
After the tall q53 or fixed q54 price, try rank12,
z2047,h=b+11 with the same true width and literal tail.
For the selected q54 rank12 also try z3080,h=b+13.
At q55 width37 and <=2^18 true literal bits offer rank12
z2047,h=48 under the earlier caps even without rank11.
After selection try h50, then h52 after h50. Count actual
raw/omitted unions, retained bins and touched headers;
charge fields, masks, frames and tail. Require strict whole T
under prior C,R, and keep the original locality and recovery.

For exact prefix pricing, with k=cmax put U_j=B^(k-j+1)binom(L,j).
Start with U_k and marker m B^k. Descend by
U_(j-1)=U_j B j/(L-j+1), an exact quotient. If B j<=L-j+1 then
all j unadded terms are <=U_j. Stop only when the current sum and
its upper bound with j U_j added give the same ceiling log.
This yields the same header prices for each fixed bin.

If height52 qualifies at q55, also try h=q. The same chart and
syndrome retain exactly 2^q−F actual fields, now in one bin. Merge
the retained lengths without recounting selectors. Charge the one
actual header and unchanged fields, masks, frames and tail.
Keep strict whole T under prior C,R.
After the q55 full-height plan qualifies, try syndrome596 on the
same rank, width, coordinates and actual input. Count its new
omissions in 32 height50 bins and merge to the one height55 bin.
Reprice that header and charge all unchanged fields, masks,
frames and true tail. Keep strict whole T under prior C,R.

At q56 offer width38, rank12, z2268, h49 and <=2^18 genuine
tail bits. Count actual raw offsets and target-span omissions.
Charge the whole price and keep strict T within prior C,R.

For predecessor replays at q56..58 use integer intervals
for unused expensive raw ranks. For subsets of w columns, m is
the number of nonzero surviving dual selectors, zero or 2^k−1.
Moments M1,M2,M3 sum m, binom(m,2), and linear 3-space counts.
A selector subspace with l common-zero columns contributes
binom(l,w). The nonempty count is at least M1−2M2/3 and at
most M1+(168 M3−(2a+2b−6)M2)/(ab) for consecutive positive
allowed a,b or a=b. Use indicator bounds 1−(m−1)(m−3)/3 and
1+(m−1)(m−a)(m−b)/(ab). Rank14 uses the singleton upper
bound. Clip and outward-round within [0,binom(q,w)], sum w,
and compare affine prices with fixed truth values over the box.
The selected predecessor output must have actual integer prices.

After the q56 height49 plan qualifies, try output height q.
The unchanged chart and z retain exactly 2^q−F fields in
one bin. Charge its actual header, all fields, same masks,
frames and genuine tail. Keep strict T within prior C,R.

At q57 offer width39, rank12, z3098, one full-height bin and
<=2^18 genuine tail bits. Count actual raw and omitted spans,
and charge field probes, header, masks, frames and real tail.
Keep strict T within predecessor C,R. The added trial is bounded.

At q58 offer width40, rank12, z79, one full-height bin and
<=2^18 genuine literal tail. Count actual unions. Price fields,
header, frames, masks, tail and right state at true width.
Keep strict whole T within predecessor C,R. Choices are bounded.

### Computing the charged raw union

The selector enumerates the actual greedy chart from length.
In the bounded counter range compute the number of deficient
coordinate subsets. After any prefix, retain the span W of
its selected columns and add the counts for skipping and
taking the next column. At full span the answer is zero. If
the remaining number of columns is below the deficit, all
remaining subsets are deficient. At small deficit, sum the
exact union of suffix zero subcubes of W's nonzero dual
selectors. For dual dimensions <=3, each rank-s generated
subspace has coefficient (-1)^(s+1) 2^(s(s-1)/2) by the
binary subspace inclusion-exclusion identity. For large
rank-twelve or rank-thirteen slabs the active selectors
are filtered by orthogonality to the present columns;
explicit bitmap unions finish the low slab. Column
permutations used for counting preserve the cardinality.
These recurrences count each subset once. The replay
reference numbers are compared in the scoped diagnostic.
The public selector derives its charges from these counts.
The bounded counters add finite public work, with the
unbounded fallback and all six eventual bounds as proved.
