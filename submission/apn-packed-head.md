# Packed five-bit Gold chart on a twenty-bit cube

Let E=F2[z]/(z^5+z^2+1), irreducible by no binary root and
remainder one modulo the irreducible quadratic. Put X=E^2
with coordinatewise trace pairing (nondegenerate since Tr(1)=1).
For v=(alpha,beta) in X^2 use h(v)=(-1)^(alpha dot beta) and
J the swap, so h(v+i)=h(v)h(i)chi_(Ji)(v). All powers of two
are units over the odd ring. Define 32768 offsets A by
(a,b,u,w) with u=(b+a^3)^10+B_a(w), B_a(w)=(wa)^16+wa².
Write f=sum_(e in A) chi_e.

## Exact cone identity

Neighbors x=(a,b), z=(a+k,b+a k²+a² k), k in E, form a
symmetric relation including x. Set H(x,z)=(-1)^Tr(k(b+a³)^10)
on neighbors, zero elsewhere. For k≠0, c=b+a³ changes to
c+k³. Set c=k³r and use k^31=1; the two sign exponents sum
to Tr(r^10+(r+1)^10)=Tr(r^8+r²+1)=1. Thus
H(x,z)+H(z,x)=2[x=z]. The row Walsh sum over k has
trace coefficient (b+a³)^10+u+B_a(w), by trace invariance.
It equals 32 on the affine fiber A at x and zero off it.
Consequently the fiber sum at beta is 32 H(x,x+beta).
At nonzero beta with alpha dot beta zero, pair x with
x+beta; contributions cancel. At beta=0 orthogonality
leaves only alpha=0, with f(0)=2^15. Hence (1+h)f=2^16 delta.

## State layout and one-round protocol

At n=b*2^20, b=2..7, take Q=2^b+1, L=ceil(log2(Q^32)).
Role j transforms D h^j in public trace coordinates. For
each s,a,b0,Z in E store the residues at
(a,b0,Z+B_(a+s)(w),w) in increasing w as one radix-Q cell.
Lexicographic cells use 2^20 L bits per role, <=38n,
<=76n total. Discard setup buffers and raw words.

Send uniform twenty-bit r and r+Ji. At mask (s,t,U,W)
row (a,b0) uses Z=U+(b0+t+(a+s)^3)^10+B_(a+s)(W).
Removing the mask gives the A fiber at (a+s,b0+t).
Read 1024 L-bit cells per role. Both views are locally
deterministic with uniform masks. Weight digits by
chi_offset(i), the right sum also by h(i). The cone gives
2^16 chi_r(i)D(i); normalize and extract the bit.
Keep masks for the request and no persistent client hint.

## Finite whole selection

At six exact sizes use T=2048L and C=T+40 only for strict T
under prior C. Charge both transforms, all orientation layouts,
writes, arithmetic, unpacking and twenty random bits. The
bounded options preserve every eventual envelope.
Replays: apn_packed_price.py and apn_packed_replay.cpp.
Related: https://arxiv.org/abs/2611.11859 and
https://arxiv.org/abs/2608.23888.

## Short Gold suffixes

At b2..7 and 1<=r<=65535 offer true right literals, q6 thin
suffix when r>=64 and reciprocal F64 when r>=40960. Project
each ten-bit half to its lowest three or six bits, then
three for the inner thin suffix. Projections commute with J.
Embed actual suffix targets, use full addresses for head and
zero for literals. Charge appended states, suffix probes and
replies, 2048L and both uploads. Require 38n per role and
strict T within prior C.

## Direct-field Walsh suffixes

At b2..7 and 65536<=r<2^20 offer even w=6..32 with true dyadic
word cubes and r mod w literals. Left adds r bits. Try raw
or greedy ranks max(1,d0−1)..min(q,d0+2) in each cube. Ranked
state is (w+1)2^q and probes w|E|+(w+1)2^(q−d).
Minimize probes, state and layout. The low q mask bits have
local difference j for suffix word j by embedding J20(j).
Use full shift for head and zero for literal. Read translated
raw E and the full-rank annihilator; subtract raw terms or
use the raw target at deficiency. Right suffix <=(7/6)r.
Charge head, suffix and forty uploads under 38n and prior C.

## Disjoint dependency radix banks

In each zero-sum column family take the first unit on a zero
of y or the whole family indicator. These annihilate masked
rows. Try a second disjoint family when their size product
is <=32, or use one family or ordinary fields. Each tuple
of s directions gives distinct pivots and a bank of 2^(q−s)
cosets. Pack 2^s digits in subset-mask order at each zero-pivot
representative, L_s=ceil(log2(Q^(2^s))) bits.
At full rank read 2^(q−d−s) packets in the contained bank.
Charge all banks and raw, literal and upload bits.
For w>=6,s<=2, L_s=2^s w+1 and right uses at most
32(w+1/2)2^q bits per block.

## Whole-state funding

Try up to four disjoint dependencies largest cube first,
choosing largest s funded within 38n for the right state.
For w>=6,s<=4, L_s=2^s w+1. Left stores Gold and r bits.
Keep strict whole T within prior C.

### Width eight and joint suffix allocation

For b=8 and 2^19<=r<2^20, radix-257 head cells take
257 bits (five 64-bit limbs). Charge 257*2^20 bits on
each role plus actual suffix within 38n. T=2048*257
plus suffix probes and C=T+40. At n9437183
the quote changes from (664752,645653,9296473) to
(634781,634821,357395412). The window ends below 9*2^20.

At b2..7 use 8192<=r<2^20; keep the b8 window. Try
w=6..32 and true dyadic suffix cubes. A block may send
raw, ranked fields, or packets with k<=4 disjoint families.
Charge actual E, 2^(q−d−k) full-mask packets, less on
deficiency, plus every bank. Start with genuine literals.
Combine nonnegative public costs, keeping the least T at
each R and pruning dominated pairs or excess right state.
Minimize T,R, then tuple order. Left keeps Gold and r bits,
with shared masks and 40 upload bits.

Also try each first width 6..32 and largest q with w*2^q<=r.
For each nondominated first mode, query the one-width frontier
on the real remainder and residual right budget. Each ring,
offset set and projected query is the actual component's.
Keep strict whole T under prior C and both state caps.

### Projected banks, reachable cosets and syndromes

The key (17,4,5) uses all eight positions
(0,1,2,5,6,9,15,16). Its ordered projected rows are
89,170,52,0 in binary-mask integer notation. The row
rank is three (distinct leading positions), so nullity is
five even for the all-ones mask. The seven-position row
(0,1,2,5,6,9,15) is a separate (16,4,4) entry.
Before offering a projected layout, compute the actual
restricted rank and require nullity at least k. If the
test fails, discard that offer and keep the other choices.


Fixed PROJECTIONS positions P have column rank <=|P|−k,
also under masking. Order distinct projected kernels by
dimension then tuple. Reuse a contained allocated k-space
or lift the first k null basis vectors, with distinct pivots.
Each bank has 2^(q-k) radix packets, each of 2^k residues.
On full rank take the first contained bank and read
2^(q-d-k) packets. Deficiency uses the raw target. Add
these options to both parts of the bounded planner.

At full rank solve sum_i u_i y_i c_i=z for public syndrome z.
The character sum divided by 2^(q-d) yields the sum of
D(i XOR (y AND c(a))) with signs (-1)^(a dot z).
Subtract signed raw values at offsets y AND NOT c(a), a!=0.
For bank V let Y be its projected mask preimage. Retain a
canonical u when for some y_P in Y the residual
z+sum_(i in P, u_i=y_i=1)c_i is in the span of outside
columns with u_i=1. The test includes all reached addresses
and is invariant modulo V. Sort retained representatives
and compute starts and ordinals publicly. Minimize stored
packets over syndromes, ties by least integer. Charge all
retained radix bits, original raw union and both uploads.

For each z process masks by eligible bank count then integer.
Assign to the eligible bank adding the fewest cosets, ties
by bank index. Use the same span-test bitmap union. Compare
the first-valid assignment, then minimize count over the
assignments and syndromes. Allow equal T with smaller R
within C and state caps. The mask assignment and fixed
field counts depend on public geometry.

Try also one-position swaps of P with nullity >=k. Deduplicate
lifted reduced bases from all projected mask kernels. The
original P guarantees coverage. Greedily cover the most
remaining masks, with fixed basis ties. For each bank project
its preimage onto its own direction support for the span test;
minimize the retained count over syndromes. A second cover uses
another public basis-signature order. Regroup masks by that
bank's support projection. A group can move if every member
annihilates the new bank. Keep the source's other bitmap unions
and reproject the moved masks at their destination. Only move
on strict stored-count decrease, using at most four passes.
Keep the cheaper inherited plan under the whole caps.

Also try splitting a source group across eligible banks,
using each destination once and preferring least new packets
per eligible unassigned mask by cross products. Keep complete
routes that save more than the best single move or staying.
Charge actual bitmap unions. At q16,d4 also try cover offsets
20 at k3 and 10 at k4, retaining the cheaper exact union.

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
