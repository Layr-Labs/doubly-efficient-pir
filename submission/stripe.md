# A padded width-fourteen zero stripe

Use only a displayed width-six remainder row that selects
\(z_{k,s}\). Set \(q=p-1\), and write the \(q\)-bit record index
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
represented by their least-bit-first integers. Skip the raw slot \(u=Lh\) in every high block.
When \(k>0\), also skip \(u=Lh+5\) in that block if
\(Gh<k\), where the numeric four-bit map \(G\) has columns
\[
 (2,1,8,7,2,10,11,7,13,9,0,14,10,4,13,0,1,9,
    3,3,6,3,2,10,15,11,2,7)
\]
at the same first 28 high coordinates, and zero columns elsewhere.
The two markers are distinct because \(5\ne0\), and each
high block has 126 or 127 eligible positions. The joint map \((L,G)\) on the 28 high columns has rank 11.
For its nonzero functional products the sum of \(3^{28-\mathrm{wt}}\)
is 285178872015, strictly below \(3^{28}\), so none has zero
weight. Thus the eligible capacity is \(7[1-(1+k/16)/128]M\).
Fill the real bits in increasing eligible order.
Whole high periods of \(2^{28}\) blocks use their
fixed eligible count; in the last partial period,
decompose the high-index prefix into at most 28 binary
fixed-prefix cylinders and count the \(Gh<k\) condition
by binary elimination on each of its at most 16 values.
Within a block simply subtract its preceding missing ordinals.
This gives the address with \(O(\ell)\) bit work (the linear
tests have bounded dimension). The client can invert once by
division by the fixed eligible period count and binary search
inside that bounded period. All remaining virtual positions are zero.
The combinadic palette processing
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

For the first marker use the map \(u+Lh\) from the seven low
and 28 specified high coordinates to \(\mathbb F_2^7\).
For the second use \((u+Lh,Gh)\) into \(\mathbb F_2^{11}\).
The low columns are the seven unit vectors, with zero entries
in the extra four coordinates of the second map.
For each map and nonzero functional \(\eta\) on its codomain,
let \(P_\eta\) contain all positions of the 35 relevant columns
on which the functional is one. Let \(X_\eta\) indicate that
all positions in \(P_\eta\) are fixed in the raw subcube.
These are the positions where the corresponding code bits
are all one. If no indicator is one for a map, then its
free columns span the entire codomain. Its image in any
translated subcube is uniform on that codomain.
Thus the first marker removes fraction \(\delta_0=1/128\)
in that case. The second removes fraction
\(\delta_1=k/2048\) when its own free columns span the
codomain. The target image for the second marker is
\(\{5\}\times\{0,\ldots,k-1\}\). The two markers are disjoint.

Writing \(X^0,X^1\) for the two indicator families, an upper
weight for the retained fraction under every translation is
\[
 W(c)=1-\delta_0-\delta_1+
      \delta_0\sum_{\eta\ne0}X^0_\eta+
      \delta_1\sum_{\eta\ne0}X^1_\eta.
\]
When a rank test fails, its sum is at least one and no
saving for its marker is required. When \(k=0\) the second
term has coefficient zero. For an independent fair initial
column, tilting by raw subcube volume makes the probability
of a required code bit equal to one be \(1/3\).
Define \(\gamma_j=\sum_{\eta\ne0}3^{-|P_\eta^j|}\).
The following numerators over \(3^{35}\) reproduce the
weight sums, including the seven low columns:
\[
 3^{35}\gamma_0=361215310437,\qquad
 3^{35}\gamma_1=32000098232421.
\]
Equivalently enumerate \(1\le\eta<2^7\) or \(2^{11}\),
and subtract from 35 its low-seven Hamming weight and the
number of odd products with the relevant 28 high columns.
Use
\[
 A=14[1-\delta_0(1-\gamma_0)-\delta_1(1-\gamma_1)]
\]
as the weighted raw price of this cube.
In conditional minimization a required bit fixed to zero makes its
indicator vanish, while an unassigned required one multiplies its
ordinary volume expectation by \(1/3\).
The unweighted volume bound follows from \(W(c)\ge126/128\).
Each stripe tuple uses \(j=1,e=1\) and satisfies
\[
 (128/126)^2 4(4/3)^2(3/4)^{38}<1.
\]
This strict guard establishes injectivity and bounds the work of
enumerating the unweighted subcubes before skipping the vacancies.
The right repairs described above still use only the first, always
zero marker. They do not require any extra stored value for the
second marker, or any auxiliary count in the right syndrome choice.
