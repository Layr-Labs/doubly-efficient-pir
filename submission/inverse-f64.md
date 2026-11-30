# Reciprocal subfield chart

At n=b*4096+r, b10..15,0<=r<4096, use head addresses
in E², E=F2[z]/(z^6+z+1). The modulus has no root and
remainders z,z²+z,z²+1 modulo the irreducibles of degrees
two and three, so is irreducible. Let K={x:x^8=x}, relative
trace R(x)=x+x^8 and absolute trace Tr=Tr_K R.

For u≠0,1 in K, u and 1/u have reciprocal irreducibles
t³+t+1 and t³+t²+1, with root traces zero and one.
Thus Tr_K(u+1/u)=1. Set H(0,z)=1 and for x≠0 set
H(x,z)=-(-1)^Tr_K(z/x) if z/x∈K, zero otherwise.
Inversion reverses signs off the diagonal, also
H(x,0)=-1 for x≠0; Tr_K(1)=1 gives H+H^T=2I.

For x≠0, H(x,x+v) is (-1)^Tr_K(v/x) on xK, zero off.
Its E-Walsh transform is 8 on A_x={y:R(xy)=1}, zero
elsewhere; at x=0 the transform is 64 only at y=0.
Give offsets W weight 1 on A_x for x≠0 and 8 at (0,0).
Then sum_y W(x,y)chi_y(v)=8H(x,x+v). For
f(a,v)=sum_(x,y) W(x,y)chi_x(a)chi_y(v), pair x,x+v
when v≠0 and Tr(av)=0. Orthogonality at v=0 leaves
only a=0, where f=512. Thus (1+(-1)^Tr(av))f=1024 delta.

Store two spectra as in thin-head.md with this phase and
polar swap. Use Q=2^b+1 at b<=12, else Q=2^b−1 with a
13-bit absent label left (2^b>4096). Direct width is
w=ceil(log2 Q). Weight digits by W and normalize by 1024.
For nine least K*-coset representatives c, each first
coordinate and label s in K, pack the eight fields
R(cy)=s at L=ceil(log2(Q^8)). Mask (a,v), offset x≠0
and k=x/c use row x+a and label R(cv)+1/k, yielding
the shifted A_x in known order. Read 63 packets per role,
and one w-bit field at (a,v) from the stored direct
spectrum (weight eight). State 9*512L+4096w per role,
plus optional left label.

Append r true literals right, or at r>=64 use a genuine
64-record thin suffix with its label and real literals.
Project each mask half to its low three bits, surjective
and commuting with swap. Embed suffix target halves and
use zero for literals. Views are deterministic in uniform
local masks, with public reply boundaries. Head T=126L+2w+l;
bill actual suffix and 24 uploaded bits in C. Require strict
T under C. Each state <=11n by L<=8b+1,w<=b+1 and suffix
<=2r per role. This finite chart preserves all bounds.

## Three joint cells per orientation at widths 10 through 12

Keep the previous offer. For each orientation c, pair all three
pairs {k,k+1} with k,k+1 in K*, leaving k=1 as the one singleton.
For a pair let delta=1/k+1/(k+1). Their translated rows differ
by c and their packet labels by delta. For each of the 32 unordered
row pairs {a,a+c} and each label s in K, concatenate the eight
digits from the smaller row at s and the eight from the other at
s+delta, as one 16-digit radix-Q integer. Reserve
L2=ceil(log2(Q^16)) bits per joint cell. All three pair kinds use
their own delta. A query uses the label of the smaller row and
computes both positions and all digit signs from the full mask.
This sends the same residues from the same offsets as before.
Each orientation sends 3L2+L bits per reply plus the exceptional
field shared across orientations. Head T is 18(3L2+L)+2w.
Here Q=2^b+1, L=8b+1 and L2=16b+1. Both roles together save
54 probes and wire bits versus the same unbundled shape.
All original packet banks and the direct table remain allocated.
The added cells occupy 9*3*32*8*L2 bits per role, so each main
state uses 9*512L+9*768L2+4096w bits. This is
4096(37b+61/16)<=38*4096b since b>=10. Each appended suffix
costs at most 2r state bits per role. Offer both prior suffix
choices, retaining a switch only if full T drops under current C.
The same masks, skew proof and reconstruction apply. All six
eventual envelopes remain unchanged.
