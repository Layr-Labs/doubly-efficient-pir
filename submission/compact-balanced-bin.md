# A raw full bin marked in unused subset-rank bits

Consider a public width b and ranked bin height h=b+t with b≥2 and
t≥2. Let B=2^b and N=2^h. The retained size s is public. For partial
bins keep the previous format and its pigeonhole bound. For a full
bin keep the same normal format when some ordinary label appears at
most k=2^t−1 times. If no ordinary label does, each of the B labels
appears at least 2^t times. The total bin length is exactly B·2^t.
Therefore all ordinary labels appear exactly 2^t times and the
sentinel never occurs. Such a full bin can store all its ordinary
payload directly in bN bits.

In a full bin, use the existing b label bits and t count bits. For
normal label 0 and count 3, serialize the highest two subset-rank
bits first and then the remaining rank bits. Set
w=ceil(log2 binomial(N,3)). For N=2^h≥16,

    2^(3h−3) < binomial(N,3) < 2^(3h−2)
    binomial(N,3) < 3·2^(3h−4).

The first lower bound follows by substituting N≥16 into
(1−1/N)(1−2/N)>3/4. Both upper bounds follow from
binomial(N,3)<N³/6. Thus w=3h−2, and no valid rank begins
with its two most significant bits both one. Encode the direct
full-bin case as label 0, count 3, those two one bits, and the bN
ordinary payload bits. Decode the marker by reading just those
two bits after the label and count. An ordinary rank parse reuses
those bits when reading the rest, so its actual read debit is
unchanged. The direct case reads only b+t+2 header bits and one
ordinary b-bit field per requested position, within the original
maximum debit and per-field bounds.

The existing fixed reservation for a full bin contains at least
bN+b+t+t bits. To see this, consider count one in the original
reservation maximum. Its position rank takes h bits and replaces one
b-bit payload, increasing the reserve by h−b=t. Hence the direct
case fits since t≥2. Every normal branch has the original slot
length. Exact right allocation, public bin starts and canonical
residues are preserved. Only the local header parsing of that
one full-bin pair and its reserved marker differ.

Apply this codec to the complete span-counted head with the actual raw
tail. Use widths 15, 16, 18 or 20 and head dimensions 31 through 35 with
0 ≤ q−b−11 ≤ 9. Keep the existing deterministic rank and prefix ranges
for those heads. Offer ranked heights b+t with max(2,q−b−9)≤t≤11.
The genuine tail is still charged in full and both q-bit masks are
unchanged. Use the original head data in the transform, read raw
corrections from the actual head, and apply the original full-rank coset
or deficient raw decoder. The exact omitted fields, span-counted bin
sizes, header debit, and actual right-state reservations continue to use
the actual input-independent chart.

If the old head quote for a given chart and height is (T,C,R), subtract
the genuine raw stripe of b·2^(q−b−t) bits from both T and C and add
every genuine remaining tail bit to both. R remains the actual old head
reservation. Each new whole quote must fit the preceding complete probe,
communication and right-state caps, with the earlier whole protocol on
ties. This uses a fixed finite menu. The same complete time accounting,
privacy and correctness proofs apply to the selected protocol.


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


### A coded remainder after an extra-width full input head

For the same extra-width full head, also admit a true remainder of more
than 2^18 bits below the existing coded-suffix length cap in composition.md.
Use the five existing suffix widths and dimension-at-most-20 dyadic cubes,
with each allowed compact or direct suffix choice and its literal tail.
All suffix queries are projections of the full head masks. Sum the actual
whole probe, wire and persistent right sizes, including real suffix
metadata and every final bit. Exact nondominated additive prefixes and
the old complete quote govern selection. Switch only on strict T within
both complete C and actual right R. The fixed menu uses the earlier shared-mask recovery proof.


### Two larger cubes in one complete dyadic partition

Consider widths 17, 19 and 21 across the full word quotient,
including its actual raw remainder. Require a highest dimension
q from 31 to 35 with q-b<=20, exactly two cube dimensions at
least 21, and at most seven cubes total. The largest cube must
be coded. Every cube of dimension above 20 can use its raw
reply or the existing full-input span-counted prefix layout
when its dimension exceeds b by at least two. Smaller cubes
use the previous local modes and their actual stripe charges.

The new plan pays both q-bit masks once. Remove component upload
quotes from the larger cube prices and use their full-input
probe and field charges. Small component prices already exclude
uploads. The actual fixed tail costs one raw probe and one wire
bit per bit. Use the shared mask projections and signed or raw
recovery on each component. Offsets, width and component choices
are public. Thus exact correctness and uniform view marginals
hold jointly for every target.

Start the additive prefix enumeration with the true tail and
both uploads. Every completion has the same future increments
from two prefixes at the same position, so Pareto pruning is
safe. Compare the complete sum within all three prior caps,
with strict improvement in T required. Store the full input at
the raw role and the selected exact bit arrays at the right.
All options are bounded independently of n.


### Two full-input cubes at different widths

Also try a first full head at width 17, 19 or 21 and dimension
q0 from 31 through 35. From its actual remainder take a second
full cube at a distinct width 15 through 24 with dimension
25<=q1<=q0. Require qj-bj<=20 for both and keep the actual final
0 to 2^18 raw bits. Both cubes use the charged full-input prefix
bin menus and valid signed charts. Otherwise keep the old plan.

Query the first cube at the full q0-bit masks and the second at
their q1-coordinate projections. Use separate odd rings for their
actual word widths. Neither decoding identity mixes rings.
Replace the second cube's upload term by its projection, so the
complete wire is C0+C1-2q1 plus all residual raw bits. Probes are
T0+T1 plus those bits and the physical right size is R0+R1.
A raw target uses zero displacement. The public complete guard
requires strict T and both prior C and R. All new loops are bounded.


### A coded remainder after both independent widths

When the same two full cubes leave real input above 2^18 bits
within the earlier coded suffix cap, use the established five
suffix width choices and exact local modes through dimension 20.
All three layouts project the first full mask pair. The two
head charges combine as before, and the suffix price contains
all its probes, packets, state bits and actual raw remainder.
At a fixed pair of heads each continuation adds the same cost
to every head quote. Keep its nondominated pairs and admissible
suffix prefixes under the prior complete caps. Reject every
sum outside those caps and switch only for strictly lower T.
Each actual component decodes at its own width with the earlier
signed or raw proof. The shared masks stay uniform.
