# Reciprocal subfield chart

Offer at n=b*4096+r, b=10..15 and 0<=r<4096, after the existing
thin and packed choices. Identify each twelve-bit head word address
with a pair in E². Here E=F2[z]/(z^6+z+1). Its modulus has no
linear root and no irreducible factor of degree two or three:
reducing modulo the three candidates gives respectively z,
z²+z, and z²+1. Any proper factorization would have a factor
of degree at most three. Let K={x:x^8=x}, the order-eight
subfield. Denote relative trace by R(x)=x+x^8 and absolute
trace by Tr, the composition of R and Tr_K.

For u≠0,1 in K, u and u^-1 belong to the two distinct
irreducible cubic polynomials t³+t+1 and t³+t²+1. They are
reciprocal polynomials and each element outside {0,1} has
degree three. Their root traces are zero and one respectively.
Thus Tr_K(u+u^-1)=1. Define a row function for x,z in E as follows:
    H(0,z)=1;
    H(x,z)=-(-1)^Tr_K(z/x) for x≠0,z/x in K;
    H(x,z)=0 otherwise.
Inversion preserves ratio support and negates off-diagonal
signs. H(x,0)=-1 for x≠0. Since Tr_K(1)=1, H+H^T=2I.

For x≠0, H(x,x+v) is the character (-1)^Tr_K(v/x) when
v is in xK, zero outside. Its Walsh transform on E is eight
on A_x={y:R(xy)=1} and zero elsewhere. For x=0 the transform
is sixty-four on y=0 alone. The weighted offset bank W has
weight one on A_x for nonzero x and weight eight at (0,0).
The sum over y of W(x,y)chi_y(v) is 8H(x,x+v).
For f(a,v)=sum_(x,y) W(x,y)chi_x(a)chi_y(v), the rows x and
x+v cancel when v≠0 and Tr(av)=0. When v=0, orthogonality
leaves just (a,v)=(0,0) with f(0,0)=512. Consequently
(1+(-1)^Tr(av)) f(a,v)=1024 [(a,v)=0].

Use the two spectra from thin-head.md with this quadratic
phase, odd modulus Q=2^b+1 for b<=12 or Q=2^b−1 otherwise.
The latter sends a 13-bit absent label from the first role,
as 2^b>4096. Use w=ceil(log2 Q) bits for each direct field.
The client weights every selected coefficient by W, including
the weight eight at the one special position, and normalizes by
the same signed unit 1024. Use the absolute-trace phase and polar swap.

There are nine nonzero orientations, represented by the smallest
element c in each K* coset. Preprocess for each c, each of 64
first coordinates and each of eight labels s in K, one radix-Q
packet of the eight spectrum fields y with R(cy)=s. A packet
has L=ceil(log2(Q^8)) bits. For local mask (a,v), offset row
x≠0, c its orientation, and k=x/c in K*, read first coordinate
x+a, cell label R(cv)+1/k. This cell contains exactly the
shifted y fields of A_x; the client knows their fixed order.
There are 63 such packets per reply. Also store the direct
w-bit spectrum table so the special row reads exactly one
field at (a,v), with coefficient eight. Each role's main state
is 9*512 L+4096w bits, plus the first role's optional label.
Both states include all orientation and direct copies.

Append r literal bits to right. Alternatively at r>=64 use
the full 64-record thin suffix including its own label and true
literal remainder. As in thin-extended.md, project the full mask
onto the low three bits of each six-bit coordinate. It commutes
with swapping the coordinates, and is surjective. A suffix word
pads its two coordinates into the full address; literal targets
use address zero. Full masks remain uniform and complete views deterministic.
Reply boundaries are public. Require strict T under current C.
Before suffix probes,
T=126L+2w+label length. Add the actual suffix charge and exactly
24 uploaded bits for C. Each role's total size is at most 11n,
since L<=8b+1, w<=b+1 and the appended components cost at most
2r bits. All six eventual envelopes remain unchanged.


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
