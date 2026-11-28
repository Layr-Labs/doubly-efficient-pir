# A padded width-fourteen zero stripe

Use only the displayed width-six rows and phases that select
a stripe head suffix of the form z\(s\)k or z\(s\)_\(a_g\)k. Set \(q=p-1\) and write the record index as \((u,h)\)
with \(u\) the lowest seven bits. The first 28 columns of \(L\),
from the lowest higher bit, are
\[
 (19,86,23,21,40,1,72,30,119,120,17,51,115,116,
    58,117,65,125,127,75,35,103,122,112,46,45,53,55);
\]
all other columns are zero. Entries are seven-bit vectors
represented by their least-bit-first integers.
For a stripe with gate parameter zero, skip the raw slot \(u=Lh\) in every high block. The exactly
127 eligible digits in each block give capacity
\(7(127/128)M\) bits. Fill the eligible positions in increasing
order. The client divides its digit ordinal by 127 to obtain
the high index and within-block eligible ordinal. Increment
that ordinal by one if it is at least the omitted \(Lh\).
The inverse subtracts one above the omitted slot. These
bounded local transformations and the evaluation of \(Lh\)
give addresses in \(O(\ell)\) bit work. Unfilled bits are zero.
The shared palette processes the original virtual digit
order and preserves every zero.

## Storage and exact repair

Let \(f\) now denote the recoded input. The map
\(T(u,h)=(u+Lh,h)\) is linear and is its own inverse. For \(g=f\circ T\) we have \(g(0,h)=0\) for all \(h\),
and \(\widehat g(t)=\widehat f(T^Tt)\).
For every high-frequency value \(h\),
\(\sum_{u\in\mathbb F_2^7}\widehat g(u,h)=2^7\widehat {g(0,\cdot)}(h)=0\).
The dot-product transpose is \(T^T(u,h)=(u,h+L^Tu)\), so it
fixes \((0,h)\). Reserve the first \(s\) of \(65536\) banks
given by the highest 16 bits of \(h\). In any reserved bank
omit the canonical field at \(u=0\) in each block. All other
fields stay canonical in original index order. There are
\(s\,2^{q-7-16}\) omitted fields, so the right state saves
\(14s\,2^{q-23}\) bits, or \(7s/2^{23}\) per \(M\).

For a selected omitted slot \((0,h)\), read all 127
other canonical fields \((u,h+L^T u)\) for \(u\ne0\),
and negate their sum modulo \(2^{14}-1\).
They are stored because all these low indices are nonzero.
If a field also occurs in the ordinary reply, charging both
reads is sufficient. All selected frequencies, including those
reconstructed, enter the right residue packets in public order.

For full rank the right chooses the least syndrome minimizing
the number of omitted slots in its coset. Over equal-size
cosets the number of omissions per term averages to \(s/2^{23}\).
Compute the counts by fixing the seven low bits to zero and
intersecting the high affine syndrome with the bank prefix.
The strict inequality on the 16 bank bits is the disjoint union
of at most 16 fixed-prefix patterns, each counted by binary
rank and consistency. This costs
\(2^d\operatorname{poly}(\ell)\) bit work for all syndromes.
Reading an omitted field costs \(127\cdot14\) probes instead
of its canonical 14. The main cube therefore has probe
price \(B=14+126\cdot14\,s/2^{23}\).
Use zero spectral bits when rank is deficient, as for other heads.

## Translation-uniform raw price for the first marker

For a nonzero functional \(\eta\) on \(\mathbb F_2^7\),
let \(P_\eta\) be the positions among the 35 relevant
columns of the map \((u,h)\mapsto u+Lh\) where its product
is one. These columns are the seven low unit vectors and
the 28 displayed high columns. Let \(X_\eta\) indicate that
all these positions are fixed in the raw subcube, meaning
all corresponding code bits are one. If no such indicator
is one, the images of the free columns span the codomain.
For every raw translation their image is then uniform; the
omitted marker occupies fraction \(1/128\) of that subcube.
If the span is deficient, at least one indicator is one.
Thus in every case the retained fraction is at most
\[
 W(c)=127/128+\tfrac1{128}\sum_{\eta\ne0}X_\eta.
\]
For independent fair initial columns, tilting by raw subcube
volume gives a factor \(1/3\) for every required code bit
equal to one. The moment numerator is
\[
 \sum_{\eta\ne0}3^{35-|P_\eta|}=361215310437.
\]
Set \(\gamma=361215310437/3^{35}\); the raw price is
\(A=14(127+\gamma)/128\).
In conditional minimization a required bit fixed to zero makes its
indicator vanish, while an unassigned required one multiplies its
ordinary volume expectation by \(1/3\).
The unweighted volume bound follows from \(W(c)\ge127/128\).
Each stripe tuple uses \(j=1,e=1\) and satisfies
\[
 (128/127)^2 4(4/3)^2(3/4)^{38}<1.
\]
This strict guard establishes injectivity and bounds the work of
enumerating the unweighted subcubes before skipping the vacancies.

## Additional gated zero

The optional gate parameter \(a_g\) is an integer in \([0,64]\).
In a high block also skip the raw slot \(u=Lh+1\) exactly
when the six-bit integer \(Gh<a_g\), where the first 28
columns of \(G\) in the same order are
\[
 (9,6,35,28,9,40,44,28,52,36,1,57,40,16,54,0,4,39,
  14,13,25,12,9,42,60,45,8,31).
\]
The remaining columns of \(G\) are zero. The two omissions
are distinct. The first marker still forces \(g(0,h)=0\),
and the entire right storage and repair rule stays as displayed.

The high map \(G\) has rank six, so over each aligned period
of \(2^{28}\) blocks exactly \(a_g2^{22}\) second slots are
omitted. The capacity is
\[
 7\bigl(1-(1+a_g/64)/128\bigr)M.
\]
For ordinal lookup divide by the fixed eligible-digit count
\(127\cdot2^{28}-a_g2^{22}\) in one period. Within a period,
the eligible count below block \(b\) is \(127b\) minus the
count of indices \(h<b\) with \(Gh<a_g\). Decompose each
strict binary bound into the disjoint fixed prefixes whose
first differing bit is zero when that of the bound is one.
For each pair of prefixes count the simultaneous linear
equations on the 28 bits by rank and consistency. At most
28 binary search steps locate the block from the ordinal,
and one skips the one or two omitted low slots in sorted
order. The inverse uses the same prefix count and the number
of earlier omitted low slots. The work within a period is
bounded by an absolute constant, and arithmetic on the
period quotient takes \(O(\ell)\) bit work. Setup and the
raw responders use the same direct marker and gate tests.

For a set bit in the six-bit expansion of \(a_g<64\), let
\(b\) be its position counted from the most significant bit
starting at one. Its fixed gate prefix of length \(b\)
gives one affine cylinder below
the threshold. Inside the second omitted slot its density is
\(\delta_b=2^{-7-b}\). The first marker is a cylinder with
\(b=0\) and \(\delta_0=1/128\). For each used \(b\) consider the
joint map of the seven marker bits and the first \(b\) gate
bits, including the seven low units and the 28 high columns.
It has full rank. For a nonzero functional \(\eta\) on this
codomain, let \(X_{b,\eta}\) indicate that every position in
its support is fixed. Whenever all these indicators vanish,
every translate of the free cube has exact fraction
\(\delta_b\) in that cylinder. Otherwise the quantity
\(\delta_b(1-\sum_\eta X_{b,\eta})\) is a nonpositive lower
bound on the omitted fraction. All cylinders are disjoint,
so a translation-uniform upper weight is
\[
 W=1-\sum_b\delta_b+
       \sum_b\delta_b\sum_{\eta\ne0}X_{b,\eta}.
\]
Here the index list includes zero for the first marker and
includes the positions of the set bits of \(a_g\). For \(a_g=64\)
the second slot contributes a second copy with \(b=0\).
The minimum \(W\) is at least \(63/64\), giving the common
injectivity guard \((64/63)^2 4(4/3)^2(3/4)^{38}<1\).
Conditional expectations of all indicators are evaluated
by the same volume tilt of \(1/3\) per required bit.
The exact moment numerators with denominator \(3^{35}\)
in order of \(b=0,\ldots,6\) are
\[
 (361215310437,1680516726885,6506201301093,12387101268069,
    32000098232421,97422028269669,173506429413477).
\]
Each is the sum of \(3^{35-|P_{b,\eta}|}\) over all nonzero
functionals of the specified joint map. Write \(\gamma_b\)
for the corresponding ratio. The raw probe price is
\(A=14(1-\sum_b\delta_b(1-\gamma_b))\). This is also the
unpacked reply price. The selected reply uses the smaller
of that price and the public packed-reply bound in
analytic-six-width.md.
