# A padded width-fourteen zero stripe

Use only the displayed width-six remainder row that selects
\(z_s\). Set \(q=p-1\), and write the \(q\)-bit record index
as \((u,h)\) with \(u\) the lowest seven bits. Since \(p\ge38\),
there are at least 30 higher bits. Define
\[
 T(u,h)=(u+Lh,h)
\]
over \(\mathbb F_2\). The first 28 columns of \(L\), from the
lowest higher bit, are
\[
 (19,86,23,21,40,1,72,30,119,120,17,51,115,116,
    58,117,65,125,127,75,35,103,122,112,46,45,53,55);
\]
all other columns are zero. Entries are seven-bit binary vectors
represented by their least-bit-first integers. Skip the single
raw slot \(u=Lh\) in each high block. In every high block the
other 127 positions are eligible. Their addresses and inverse
ranks follow from comparing to the single missing ordinal.
Fill the real input in increasing eligible index order, with
public zeros at every remaining bit position. The eligible
capacity is \(7(127/128)M\). The shared palette processing
operates on the original virtual index order, including its zeros.
Recoding only decreases a digit, hence preserves these zeros.

## Storage and exact repair

Let \(f\) now denote the recoded input. The linear map \(T\) is its
own inverse. For \(g=f\circ T\) we have \(g(0,h)=0\) for all \(h\),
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
reconstructed, are sent as canonical 14-bit values.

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
price \(B=14+126\cdot14\,s/2^{23}\) and reply price \(B'=14\).
Use zero spectral bits when rank is deficient, as for other heads.

## Translation-uniform raw price

For a nonzero seven-bit functional \(\eta\), define \(P_\eta\)
as the positions of the 28 high columns with odd
\(\eta\)-product. For a raw subcube with mask \(c(a)\), let
\(X_\eta\) indicate that all those positions are fixed
rather than free, equivalently all its indicated code bits are one.
If no \(X_\eta\) is one, the images of free high coordinates
span the full seven-dimensional space. On any translation
of the subcube, for each fixed setting of the low coordinates
the stripe marker is then uniform on all 128 values.
The retained fraction is \(127/128\). In general a valid
upper weight is
\[
 W(c)=127/128 + (1/128)\sum_{\eta\ne0} X_\eta .
\]
For each nonzero outer message the unassigned generator columns
initially produce independent fair bits. Weighting by the ordinary
subcube volume makes each indicated one bit contribute a
relative factor \(1/3\). Thus the expected weighted volume
relative to \((3/2)^q\) is
\[
 127/128+(1/128)\sum_{\eta\ne0}3^{-|P_\eta|}
 \ \le\ 1-99/12800.
\]
For the displayed columns, enumerating the 127 nonzero functionals
gives \(\sum_\eta3^{28-|P_\eta|}=3478653135\), and
\(100\cdot3478653135<3^{28}\).
The initial raw price is therefore \(A=14(1-99/12800)\).
During conditional minimization an affected required bit already
fixed to zero makes its indicator contribution vanish.
A required bit still unassigned contributes the extra \(1/3\)
relative to its ordinary volume expectation. This computes the
same two conditional means per message as in proof.md.
The unweighted volume is bounded by the achieved weighted
volume times \(128/127\). The sole stripe tuple has \(j=1,e=1\);
indeed \((128/127)^2 4(4/3)^2(3/4)^{38}<1\), so its
unweighted volume guard is strict. This also ensures enumerating
the unweighted raw positions then skipping vacancies has the same
charged order of work. All raw slots stored and all right repairs
are determined by public geometry and the received local mask.
