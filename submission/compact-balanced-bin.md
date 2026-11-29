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

For its dimension-31 through dimension-35 full-input head, also
price heights h=b+t with t in {12,13,14,15} and h<=q.
Keep the selected chart, true input spectrum and literal omission set.
Only the public bin partition changes, with its exact span-derived
shape histogram and canonical prefix gate. A full query selects the
same affine set of right frequencies. Its bin projection visits at
most 2^(q-d-h+r) bins, where r is the rank of the public low columns.
The sum of that many largest charged shape debits bounds headers, and
all original payload probes are charged. The true full-input quote
has no raw stripe. Use a taller height only with a strictly smaller
complete probe quote and within the preceding exact right allocation.
The true coded suffix and both full masks are outside this replacement,
with the same payload and wire. An accepted height reduces the whole
probe quote, keeps the n-bit physical limits, and preserves the six
asymptotic bounds since the additional height range is absolute.


### Extra record widths close to a pure large cube

Offer a complete full-input head of width 11, 12, 13, 14, 17, 19,
21, 22, 23 or 24 when its dimension q lies from 31 through 35,
q-b<=20, and the actual remaining bit count lies from 0 to 2^18.
Use the same charts, rank menu and prefix-bin gate at height
b+min(11,q-b). The full-input quote charges both q-bit masks and
all addressed data. Charge one raw probe and reply bit for each
actual tail bit. A tail target uses zero displacement and the
same uniform marginal. The right state is the head's binary
array. Switch only for a strict complete probe reduction within
both prior complete wire and physical right prices. The added
dimensions, widths and true tail range are bounded.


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

The same rank-at-most-eight full heads at dimensions 36 through 39
may have an actual remainder above 2^18 within the existing coded
suffix cap. Use its five suffix widths and exact direct or coded
local modes through dimension 20. Its masks are projections of the
true full head masks. The head uses the same full-input prefix bins,
with no raw stripe. Charge every smaller field, header, frame and
residual bit. The admissible nondominated prefixes add the same
continuation costs. Require the combined complete T to decrease
strictly while C and actual right size satisfy all prior caps.
The finite head and suffix ranges retain the exact resource proof.


### Two full-input dyadic cubes through dimension thirty-nine

Try the actual binary cube partition at common width 17, 19, 21
or 23 when the largest cube has q from 36 through 39, q-b<=20,
exactly two dimensions at least 21 and at most seven cubes.
Require the largest cube to be coded. Smaller cubes may use direct
raw replies or their established exact compact modes. Large cubes
use the full-input head menu when their dimension exceeds b by
at least two. Every genuine field, header, local stripe and raw
bit is charged. Pay both masks at the largest q and remove only
the local upload terms of full-input prices, since lower masks are
their projections. Compare the exact additive nondominated prefixes
under all prior complete caps and require strict T. Actual local
widths and ranges are bounded, so the signed recovery, privacy
and bit-operation proof remains valid.


### Independently sized full-input cubes through dimension thirty-nine

Try b0 in {17,19,21,23} for the largest fitting first cube
of dimensions 36 through 39. From its true remainder take
the largest fitting full cube at a distinct width b1 in
15 through 24. Require 25<=q1<=q0, qj-bj<=20, and at most
2^18 actual final raw bits. Both heads use the charged exact
span and prefix-bin menus and decode in their respective rings.
Use only the q1 projections of the q0-bit masks on the second
cube. Sum probes and actual right bits, subtract exactly the
second cube's two q1-bit uploads from its communication, and
charge all real raw tail bits to T and C. Each component's
signed recovery is unchanged. Require strict T within the
prior whole T, C and R caps. All added cases are bounded.


### Coded remainders after two through39 full heads

Keep the two actual heads at their respective widths and largest
mask dimension. Also offer a coded final remainder above 2^18
and below the existing suffix cap. Split that true remainder into
the same five bounded suffix widths' actual word blocks and literal
residual. Each uses a projection of the first head's two uniform
masks. Charge every field, stripe, metadata bit, frame and literal
bit at its actual width and dimension, with no duplicated uploads. Compare the
nondominated exact head and suffix costs under all prior complete
ceilings and require strict T. The true state concatenates every
disjoint right piece, and the raw role still stores the input verbatim.
The bounded ranges use the same signed recovery in each separate ring.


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

Offer widths 31 through 33 at q49 through q51 with rank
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


### A taller alternate q51 syndrome

For the selected q51 rank-eleven offer also price z892
at h=b+13. Keep the rank, chart, masks, frames and true
tail. Compute actual omitted bins, exact reservations
and all touched headers with the same counts. Select a
strict whole probe saving inside both other caps.
