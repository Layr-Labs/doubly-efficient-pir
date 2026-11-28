# A padded width-fourteen zero stripe

Use only the displayed width-six rows and phases that select
\(z_s\). Set \(q=p-1\) and write the record index as \((u,h)\)
with \(u\) the lowest seven bits. The first 28 columns of \(L\),
from the lowest higher bit, are
\[
 (19,86,23,21,40,1,72,30,119,120,17,51,115,116,
    58,117,65,125,127,75,35,103,122,112,46,45,53,55);
\]
all other columns are zero. Entries are seven-bit vectors
represented by their least-bit-first integers.
Skip the raw slot \(u=Lh\) in every high block. The exactly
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

## Translation-uniform raw price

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
