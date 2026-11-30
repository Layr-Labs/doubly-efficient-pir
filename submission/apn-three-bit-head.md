# Packed three-bit Gold head

Use the packed five-bit protocol's algebra and layout with
E=F2[z]/(z^3+z+1), whose cubic has no binary root. Replace
its center c^10 by c^2 and B^*_a(w) by (wa)^4+wa^2.
As before the trace pairing is nondegenerate and the polar
map exchanges the two coordinate pairs. The ambient
addresses have twelve bits. The neighbor graph has x=(a,b)
and z=(a+k,b+a k^2+a^2 k), with the sheared c=b+a^3
changing to c+k^3. For k≠0 write c=k^3 r. Then

    Tr(k(c^2+(c+k^3)^2))=Tr(k^7(r^2+(r+1)^2))=Tr(1)=1.

Thus the same skew row identity holds. The row transform
selects 8 coefficients at the affine fiber
u=(b+a^3)^2+(wa)^4+wa^2, one for each w. The trace pairing,
skew cancellation at nonzero orthogonal pairs, and
orthogonality at beta=0 give the exact cone identity
(1+h(v)) f(v)=2^10 [v=0] for the 512-point offset set.
Use the same odd-ring signed decoder, dividing by 2^10
times the target phase. All unit and privacy arguments
hold with twelve-bit masks in place of twenty-bit masks.

At n=b*2^12, b=1..13, use Q=2^b+1 and L=ceil(log2(Q^8)).
Each role uses eight orientations, 64 rows per orientation,
eight cell labels per row, and eight fixed-width radix
digits per cell. Explicit cell labels, query orientation
and decoder offset order are the five-bit formulas with
the substitutions above. Each role has exactly 2^12 L
persistent bits. The maximum at b=1 is 13n per role
and 26n together. Charge T=128L and C=T+24, with one
full twelve-bit mask to each role. Each reply contains
all 64 selected cells, no variable boundary or header.

For these lengths the incumbent is the existing standalone
route. Select its public width by the same earlier width
rule, then price the actual two-word/singleton layout and
the full two uploads. Offer the packed chart only for
strictly smaller T and within incumbent C. For all other
n<65536, the same standalone route remains available.
The six previously specified five-bit packed lengths are
disjoint and still use their own original comparison.
All packed choices depend only on the input length.

The finite construction writes every radix cell of both
states and charges both actual Walsh transforms. Client
and server bit work use the existing full-cell arithmetic.
The complete protocol fits 38n bits per role, 76n jointly,
and the eventual unchanged envelopes. The native fixture
runs all 4096 cone tests and one addressed recovery per
orientation and width. At the original six larger lengths
it exposes the same five-bit tests.
