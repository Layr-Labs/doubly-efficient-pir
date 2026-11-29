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
