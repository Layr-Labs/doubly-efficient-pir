# Residue packet encoding

For an odd modulus \(Q>1\) and a packet of \(r\) canonical
residues \(a_0,\ldots,a_{r-1}\), encode
\(\sum_{i=0}^{r-1}a_iQ^i\) in
\(b_r=\lceil\log_2(Q^r)\rceil\) bits, including leading zeros.
Repeated quotient and remainder by \(Q\) recovers all entries.
The fixed width \(b_r\) equals the bit length of \(Q^r-1\).

For a full right rank there are \(2^{q-d}\) selected values.
Each growing right reply partitions these values in their
prescribed order into complete packets. The packet length is
16384 for ordinary canonical or ranked heads, main Mersenne
heads including the striped ones, index cubes and individual
label cubes. For a joint dictionary rank cube the packet length
is the power of two specified by the chart formula in
analytic-six-width.md. The selector guarantees divisibility in every case and its
probe accounting includes every bit read to obtain the values.
A deficient right rank sends an empty payload. Finite tier
right encodings are specified separately and are used as before.

The left uses complete packets followed by one short packet
for each growing unstriped Mersenne main, index, and individual
label cube. The respective full packet lengths are 65536,
1024, and 512. Every raw offset supplies one canonical residue
in the public order. Main padding bits are restored in memory,
at zero extra probes. Since all raw residues in an included
main cube are below its modulus, even a partially fixed digit
can be encoded as its full residue. The public raw list gives
the packet partition and lengths. If there are \(L\) entries,
the full packets cost at most \(L\pi_g(Q)\) after removing the
trailing entries and the short packet costs at most the removed
entries times \(\pi_g(Q)\), plus one. Thus the total is at most
\(L(\pi_g(Q)+1/g)\) when \(L\ge g\), as guaranteed by the
selector. Ordinary, striped raw and raw rank replies retain their
original raw encoding. The stripe’s right repair recovers the
omitted value before placing it in the packet.

All packet lengths and field widths are absolute constants.
Encoding, decoding, local address calculations and transfer of
packet bits require \(O(\ell)\) addressed bit work per entry.
There is no persistent packet table. Packet boundaries depend
only on the public parameters and the corresponding mask.
