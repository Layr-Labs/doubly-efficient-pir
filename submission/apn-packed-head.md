# Packed five-bit Gold chart on a twenty-bit cube

Let E=F2[z]/(z^5+z^2+1), irreducible by no root and
remainder one modulo the irreducible quadratic. Use
X=E² with coordinatewise trace pairing (Tr(1)=1).
For v=(alpha,beta) in X² set h(v)=(-1)^(alpha dot beta)
and J the swap, so h(v+i)=h(v)h(i)chi_(Ji)(v).
The offset set A consists of 32768 (a,b,u,w) with
u=(b+a³)^10+B_a(w), B_a(w)=(wa)^16+wa².
Write f=sum_(e in A) chi_e.

## Exact cone identity

Neighbors x=(a,b), z=(a+k,b+a k²+a² k), k in E,
form a symmetric relation including x. Set H(x,z)=
(-1)^Tr(k(b+a³)^10) on neighbors and zero elsewhere.
At k≠0, c=b+a³ changes to c+k³. Put c=k³r and use
k^31=1; the exponents sum to Tr(r^10+(r+1)^10)=
Tr(r^8+r²+1)=1. Thus H(x,z)+H(z,x)=2[x=z].
The row Walsh sum over k has trace coefficient
(b+a³)^10+u+B_a(w), giving 32 on the fiber and zero
elsewhere. Hence the fiber's Fourier value at beta
is 32 H(x,x+beta). For beta≠0 and alpha dot beta=0,
pair x,x+beta to cancel. At beta=0 only alpha=0
survives and f(0)=2^15, so (1+h)f=2^16 delta.

## State and one-round protocol

At n=b*2^20,b2..7 use Q=2^b+1,L=ceil(log2(Q^32)).
Role j transforms D h^j and for s,a,b0,Z in E packs
(a,b0,Z+B_(a+s)(w),w) in w order. Each role's public
lexicographic cells take 2^20 L bits <=38n; discard scratch.

Query uniform twenty-bit x and x+Ji. At mask (s,t,U,W)
row (a,b0) uses Z=U+(b0+t+(a+s)^3)^10+B_(a+s)(W).
Subtract mask to obtain A fiber at (a+s,b0+t).
Read 1024 cells per role, sign by chi_offset(i) and right
h(i). Normalize 2^16 chi_x(i)D(i) in Q; recover bit.
Uniform masks give uniform local views, no client hint.
T=2048L,C=T+40, strict T under C. Bill transforms,
orientations, writes, arithmetic, unpacking and randomness.
Finite replays: apn_packed_price.py and apn_packed_replay.cpp.
Related: https://arxiv.org/abs/2611.11859, https://arxiv.org/abs/2608.23888.

## Short Gold suffixes

At b2..7,r1..65535 try right literals, q6 thin at r>=64
or reciprocal F64 at r>=40960. Project each ten-bit half
to three or six low bits, then three for inner thin. These
commute with J. Use real suffix targets, full head or
zero literal shifts. Bill full states, suffix replies and
reads, 2048L and uploads, strict T within C and 38n.

## Direct-field Walsh suffixes

At b2..7 and 65536<=r<2^20 try even w=6..32, true
dyadic cubes and r mod w literals. Left adds r bits.
Try raw and greedy ranks max(1,d0−1)..min(q,d0+2).
Ranked state is (w+1)2^q with probes w|E|+(w+1)2^(q−d).
Minimize T,R and layout. Embed suffix target j by J20(j)
to get difference j in the low mask bits; use full head
or zero literal shifts. Read translated raw E and the
full-rank annihilator, subtracting raw terms; use the raw
target at deficiency. Right suffix <=(7/6)r. Bill head,
suffix and forty upload bits under 38n and prior C.

## Disjoint dependency radix banks

Each zero-sum family supplies first unit at a zero of y
or its whole indicator, annihilating masked rows. Try
disjoint pairs if size product<=32, single or ordinary.
Each tuple gives s distinct pivots and 2^(q−s) cosets.
Pack 2^s digits at zero-pivot starts, L_s=ceil(log2(Q^(2^s))).
Read 2^(q−d−s) packets at full rank; bill all banks and
raw, literal, upload bits. For w>=6,s<=2, L_s=2^s w+1,
right state <=32(w+1/2)2^q. Also try s<=4 (same L_s)
largest cube first within 38n, left Gold+r. Require
strict whole T under C.

### Width eight and joint suffix allocation

Use 8192<=r<2^20 at b2..7; at b8 use 2^19<=r<2^20
and radix-257 cells of 257 bits (five 64-bit limbs).
Bill 2^20 L bits per role plus suffix within 38n,
T=2048L plus suffix and C=T+40. The b8 window ends below 9*2^20.

At w6..32 use dyadic cubes: raw, ranked or k<=4 disjoint
banks. Bill E, all banks and 2^(q−d−k) full-rank packets,
fewer on deficiency. Start at true literals and keep
nondominated T,R under right cap. Left keeps Gold+r.
Try each first w and largest q with w*2^q<=r; for each
nondominated first mode use the one-width frontier on
actual remainder and residual budget. Bill component
rings, offsets, projections and 40 uploads. Strict T
under C and both state caps.

### Projected banks, reachable cosets and syndromes

For (17,4,5), P=(0,1,2,5,6,9,15,16) gives rows
89,170,52,0 with rank3 and nullity5 by distinct leaders.
The seven-position prefix belongs to (16,4,4).
Require restricted rank<=|P|-k before offering a bank.

Order projected kernels by dimension then tuple; reuse
a contained k-space or lift first k null vectors.
Each bank holds up to 2^(q−k) packets of 2^k residues.
Full masks read 2^(q−d−k) from first contained bank;
deficiency uses raw. Offer in both planner parts.

At full rank solve sum_i u_i y_i c_i=z. The normalized
sum returns signed D(i XOR (y AND c(a))) over a with
sign (-1)^(a dot z). Subtract nonzero-a corrections
at offsets y AND NOT c(a). For bank V with mask
preimage Y, keep canonical u when some y_P in Y leaves
z+sum_(i∈P,u_i=y_i=1)c_i in the span of outside
columns with u_i=1. This covers reached addresses
and is invariant mod V. Sort representatives, minimize
count over z (integer ties), bill radix, raw and uploads.

Also route masks by eligible bank count then integer,
to eligible bank adding fewest cosets (index ties).
Compare first-valid routing. Equal T can lower R under
C and state caps. The routes and sizes are public.

Try one-position swaps with nullity>=k, deduplicating
lifted bases. Original P ensures coverage. Greedily cover
most unassigned masks, using both fixed basis orders.
Project each preimage to its bank's own support for the
span test and optimize z. Regroup by support projection.
Move a group only if all annihilate destination and
actual union shrinks, preserving other source groups.
Reproject at destination; at most four passes.
Try split moves to distinct eligible banks, using least
new packets per unassigned eligible mask by cross-products.
Require complete route beating best single move or staying.
At q16,d4 try offsets20 at k3 and10 at k4. Bill actual
unions and keep the better inherited plan within caps.

### Narrow and one-bit choices

Try widths2..32 then1..32, Q=2^b+1 and
ceil(log2(Q^(2^k))) per packet (trits at b1).
Keep rank menus, twenty-bit masks, true literals and
38n under prior T,C. At b1 use the same Gold head for
2^19<=r<2^20: thirty-two trits take 51 bits per cell
per role. Decode modulo three with the same suffix menu.

### Cubic graph at dimension fourteen

For v=(alpha,beta), each seven bits, use h=(-1)^(alpha dot beta),
polar swap J and odd Q=2^b+1. A={(j,F(j))} packs three j bits
and four F bits from GRAPH in apn_packed_price.py. The CUBIC
ANF gives q(beta)=1 at every beta≠0 with nonzero
B(beta)=sum_(w in A) chi_w(beta). Check all 128 cases.

For each cubic use all three formal derivatives in g(t);
for a quadratic assign its other variable to the least
coordinate, and for a linear use that coordinate. Then
beta dot (g(t)+g(t+beta))=q(beta): mixed cubic terms occur
twice and the pure term three times. For E={(t,w+g(t)):t in F2^7,w in A}
and f=sum_E chi_e, pair t and t+beta when alpha dot beta=0.
At beta≠0 either B=0 or signs cancel; at beta=0 only alpha=0
survives by orthogonality, with f(0)=1024. Thus (1+h)f=2048 delta.

At n=b*2^14+r, b=1..13,r=0..255, transform D and hD.
At row t, orientation a (three bits) and c (four bits),
store frequencies (t,j,F(j+a)+c) in order j, radix Q in
L=ceil(log2(Q^8)) bits. The 2^14 cells per role are public
ordered; append r literals left. At mask x, the cell label
(a,c) is its upper seven bits plus g(t+x_low), yielding x+E.
Send uniform x,x+Ji for word i, or i=0 for a literal.
Weight by chi_e(i) and the right sum also by h(i). The
polar identity and cone give 2048 chi_x(i)D(i), a unit
normalization. Both complete local views are uniform.

T=256L+r, C=T+28. Right state is 2^14 L, left adds r.
Both fit 38n. Charge both transforms,
all writes and poly(b+14) work per cell. Require strict T
within prior C. This finite chart preserves eventual bounds.

#### Shared pair for width two

Pair each even a and label c with a+1 and
c'=c+F(a)+F(a+1). Frequencies for j=0,1 coincide.
Store those two radix-five residues in five bits and
each cell's six others in fourteen. The 8192 groups
take 270336 bits per role before any left suffix.
Read the shared and applicable private fields for the
original nineteen bits, with no wire header.

#### Coded suffix and zero padding

For 0<r<2^14 try w=1..32, descending dyadic cubes and
true literals with priced_walsh_block. Raw sends all;
ranked costs w|E|+(w+1)2^(q−d) and (w+1)2^q right bits,
skipping spectrum on deficiency. Left adds r bits.
Send all components at fourteen-bit masks with shift Ji
for head, zero-extended suffix word or zero literal.
Bill full fields and tails under C and 38n with strict T.

Alternatively pad nonmultiple n to b*2^14 with
b=ceil(n/2^14)<=13 and 2^14 words of width b. Only real bits
are targets. Bill both transforms, zeros, reads, writes,
T=256L,C=T+28 and both full states (width two shared).
Keep strict T under C and 38n.

Or keep floor-width head and choose least w*2^q>=r
for each w1..32,q<=14, offering strictly larger cubes.
Left stores its zeros and right transforms the full cube.
Bill all physical bits, raw padding reads and the same
shared masks. Last real word may be partial. No literal
reply. Keep strict T under C and 38n.

#### Packet banks in the rounded suffix

The one suffix cube may also use a packet layout for
k=1..4 disjoint dependency families. This includes
an exact-volume tail. Set up every Cartesian bank of
the chosen directions, using 2^(q-k) cosets per bank.
Use the canonical pivot layout above. A packet holds
2^k radix-Q fields in L_k=ceil(log2(Q^(2^k))) bits. At full
rank the directions chosen from the local right mask
are independent and annihilate the masked rows. Read
2^(q-d-k) packets in that bank. Tail probes are
w|E|+L_k*2^(q-d-k) at full rank. At deficiency send only
the raw corrections. Charge all stored banks and all true or
padded left bits. Keep strict T under C and 38n.


### Reachable graph packets

For q<=14 try dependency and adaptive projection banks.
At full rank y select its first orthogonal bank and canonical
flat representatives. Store their sorted union per bank,
recomputing ordinals transiently. Deficiency reads raw.
Bill retained radix fields and full padded left state.
Use the same packet charges, masks and T,C as banked tails.
Minimize (T,C,R) within prior T,C and both 38n caps with
strict T or R gain. Public reachability in this finite
menu differs from finite differences.

### Live raw bits under public permutations

Transform logical word i at P(i), with public zero fill.
Left stores r bits; at offset u read live prefix of
P^-1(x+u). Client restores zeros. Use shift Ji or P(i)
and original signed or deficient decoder at physical index.

Write W(i)=min(w,max(0,r-wi)). Exact raw peak is
max_x sum_(u∈E) W(P^-1(x+u)). For shear
P(i)=i+e_top parity(m&i), choose least m<2^(q−1)
minimizing |Walsh(1_E)(e_top+m)|. Relabel by P;
Walsh(1_(P(E))) indexes old at P^t, adding m if top bit
is one. Also try P(i)=rev_q(ai mod 2^q), a in
{1,5,29,40503,27947,43361}. Convolve 1_E and W∘P^-1.
Use average r|E|/2^q for a lower filter; minimize real peak
with least residue ties. Count via two Walsh transforms,
product and another transform in modulus 2^(2q+6),
above scaled counts w*2^(2q). Divide max by 2^q.
Bill actual fields and caps, require strict T under C.
These finite live addresses differ from finite differences.

### Shared cubic head frequencies

For selected graph plans at 65536<=n<14*2^14,b>=4,
store one b-bit slot and one sentinel flag per frequency
(t,u), zero slot at sentinel. Cell (t,a,c) visits
u=j|(F(j+a)+c)<<3 for j=0..7 (binary sums).
Use thin-head.md headers: H=8 at b<8, H=1 otherwise.
Public starts reserve 2^14(b+1+H) head bits per role
instead of 2^14 L. Build both transforms and all headers.
Each addressed cell reads <=L and sends its same L=8b+1
radix bits. Both T,C and original suffixes stay valid.

### Query-level sentinel ranks

For b>=5 keep eight-bit cell headers. Each mask indexes
a slot for 1024 fields. At cutoff k set h=ceil(log2(k+1)),
e_j=ceil(log2 binomial(1024,j)). For j<=k sentinels store
tag zero, h-bit count and e_j-bit colex rank; pad to
1+h+e_k. At j>k store tag one. Keep exact slots and flags.

Emit used prefix and ordinary fields when small. When
large emit tag then each used cell header and ordinary
fields. Parse to restore ordered residues and find old
suffix boundary. Compact headers cost <=128+4j. Per-role
gain versus 128L in reads and wire is
min(128-max_(j<=k)(1+h+e_j-bj),(k+1)(b-4)-1).
Reserve 2^14(b+10+h+e_k). Initially try k0,1,2,4,8,12,16,24,32
with actual right suffix and left bound 32766: r<2^14,
rounded q0 width<=32, else volume<2r. Padded head has
no suffix. Require positive gain within 38n.

### Exact funding and reopened suffixes

Try all k0..32 at actual state sizes. Offer floor head
with r true literals and ceil head with zeros. For
inherited plans left suffix uses r for true literal,
dyadic or trimmed, zero for padded head, w*2^q for
rounded, banked or untrimmed reachable. Right suffix
is old right total minus its head. Literal shift zero;
padded targets are real bits.

For floor b5..13,r>0 reprice true width-optimized
dyadic and rounded widths1..32 with positive banks.
Also reprice reached bank unions and balanced/permuted
live bits, keeping projected nullity admissible.
Use ceil(r|E|/2^q) raw mean plus packet debit as lower
filter against best possible head gain with at least r
left suffix bits. Surviving layouts bill real peaks and
canonical union; left uses r if trimmed, w*2^q otherwise.
Keep strict T or R with prior T,C and both 38n caps.
Old shifts, parsed replies and uniform views apply.
All finite windows preserve the six indices.

### Bundles of cubic rows

At b4..6 use a initial adjacent quads (cosets of
span{1,2}), then p pairs (span{1}), then shared singles.
For base row t, relative orientation at t+v is
g(t+v)+g(t)+B(s,v), B(s,v)=g(s+v)+g(s)+g(v)+g(0).
The seven columns of B(s,1) are (0,0,0,16,8,0,0);
for (B(s,1),B(s,2)) in low/high seven bits they are
(0,0,0,16,8200,0,2048). Ranks two and three follow
from the nonzero columns; v=3 sums v=1,2. High mask
chooses any base orientation. Sort the actual 512 pair
or 1024 quad keys per group.

Pack 8m residues in row order at P_m=ceil(log2(Q^(8m))),
m=2,4. Read and send the packet, splitting back before
signed decode. Singles send L bits with compact headers.
Head state (128−4a−2p)128(b+9)+1024aP_4+512pP_2 per role;
save a(4L−P_4)+p(2L−P_2) probes and wire bits each.
Try literal, padded and selected shared placements with
real suffix charges. For 4a+2p<=128 keep strict T or R
under prior T,C and both 38n caps. Masks and privacy hold.

### Shared sentinel subsets within row bundles

For m=16,32 digits and radix width L=bm+p, share b-bit
slots and flags per true frequency. A key with j<=k
sentinels uses prefix length p+bj, with colex rank in
its count interval. For j>k use one D-bit prefix and
read all m flags. At H=p+bk the free slots are
2^H−sum_(j<=k)binom(m,j)2^(b(k-j)).
Choose least D with 2^(-D) within that free Kraft mass
and D+m<=p+b(k+1). Minimize max(H,D) over k. Sort
classes by length then tag, extending previous last
plus one to the next length. Kraft gives fit.

Read used prefix, flags if needed and b per ordinary
field, at most L. Send rebuilt L-bit packet. Per key
reserve max(H,D), plus 128(b+1) true frequency bits
per row. Reprice both role caps and keep strict T or
R under T,C. All b4..6,m16,32 have feasible ranks.

### Eight- and sixteen-row rank packets

At b5..6 allow 8 and 16 rows, using consecutive cosets of
span{1,2,4} and span{1,2,4,8}. In successive seven-bit
fields the relative orientation columns of the added maps are
(0,0,0,262160,1712136,262144,264192) and
(33554432,0,33554432,262160,12197896,134479872,67373056).
They have ranks four and five. Thus each group size m uses
256m sorted keys, the folded relative image times 128 base
orientations. Use the same prefix codec at 8m digits
and P_m, with exact head state 128m(b+1)+256mH.
A singleton keeps the shared cell format.

Add groups in public descending size, so every group
starts at a multiple of its size. A finite dynamic program
keeps minimum head state by total rows and gain, since
both costs add. At 128 rows apply the whole T,C,R and
two role caps for each actual placement. Restore radix
digits before the same signed recovery and true suffix.
