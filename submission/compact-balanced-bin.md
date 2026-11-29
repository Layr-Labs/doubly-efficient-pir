# A raw full bin marked in unused subset-rank bits

Set B=2^b, h=b+t, N=2^h with b,t>=2. Keep the partial-bin
codec and its count cap. A full bin normally has an ordinary
label occurring at most k=2^t−1 times. Otherwise all B
ordinary labels occur precisely 2^t times, and no sentinel
occurs. Store such a balanced bin directly in bN payload bits.

Use the usual b-bit label and t-bit count. For label 0 and
count 3 put the top two subset-rank bits first. For N>=16,
2^(3h−3)<binomial(N,3)<2^(3h−2) and
binomial(N,3)<3*2^(3h−4). The lower inequality follows
from (1−1/N)(1−2/N)>3/4 and the upper bounds from N^3/6.
Thus the rank width is 3h−2 and no valid rank starts 11.
Use exactly (label 0,count 3,11) as the balanced marker;
normal rank parsing reuses those bits. The marker costs
b+t+2 probes and b per read field. The ordinary full reserve
has at least bN+b+t+t bits, since count one needs h rank bits
and removes b payload bits. Hence the direct case fits.
Preserve reservations and every public slot offset.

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

## Canonical prefix bins on the selected coded-remainder head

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

Use widths 16 through 24, q36..39, q-b<=20 and rank at most
eight, under the same height, literal tail and complete caps.
Use subset-span counts for q36..40 and rank up to eight.
For eight higher-rank entries count by canonical span and
prefix length. A zero keeps the span; a one adds its column.
Count full span zero, or all completions if too few columns
remain. At rank deficit one use its dual zero subcube; at
deficit two use the three dual subcubes and subtract their
common pair intersection twice. The raw-count replay
regenerates these exact entries from the greedy chart. The
physical addresses, setup and charged reads are as before.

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

If the incumbent quote equals a through39 full-input head with
a literal short tail, offer t=12 through min(15,q-b) at its same
chart and width. Keep masks, raw and spectral fields, packets and
literal tail. Charge exact bin reservations and largest touched
headers. Require strict T under prior R and identical C.
Use the existing codec gate, setup and uniform view proof.


### Near-pure full heads through dimension forty-three

Use the same full-input, stripe-free head at q=40 through 43
and b=20 through 27 with q-b<=20 and a literal suffix of at
most 2^18 bits. Add the ordinary exact rank-nine chart to the
existing rank-at-most-eight menu, keeping distinct nonzero z.
Charge both q-bit masks, all replies, actual fields and headers,
and every literal residual bit. Select only strict whole T
improvements under previous C and actual R caps. All added
widths, dimensions and work are absolutely bounded.

Exact predecessor raw counts at q=39 through 41 and ranks
9 through 11 use the same generated columns. Reorder only
this counting recurrence, grouping columns by large zero
hyperplane cuts. Count selected spans by their canonical bases.
For deficit three, the number of deficient completions is
the sum of the seven dual zero-subcube sizes minus twice the
sum of their seven plane-intersection sizes plus eight times
the common intersection size. Indeed a final annihilator of
positive dimension k has respectively (1,0,0), (3,1,0) or
(7,7,1) lines, planes and whole three-space, and contribution
one in each case. A zero annihilator contributes zero. This
counts the same raw addresses without materializing their union.


### Coded remainders after full heads through dimension forty-three

For the same q40 through q43 heads also offer a true suffix
between 2^18 and the established coded suffix cap. Split its
actual words at one of the same five public suffix widths,
using direct or charged coded blocks through dimension 20
and paying all literal residual bits. Both full uniform masks
are projected to every suffix cube. Pay each state and reply
component, including its actual stripe, header and field costs.
Within all prior complete caps retain only strict T gains.
Use the same independent signed ring decoders. The bounded
additions preserve all stated envelopes and one-server views.


### Two larger dyadic cubes through dimension forty-three

Offer the actual binary partition at shared width 21,23,25
or 27, largest dimension 40 through 43 and q-b<=20. Require
exactly two cubes of dimensions at least 21 and at most seven
cubes altogether. Use a coded largest cube and each smaller
cube's existing eligible direct or compact mode. For q>=40
include the full rank-nine head offers. Each smaller cube
takes a projection of the two largest masks. Pay both largest
uploads and remove only the separate local uploads already
in head prices. Charge all fields, actual headers, states,
stripes, frames and literal residual bits. The usual exact
prefix comparison retains all prior complete ceilings and
requires strict T. Every added range is bounded.


### Rank-ten full-input heads in dimensions 44 and 45

Offer q44 width26 and q45 width27, rank ten, syndrome 511
and t=11 for a true tail of at most 2^18 bits. Greedy full-rank
columns supply the same signed full-input decoder. Count each
bin from the selected high-column span and every low choice.
Missing syndrome z means some selected-span dual selector a
has binary dot product a·z=1. Count the union of its zero subcubes. In codimension
three those four dual lines give six pair intersections and
all triples have the same intersection as the whole four-set.
Thus use singles minus pairs plus three times the common size.
Use one or two lines at smaller deficits, and ordinary exact
rank prefix recursion otherwise. Charge every nonempty bin
header. Both query masks, frame bits,
state and literal residual are charged. Select strict T inside
all preceding complete caps. The added ranges remain bounded.


### Coded remainders after the rank-ten full head

Also offer its actual remainder above 2^18 and below the
existing coded suffix cap. Its same five widths use true
word cubes through dimension 20, or direct bits. Pay all
actual suffix state, fields, stripe, frames and raw bits.
Project both fixed full masks for every smaller cube.
Require strict whole T under all prior caps. The separate
signed ring recoveries and bounded resource proofs apply.


### Two large dyadic cubes behind the rank-ten option

Use the actual binary partition at width26 with leading q44,
or width27 with leading q45. Require exactly two dimensions
at least 21 and at most seven cubes. The largest is the coded
rank-ten full head above. Lower cubes retain their exact
existing direct or compact modes. Both largest masks cover
all their low projections. Charge all real fields, stripes,
headers, frames and raw residual bits, removing only local
uploads already included in head prices. Require lower whole
T under all prior complete caps. All added work is bounded.


### Two further full rank-ten heads

Use widths 28 through 31 at q46 through q49, respectively,
syndrome 511, rank
ten and height b+11. The same exact dual union counts each
retained bin. Charge every header and both full masks with
the actual tail up to 2^18. Use only a whole probe saving
under the earlier whole wire and right-state caps. These
fixed options obey the same recovery and resource proof.


### Rank-eleven full heads

Offer widths 31 through 35 at q49 through q53 with rank
eleven, syndrome 1023, height b+11 and the same bounded
literal tail. For each bin filter the affine dual coset
a·z=1 by the annihilators of the selected high columns.
Each low coordinate either leaves the coset alone or
intersects it with that column's annihilator. Empty
cosets contribute zero. With a nonempty coset at the end
count one omission. At sizes one, two and four use the
exact short dual union. A bounded low slice uses the
literal union of its surviving zero subcubes. Reorder low columns
only for counts and cache bounded states. Apply the
same original physical address and signed correction
proofs, exact charge rules and strict whole probe gate.


### A taller alternate q53 syndrome

For the selected q53 rank-eleven offer also price z779
at h=b+13. Keep the rank, chart, masks, frames and true
tail. Compute actual omitted bins, exact reservations
and all touched headers with the same counts. Select a
strict whole probe saving inside both other caps.


### Rank twelve for the selected q53 head

Keep the true width and literal tail. Also price the full-rank
greedy chart at rank twelve, z2047 and h=b+11. Count actual raw
and omitted unions and keep exact masks, frames and packing.
Select only a strict complete probe reduction under prior C,R.

For the selected q53 rank12 plan try the smallest ordinary
label of minimum count. With B labels, count c and chosen
index l, at least Bc+l fields are ordinary, since preceding
labels have larger count. Only min(B,L−Bk+1) labels can
occur at the terminal cap k. Narrow only that prefix row
and its final Kraft contribution. Keep the balanced marker,
omitted frequencies, fields, signed decoder, frames, masks
and true tail. Charge real bin reserves and reached headers.
Select strict whole T under prior C,R.
