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

Apply this to bounded pure cubes for dimensions 15 through 23 and
widths 6 through 12, with width at least 8 above dimension 20. Use
the verified rank charts offered at these dimensions, including the
medium adaptive charts and the larger pure chart menu, at ranked
heights t=2 through min(15,q−b). Use the real input spectrum and
the ordinary unzeroed raw corrections exactly as in the prior
partial-bin option. For an adaptive chart use its existing actual
syndrome choice and safe omissions. Full and partial bins now both
accept the full input spectrum. Therefore the same price as the
previous zeroed transform loses the b·2^(q−h)-bit raw stripe on
both probes and wire while the actual right allocation stays the
same. All ranked header and field reads, real frames, and both
masked uploads are charged. The preceding whole plan is retained
unless a new exact quote is lexicographically smaller and no
higher than any of the three preceding complete resource caps.
All ranges are fixed and old algorithms and accounting apply
to each full rank, deficiency and marginal privacy branch.
