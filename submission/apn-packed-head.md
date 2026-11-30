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

At n=b*2^20,b2..7, take Q=2^b+1,L=ceil(log2(Q^32)).
Role j transforms D h^j. For each s,a,b0,Z in E
pack frequencies (a,b0,Z+B_(a+s)(w),w) in w order.
Lexicographic cells use 2^20 L bits per role (<=38n).
Discard setup buffers and original words.

Send uniform twenty-bit r and r+Ji. At mask (s,t,U,W)
row (a,b0) uses Z=U+(b0+t+(a+s)^3)^10+B_(a+s)(W).
Subtracting the mask yields the A fiber at (a+s,b0+t).
Read 1024 L-bit cells per role and weight by chi_offset(i),
with h(i) for the right. The cone gives 2^16 chi_r(i)D(i);
normalize by units and recover the bit. Uniform masks give
uniform local views for fixed states. Keep no client hint.

Use T=2048L,C=T+40, only strict T under prior C.
Charge transforms, all orientations, writes, arithmetic,
unpacking and twenty random bits. This finite menu
preserves eventual bounds. Replay in apn_packed_price.py
and apn_packed_replay.cpp. Related: https://arxiv.org/abs/2611.11859
and https://arxiv.org/abs/2608.23888.

## Short Gold suffixes

At b2..7,1<=r<=65535 try true right literals, q6 thin at
r>=64 and reciprocal F64 at r>=40960. Use the low three
or six bits of each ten-bit half, then three for the inner
thin suffix. These projections commute with J. Embed real
suffix targets, using full head and zero literal shifts.
Bill appended states, actual suffix reads and replies,
2048L and uploads. Require both 38n caps and strict T
under prior C.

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

In a zero-sum family choose the first unit on a zero
of y or its whole indicator, annihilating masked rows.
Try a second disjoint family if size product <=32; keep
single and ordinary options. Each s-tuple has distinct
pivots and 2^(q−s) cosets. Pack 2^s digits in subset order
at zero-pivot representatives, L_s=ceil(log2(Q^(2^s))).
At full rank read 2^(q−d−s) packets in its bank. Bill all
banks, raw, literals and uploads. For w>=6,s<=2, L_s=
2^s w+1 and right state is <=32(w+1/2)2^q per block.

## Whole-state funding

Try up to four disjoint dependencies largest cube first,
choosing largest s funded within 38n for the right state.
For w>=6,s<=4, L_s=2^s w+1. Left stores Gold and r bits.
Keep strict whole T within prior C.

### Width eight and joint suffix allocation

Use 8192<=r<2^20 at b2..7; at b8 use 2^19<=r<2^20
and radix-257 cells of 257 bits (five 64-bit limbs).
Bill 2^20 L bits per role plus suffix within 38n,
T=2048L plus suffix and C=T+40. At n9437183,
(664752,645653,9296473) becomes (634781,634821,357395412).

For w=6..32 use dyadic suffix cubes, choosing raw, ranked
or k<=4 disjoint-family packets. Bill actual E, all banks
and 2^(q−d−k) packets at full rank, fewer on deficiency.
Start at real literals; add public costs, keep least T at
each R and prune dominated pairs and excess right state.
Minimize T,R then tuple order. Left keeps Gold and r bits.
Also select each first w and largest q with w*2^q<=r.
For its nondominated modes use the one-width frontier on
the true remainder and residual budget. Use actual rings,
offsets and projected masks. Keep strict T under prior C
and both caps, including 40 upload bits.

### Projected banks, reachable cosets and syndromes

The (17,4,5) positions (0,1,2,5,6,9,15,16) give masks
89,170,52,0 with distinct leading positions for the nonzero
rows: rank three and nullity five before masking. The seven
positions (0,1,2,5,6,9,15) belong to (16,4,4). Require
actual projected rank <=|P|-k before offering a bank.

Order kernels by dimension and tuple. Reuse a contained
k-space or lift the first k null basis vectors.
Each bank holds up to 2^(q-k) radix packets of 2^k residues.
Full masks read 2^(q-d-k) packets from the first contained
bank; deficient masks read raw. Offer in both planner parts.

For full rank solve sum_i u_i y_i c_i=z. The normalized
character sum gives sum_a D(i XOR (y AND c(a))) with signs
(-1)^(a dot z). Subtract nonzero-a signed raw terms at
offsets y AND NOT c(a). For bank V with projected mask
preimage Y, retain canonical u if some y_P in Y leaves
z+sum_(i in P, u_i=y_i=1)c_i in the span of outside
columns with u_i=1. This includes all reached addresses
and is invariant modulo V. Sort public representatives.
Minimize packets over z (integer ties); bill radix, raw
union and uploads.

Try assigning masks by eligible bank count then integer to
the eligible bank adding fewest cosets (bank-index ties).
Compare first-valid routing; equal T can lower R under C and
state caps. All routes and allocations are public.

Try one-position swaps of P with nullity >=k, deduplicating
lifted reduced bases. Original P ensures coverage. Greedily
cover most remaining masks using two fixed basis orders.
Project mask preimages onto each bank's own support for
the span test and optimize z. Regroup by support projection.
A group can move to a bank all its members annihilate.
Reproject there and preserve other source unions. Accept
only strict packet savings, at most four passes. Also try
splitting a group, each eligible destination used once,
favoring fewest new packets per remaining eligible mask
by cross products. Require a complete route beating the best
single move or staying. At q16,d4 try cover offsets 20 at
k3 and 10 at k4. Use actual unions and retain the better
inherited plan under whole caps.

### Narrow suffix words

Try widths 2..32 and 1..32 at both choices. Use Q=2^b+1 and
ceil(log2(Q^(2^k))) bits per packet, with trits at b=1.
Keep rank menus and shared 20-bit masks, charge true literals,
and enforce 38n and the prior T,C. All added shapes are finite.

### One-bit head

At b=1 also offer the same head when 2^19<=r<2^20.
Thirty-two trits take 51 bits per cell in each full state.
Use the same suffix menu and 38n state cap under prior T,C.
The addressed decoder works in the odd ring modulo three.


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

#### A true coded suffix

For 0<r<2^14 try widths 1..32, descending dyadic cubes
and genuine literals with priced_walsh_block. Raw sends
all words. Ranked probes are b_t|E|+(b_t+1)2^(q−d),
with (b_t+1)2^q right bits and deficient rank skipping
the spectral reply. Left stores r bits. Use delta=Ji
for head, zero-extended local word index for tail and
zero for literals in shared fourteen-bit masks. Reply
with all components, parsing by public rank. Charge
all fields and literals, require strict T under C and 38n.

#### Padding the last cube

For nonmultiples set b=ceil(n/2^14)<=13 and append zeros
through b*2^14. Only real bits are targets, even in the
partial word. Charge T=256L, C=T+28, both full states
with shared pairs at width two, both transforms, input
read, zeros and writes. Require 38n and strict T under C.

#### Padding only the suffix

Keep the full cubic head at width b with true r=n-b*2^14.
For w=1..32 choose the least w*2^q>=r and offer it
when strictly larger with q<=14. Fill its extra bits with public zeros on the left
and transform that full cube in ranked mode. Charge
all padded left bits, all right fields and actual probes,
including raw corrections from padding. Use the same
shared masks and one ordinary local suffix word index
for a valid suffix target. Its last real word may contain
zeros after the requested bit. There is no separate
literal reply. Keep strict T under prior C and 38n.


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

For q<=14 offer dependency banks from tail_block_options
and the adaptive projection banks. For each full-rank y
take its first orthogonal bank and its canonical flat
representatives. Store the union for each bank in sorted
order. Recompute these public ordinals transiently, with
no persistent index. Deficient y reads raw only. Charge all
retained radix bits and full padded left bits. Packet reads,
shared masks and T,C are as for banked tails. Minimize
(T,C,R) within prior T,C and both 38n caps, requiring
a strict T or R decrease. Enumeration is finite.
Public reachability differs from finite-difference evaluation.

### Live raw bits under public permutations

For either placement P, put logical suffix word i at P(i)
before the right transform, zeroing absent bits. The left
stores just r bits and at mask x, offset u reads only the
live prefix at P^-1(x+u). The client restores zeros from x.
Use head difference Ji or suffix P(i), both with the same
uniform fourteen-bit masks. Keep head and retained right
packets, and the original signed or deficient decoder at
the physical index. Left state is head plus r.

With W(i)=min(w,max(0,r-w*i)), the exact raw maximum is
max_x sum_(u in E) W(P^-1(x+u)). For shear
P(i)=i+e_top parity(m&i), choose least m<2^(q−1)
minimizing |Walsh(1_E)(e_top+m)|. Relabel x by P;
the XOR convolution uses W and 1_(P(E)). Its indicator
spectrum indexes the original at P^t(a), adding m when
a's top bit is one.

Also try P(i)=rev_q(ai mod 2^q), a in
{1,5,29,40503,27947,43361}, rev_q reversing q bits.
In physical coordinates convolve 1_E and W(P^-1(v)).
The mean r|E|/2^q is a lower bound for prefiltering.
Minimize exact peak with least residue ties.

Transform both inputs, multiply, and transform again.
The modulus 2^(2q+6) exceeds scaled counts w*2^(2q).
Divide the largest residue by 2^q. Add all spectral probes,
both replies and uploads within prior C and both 38n caps,
requiring strict T. All sizes are bounded. Skipping public
padding in shifted raw reads differs from finite differences.


### Shared cubic head frequencies

For a selected graph plan at 65536<=n<14*2^14, b>=4,
keep its exact masks, suffix and two ordered replies.
For each role store one b-bit slot (zero at sentinel)
and a flag per actual frequency (t,u). For packet (t,a,c)
look up the eight frequencies u=j|(F(j+a)+c)<<3.
Use the shared sentinel headers from thin-head.md, with
reservation H=8 for b<8 and H=1 otherwise. Both the
2^14 frequency slots and 2^14 packet headers have public
addresses independent of the database. Decode each cell
before sending the original L=8b+1 bits. Each cell costs
at most L genuine reads and the prior suffix bills stand.

The two states each replace 2^14 L head bits by
2^14(b+1+H). T,C stay valid and both states decrease
by their positive difference. Compute both transforms
and build all headers at setup. All windows are bounded.
This shares frequency storage across repeated cell addresses.


### Query-level sentinel ranks

For these graph heads at b>=5, reserve the compact
eight-bit header at every cell. Each local mask indexes
an additional fixed header for its 1024 ordered fields.
For cutoff k in 0,1,2,4,8,12,16,24,32 put h=ceil(log2(k+1))
and e_j=ceil(log2 binomial(1024,j)). With j<=k sentinels
write tag zero, the h-bit count and e_j-bit combinadic
rank of their increasing field ordinals, padded to
1+h+e_k. With j>k write tag one. Both roles retain exact
frequency slots and flags.

Read and emit only the tag, count and used rank in the
small case, then b bits for each ordinary field. In the
large case emit tag one and the successive compact cell
headers and ordinary fields as read. These encodings
parse from the prefix and restore the exact ordered
residues before the same decoder and suffix parsing.
With j sentinels, compact headers cost <=128+4j reads.
The gain per role against 128(8b+1), also in wire bits, is
min(128-max_(j<=k)(1+h+e_j-bj),(k+1)(b-4)-1).
Store 2^14(b+10+h+e_k) head bits per role. Any genuine
or rounded left suffix has <=32766 bits. A rounded
cube has width <=32 if q=0 and volume <2r if q>=1
by minimality of q and r<2^14. Padded heads have no suffix. Bill exact right suffix, and keep
positive whole gains within both 38n caps. All masks,
uniform local views and finite index bounds persist.

### Exact funding and separate head placements

Try every cutoff k=0..32, from the selected shared head and
two fresh placements: floor width with all r true literals on
the left, or ceil width with public zero padding and no literal.
Charge the same head formula and exact appended state per role.
For existing suffixes, left size is r for literals, coded dyadic
or trimmed layouts, zero for padded heads, and w*2^q for
rounded, banked or untrimmed reachable cubes. Right suffix
size is the earlier right total minus its head. This restores
capacity when the generic left reserve exceeds the actual state.
Keep prior T,C and both 38n caps with strict T or right-state
gain. Literal targets use word zero; padded targets are real
partial or full words. Replies keep the rank prefix parsing.
