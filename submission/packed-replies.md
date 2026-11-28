# Residue packet encoding

For an odd modulus \(Q>1\) and a packet of \(r\) canonical
residues \(a_0,\ldots,a_{r-1}\), encode
\(\sum_{i=0}^{r-1}a_iQ^i\) in
\(b_r=\lceil\log_2(Q^r)\rceil\) bits, including leading zeros.
Repeated quotient and remainder by \(Q\) recovers all entries.
The fixed width \(b_r\) equals the bit length of \(Q^r-1\).

Let \(M=2^p\) be the leading scale, with \(p\ge38\), and
\(t=4^{d_0}3^p/4^p\in(1/4,1]\). Leave all reads, rank
correction and residue reconstruction as in the parent.
For an odd-modulus raw residue cube, partition its exact
reply list into complete packets of a fixed maximum size
\(g\), followed by a final shorter packet if needed.
The receiver knows the list length and partition from
the public address generator and the query masks.

For a list of \(L\) residues, the complete packets cost
their number of residues times \(\pi_g(Q)\).
The last packet costs at most its number times
\(\log_2Q\), plus one bit. Thus the aggregate length is
at most \(L\pi_g(Q)+1\), for every \(L\) including zero,
and no multiplicative allowance of \(1/g\) per residue
is needed. There is at most one such rounding bit per
packed raw cube. In the group bill normalized by \(M^\theta\),
the rounding charge is at most \(1/3^{19}\). Add
\(2/3^{19}\) to the affine coefficient of \(\sqrt t\),
which pays this charge uniformly since \(\sqrt t\ge1/2\).

For width-\(w\) Mersenne main cubes use \(g=131072\).
For ordinary unstriped main cubes the bound on the number
of raw residues is their full raw list cardinality.
For striped raw cubes it is the number of retained raw
positions, estimated by the exact translation-uniform
stripe weight. Therefore use the same raw counting
bound for probes and replies, with per-residue prices
\(w\) and \(\pi_g(2^w-1)\) respectively, and charge one
additional rounding bit only in the reply. Vacancies
are omitted on the same public order as before. An
unpacked option retains its original reply width and
has no rounding charge.

For ordinary index, individual-label, and joint dictionary
raw cubes use packet sizes 32768, 16384, and 8192,
respectively. Choose between packet and ordinary raw
encoding according to the smaller certified reply price,
using only public parameters. The option of sending raw
fields bounds every comparison even if the extra rounding
would outweigh a packet's savings.

For the growing right canonical, ranked, main and index
cubes, take complete packets of \(2^{\min(17,31-J-e)}\)
entries at offset \(J\) and dimension \(d=d_0+e\).
Here \(q-d=\lceil\theta p\rceil-J-e\) is an integer and
\((527/665)38>30\), so \(q-d\ge31-J-e\).
For the joint dictionary cube use \(2^{\min(10,31-J-g)}\)
entries with its own offset \(J\) and dimension \(d_0+g\).
These packet sizes divide the respective full coset lengths. Right packets never require the
separate trailing allowance. The finite-tier packet
rules are unchanged.

All sizes and field widths here are absolute constants.
Accumulation and extraction use bounded-width integer
arithmetic within each packet. One may recursively merge
two consecutive parts by multiplying the later rank by
\(Q\) raised to the earlier part length and adding the
earlier rank. Quotient and remainder by that power split
it back into the two parts. These operations add bounded
bit work per residue, in addition to addressing cost
\(O(\ell)\), without a precomputed packet table.
