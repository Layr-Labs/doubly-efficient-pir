# Packed three-bit Gold head

Use the five-bit construction over E=F2[z]/(z³+z+1),
irreducible since it has no binary root. Trace pairing is
nondegenerate. Addresses use twelve bits and J swaps
the coordinate pairs. Center power c² replaces c^10
and B_a(w)=(wa)^4+wa² replaces the former term.

Neighbors (a,b) and (a+k,b+a k²+a² k) change c=b+a³
to c+k³. For k≠0 write c=k³r and use k^7=1:
Tr(k(c²+(c+k³)²))=Tr(k^7(r²+(r+1)²))=1.
Thus the same skew row cancellation holds. The row
transform selects eight frequencies u=c²+B_a(w),
one per w. Orthogonality at beta=0 and paired nonzero
beta with alpha dot beta zero give (1+h)f=2^10 delta
for the 512 offsets. Divide the signed reply sum by
2^10 times its target phase in the odd ring.

At n=b*2^12, b=1..13, set Q=2^b+1 and
L=ceil(log2(Q^8)). For eight orientations, 64 rows,
eight labels per row, pack eight radix digits per
cell using the five-bit layout formulas with these
substitutions. Each role stores 2^12 L bits. At b=1
this is 13n, maximum across widths. Charge 128L
probes and 128L+24 wire, reading 64 full cells per
role at the two uniform twelve-bit masks. No header.

Compare to the prior local width and actual
two-word/singleton price at each such length.
Keep strict T under C and 38n per role. The six
five-bit lengths are disjoint. Other n<65536 retain
their incumbent. Charge both transforms, every cell,
direct reads, packed arithmetic and decoding. The
fixed window preserves all eventual envelopes.
Native replay checks 4096 cone values, each
orientation and width, and the earlier five-bit cases.
