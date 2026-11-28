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
high block has 126 or 127 eligible positions. The joint map
\((L,G)\) has rank 11, as certified below, so the eligible
capacity is \(7[1-(1+k/16)/128]M\).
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

For \(k=0\) put \(J=L\); for \(k>0\) put \(J=(L,G)\).
Set \(\delta=(1+k/16)/128\). For a nonzero functional \(\eta\)
on the image dimension of \(J\), define \(P_\eta\) as the
positions of the 28 high columns with odd \(\eta\)-product.
Let \(X_\eta\) indicate that all those positions are fixed
in the raw subcube, meaning all corresponding code bits are one.
If no \(X_\eta\) is one, the images of the free high coordinates
span the full seven- or eleven-dimensional space.
For each fixed setting of the low coordinates, the first
marker is then encountered with probability \(1/128\).
In the eleven-dimensional case the second marker has the
independent gate of probability \(k/16\), and it differs from the
first marker, so the additional exclusion is \(k/(16\cdot128)\).
These statements hold in every translated subcube.
A valid upper weight for its retained fraction is
\[
 W(c)=1-\delta+\delta\sum_{\eta\ne0} X_\eta .
\]
For each nonzero outer message the initial fair independent code
bits, tilted by subcube volume, give a factor \(1/3\) per required
one. Hence the expected weighted volume relative to \((3/2)^q\)
is at most \(1-\delta(1-\gamma_k)\), where \(\gamma_k\)
is the corresponding exact sum of \(3^{-|P_\eta|}\).
Enumerating the nonzero functionals gives respectively
\[
 \sum_{\eta\ne0}3^{28-|P_\eta|}
  =3478653135 \quad\text{and}\quad 285178872015.
\]
The first is below \(3^{28}/100\) and the second below \(3^{28}/80\).
Both rank assertions follow because a zero-weight functional would
already contribute \(3^{28}\).
Use \(A=14[1-\delta(1-\gamma_k)]\) for the striped main cube,
with \(\gamma_0=3478653135/3^{28}\) and
\(\gamma_k=285178872015/3^{28}\) for \(k>0\).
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
