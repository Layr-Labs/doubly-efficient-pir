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

At b10..12 also pair k with k+1 in K*, leaving k=1.
For each orientation c and each of three pair kinds use
delta=1/k+1/(k+1). For each of 32 row pairs {a,a+c}
and s in K, concatenate the eight digits at smaller row
and label s with the eight at other row and s+delta.
Use L2=ceil(log2(Q^16)); the mask chooses the first row's
label and determines both positions and signs. Replies
send each orientation's 3L2+L bits plus the special field.
Head T=18(3L2+L)+2w. Q=2^b+1 gives L=8b+1,L2=16b+1
and saves 54 T,C bits versus the same unbundled layout.

Keep original banks and direct fields. Added per role
9*3*32*8*L2 yields main state 9*512L+9*768L2+4096w
=4096(37b+61/16)<=38*4096b. Either suffix takes <=2r
per role. Keep strict T under C and 38n. Masks, signed
recovery and eventual bounds are unchanged.
