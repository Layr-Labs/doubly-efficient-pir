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

For n=b*2^20,b2..7, Q=2^b+1, L=ceil(log2(Q^32)).
Role j transforms D h^j. In cell (s,a,b0,Z) pack
(a,b0,Z+B_(a+s)(w),w) in w order. State 2^20 L<=38n.
For mask (s,t,U,W) read row (a,b0) at
Z=U+(b0+t+(a+s)^3)^10+B_(a+s)(W). Subtract mask for A
fiber. Uniform x,x+Ji, 1024 cells per role, sign both by
chi_offset(i), right also h(i). Normalize 2^16 chi_x(i)D(i).
T=2048L,C=T+40. Charge transforms, writes and work.
Related: https://arxiv.org/abs/2611.11859, https://arxiv.org/abs/2608.23888.

## Gold suffix menus

At b2..7,r<=65535 use right literals, q6 thin from64 or
F64 from40960. Project halves to low3 or low6 then low3;
commute with J, zero shift for literals.
At b2..7,r>=8192 or b8,r>=2^19 (257-bit cells, n<9*2^20)
try even w6..32, largest cube<=r, nondominated T,R and
one-width remainder under residual cap. Raw or ranks
max(1,d0−1)..min(q,d0+2), up to four dependency banks.
Unbanked S=(w+1)2^q,T=w|E|+(w+1)2^(q−d). Shift J20(j);
raw on deficiency, else translated E and annihilator
with corrections. Choose first unit at zero of y or
whole indicator; try 1–2 disjoint dependencies, product<=32.
With s pivots store 2^(q−s) packets at L_s=ceil(log2(Q^(2^s))),
read 2^(q−d−s). For w>=6,s<=2 get L_s=2^s w+1.
Bank S<=32(w+1/2)2^q. Bill actual fields, tails and masks
under prior C, strict T, both 38n caps.

### Projected banks, cosets and syndromes

At (17,4,5) use P=(0,1,2,5,6,9,15,16), rows89,170,52,0,
rank3, nullity5. First seven for (16,4,4). Require
rank<=|P|−k. Order kernels by dimension/tuple, reuse
contained k-space or lift first k null vectors. Bank at
most 2^(q−k) packets, full masks read 2^(q−d−k) from
first eligible bank; deficiency uses raw.

Solve sum_i u_i y_i c_i=z; normalize to D(i XOR (y AND c(a)))
weighted by (-1)^(a dot z), subtract nonzero-a raw.
For bank V, preimage Y keep canonical u if some y_P in Y
leaves z+sum_(i∈P,u_i=y_i=1)c_i in outside span at u_i=1.
Invariant mod V. Sort reps, minimize count over z (integer ties).
Bill radix, raw, masks. Route by eligible count/integer;
choose fewest new cosets (index ties). Try one-position
swaps retaining P, nullity>=k, distinct lifted bases.
Greedy most unassigned in both basis orders. Project to
bank support and move equal eligible projected groups to
shrink union, reproject destination, <=4 passes. Split
by least new packets per newly covered mask, compare
cross products; complete routing must beat move or stay.
At q16,d4 offsets20(k3),10(k4). Use prior caps.

### Narrow and one-bit choices

Try w2..32 then1..32, radix ceil(log2(Q^(2^k))).
Keep ranks, masks, literals, guards. At b1 and
2^19<=r<2^20 use Gold with 32 trits in 51 bits mod3.

### Cubic graph at dimension fourteen

Use seven-bit halves v=(alpha,beta), h=(-1)^(alpha·beta),
swap J, Q=2^b+1.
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

At n=b*2^14+r, b1..13,r0..255 transform D,hD. Cell
(t,a,c) packs (t,j,F(j+a)+c) by j in L=ceil(log2(Q^8)).
Use r left literals. Mask x visits x+E via upper bits
plus g(t+x_low). Upload uniform x,x+Ji (i=0 for literal),
sign by chi_e(i), right also h(i). Normalize
2048 chi_x(i)D(i). Views depend only on each uniform mask.

T=256L+r,C=T+28, states 2^14 L plus left r.
Bill transforms and writes, strict T under C,38n.

#### Shared pair for width two

Pair even a,c with a+1,c+F(a)+F(a+1). Share j0,1 in
five radix-five bits, then two 14-bit private fields.
8192 groups use 270336 bits per role; read 19 per cell.

#### Coded suffix and zero padding

Try w1..32, descending dyadic cubes, genuine literals.
Raw sends all. Rank-d bills w|E|+(w+1)2^(q−d), right
(w+1)2^q; skip spectrum on deficiency. Left adds r.
Shift Ji for head, padded suffix index or zero for literals.
Try padded head ceil(n/2^14)<=13, T=256L,C=T+28, shared
width two, or floor head plus least w*2^q>=r at each w,
q<=14. Bill full transforms, zero fills and both caps;
keep strict T under C.

#### Packet banks in the rounded suffix

For k1..4 disjoint dependencies including exact volume,
store all banks of 2^(q−k) cosets at L_k=ceil(log2(Q^(2^k))).
Full right masks read 2^(q−d−k) packets in the independent
annihilating bank; deficiency uses raw. Tail T=w|E|+
L_k*2^(q−d−k). Bill all banks and actual left under caps.

### Reachable graph packets

At q<=14 use first eligible bank, raw on deficiency.
Store sorted coset union, recompute ordinals. Bill used
fields and padded left under both caps and prior T,C.

### Permuted live raw bits

Transform padded words at P(i). Read live W(P^-1(x+u))
bits, W(i)=min(w,max(0,r−wi)); shift P(i), restore zeros.
Peak max of 1_E*(W∘P^-1). Try shear i+e_top parity(m&i)
with least m<2^(q−1) minimizing |Walsh(1_E)(e_top+m)|,
relabel by P^t. Try rev_q(ai mod2^q) at a=1,5,29,40503,
27947,43361. Filter by r|E|/2^q. Three Walsh transforms
and product mod 2^(2q+6)>w*2^(2q), divide max by 2^q.
Least seed on ties, head shift Ji, exact guards.

### Shared cubic head frequencies

For 65536<=n<14*2^14,b>=4 store b bits and flag per
(t,u), zero slot at sentinel. Cell (t,a,c) visits
u=j|(F(j+a)+c)<<3,j0..7. Use thin-head.md H=8 at b<8,
else1. Reserve 2^14(b+1+H) per role. Read <=L, send L=8b+1.
Bill transforms, headers and suffixes.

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

Try k0..32. Left suffix r for literal/dyadic/trimmed,
zero for padded, else w*2^q. Remove old head from
right. Reprice dyadic, banked, reached and trimmed
w1..32 at b5..13 with projected nullity. Filter mean raw
ceil(r|E|/2^q)+packet bill versus best head gain, left>=r.
Bill peaks and banks, same shifts, parsing and guards.

### Bundles of cubic rows

At b4..6 use a span{1,2} quads, p axis-1 pairs, singles.
Relative orientation is G(t+v)+G(t)+B(s,v), with bilinear
B(s,v)=G(s+v)+G(s)+G(v)+G(0). Columns at v1,v2:
(0,0,0,16,8200,0,2048). Ranks2,3 give 512,1024 keys.
Pack P_r=ceil(log2(Q^(8r))) for r rows, unbundle for decode.
State 512pP_2+1024aP_4+(128−4a−2p)128(b+9), gain rL−P_r.
Apply literal, padded, shared placements with both caps,
prior T,C and strict T or R.

### Shared sentinel subsets in row bundles

At L=bm+p use b-bit slots and flags. For j<=k encode
sentinels by colex at length p+bj or cap min(H,p+bj).
Other sets use D bits plus m flags. Set
F=2^H−sum_(j<=k)binom(m,j)2^max(0,H−p−bj)>0 and
D=H−floor(log2 F). Require D+m<=p+b(k+1).
Original H=p+bk; capped codec minimizes H. These lengths
maximize free space. Sort by length and tag, shift next
start to its length. Add b probes per ordinary digit.

### Rank packets and placement

Group aligned rows in descending sizes 1,2,4,8,16.
Capped widths are b4..6 or b7..8 at 7*2^14<=n<9*2^14.
Long packets add 32,64,128 rows and use b4..13.
Longer packets swap row bits 4,5. Initial spans use
(1,2,4,8,32,16,64). Relative orientation is
B(s,v)=G(s+v)+G(s)+G(v)+G(0); columns for v32 are
(0,0,16,64,4,0,8). Ranks 2,3,4,5,6,7,7 at r>=2 give
min(256r,16384) keys with 128 base choices. State stores
that many headers and 128r(b+1) field bits; reuse
singletons. At fixed total rows and gain minimize state;
keep shifts, both caps and strict T or R under T,C.

Consecutive intervals in swapped order use the
intersection of B(s,v) kernels. There are
16384/|kernel| sorted keys. Minimize state at each
row end and gain, keeping the interval lengths;
bill exact fields and headers under the same guards.
Binary search gives the same Kraft minimum.

At b8 split by bit4. Each half: four span{1,2,4,32}
cosets (16,rank5), or 21,21,22. Per bit3 take 16 rows
at bit6=1 plus first five at bit6=0; then the last 22.
Bases (1,2,4,32,64),(1,2,4,8,32) rank6; size>16 spans,
8192 keys. Cross one or both halves, bill all bits.

At b4 use I_h={h,...,h+7} where bit4=0. Size10:
I_0+{8,9}, I_32+{40,42} (unions). For each (a,c,U,e)
and f=0,e use a+(f XOR U) except a+f, with c+(f XOR U):
(8,64,(0,3,4,7),1),(40,72,(0,1,4,5),2),
(96,104,(0,2,5,7),1). Add {96,97}; XOR16 for second
half. Ranks by polarization 5,4,2 at sizes 10,7,2.

At b5 take {v+2,...,v+15}, v=0,32,64,96, rank5.
Join eight leftovers; span(1,32,64), rank6. Other half
uses eight-row cells, rank4. Use 128*2^rank keys.

### Wide shared cubic fields

At h14..18 try floor+literal/dyadic or padded ceil.
Count a words incl. partial and zero if used. For a<2^h
delete least absent in [0,a], store h-bit spectra mod2^h−1,
send a.bit_length() label at left; else mod2^h+1 with
one-bit headers. T=2048h+label or +256, S=h*2^14
plus 2*2^14 for sentinels and label at left. Bill tails,
masks and caps. At 0<14*2^14−n<28 remove partial tail
as literal if needed to keep fewer than 2^14 real words.
Zero dummy residues, no targets. Send 14 label bits,
zero shift for literals.

At b4 pair I_v,I_(v+8), v=0,32,64,96, U=(0,2,5,7),e=1.
Pair leftovers {v,v+1} across v=0,32 and 64,96.
Four-row span(1,32) and seven-row groups rank4. XOR16
other half. Twenty groups have 2048 keys. Widths229,131
and depths46,27 give state1810432, gain36 per role.

### Dense cell escape

Keep short classes. Cell charge for j sentinels is
H_j=(1,5,8,11,11,11,11,11,11), or (1,9,...,9) at b>=8.
Concavity gives worst sum (r−t)H_a+tH_(a+1) for j=ar+t.
Net of bj is nonincreasing. For escape D need net at
k+1<=p−D. Reserve 128r headers of 8 or 1 bits; negative
r marks use when exact state falls. Apply both caps.

### Split dense cell layouts

At b5 use one or two mixed halves.
Four rank5 groups of 14 and one rank6 group of 8 per
mixed half; the unmixed half uses eight rank4 groups of 8.
Dense state is 1792r+K*H per group. Radix savings
and state give (81,2179072),(82,2949120). Bill suffixes;
enforce both caps, prior T,C and strict T or R.

### Mixed width-four halves

Bit16=1 uses paired leftovers. At bit16=0 the groups
below have ranks 4,4,5,5,5,5,5:

0 1 4 96 97 100 101
2 5 7 9 11 12 14
3 6 64 65 66 67 68 69 70 71
8 10 13 15 72 73 74 75 76 77
32 33 34 35 36 37 38 39 40 45
41 42 43 44 46 47 98 99 102 103
78 79 104 105 106 107 108 109 110 111

Ordinary capped headers give state2609152, gain37.
Bill tails with both caps, prior T,C and strict T or R.

### Padded grouped heads

For h4,5 pad up to h*2^14 with zeros. Use paired leftovers
at h4 or split dense at h5. No tail or label.
T=256(8h+1)−2gain,C=T+28, both states S. Keep caps,
prior T,C and strict T or R; targets only use real bits.

### Narrow capped row intervals

For h1..3 use ordinary capped intervals. Singleton
(P,H,k,D)=(13,9,4,2),(19,8,3,3),(26,7,2,2).
Try floor with literals or padded ceil. Exact L_1 gives
T=256L_1+literal−2gain,C=T+28, and left adds literals.
Keep prior T,C, both caps, strict T or R and masks.

### Six-bit projected cubic heads

Restrict beta,t to even masks and project u,G by >>1.
Dot products against even beta retain all phases. For
nonzero beta, t -> t+beta stays in the even rows and
the certified seven-bit cancellation still applies.
At beta=0 sum over 64 rows and eight weighted entries.
Projection gives seven frequencies with one of weight two.
Thus (1+h)f=1024 delta. Row t reads orientation
x_hi XOR (G(2(t XOR x_low))>>1), a 23-bit radix-nine
packet. Decode with multiplicities and normalize mod9.
Use uniform 12-bit masks with swap, zero shift for literals.
At 8192<n<16384 use 4096 padded or full triples.
With left literals r, T=2944+r,C=T+24, states94208+r,94208.
Both caps, prior T,C and strict T or R.

### Grouped six-bit rows

Pack 7r digits with capped heads. K=64 times relative
orientation count on 64 low masks. State256r+KH.
Gain49 swaps row bits3,4 with interval lengths
4 5 4 5 5 5 4 4 8 4 4 8 4
S377856. Gain50 uses these groups:

1 2 20 21 22
5 6 7 17 19
33 34 52 53 55
41 43 60 61 63
0 3 4 18 23
8 10 16 29 30
9 11 28 31 40
32 35 42 54 62
12 13 14 15 24 25 26 27
36 37 38 39 48 49 50 51
44 45 46 47 56 57 58 59

S448512. T=2944−2gain+r,C=T+24, left S+r.
Both caps and prior T,C.

### Compatible six-bit cubic center

Six-bit ANF masks for the same gradient:
4 6 9 10 16 18 20 32 36 38 41 42 48 50 52
The six-bit butterfly uses frequencies (0,0,1,61,2,42,15,27),
retaining their multiplicities. The nonorigin B support mask is
`13653f5995f35630`. XORing the monomial masks as above gives
zero-set mask `000000006a0ca9cf`; their AND is zero. Use the
same per-monomial shift and cone cancellation. Rows:

15 24 34 53
0 13 19 23 26
1 2 7 21 22
3 8 14 20 25
4 5 12 18 27
6 10 16 17 28
9 11 29 30 31
32 37 50 51 55
33 39 41 47 62
35 42 48 52 61
36 40 45 54 63
38 43 44 49 60
46 56 57 58 59

Ranks4 then twelve rank3. Per role width89+12*111=1421,
state258048. T=2842+r,C=T+24,left adds r. Both caps,
prior T,C and strict T or R.

### Compatible seven-bit cubic center

Gradient ANF masks:
8 9 12 16 24 25 28 32 36 40 48 52 56 64 66 68 72 80 82 84 88 96 112
The cubic-zero mask is `000069cc0000663c0000aaf000005aff`
by the same monomial XOR, with beta as bit index. Its AND with
the original nonorigin B support mask is zero. Use the same
per-monomial shift and cone cancellation.
At b4 the four-row groups now rank3, others unchanged:
paired gain36/S1699840, mixed gain37/S2553856.
At b5 double mixed leftovers rank4, gain82/S2506752.
Prior T,C, both caps, strict T or R.
