# Packed five-bit Gold chart on a fixed twenty-bit cube

Use E=F2[z]/(z^5+z^2+1), with absolute trace Tr. Put
X=E^2, and use the symmetric nondegenerate pairing of
two coordinates given by the sum of the two traces.
The degree-five polynomial has no binary root and has residue
one modulo the only irreducible quadratic, so is irreducible.
The trace pairing is nondegenerate since Tr(1)=1.
A data address is v=(alpha,beta) in X^2, 20 bits. Its
quadratic phase is h(v)=(-1)^(Tr(alpha_1 beta_1 + alpha_2 beta_2)).
Let J swap alpha and beta. The polar identity is
h(v+i)=h(v)h(i)chi_(Ji)(v). All computations below hold
over any odd modulus, where powers of two are units.

Write a frequency address as (x,y), x=(a,b) and y=(u,w).
Take the offset set
    A={(a,b,u,w): u=(b+a^3)^10+(wa)^16+wa^2}.
It has 32^3=32768 entries, one u per a,b,w. Let
f(v)=sum_(ell in A) chi_ell(v).

## Exact cone identity

The relative neighbor relation on X is
    x=(a,b), z=(a+k,b+a k^2+a^2 k), k in E.
It is symmetric and includes x for k=0. Define
H(x,z)=(-1)^Tr(k(b+a^3)^10) on these neighbors, zero
elsewhere. If k is nonzero, the sheared coordinate
c=b+a^3 changes to c+k^3 at z. Write c=k^3 r.
Then k c^10=r^10 since k^31=1. Therefore
    Tr(k(c^10+(c+k^3)^10))
      =Tr(r^10+(r+1)^10)=Tr(r^8+r^2+1)=1.
The two trace powers agree and the extension degree is odd.
Hence H(x,z)+H(z,x)=2[x=z].

For a row x=(a,b), the Walsh transform of H(x,x+k')
over k' in X is 32 on the indicated affine frequency fiber
and zero elsewhere. Indeed the row is supported on the flat
k'=(k,a k²+a² k). The trace coefficient of k is
(b+a³)^10+u+(wa)^16+wa², using trace invariance under
squaring. The sum over k of any nontrivial character is zero.
Thus the indicator W(x,y) of A satisfies
sum_y W(x,y)chi_y(beta)=32 H(x,x+beta).
For beta=0, this value is 32 at every x. For beta≠0 it
changes sign under x -> x+beta. When alpha dot beta=0,
the two corresponding terms of f cancel, unless beta=0.
At beta=0 Walsh orthogonality leaves only alpha=0,
where f(0)=32*|X|=2^15. We obtain
    (1+h(v))f(v)=2^16 [v=0].

## State layout and one-round protocol

For n=b*2^20 and b=2..7, use b-bit words D(v),
Q=2^b+1 and Walsh spectra B_j of D h^j, j=0,1.
Trace coordinates are a public invertible relabeling.
Set L=ceil(log2(Q^32)). For s,a,b0,Z in E store the
32 B_j values at (a,b0,Z+B^*_(a+s)(w),w) in increasing
w as an L-bit radix-Q integer. Here B^*_a(w)=(wa)^16+wa².
Lexicographic cells use 2^20 L bits per role, <=38n,
with <=76n total. Discard all setup buffers and raw data.

Send uniform 20-bit r and r+Ji. At local mask (s,t,U,W)
row (a,b0) uses Z=U+(b0+t+(a+s)^3)^10+B^*_(a+s)(W).
Subtracting the mask from its cell frequencies gives the
fiber in A at (a+s,b0+t). Each role reads and sends
1024 cells of L bits each, in public row order.
Roles see one uniform mask and deterministic local work.

Unpack, weight each residue by chi_offset(i) and multiply
the second sum by h(i). The polar identity and cone give
sum_v D(v) chi_r(v)(1+h(v+i))f(v+i)=2^16 chi_r(i)D(i).
Divide by this odd-ring unit to recover the word and bit.
The client retains the masks for this request and uses
no persistent hint or further message.

## Finite whole selection

At the six exact head sizes, take T=2048L and C=T+40 only
for strict T under the inherited C. Each state is <=38n.
Charge both full Walsh transforms, all 32 orientation
layouts, exact writes, address arithmetic, unpacking and
arithmetic on the b-bit words, and 20 random mask bits.
The fixed-size options preserve all eventual bounds.
See apn_packed_price.py and apn_packed_replay.cpp.
Related quadratic-phase PIR: https://arxiv.org/abs/2611.11859
and https://arxiv.org/abs/2608.23888.

## Gold heads with short real suffixes

At b2..7 and 1<=r<=65535 try right literal bits and the
q6 thin suffix at r>=64. Also try the reciprocal F64
suffix at 40960<=r<=65535. Project each 10-bit coordinate
to its low three bits for thin, six for reciprocal, and
again three for its inner thin tail. Embed the true
target into the matching positions. Head targets use
full addresses and literals use zero. Projections commute
with swap. Charge all appended states and suffix probes
and replies, plus 2048L and forty uploads. Each total
state is <=38n. Require strict T under prior C.

## Direct-field Walsh suffixes

At b2..7 and 65536<=r<2^20, try even widths w=6..32.
Split actual words into descending dyadic cubes and
leave r mod w literal bits. Store r left bits. For cube q
try greedy rank max(1,d0-1)..min(q,d0+2) or raw. Ranked
cubes store (w+1)2^q right bits and charge
w|E|+(w+1)2^(q-d). Minimize probe cost then state and
layout. Use the low q bits of each mask. Embed J20(j)
for suffix word j so the masks differ locally by j.
Head targets use their own addresses and literals zero.
Send x+E and the annihilator fields at full rank. Use
the signed average and raw subtraction, or the raw
target at deficiency. Charge all suffix bits, 2048L and
forty uploads. Right suffix is <=(7/6)r and each state
<=38n. Keep strict T under C.

## Disjoint dependency radix banks

For the first nonempty column dependency I, use its
first unit at a zero of y, or its indicator otherwise.
It is orthogonal to the masked rows. Try a second
disjoint dependency when the product of family sizes
is <=32, or fall back to one family or ordinary fields.
Each tuple of s directions gives distinct pivots and
a bank of all 2^(q-s) cosets. At the representative
with zero pivot bits pack the 2^s digits in basis
subset-mask order into L_s=ceil(log2(Q^(2^s))) bits.
At full rank choose a contained bank and read exactly
2^(q-d-s) packets, then unpack for the same signs.
Pay every stored bank, raw and literal response, and
the forty uploads. For w>=6 and s<=2 the packet width
is 2^s*w+1, so at most 32(w+1/2)2^q bits per block.

## Whole-state funding

Try up to four disjoint dependencies from largest
suffix cube to smallest, taking the largest s within
38n for the full right layout. At w>=6 and s<=4,
L_s=2^s*w+1. Left keeps the Gold table and r bits.
Keep strict whole T within prior C.

### Width eight

At b=8 and 2^19<=r<2^20 the same 32-digit radix-257
head packets have exactly 257 bits, using five 64-bit
limbs. Left uses 257*2^20+r<=38n and charge the same
head plus the actual entire funded right suffix to 38n.
Keep strict complete T under C. T=2048*257 plus suffix
and C=T+40. This ends below 9*2^20. At n=9437183 the
new quote is (634781,634821,357395412) from
(664752,645653,9296473).

### Joint suffix allocation and two widths

At b2..7 use 8192<=r<2^20; keep the b8 window. Price
each integer suffix width w=6..32 and its real dyadic
partition. Per block try literal, permitted ranks with
individual fields, or k<=4 disjoint families. Charge
actual E and 2^(q-d-k) full-mask packets, weakly less
at deficiency, plus every stored bank.

Begin with the true final bits charged to T. Add costs
block by block, keeping at each R only least T and
dropping pairs dominated by smaller R. Discard R above
the whole right allowance after the Gold table. All
continuations add nonnegative public costs, so optimum
survives. Minimize T over widths with smaller R and then
tuple order for ties. The left remains the Gold table and
all real r bits, with the same masks and 40 uploads.

Also try each separate first-cube width w=6..32 and
largest q with w*2^q<=r. For every nondominated first
mode, query the one-width frontier on the actual
remainder and remaining right budget. The two widths
may have different odd rings; each uses its actual offsets
and the same projected queries. Require strict complete T
and weak C against the selected whole incumbent.

### Projected annihilator banks

The fixed positions in PROJECTIONS have restricted
rank <=|P|-k. Masking some columns preserves this cap.
Enumerate projected masks and process distinct kernels by
dimension, then tuple order. Reuse a contained allocated
k-space, else take its first k null basis vectors.
Lift to the true coordinates and choose distinct leading
pivots. Store all 2^(q-k) exact packets per bank, paying
width ceil(log2((2^w+1)^(2^k))). On full rank choose the
first contained bank and read 2^(q-d-k) packets; deficiency
uses raw. Add the choices to both parts of the bounded
planner under the same full state/T/C guards.

### Reachable cosets and affine syndromes

For each bank V let Y be the preimage of its selected
projected masks. At full rank use the affine solution
sum_i u_i y_i c_i=z for public syndrome z. Divide the
signed spectral sum by the unit 2^(q-d). Orthogonality
gives sum_a (-1)^(a dot z)
D(i XOR (y AND c(a))). Subtract signed raw corrections
at y AND NOT c(a) for a!=0. Deficiency uses the raw target.

Keep a canonical u when for some y_P in Y the residual
z+sum_(i in P, u_i=y_i=1)c_i lies in the span of outside
columns with u_i=1. This includes every reached address
and is invariant modulo V, which annihilates each
masked row in Y. Sort retained representatives by
index and derive starts and ordinals publicly. Minimize
packet count over syndromes, with least-integer ties.
Charge each full retained radix packet, the original
raw union, both uploads and the same whole guards.

### Mask assignment and state ties

For each syndrome order masks by eligible bank count and
mask integer. Assign each to its eligible bank adding the
fewest reachable cosets (ties by bank index). Each bank
bills the union of the same span-test bitmaps over its
assigned masks. Compare also the first-valid assignment and
use the least stored count over assignments and syndromes.
The assignment uses its own projected mask and public geometry.
Besides strict T savings, allow equal complete T and lower R
under the same C and state caps. Fixed block shapes preserve
their field counts. All eventual bounds still hold.

### Multiple projections and mask groups

Try the original projection and each one-position swap with
nullity at least k. Collect k-spaces of local mask kernels
and deduplicate lifted reduced bases. The original projection
ensures every full-rank mask is eligible for a bank. Cover
remaining masks by the bank admitting the most, with fixed
basis ties. For each bank project its own mask preimage onto
its direction support. Use the outside span test and minimize
total retained cosets over syndrome. Bank tables depend on
length and ownership depends on the right mask. Deficiency
uses raw recovery. Each bank packs 2^k fields.

Another public basis-signature order supplies a second cover.
Group each bank's masks by projection onto its support. A
group can move if every member annihilates the destination
directions. On removal keep the other groups' bitmap union.
On addition project the moved masks anew and add their span
bitmaps. Move only if the actual stored count shrinks. Do at
most four passes. Keep the cheaper inherited plan, preserving
signed recovery and all complete price caps.

### Splitting a whole group across banks

Try several eligible destinations per source group. Prefer
least new packets per eligible unassigned mask, using exact
cross products. Use each destination once. Keep completed
routes saving more packets than the best single-bank move
or keeping the group. Charge projected span-bitmap unions.

### Alternate initial covers

At q16,d4 try the same routing with offsets 20 at k3 and
10 at k4 as alternate cover ties. Retain the cheaper exact
coset union.

### Narrow suffix words

Try widths 2..32, then 1..32, at both width choices.
With width b use signed residues modulo 2^b+1 and
bit_length((2^b+1)^(2^k)-1) bits for a 2^k-cell packet.
For b=1 these are trits containing true binary words.
Keep the same rank menus and project the same 20-bit
masks. Charge the actual final literal bits. The 38n cap
and whole predecessor T,C guard still apply.


### One-bit head

At b=1 also offer the same head when 2^19<=r<2^20.
Thirty-two trits take 51 bits per cell in each full state.
Use the same suffix menu and 38n state cap under prior T,C.
The addressed decoder works in the odd ring modulo three.


### Cubic graph at dimension fourteen

Write v=(alpha,beta) with seven bits per coordinate. The
binary dot product gives h(v)=(-1)^(alpha dot beta). Its
polar J exchanges the coordinates. Work modulo Q=2^b+1.
Use the graph A={(j,F(j)):0<=j<8}, with three low bits
for j and four high bits for F from GRAPH in apn_packed_price.py.
Let q(beta) have ANF masks CUBIC from that file. The
128-case certificate checks q(beta)=1 if beta≠0 and the
integer sum B(beta)=sum_(w in A) chi_w(beta) is nonzero.

Define g(t) for each cubic monomial as its three formal
partial derivatives. For a lower term assign its least
coordinate the product of its other coordinates (for a
linear term assign that coordinate itself). Sum contributions
over F2. Then beta dot (g(t)+g(t+beta))=q(beta). For a
cubic monomial, all mixed contributions occur twice and
the pure beta term occurs three times. The lower terms
follow by differencing their assigned coordinate.
Set E={(t,w+g(t)):t in F2^7,w in A} and f(v)=sum_E chi_e(v).
For beta≠0 and alpha dot beta=0, pair t with t+beta.
Either B(beta)=0 or the two terms have opposite signs.
For beta=0, orthogonality leaves only alpha=0, with f(0)=1024.
Thus (1+h(v))f(v)=2048[v=0].

At n=b*2^14+r with 1<=b<=13 and 0<=r<=255 use a
true b-bit word at every cube address and r raw suffix bits.
Compute the spectra of D and hD by two indexed Walsh
transforms. At physical row t, orientation a in F2^3
and label c in F2^4, store the eight residues at frequency
(t,j,F(j+a)+c), ordered by j. Encode the base-Q integer
in L=ceil(log2(Q^8)) bits. Each role stores 2^14 such
cells. Append the r raw bits to the left role only.
For the mask x, the server uses (a,c) equal to the last
seven bits of x plus g(t+x_low). Its packet visits
exactly the row of x+E. The left appends the suffix bits.

For a word target i send uniform x and x+Ji. Weight
each returned residue by chi_e(i) with its public offset e.
Add the right weighted sum times h(i) to the left sum.
The polar identity gives 2048 chi_x(i) D(i) modulo Q.
The multiplier is a unit, including when Q is composite.
For a suffix target take i=0 and select the literal bit.
Each role sees one uniform 14-bit mask and deterministic
accesses to its state. Charges are T=256L+r, C=T+28,
left state is right state plus r. Right state is at most
2^14 L. Both fit 38n. Setup includes both butterflies and every packet
write. Online addressing, packing and decoding each cost
poly(b+14) per cell. Select the chart only on strict T
within prior C. The finite range preserves all eventual
bounds.


#### Shared pair for width two

For each even orientation a and label c, join its cell
with orientation a+1 and label c'=c+F(a)+F(a+1).
For j=0,1 the two frequency addresses coincide because
j exchanges the two arguments of F. Encode these shared
residues in five bits, since Q=5 and Q^2=25. Encode each
six-residue remainder in fourteen bits, since Q^6=15625.
Store one 33-bit group per row, even orientation and c.
The odd orientation computes c from c' by the same XOR.
Read the five shared bits and the applicable fourteen,
then assemble the original eight radix digits. This
costs exactly the original nineteen probes and reply
bits per row. No extra header is sent. Each role stores
8192 groups, namely 270336 bits, with the actual r raw
bits appended on the left. The shared layout applies at
every selected width-two length.


#### A true coded suffix

For 0<r<2^14 try tail widths 1..32 and descending word
cubes plus real literals. Use priced_walsh_block. Raw
mode sends all its words. Ranked mode charges b_t E+
(b_t+1)2^(q-d) and stores (b_t+1)2^q right bits, skipping
deficient replies as in proof.md. Add literal bits and
these probes and replies to the head. Concatenate states
with r left bits. Send fourteen-bit masks x and x+delta,
where delta=Ji for a head target, the zero-extended local
index for a suffix word, and zero for literals. Each
role sends all components. Parsing uses public rank tests.
Keep strict T under prior C and 38n per role.


#### Padding the last cube

At nonmultiple n, set b=ceil(n/2^14)<=13 and append
zeros through b*2^14 bits before transforming. Only the
original n bits are targets, including the partial final
word. Pay 256L probes and 256L+28 wire bits. Use the
actual full packed states with width-two shared pairs,
under the 38n cap. Setup reads all real input, generates
the zeros and writes both arrays. Require strict T under C.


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


### Reachable graph suffix packets

Run graph_reachable_quote after the preceding graph selectors. Also
test the same dependency-family banks (the chart rank range in
tail_block_options) and the existing adaptive
projection banks at suffix dimensions at most fourteen. In each layout
order, for every local mask y that gives full rank, take the first
orthogonal bank and record only the canonical representatives in its
orthogonal flat. Keep the union for each bank in increasing order.
The packed right state concatenates those retained packets in bank order.
A full-rank query addresses a representative by its position in that
ordered union and a deficient query reads no packet. The unions depend
only on public shape and can be recomputed with temporary workspace,
without storing an index. Preprocessing writes exactly these packets.
All coefficients within each retained packet are the original residues.

Each full-rank mask reads exactly the same number of packets as in the
complete layout. Left state includes all padded zeros and both roles
answer using the original graph uploads. Quote T and C as for the
banked tails and count the right bits using the exact retained union.
The guard requires both 38n state caps, no increase in T or C, and
a strict probe or right-state reduction against the earlier selector.
Taking the minimum (T,C,right bits) of eligible offers uses only public
shape. All enumeration is confined to the same fixed finite window,
so the uniform bounds are unchanged. Public mask reachability omits packets in the spectral selector,
distinct from the published finite-difference evaluation.


### Balanced padding and live raw bits

After the reachable selector, offer its ranked banks with a permuted
padded suffix. Let P(i)=i+e_(q-1) parity(m&i) with m<2^(q-1).
Choose the least m minimizing the absolute Walsh coefficient of 1_E
at frequency e_(q-1)+m. Place logical word i at P(i) before the
right transform, filling absent words and the unused part of the
last word with zero. The left stores only the r genuine bits.
Use the same head target difference or P(i) for a suffix target.
Both server views are still uniform fourteen-bit masks.

At left mask x the raw offset u addresses logical word P(x+u),
since P is its own inverse. Send only its real prefix, determined by
r,w and that address. The client holds x and restores the public
zeros before the unchanged correction and deficient decoder.
The right reply is unchanged for the chosen bank and the client
decodes at physical P(i). The right still charges every retained
packet. The left state is the head and r bits.

For W(i)=min(w,max(0,r-w*i)), the largest raw charge is
max_x sum_(u in E) W(P(x+u)). With a relabelled mask, this is the
maximum XOR convolution of W and 1_(P(E)). The spectrum of
1_(P(E)) at a is the spectrum of 1_E at P^t(a), which adds m
when the top bit of a is one. Multiply spectra and transform
again to obtain 2^q times the convolution. The modulus 2^(2q+6)
exceeds all nonnegative scaled entries, bounded by w*2^(2q).
Divide the largest residue by 2^q. Add all spectral probes and
both uploads, enforce both 38n caps and prior C, and require
strict T. Enumeration and permutation are bounded finite work.
Skipping these public zeros in a shifted raw read is distinct from
the published finite-difference evaluation.


### Multiplicative order with live raw reads

Try P(i)=rev_q(ai mod 2^q), where rev_q reverses q bits, for
a in {1,5,29,40503,27947,43361}. Each odd a is invertible.
A suffix query uses P(i). The true left word addressed by u
at mask x is P^-1(x+u). Use the same real prefixes, padding,
right packets and correction as in the shear plan.

Compute the exact XOR convolution in physical coordinates:
its inputs are 1_E and v→W(P^-1(v)). Sum over all left masks
to get average r|E|/2^q, a lower bound on the maximum useful
for discarding options. The integer Walsh procedure above
then gives the largest raw debit. Minimize over multipliers,
breaking ties by their residue. Keep strict whole T within
prior C and both state caps. The finite public permutation
changes which shifted raw reads touch padding, distinct from
published finite-difference evaluation.
