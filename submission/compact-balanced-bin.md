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

This variant replaces only the full-input head of the last combined
layout in composition.md, after making that same public selection.
The finite bounds on head dimension, bin height, and width still apply.
Fix a nonempty bin with L retained fields, alphabet size B=2^b and
public power-of-two full length 2^(b+t). A short bin L<B retains
its previous format. Else take cap cmax=floor(L/B) minus one for a
full bin, as in the preceding balanced-bin format. In the balanced
case with no eligible ordinary label, use the previous raw marker
semantics. Let m be one for a full bin and zero for a partial bin.

For an ordinary label and c positions there are B binom(L,c)
possible pairs. Put A_0=m and
A_(c+1)=B(A_c+B binom(L,c)). Assign these pairs consecutive
integers starting at A_c, using the label as the major index
and the position colex rank as the minor index. The optional
marker is integer zero at the first length. Use most significant
bit first for prefixes of length d+bc, with
d=ceil(log2(A_cmax+B binom(L,cmax)))-b cmax.
The bound at the longest length ensures every earlier integer
fits its own length. At each next length all descendants of
previous prefixes occupy the interval below A_(c+1), so the
new prefixes are disjoint and prefix-free. This is exact
Kraft accounting with integer products and comparisons.

To parse, read d bits, resolve the marker if present, then check
the current count interval. Read the next b bits only when the
current interval fails. A success gives the label and subset rank
by quotient and remainder; unrank the positions as before.
The probe debit is at most d+b cmax; once the header is cached,
the next addressed payload field uses the unchanged b-bit
decoder. Each omitted-label occurrence saves one b-bit digit,
so every ordinary bin has exact length bL+d. The raw marker
likewise uses d bits followed by exactly bL payload bits. Every
bin's starting offset is public. Empty bins have zero length.

Use this codec only when its reservation and maximum header
debit are each bounded by the previous shape's values and at
least one strictly improves. The shape depends only on the
public omitted set. The span histogram gives the exact
new state size and the sum of the largest touched header
debits gives the new complete probe bound. Each individual
shape debit is no greater than its prior debit, hence the
sorted-sum bound cannot increase. The underlying residue replies,
frames, actual residual bits, raw subcubes and masks are identical.
Therefore C is unchanged, and right size stays within its
preceding at-most-n bound. Setup and lookup use integer
arithmetic and charged addressed work as before. The rank
coefficients, counters and loops have fixed finite limits on
this route, and no extra metadata persists. The asymptotic
probe and bit-work bounds therefore persist.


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

Apply the same near-pure head test at dimensions 36 through 39
with widths 16 through 24 and q-b<=20. Keep generated full ranks
at most eight. Reuse the same bin height, exact shape accounting
and true tail limit. Require strict complete T and the earlier C
and physical right caps. The suffix consists only of the actual
raw bits. All these dimensions and widths are absolute.

In the earlier exact head price, count distinct raw offsets for
q=36 through 40 and d<=8 by the same span distribution as in
dimensions 25 through 35. Each mask contributes to its spanned
column set, and it belongs to the raw union exactly when this
span is proper. This gives the identical count without explicitly
materializing the raw set during pricing. The actual addresses
and all setup and online charges follow the prior proof.


For eight rank-nine and rank-ten prices, count the raw union
by memoizing the prefix length and canonical selected span.
A zero bit keeps the span and a one bit adjoins its column.
Sum the two counts. Full span contributes zero. If the rank
deficit exceeds the remaining positions all completions are raw.

An annihilator of dimension one gives one zero-position subcube.
In dimension two three such subcubes share the same pairwise
intersection. Add their cardinalities and subtract it twice.
The raw-count flag regenerates the eight exact values in replay.py
from the greedy columns. The stored bits and addressed reads use
the previous proof. This finite count preserves all envelopes.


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

Use width28 at q46 or width29 at q47, syndrome 511, rank
ten and height b+11. The same exact dual union counts each
retained bin. Charge every header and both full masks with
the actual tail up to 2^18. Use only a whole probe saving
under the earlier whole wire and right-state caps. These
two fixed options obey the same recovery and resource proof.


### Coded remainders behind both larger rank-ten heads

Also try the established actual coded suffix behind width28
q46 or width29 q47. Keep its five widths and full charges,
one pair of largest masks, and all whole caps. Its size
must exceed 2^18 and fit the same coded suffix limit.


### Actual dyadic cubes behind the larger rank-ten heads

Use same-width binary cubes at b28 with leading q46 or
b29 with leading q47. Price exactly two large components
(q>=21) and at most seven actual cubes. Also offer rank
ten, same syndrome and height b+11 at b28 q44 or b29 q45.
Keep actual lower-cube modes and literal residual. Use a
single pair of full masks and charge every genuine field,
header, frame and state bit. Require strict whole probes
under all former complete caps.
