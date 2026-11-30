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
Trace coefficient (b+a³)^10+u+B_a(w) gives fiber sum
32 H(x,x+beta). Pair x,x+beta at beta≠0, alpha dot beta=0.
At beta=0 only alpha=0 survives: (1+h)f=2^16 delta.

## State and views

At n=b*2^20,b2..7 set Q=2^b+1,L=ceil(log2(Q^32)).
Role j transforms D h^j, packing (a,b0,Z+B_(a+s)(w),w)
in w order per cell (s,a,b0,Z). State 2^20 L <=38n.
Use uniform masks x,x+Ji. For (s,t,U,W) read at
Z=U+(b0+t+(a+s)^3)^10+B_(a+s)(W) in row (a,b0).
Subtract mask for A fiber. Read 1024 cells per role,
sign by chi_offset(i) and h(i) on right, normalize
2^16 chi_x(i)D(i) mod Q. T=2048L,C=T+40. Bill transforms,
writes, arithmetic and randomness at prior C and strict T.
Related: https://arxiv.org/abs/2611.11859, https://arxiv.org/abs/2608.23888.

## Gold suffix menus

For b2..7,r1..65535 try right literals, q6 thin from64
or reciprocal F64 from40960. Project ten-bit halves to
low three or six then three, commuting with J. Literal
targets use zero shift.

For b2..7 try r>=8192; b8 starts at 2^19 with 257-bit
cells, below 9*2^20 total. Use even w6..32 and largest
w*2^q<=r, nondominated (T,R), then one-width remainder
under the residual cap. Try raw or ranks
max(1,d0−1)..min(q,d0+2), and k<=4 dependency banks.
Unbanked costs are (w+1)2^q state and w|E|+(w+1)2^(q−d)
probes. Shift target J20(j), read translated E and full
annihilator, subtract raw or use raw on deficiency.
Choose first unit at a zero of y, else whole indicator;
try one or two disjoint dependencies of product<=32.
With s pivots store 2^(q−s) cosets of L_s-bit packets,
L_s=ceil(log2(Q^(2^s))); read 2^(q−d−s) at full rank.
For w>=6,s<=2, L_s=2^s w+1. Bank state
<=32(w+1/2)2^q. Bill exact literals, masks, fields,
raw, left and right states under strict T, prior C and
38n per role. Head T=2048L and C=T+40.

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
swap J and Q=2^b+1.
For A from GRAPH, the indicator has ones at (0,1,2,123,4,85,30,55).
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

### Permuted live raw bits

Transform word i at P(i), zero-filling. Left stores r
real bits; raw offset u reads the live prefix of P^-1(x+u).
Restore zeros and use original decoder at shift P(i).
Let W(i)=min(w,max(0,r−wi)). Raw peak is
max_x sum_(u∈E) W(P^-1(x+u)). For shear
P(i)=i+e_top parity(m&i), use least m<2^(q−1)
minimizing |Walsh(1_E)(e_top+m)|; relabel at P^t.
Also try P(i)=rev_q(ai mod2^q) at
a∈{1,5,29,40503,27947,43361}. Filter by r|E|/2^q.
Convolve 1_E and W∘P^-1 via three Walsh transforms
and product modulo 2^(2q+6)>w*2^(2q), then divide
the max by 2^q. Least seed on ties. Use head swap Ji
and exact state/cost guards.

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

### Query ranks and exact funding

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

Then try k0..32 with actual states. Offer floor with
literals and padded ceil. Left suffix is r if literal,
dyadic or trimmed, zero at padded head, w*2^q otherwise.
Subtract old head from right to get suffix state. At b5..13
reprice dyadic, banked, reached and trimmed suffixes at
w1..32, testing projected nullity. Filter by mean raw
ceil(r|E|/2^q) plus packet charge against best possible
head gain with left >=r. Bill real peaks and used banks.
Keep prior T,C and strict T or R within both 38n caps.
Reuse the shifts and suffix parsing.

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

For h14..18 use floor head plus literal or dyadic suffix,
or padded ceil head. Count real words a, including partial
and one zero if needed. For a<2^h delete least missing
label in [0,a], store h-bit spectra mod 2^h−1, and send
the a.bit_length() label from left. Else use 2^h+1 and
one-bit cell headers. Total over both roles is 2048h plus label or
256; state h*2^14 each plus 2*2^14 for sentinels and the
left label. Bill suffix, two 14-bit masks, and both caps.
Padding has no targets. When 0<14*2^14−n<28 use
literal partial tail as needed for fewer than 2^14 real
words. Dummy residues are zero. Send 14 label bits;
literal targets use zero shift and others cubic recovery.

At b4 pair I_v,I_(v+8), v=0,32,64,96, with U=(0,2,5,7),
e=1, and pair leftovers {v,v+1} across v=0,32 and 64,96.
The four-row spans (1,32) and seven-row groups give
rank4. XOR16 for other half. Twenty groups have 2048
keys each. Widths 229,131 and depths 46,27 give head
1810432 and gain36 per role.

### Dense cell escape

Keep short classes. For j sentinels read cell header at
H_j=(1,5,8,11,11,11,11,11,11), or (1,9,...,9) at b>=8.
Concavity maximizes sum at balanced j=ar+t across r
rows: (r−t)H_a+tH_(a+1), ignoring the t=0 term. Net of bj
this is nonincreasing. Require net at k+1 <=p−D for
escape D. Charge 128r headers of 8 or 1 bits. Negative r
marks use only if exact state falls; both caps apply.

### Split dense cell layouts

At b5 use one or two mixed halves.
Four rank5 groups of 14 and one rank6 group of 8 per
mixed half; the unmixed half uses eight rank4 groups of 8.
Dense state is 1792r+K*H per group. Radix savings
and state give (81,2179072),(82,2949120). Bill suffixes;
enforce both caps, prior T,C and strict T or R.
