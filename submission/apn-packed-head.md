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

Use v=(alpha,beta) with seven bits each, h(v)=(-1)^(alpha dot beta),
swap J and Q=2^b+1. For A={(j,F(j))} from GRAPH, check CUBIC
gives q(beta)=1 on nonzero beta with B(beta)=sum_A chi_w(beta)≠0.
For cubic monomials form g from all formal derivatives;
for each quadratic assign the other variable to its least
coordinate, for a linear use its coordinate. Then
beta dot (g(t)+g(t+beta))=q(beta) by pair cancellation.
With E={(t,w+g(t)):t∈F2^7,w∈A}, let f=sum_E chi_e.
If beta≠0 and alpha dot beta=0, pair t and t+beta
to cancel terms unless B=0 already. At beta=0
orthogonality leaves only alpha=0, giving (1+h)f=2048 delta.

At n=b*2^14+r, b1..13,r0..255, transform D and hD.
Store each (t,a,c) cell of frequencies (t,j,F(j+a)+c)
in L=ceil(log2(Q^8)) radix bits in j order. Append r
left literals. A mask x reads upper seven bits plus
g(t+x_low) as orientation, visiting x+E. Upload uniform
x,x+Ji for word i (i=0 for literals). Weight returned
sums by chi_e(i), also by h(i) on right. The cone
identity gives 2048 chi_x(i)D(i), with unit normalization.
Each view is determined by its own uniform mask.

T=256L+r, C=T+28; states 2^14 L plus r on left.
Charge both transforms, all writes and poly(b+14) work
per cell. Keep strict T under prior C and both 38n caps.

#### Shared pair for width two

Pair even a,c with a+1,c+F(a)+F(a+1). Share the two
j=0,1 radix-five residues in five bits, then two private
six-residue fields of fourteen bits. There are 8192 groups,
270336 bits per role; read nineteen bits per cell without
a wire header.

#### Coded suffix and zero padding

Try w1..32 and descending dyadic cubes with true literals.
Raw sends all; ranked bills w|E|+(w+1)2^(q−d) probes and
(w+1)2^q right bits, skipping spectrum on deficiency.
Left adds r bits. Reuse fourteen-bit masks with shift Ji
for head, suffix word (zero-extended) or zero for literals.
Try padded head b=ceil(n/2^14)<=13, billing full transforms,
full states (shared width two), T=256L, C=T+28.
Or retain the floor head and least w*2^q>=r for each w,
q<=14, offering larger cubes. Bill all zero fills and
no literals; last real word can be partial. Use the same
strict T, prior C and physical 38n guards.

#### Packet banks in the rounded suffix

For k1..4 disjoint dependencies (including exact volume),
store all banks of 2^(q−k) cosets at L_k=ceil(log2(Q^(2^k)))
bits. For a full right mask read 2^(q−d−k) canonical
packets in its independent annihilating bank; deficient
masks read only raw. Full tail T=w|E|+L_k*2^(q−d−k).
Bill all banks and actual left bits under the same caps.

### Reachable graph packets

At q<=14 use dependency or adaptive banks. Full masks
use first eligible orthogonal bank; store the sorted union
of canonical cosets, recomputing ordinals transiently.
Deficiency reads raw. Charge occupied radix fields and
full padded left state under T,C and both 38n caps.
Minimize (T,C,R) with strict T or R under prior T,C.
This public reachability differs from finite differences.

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

At b4..6 use a quads in cosets of span{1,2}, then p
pairs along axis 1, then shared singles. At row t+v
the relative orientation is G(t+v)+G(t)+B(s,v).
Here B(s,v)=G(s+v)+G(s)+G(v)+G(0) is bilinear.
The stacked columns for v1,v2 are (0,0,0,16,8200,0,2048).
At ranks 2,3 the high mask supplies 128 base choices, so
each group has 512 or 1024 sorted keys respectively.
At r rows pack P_r=ceil(log2(Q^(8r))) bits; unbundle
before signed decode. Raw head state is the sum of
512pP_2,1024aP_4 and (128−4a−2p)128(b+9).
Save rL−P_r per role and group versus shared singles.
Use true literal, padded and selected shared placements,
both caps and strict T or R under prior T,C.

### Shared sentinel subsets in row bundles

With L=bm+p, store b-bit slots and flags per frequency.
Encode sentinel sets of size j<=k by colex rank in a
prefix class. Its length is p+bj, or min(H,p+bj) under
a cap H. For j>k use a D-bit prefix and m flags.
With F=2^H−sum_(j<=k)binom(m,j)2^max(0,H−p−bj)>0,
take D=H−floor(log2 F) and require D+m<=p+b(k+1).
Use H=p+bk in the original codec. For the cap, test H
in increasing order: the chosen lengths maximize free
space among lengths bounded by H and p+bj. Sort classes
by length and tag; shift each next start
to its length. Add b probes per ordinary digit within L.

### Rank packets and placement

Group aligned rows in descending sizes 1,2,4,8,16.
Capped widths are b4..6 or b7..8 at 7*2^14<=n<9*2^14.
Long packets add 32,64,128 rows and use b4..13.
For longer packets the physical row order swaps bits 4
and 5. Group directions are initial spans of the basis
(1,2,4,8,32,16,64). For a direction v the relative
orientation after offset is G(s+v)+G(s)+G(v)+G(0).
Its columns at basis s give (0,0,16,64,4,0,8) for
v32. Stacked ranks are 2,3,4,5,6,7,7 for r>=2.
Including 128 base orientations gives min(256r,16384)
keys. State stores that many headers and 128r(b+1)
field bits. Keep shared singleton state. Minimize state
at fixed rows and gain, then apply both 38n caps and
strict T or R under prior T,C. Use the same recovery.

The interval option uses any consecutive row counts in
the swapped order. A key fixes the arbitrary 128-way
base orientation and the tuple of differences B(s,v).
The common kernel is the intersection over relative
directions v, so there are 16384/|kernel| sorted keys.
Reserve exact headers and fields. Minimize state by
reached row and gain, retaining interval lengths. The
allowed Kraft mass falls with H, so binary search gives
the same minimum. Apply both actual role caps and guards.
