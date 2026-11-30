# Packed Gold chart on a twenty-bit cube

Let E=F2[z]/(z^5+z^2+1), with no root or quadratic factor,
and X=E² with trace pairing. For v=(alpha,beta) in X²,
h(v)=(-1)^(alpha dot beta), J swaps halves, and
h(v+i)=h(v)h(i)chi_(Ji)(v). Define A of size 2^15 by
u=(b+a³)^10+B_a(w) for (a,b,u,w), B_a(w)=(wa)^16+wa².
Write f=sum_(e in A) chi_e.

## Cone identity

For neighbors x=(a,b), z=(a+k,b+a k²+a² k), k in E,
set H(x,z)=(-1)^Tr(k(b+a³)^10), zero otherwise.
At k≠0, c=b+a³ changes to c+k³. With c=k³r and k^31=1
the exponents sum to Tr(r^8+r²+1)=1. The relation is
symmetric, hence H+H^t=2I.
The row trace in k has coefficient (b+a³)^10+u+B_a(w),
so the fiber sum is 32 H(x,x+beta). Pair x,x+beta at
beta≠0, alpha dot beta=0. At beta=0 only alpha=0 survives,
giving (1+h)f=2^16 delta.

## State and views

At n=b*2^20,b2..7 set Q=2^b+1,L=ceil(log2(Q^32)).
Role j transforms D h^j; each public cell (s,a,b0,Z)
packs (a,b0,Z+B_(a+s)(w),w) in w order. State is 2^20 L
bits within 38n; discard scratch. Use uniform x,x+Ji.
Mask (s,t,U,W) reads row (a,b0) at
Z=U+(b0+t+(a+s)^3)^10+B_(a+s)(W). Subtract the mask to
get the A fiber. Read 1024 cells per role, sign by
chi_offset(i), on right also h(i), and normalize the
result 2^16 chi_x(i)D(i) in Q. Views are uniform.
T=2048L,C=T+40, keep strict T under prior C, charging
transforms, writes, arithmetic and randomness.
Related: https://arxiv.org/abs/2611.11859, https://arxiv.org/abs/2608.23888.

## Gold suffix menus

For b2..7,r1..65535 try right literals, q6 thin at r>=64
or reciprocal F64 at r>=40960. Project ten-bit halves
to low three or six (then inner three), commuting with J.
Use head or suffix target shifts, zero for literals.
Bill all bits under strict T, prior C and 38n.

For b2..7 and 65536<=r<2^20 try even w6..32, dyadic
cubes and r mod w literals. Left adds r. Try raw and
rank max(1,d0−1)..min(q,d0+2). Ranked charges (w+1)2^q
state and w|E|+(w+1)2^(q−d) probes. Minimize T,R,layout.
Use J20(j) to give suffix difference j on low mask bits.
Read translated raw and full-rank annihilator, subtract
raw terms; use raw target at deficiency. Right <=(7/6)r.
Charge all forty upload bits under C and 38n.

Each disjoint dependency chooses first unit at a zero of
y or the whole indicator. Try pairs with product<=32,
single or ordinary. For s pivots store 2^(q−s) cosets
at L_s=ceil(log2(Q^(2^s))) bits. Read 2^(q−d−s) at full
rank. At w>=6,s<=2, L_s=2^s w+1, right <=32(w+1/2)2^q.
Also try s<=4 (same L_s), largest fitting cube first.
Bill all banks and raw, literals, masks, left Gold+r.
Require strict whole T under prior C and both caps.

### Width eight and joint allocations

Use r8192..2^20−1 at b2..7; b8 starts at 2^19 and uses
257 radix bits (five 64-bit limbs). Bill 2^20 L plus suffix
per role under 38n, T=2048L plus suffix,C=T+40. The b8
window ends below 9*2^20. For w6..32, use raw, ranked
or k<=4 banks. Bill E, all banks and 2^(q−d−k) packets
(fewer on deficiency). Keep nondominated T,R under cap.
Try first w and largest w*2^q<=r, then the one-width
frontier on the true remainder and residual budget.
Bill rings, offsets, projections and both uploads,
strict T under C and both state caps.

### Projected banks, cosets and syndromes

For (17,4,5), P=(0,1,2,5,6,9,15,16) has rows
89,170,52,0, rank3 and nullity5. The seven-position
prefix is for (16,4,4). Require projected rank<=|P|-k.

Order kernels by dimension then tuple; reuse a contained
k-space or lift the first k null vectors. Each bank stores
up to 2^(q−k) packets of 2^k residues. Full masks read
2^(q−d−k) packets in first eligible bank; deficiency uses raw.

Solve sum_i u_i y_i c_i=z at full rank. The normalized sum
returns D(i XOR (y AND c(a))) weighted by (-1)^(a dot z).
Subtract nonzero-a raw corrections. In bank V with preimage
Y, keep canonical u when some y_P in Y leaves
z+sum_(i∈P,u_i=y_i=1)c_i in the outside span at u_i=1.
This is invariant mod V. Sort representatives, minimize
count over z (integer ties), charge radix, raw and uploads.

Compare routing masks by eligible count then integer, to
the eligible bank adding fewest cosets (index ties).
Try all one-position swaps with nullity>=k and unique
lifted bases, keeping original P for coverage. Greedily
cover most unassigned masks in both fixed basis orders. Project
preimages to each bank's support for the span test and z.
Regroup by projection; move eligible groups only to shrink
actual union, reprojecting destinations. At most four passes.
Split by least added packets per newly covered eligible
mask, compared by cross products; require a complete route
beating single move or staying. At q16,d4 try offset20 (k3)
and10 (k4). Reprice actual unions under prior caps.

### Narrow and one-bit choices

Try widths2..32 then1..32, with ceil(log2(Q^(2^k)))
radix bits. Keep ranks, masks, literals and guards.
At b1 and 2^19<=r<2^20 use the same Gold head with
32 trits in 51 bits per cell and decode mod3.

### Cubic graph at dimension fourteen

Use v=(alpha,beta) with seven bits each, h(v)=(-1)^(alpha dot beta),
swap J and Q=2^b+1. For A from GRAPH, the indicator has ones at (0,1,2,123,4,85,30,55).
Start the Walsh array W at that indicator. For each a=0,...,6
replace entries x,x+2^a with their sum and difference whenever
bit a of x is zero. Each step inserts the corresponding character
factor, so W[beta]=B(beta)=sum_A chi_w(beta). With bit i denoting
beta=i, the resulting nonzero support with bit 0 cleared is
`01a596330f5599c3c399550f3396a500`. The mask where q vanishes is
`005a0000f0aa00003c660000cc6900ff`: for each mask m in CUBIC XOR the
mask with ones at all i satisfying i&m=m, then complement the 128
bits. Their bitwise AND is zero; hence B(beta)≠0 implies q(beta)=1
for beta≠0.
Build g by XORing these contributions for each monomial.
For t_i put t_i in g_i. For t_i t_j with i<j put t_j
in g_i. For t_i t_j t_k put the product of the other
two variables in each of the three corresponding coordinates.
In beta·(g(t)+g(t+beta)), the first two rules give beta_i
and beta_i beta_j. In the cubic rule each t-linear term
appears twice and the constant appears three times, leaving
beta_i beta_j beta_k. The sum is q(beta).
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
Bill transforms and writes. Keep strict T under C and 38n.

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

At q<=14 full masks use the first eligible dependency or
adaptive bank. Store the sorted union
of canonical cosets, recomputing ordinals transiently.
Deficiency reads raw. Charge occupied radix fields and
full padded left state under T,C and both 38n caps.
Minimize (T,C,R) with strict T or R under prior T,C.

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

### Query-level ranks and funding

For b>=5 each mask has 1024 fields. At cutoff k let
h=ceil(log2(k+1)), e_j=ceil(log2 binomial(1024,j)).
If j<=k store tag zero, h-bit count and e_j-bit colex
rank in 1+h+e_k bits. Otherwise store tag one.
With tag zero emit exactly the used prefix and then ordinary
b-bit residues in fixed field order; unrank the colex subset first.
Read and send 1+h+e_j+b(1024-j) bits. With tag one, use 128
successive variable-length cell records in public order. At all
b use the eight-bit reserved headers of thin-head.md. Read and
send prefix 0, 10 with position, 110 with lexicographic pair rank,
or 111 with eight flags, followed by b bits per ordinary field
in cell order. The client derives the residue count from each
prefix and so determines the next record boundary and the start
of the suffix. The four header lengths are 1,5,8,11 and each is
at most 1+4c for c sentinels in that cell. Thus with j>k the
actual probe and wire lengths per role are both at most
1+128L-(b-4)j. Gain per role from 128L is at least
min(128-max_(j<=k)(1+h+e_j-bj),(k+1)(b-4)-1).
Reserve 2^14(b+10+h+e_k); initial cutoffs are
0,1,2,4,8,12,16,24,32 with left suffix bound 32766
(r<2^14, rounded volume<2r except q0 width<=32).

Then fund all k0..32 at exact sizes. Try floor head
with literals and padded ceil head. Left suffix is r
for literals, dyadic and trimmed, zero at padded head,
w*2^q for rounded, banked and untrimmed. Right suffix
is previous right state minus head. Reprice real dyadic,
rounded banked, reachable, and balanced/permuted live
suffixes at w1..32 for b5..13. Test projected nullity.
Filter with ceil(r|E|/2^q) and packet charges against
best head gain and left >=r; survivors bill real peaks,
actual bank unions and padded or live left. Observe
prior T,C and strict T or R under both actual 38n caps.
Shifts, replies and views stay as above.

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
the swapped order. A key has 128 base choices plus relative B(s,v).
The common kernel is the intersection over relative
directions v, so there are 16384/|kernel| sorted keys.
Reserve exact headers and fields. Minimize state by
reached row and gain, retaining interval lengths. The
allowed Kraft mass falls with H, so binary search gives
the same minimum. Apply both actual role caps and guards.

At b8 split by row bit 4. In either 64-row half, four
16-cosets along span{1,2,4,32} each have rank5. Or use
three groups of sizes 21,21,22. For each bit-3 value
take all 16 rows with bit6=1 plus the first five with
bit6=0 in integer order; the remaining 22 have bit6=0.
The two direction spaces at fixed bit3 and fixed bit6
have bases (1,2,4,32,64) and (1,2,4,8,32) and both
have rank6. More than 16 points span the space, so
each key catalogue has exactly 8192 entries. Cross
one or both halves, billing radix, headers, fields and suffix.

At b4 use cells I_h={h,...,h+7} in the bit-4-zero half.
The 10-row groups are I_0 with {8,9}, I_32 with {40,42}.
For each (a,c,U,e) below take two seven-row groups, for
f=0,e. Take a+(f XOR U) except a+f, and c+(f XOR U):
(8,64,(0,3,4,7),1), (40,72,(0,1,4,5),2),
(96,104,(0,2,5,7),1). Finish with {96,97}; XOR 16
for the second half. The direction spans have ranks
5 at size10, 4 at size7, 2 at size2 by polarization.

At b5 take {v+2,...,v+15} for v=0,32,64,96 and combine
the eight leftover rows in one group. The 14-row rank is five. The leftover spans (1,32,64), rank6.
Other half uses separate eight-row cells, rank4.
Use 128*2^rank keys.

### Wide shared cubic fields

At h14..18 try floor head with literal or dyadic suffix,
or padded ceil head. Let a count real words including
a partial word, plus one for padding zero if needed.
For a<2^h delete the least absent label in [0,a] and
transform over Q=2^h−1. Store h bits per frequency. Left sends a.bit_length()
label bits; client inverts deletion. The cubic identity holds
in this odd ring. Else use Q=2^h+1 and one-bit cell
headers above. Combined head T and replies cost 2048h
plus label width or 256. State is h*2^14 each plus
2*2^14 for sentinel mode, and the label on left if used.
Bill real suffix states and replies and both 14-bit
masks under prior T,C, both caps and strict T or R.
Padding has no targets.

At 14*2^14−28<n<14*2^14 omit the partial last word
when needed to have fewer than 2^14 real words. Exclude
dummy slots from label search and encode residue zero.
Left adds the omitted literals to state and reply. Use
zero shift for literal targets, cubic recovery otherwise.
The label takes 14 bits and both state caps hold.

At b4 pair I_v,I_(v+8) for v=0,32,64,96, using the
seven-row rule with U=(0,2,5,7), e=1. Pair leftover
{v,v+1} across v=0,32 and v=64,96. The four-row spans
(1,32) have relative rank4, as do the seven-row groups.
XOR 16 for the other half. All 20 groups use 2048 keys. Radix widths 229,131 and header depths
46,27 give head state 1810432 and per-role gain 36.
