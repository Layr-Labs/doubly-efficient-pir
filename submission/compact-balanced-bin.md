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

For full-input heads at b in {15,16,18,20}, q31..35 and
0<=q−b−11<=9, try the previous exact charts at
max(2,q−b−9)<=t<=11. Use full original data in the transform,
the same masked coset or deficient raw decoder and both full
uniform masks. Relative to a striped head subtract precisely
b*2^(q−b−t) bits from T and C; add all real lower raw bits.
The same omission, retained bin and header prices apply.
Keep actual R and compare under all previous whole caps.
The old complete plan remains eligible and all additions
are bounded.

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

Cache the header once per reached bin and debit at most
d+b cmax. Positions at the omitted label need no payload
bits. The remaining slots use b bits each, giving total
bL+d; the raw marker also allocates bL+d. Public shape
counts fix all starting offsets. Empty bins use no bits.
Use the new header only if reservation and largest debit
are both within the old format and one improves. Price
the exact state by span histogram and the worst reached
headers by the largest-debit sum, which cannot increase.
The underlying raw offsets, actual spectral fields,
frames, two masks and real tail are unchanged. All new
arithmetic sizes and setup choices are fixed, so the same
uniform bounds apply.

### Taller heights after the exact combined plan is selected

For q=31..35, reprice the selected full-input head at h=b+t<=q,
t=12..15. Keep its chart, spectrum, omissions, masks and coded suffix.
Charge exact span-derived bin shapes, the largest 2^(q-d-h+r) header
debits (r is the low-column rank), and all addressed payload. The head
has no raw stripe. Require strict whole T under prior physical R and
identical C. The bounded height range retains all six asymptotic bounds.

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

### A smaller coded remainder through dimension thirty-nine

For q=36..39, rank<=8 and a true tail above 2^18 within the suffix cap,
offer the five suffix widths with local direct/coded modes through q=20.
Project both masks. Keep the head prefix bins without a raw stripe.
Charge all fields, headers, frames and residual bits. Add identical
continuations to nondominated prefixes. Require strict whole T under
prior C and physical R. All added ranges are bounded.

### Two full-input dyadic cubes through dimension thirty-nine

At common width 17,19,21 or 23, try an actual dyadic partition with
largest q=36..39, q-b<=20, two cubes of dimension >=21 and <=7 cubes total.
The largest is coded. Use full-input menus on the large cubes with q>=b+2,
and established raw or compact modes on smaller cubes. Charge every field,
header, stripe and raw bit. Pay both largest masks once and remove local
upload charges only where projection replaces them. Compare additive
nondominated quotes, requiring strict T under prior C and R. The bounded
cases retain signed recovery, privacy and bit-operation bounds.

### Independently sized full-input cubes through dimension thirty-nine

For b0=17,19,21,23 take the largest first cube at q0=36..39.
From its true remainder take the largest cube at distinct b1=15..24,
25<=q1<=q0, qj-bj<=20, and <=2^18 raw tail bits. Use the exact menus
in each ring. Project both masks and subtract two q1 uploads from C.
Charge the tail to T and C. Require strict T under prior C and R.
All added cases are bounded.

### Coded remainders after two through39 full heads

Keep both actual heads and their widths. For a true remainder above
2^18 within the suffix cap, offer five suffix widths and a literal
residual. Project the first head's two masks. Charge every actual field,
stripe, header, frame and literal bit without duplicated upload. Require
strict T under prior C and R via nondominated quotes. Concatenate right
pieces and retain the verbatim raw array. Bounded cases use the same
signed recovery in each local ring.

### Taller full-input bins through dimension thirty-nine

For an incumbent through39 head with literal short tail, try
t=12..min(15,q-b) at its chart and width. Keep masks, fields, frames
and tail. Charge exact bins and largest touched headers. Require
strict T under prior R and identical C. The established codec applies.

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

### Coded remainders after full heads through dimension forty-three

For q40..43 offer a true suffix above 2^18 within the coded cap.
Use five widths, direct/coded blocks through q20 and literal residual
bits. Project both full masks. Charge every actual stripe, header,
field, raw bit and stored bit. Require strict whole T under prior
C and R. Independent signed ring decoders and full views persist.

### Two larger dyadic cubes through dimension forty-three

At width 21,23,25,27, try the true dyadic partition with
largest q40..43, q-b<=20, two cubes of dimension >=21 and <=7 total.
The largest is coded; use existing smaller raw/compact choices and
full rank-nine options at q>=40. Project both full masks, deducting
only replaced uploads. Charge all actual states, fields, headers,
stripes, frames and residual bits. Require strict whole T under
prior C and R using the exact bounded prefix comparison.

### Rank-ten full-input heads in dimensions 44 and 45

At width26 q44 or width27 q45 use rank ten, z511, t11 and
<=2^18 true tail bits. Count bins over each high span and low
choice. A missing z admits a dual selector a with a·z=1.
Count the union of its zero subcubes. At dual deficit three,
four selectors give singles minus six pairs plus three times
their common intersection. For one or two selectors use the
short direct formula; otherwise exact rank recursion. Charge
each nonempty header, both masks, fields, state, frames and
tail. Require strict T under prior C,R. All ranges are bounded.

### Coded remainders after the rank-ten full head

Offer the true tail above 2^18 within the coded cap. Five widths
use actual cubes through q20 or raw bits. Project both full masks.
Pay every suffix state, field, stripe, frame and raw bit. Require
strict T under all prior caps. Separate signed rings still apply.

### Two large dyadic cubes behind the rank-ten option

Use the actual width26/q44 or width27/q45 dyadic partition
with two dimensions >=21 and <=7 cubes. The largest uses rank ten,
others existing raw or compact modes. Project both masks, paying
largest uploads once. Charge true fields, stripes, headers, frames
and residual bits. Require strict T under prior C,R.

### Two further full rank-ten heads

At q46..49 use widths 28..31 respectively, rank ten,
z511 and h=b+11. Count exact retained bins, charge all headers,
both masks and <=2^18 true raw tail bits. Require strict whole T
under prior wire and state caps. Fixed cases retain the proof.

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
