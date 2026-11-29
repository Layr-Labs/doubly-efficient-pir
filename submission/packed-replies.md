# Residue packet encoding

For an odd modulus \(Q>1\) and a packet of \(r\) canonical
residues \(a_0,\ldots,a_{r-1}\), encode
\(\sum_{i=0}^{r-1}a_iQ^i\) in
\(b_r=\lceil\log_2(Q^r)\rceil\) bits, including leading zeros.
Repeated quotient and remainder by \(Q\) recovers all entries.
The fixed width \(b_r\) equals the bit length of \(Q^r-1\).

At \(p\ge38\), a raw list splits into complete packets of size \(g\)
and at most one shorter packet. The public list and masks give the
boundaries. A list of \(L\) residues costs at most \(L\pi_g(Q)+1\),
since the last packet costs at most its length times \(\log_2Q\)
plus one. This covers empty lists. The rounding bit divided by
\(M^\theta\) is at most \(1/3^{19}\); adding \(2/3^{19}\) to the
coefficient of \(\sqrt t\ge1/2\) pays it.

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

The widths and packet sizes are absolute constants. Concatenate by
multiplying the later rank by \(Q\) to the earlier length and adding
the earlier rank. Quotient and remainder reverse this operation.
The bounded arithmetic adds constant bit work per residue to the
\(O(\ell)\) addressing work, with no precomputed packet table.
