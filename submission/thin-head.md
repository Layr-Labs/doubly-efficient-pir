# Two thin spectral heads with actual literal tails

For 2<=n<4096, try d=2 then d=3. Put q=2d,N=2^q,
b=floor(n/N), r=n−bN, and skip b=0. Use the first bN
bits as the N words and the actual remaining r bits as
a literal suffix. The client treats a literal target as
word address zero for the two spectral replies.

Write a word index v=(a,beta) in two d-bit coordinates.
For d=2 use the usual binary dot product and
G(x_0,x_1)=(x_0+x_1,x_1). For d=3 use F8 with the trace
pairing in apn-three-bit-head.md and G(x)=x^6.
Let A consist of exactly 2^d offsets (x,G(x)), one per x.
Define h(a,beta)=(-1)^(a dot beta) and J to exchange the
two components. Here dot is the specified pairing. Its
nondegeneracy makes the character transform invertible.

For any k≠0, k dot (G(x)+G(x+k)) is one. In dimension
two it equals k_0+k_1+k_0 k_1. In dimension three put
x=k u and use k^7=1. The trace then equals Tr(u^4+u^2+1)=1.
Hence when beta≠0 and a dot beta=0, the terms in
f(a,beta)=sum_x (-1)^(x dot a + G(x) dot beta)
cancel in pairs at x and x+beta. When beta=0 ordinary
orthogonality leaves f(0)=2^d at a=0 only. Thus
(1+h(v)) f(v)=2^(d+1) [v=0].

If b>q, choose the smallest absent label lambda in 0..N.
Encode a word w as w−[w>lambda] modulo Q=2^b−1, with
the exact inverse u+[u>=lambda]. All residues need just b
bits and the first role stores a q+1-bit label. If b<=q,
use all b-bit words directly in Q=2^b+1, at b+1 bits per
residue, without a label. Both Q are odd. Signed Walsh
tables of the words and of their h-multiples use these
fixed-width fields. The first state appends the label if
present. The second appends the r literal bits. Neither
role keeps the original head words or extra metadata.

The first query is uniform r0 on the q-bit cube. The
second is r0+Ji for target word address i. Both recipients
always return their fields at local mask plus offsets A,
then their own fixed label or suffix payload. These are
exact uniform masks for every target, and state/view
functions are deterministic. The polar identity
h(v+i)=h(v)h(i) chi_(Ji)(v) makes the signed client sum
as in the packed heads equal 2^(d+1) chi_r0(i) times the
recoded word. Normalize by those units, undo the label
if present, and select the bit. Use the direct returned
suffix for a literal target.

At field width w and label length l in {0,q+1}, T is
2^(d+1) w + l + r and C=T+2q. The separate state lengths
are Nw+l and Nw+r. Both are <=2n, with sum <=4n. All
positions and lengths are fixed by the chosen public
layout. After the inherited quote, evaluate each of the
two choices in order, keeping a choice only if it strictly
lowers whole T and stays within the current C. Compare
these finite alternatives under their 2n per-role cap.
At n>=4096 select only from the inherited modes. The
window and rank are fixed, so every charged transform,
digit, suffix, layout comparison and online bit operation
leaves all six eventual resource envelopes unchanged.
