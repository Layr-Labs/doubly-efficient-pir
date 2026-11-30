# A raw full bin marked in unused subset-rank bits

Put B=2^b, h=b+t, N=2^h, b,t>=2. A full bin uses the
ordinary cap 2^t−1. If no label qualifies, all B labels
occur 2^t times with no sentinel. Store the bin in bN bits.

Use b label bits and t count bits. At label 0,count 3 put
the top two rank bits first. For N>=16,
2^(3h−3)<binomial(N,3)<2^(3h−2) and
binomial(N,3)<3*2^(3h−4), by (1−1/N)(1−2/N)>3/4
and the upper bound N^3/6. The rank width is 3h−2
and 11 is unused. Use (0,3,11) as the raw marker.
It costs b+t+2 probes plus b per field. The old reserve
is at least bN+b+t+t by the count-one h-bit rank and
b-bit payload deletion. All reservations and offsets stay.

At q31..35, b in {15,16,18,20} and 0<=q−b−11<=9,
try earlier charts and max(2,q−b−9)<=t<=11 on full input.
Keep raw/deficient or signed spectral recovery and both uniform
masks. Remove b*2^(q−b−t) stripe bits from T,C; charge actual
lower raw bits. Preserve omissions, bins, headers and caps.
The previous plan remains eligible.

## Canonical prefix bins

Apply to the selected full-input head under the existing finite
geometry. For L retained fields, alphabet B=2^b, and full
length 2^(b+t), put m=1 for a full bin and zero otherwise.
Short L<B uses the old code. Let cmax=floor(L/B)-m. Use the
old balanced marker case when no ordinary label is eligible.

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

Open each reached header once, costing at most d+b cmax.
Omit that label's payload. The ordinary and marker cases
reserve bL+d bits; empty bins cost zero. Use the new mode
if reservation and debit weakly improve and one is strict.
Charge the largest reached debits, actual fields, both masks,
raw offsets, frames and tail. All added choices are bounded.

### Taller selected bins

For q31..35 reprice the chosen head at h=b+t<=q,t12..15.
Keep chart, spectrum, omissions, masks and coded suffix.
Charge largest 2^(q-d-h+r) touched debits for low rank r,
actual bins and all fields. No raw stripe. Require strict
T at equal C within prior R. The added heights are bounded.

### Extra record widths close to a pure large cube

For q=31..35 and q-b<=20, offer widths 11,12,13,14,17,19,21,22,23,24
with a true tail of 0..2^18 bits. Keep existing charts, ranks and codec
at h=b+min(11,q-b). Pay both q-bit masks, addressed head fields and one
probe/reply per tail bit. Tail targets use zero displacement and uniform
marginals. R is the head array. Require strict T under prior C and R.
The added dimensions, widths and tails are bounded.

### Full-input widths in dimensions 36 through 39

Offer widths16..24 at q36..39, q-b<=20 and rank<=8,
at the same height and literal tail under all caps.
Subset-span counts cover q36..40 and rank<=8. For eight
higher ranks recurse by span and prefix length. A zero
keeps the span, a one adds a column. Full span contributes
zero, and too few remaining columns count all completions.
Use one dual subcube at deficit one, three minus twice
their common intersection at deficit two. Replay regenerates
the counts from the same greedy columns and charges every read.

### Through39 layouts

At q36..39 rank<=8 and 2^18<tail within the coded cap,
offer five widths and direct/coded suffix blocks through q20.
A common width 17,19,21,23 may instead use 2..7 true dyadic
cubes, at least two at q>=21, largest q36..39 and q-b<=20.
Code the largest; use full heads with q>=b+2 or smaller
raw/compact blocks. For two widths take the largest b0=17,19,21,23 cube
at q0=36..39, then largest distinct b1=15..24 cube from its
remainder, 25<=q1<=q0 and qj-bj<=20. Charge literal tail<=2^18
or code the larger true suffix within its cap in five widths through q20.
Project both masks, paying both largest uploads once. Charge
actual fields, headers, stripes, frames, right pieces and raw
bits. Keep nondominated complete continuations, strict T
under C,R. The verbatim raw array and signed rings persist.
For a selected short-tail head try t12..min(15,q-b) with
the same fields, masks, frames and tail. Debit largest reached
headers and require strict T at equal C under R.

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

For q40..43 allow five suffix widths through q20 plus raw bits
when 2^18<tail within the coded cap. At widths21,23,25,27 also
try 2..7 true dyadic cubes, two q>=21, largest q40..43/q-b<=20.
Code the largest, retain raw/compact modes and full rank-nine
heads at q>=40. Project both masks and deduct only replaced
uploads. Charge true state, fields, headers, stripes, frames and
tail. Require strict whole T under prior C,R, retaining signed
local rings and full views.

### Rank-ten layouts

At q44..49 use b=q-18, rank10, z511,t11 and <=2^18
true tail bits. Count by high span and low choices.
For missing z take zero subcubes of a·z=1 selectors.
At deficit three use four singles minus six pairs plus
three common intersections. Use the direct result for
one/two selectors or exact span recursion otherwise.
Charge real headers, masks, fields, state, frames and tail.
For the q44/45 width26/27 heads also code the actual tail
above 2^18 within its cap, using five widths through q20
and raw bits. An actual same-width dyadic partition may
instead use two dimensions >=21 and 2..7 total cubes.
Code the largest at rank ten and smaller raw/compact modes.
Project both masks and pay largest uploads once. Include
all fields, stripes, state, headers, frames and raw bits.
Require strict whole T under prior C,R. Signed rings persist.

### Rank-eleven full heads

At q49..54 offer b=q-18, rank11, z1023 and h=b+11,
with <=2^18 actual tail bits. Select the affine dual coset a·z=1,
filter by selected high-column annihilators, then for each low
position skip or intersect with its annihilator. An empty coset
contributes zero and any surviving coset at the end contributes
one omission. At sizes 1,2,4 use the exact short union; a bounded
low slab counts surviving zero subcubes literally. Reorder only
for counters. Charge actual fields, touched headers, masks, frames,
residual and physical right allocations under the strict whole gate.

### A taller alternate q53 syndrome

For the selected q53 rank-eleven offer also price z779
at h=b+13. Keep the rank, chart, masks, frames and true
tail. Compute actual omitted bins, exact reservations
and all touched headers with the same counts. Select a
strict whole probe saving inside both other caps.


### Rank twelve for the selected q53 and q54 heads

Keep true width and tail. After the tall q53 or fixed q54 choice, price the
greedy chart at rank twelve, z2047 and h=b+11. Count actual raw
and omitted unions and keep exact masks, frames and packing.
Select only a strict complete probe reduction under prior C,R.


### Taller bins and a different syndrome for the selected q54 rank

When the q54 rank-twelve head is chosen, try z3080 at h=b+13.
Keep masks, true input, raw union, fields, frames and literal tail.
Use exact new omissions and header reservations. Require strict
complete T within prior wire and physical right-state caps.


At q55, separately offer width37 and the same rank-twelve z2047,
h=b+11 geometry for <=2^18 true literal tail bits. The predecessor
need not select rank eleven there. Keep its complete C,R limits,
charge all fields and both masks and require strict whole T.
For q55 width37 rank twelve at z2047,h48, also offer real tails
above 2^18 within the coded suffix cap. Use the five widths and
actual q<=20 dyadic suffix cubes with literal residual. Project both
full masks, concatenate right pieces and charge actual headers,
fields, stripes, frames, state and raw bits. Require lower whole
probes within prior C,R. Signed local recovery and full role views
use the established separate-width construction.
After the q55 coded-suffix selection qualifies, offer syndrome596
at h55. Count new omissions in 32 bins at h50, then merge their
retained fields in the one h55 bin. Keep the true q55 head and
separate exact suffix plans. Compute the same canonical Kraft sum
from U_k=B binom(L,k), k=cmax, plus marker m B^k by descending
U_(j-1)=U_j B j/(L-j+1). When B j<=L-j+1 the unadded terms total
<=j U_j; stop only if both bounds agree in ceiling log. Repeat
all true wire, state and probe charges and keep strict T under C,R.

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
