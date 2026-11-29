# Residue packet encoding

For an odd modulus \(Q>1\), encode \(r\) canonical residues
as \(\sum_{i=0}^{r-1}a_iQ^i\) using the bit length of \(Q^r-1\),
including leading zeros. Quotient and remainder recover the digits.
The public address list and query masks determine packet boundaries.

For raw lists at \(p\ge38\) split into complete packets of size \(g\)
and at most one shorter final packet. Their total length is at most
\(L\pi_g(Q)+1\) for \(L\) residues, even for \(L=0\), since the
short packet costs at most its length times \(\log_2 Q\) plus one.
The rounding charge divided by \(M^\theta\) is at most \(1/3^{19}\)
for \(M=2^p\), paid by adding \(2/3^{19}\) to the coefficient of
\(\sqrt t\ge1/2\). A raw alternative sends the original fields.
The selected option uses the smaller certified price.

The raw Mersenne main, shared index, individual label and joint
dictionary sizes are \(524288,131072,65536,32768\), respectively.
For Mersenne cubes, bound the list by the raw cardinality, with the
translation-uniform stripe factor when needed. Apply raw counting
to both probes and replies, at prices \(w\) and \(\pi_g(2^w-1)\).
Only replies pay the rounding bit. Public vacancies stay omitted.

For growing right canonical, ranked, main and index cubes at
offset \(J\) and dimension \(d_0+e\), use complete packets of
\(2^{\min(20,31-J-e)}\) residues. For a joint dictionary at
dimension \(d_0+g\), use \(2^{\min(13,31-J-g)}\).
The right coset exponent is \(p-d_0-J-e\), or \(p-d_0-J-g\).
Since \(p-d_0=\lceil\theta p\rceil\ge31\), the packets divide the
coset size and have no trailing charge. Finite rules are unchanged.

At \(n=27\cdot2^{38}\), both phase pieces of row \((6,7)\)
have a \(Q=9,J=4,e=0\) right cube of \(2^{28}\) residues.
Its 256 packets of 3323908 bits save 1024 bits over 2048 packets
of 415489 bits. The widths are the bit lengths of \(9^r-1\).

All fields and packets have constant maximum size. To merge two
parts, multiply the later rank by \(Q\) to the earlier part length
and add the earlier rank. Quotient and remainder by that power
undo the merge. The bounded integer operations add constant bit
work per residue to the \(O(\ell)\) addressing work, with no table.
