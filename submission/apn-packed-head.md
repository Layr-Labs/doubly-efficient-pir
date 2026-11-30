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

At b>=5 reserve 8-bit headers in every cell. Each local
mask also indexes a fixed slot for its 1024 queried fields.
For cutoff k, define h=ceil(log2(k+1)), e_j=ceil(log2
binomial(1024,j)). If j<=k store tag zero, h-bit count,
e_j-bit combinadic ordinal of sentinel positions and padding
to 1+h+e_k. Otherwise tag one. Exact slots and flags remain.

The reply emits tag, count, actual rank and ordinary b-bit
fields when small. Otherwise emit tag and each used compact
cell header and ordinary field. Parsing by tag and count or
by each cell restores ordered residues and identifies the
old suffix boundary. Compact headers cost <=128+4j bits
with j sentinels. The per-role probe and wire gain from 128L
is min(128-max_(j<=k)(1+h+e_j-bj),(k+1)(b-4)-1).
Each head reserves 2^14(b+10+h+e_k) bits. Initially try
k in {0,1,2,4,8,12,16,24,32}, billing exact right suffix
and 32766 as a left suffix bound: actual r<2^14,
rounded q=0 width<=32, and q>=1 volume<2r. Padded heads
send no suffix. Require positive gains under 38n.

### Exact funding and reopened suffixes

Try all k=0..32 with exact states by role. Reopen a floor
head with r true left literals and a ceil head with zeros.
For inherited plans left suffix costs r for literal,
coded dyadic or trimmed, zero for padded head and w*2^q
for rounded, banked or untrimmed reachable cubes. The old
right state minus its head is the exact right suffix bill.
Literal shift is zero and padded targets are real bits.

At floor widths b5..13,r>0 reprice the width-optimized
dyadic code and rounded widths1..32 including positive
dependency banks. Keep their real probes and fields.
Also offer all contained-bank unions and balanced or
permuted live-bit layouts from the earlier bank selector.
Apply the projected nullity guard. Before pricing exact
peaks, use raw mean ceil(r|E|/2^q) plus spectral debit.
The head gain bound considers every cutoff that could
fit with left suffix at least r. Survivors bill true peak
and exact sorted bank union. Left is r when trimmed,
w*2^q otherwise. Retain strict T or right-state gain with
both T,C within prior and both state sizes <=38n. Prefix
parsing, physical suffix shifts and uniform views hold.
The windows are finite and all indices persist.

### Bundles of cubic rows

For width b4..6 bundle first a adjacent four-row groups,
next p adjacent pairs, and leave remaining rows shared
single. Groups are cosets of span{1,2} or span{1}.
Let B(s,v)=g(s+v)+g(s)+g(v)+g(0). If a group's base
row is t, the orientation difference at t+v is
g(t+v)+g(t)+B(s,v) for low mask s. For pairing v=1,
the seven columns of B(s,1) are (0,0,0,16,8,0,0).
For a quadruple, encode the pair (B(s,1),B(s,2)) in
low/high seven bits: (0,0,0,16,8200,0,2048).
Their independent nonzero columns have ranks two and
three. The remaining v=3 uses the sum of the two
bilinear columns. As the high mask can choose any base
orientation, there are exactly 512 pair and 1024 quadruple
keys per group. Sort the actual ordered orientation keys.

At setup pack each key's 16 or 32 genuine residues in
row order at P_m=ceil(log2(Q^(8m))) for m=2,4. Read and
send that complete packet, dividing back into the old
fields before signed decoding. Singles use compact headers
and each legacy L-bit packet. Per-role head state is
(128−4a−2p)128(b+9)+1024aP_4+512pP_2. Both roles save
a(4L−P_4)+p(2L−P_2) in probes and wire. Try literal,
padded and selected shared suffix placements with their
true role state and replies. Enumerate 4a+2p<=128 and
keep strict T or right-state gain within prior T,C and both
38n caps. Setup and complete local views use the same masks.
