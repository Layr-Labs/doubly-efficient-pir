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

Consider only n=b*2^20 for integer widths b=2..7. Split the
input directly into b-bit words D(v) and use modulus Q=2^b+1.
Compute two Walsh spectra
    B_j(k)=sum_v D(v) h(v)^j chi_k(v) mod Q, j=0,1.
Trace coordinates are an invertible public relabeling of the
ordinary Boolean Walsh indices. Thus these tables can be
computed by indexed butterflies with finite-width arithmetic.

Write L=ceil(log2(Q^32)); in the six widths it is 75, 102,
131, 162, 193, 225. For each orientation s∈E and row (a,b0)
store 32 cells, one per label Z∈E. Cell (s,a,b0,Z) holds the
32 residues at frequency (a,b0,Z+B^*_(a+s)(w),w), in
increasing w. Here B^*_a(w)=(wa)^16+wa². Store the base-Q
integer sum_w Q^w B_j(a,b0,Z+B^*_(a+s)(w),w) in exactly L
bits, including leading zero padding. Groups and offsets
are fixed by the lexicographic indices (s,a,b0,Z).
There are 32^4=2^20 cells, so each state is exactly 2^20 L
bits, at most 38n; combined state is at most 76n. The arrays
produced for preprocessing and the original database are
discarded. There is no stored recovery metadata.

For a target word i, send a full uniform 20-bit r to the
first role and r+Ji to the second. At a local mask
(s,t,U,W), each row (a,b0) uses its cell with label
    Z=U+(b0+t+(a+s)^3)^10+B^*_(a+s)(W).
Subtracting that mask from the cell's 32 frequency addresses
gives exactly the fiber in A corresponding to (a+s,b0+t).
So this deterministic server reads and returns exactly
one L-bit cell per row, in public row order. This charges
all 1024L bit probes and the same number of reply bits per
role. Both masks are uniform for every target, and local
states and accessed addresses are determined by the
database and the role's own mask. The full individual
view thus has identical law for every target.

The client unpacks both replies into canonical residues,
reconstructing the public offsets ell by subtracting the
respective masks. Weight each residue by chi_ell(i) and
multiply the second sum by h(i). By the polar identity,
the combined sum is
    sum_v D(v) chi_r(v) (1+h(v+i)) f(v+i)
      = 2^16 chi_r(i) D(i) mod Q.
The scalar is a unit. Divide to recover the exact b-bit
word and select the requested bit. No client hint or further
message is used.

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

At b2..7 and 1<=r<=65535, append r literal bits to the right
or, at r>=64, use the q6 thin suffix. From each 10-bit coordinate
take its low three bits. At 40960<=r<=65535 also try the chosen
reciprocal F64 suffix including its bundled cells and nested
thin tail from inverse-f64.md. Project the two coordinates to
their low six bits, then use the earlier three-bit projection
for the inner thin suffix. Projections are surjective and
commute with swapping coordinates. Pad the true local target into
the projected positions, pad twice for the nested component,
use the full address for a head target and zero for a literal.
Both roles answer from their complete uniform masks and actual
states. Decode the target component in its own ring and phase.

Append each real suffix state at the exact Gold state boundary.
Add suffix probes, labels and literals to 2048L and pay exactly
40 full upload bits. The head uses <=38b*2^20 and actual suffix
<=38r bits per role, including all copies. Choose strict T under
prior C. This subsection ends at (7*2^20)+65535.

## Direct-field Walsh suffixes

At b2..7 and 65536<=r<2^20, also try even suffix widths w=6..32.
Partition floor(r/w) actual words into descending dyadic blocks
plus r mod w literals. Left appends all r bits. For a q-block
try rank d=max(1,d0-1)..min(q,d0+2) of the greedy chart or
send the whole block raw at rank zero. A coded block stores
all 2^q canonical mod-(2^w+1) Walsh residues in w+1 bits each
on the right. It pays w|E|+(w+1)2^(q-d), with actual raw union E.
Minimize block T then total suffix T/R/layout over widths.

Use the low q bits of each full mask. For local suffix index j
put J20(j) in the Gold target slot; the right mask differs
by j. Head targets use their actual address, literals use zero.
Coded left returns x+E; full masked rank returns annihilator
fields, deficiency only raw. Recover by signed average and
raw subtraction, or by the raw target word at deficiency.
Complete T=2048L plus all true suffix bills, C=T+40.
Right suffix <=(7/6)r, left r, each total <=38n. Require strict
T under C. This menu ends below 8*2^20.

## Disjoint dependency radix banks

For a coded chart choose the smallest nonempty column dependency
I in subset order. Its family is the distinct units e_i for i in I
and its indicator. If y has a zero in I use its first such unit;
otherwise the indicator is orthogonal to the masked rows.
Greedily choose a second disjoint dependency when the product
of family sizes is <=32. Fall back to one family or no packing.

Store one bank per tuple of directions, whose disjoint supports
give distinct leading pivots. A bank has all 2^(q-s) cosets for s
directions. A representative has its pivot bits zero; encode each
coset's 2^s residues in order of basis subset masks using radix
Q=2^w+1, with exact width L_s=ceil(log2(Q^(2^s))).
On full rank choose a contained bank and read exactly 2^(q-d-s)
packets in the actual annihilator. Unpack and apply the original
character sums. Each bank state is its full size, not the number
of addressed packets. The cap of 32 banks fits within 38n in the
offered widths: Q packets of size two/four need 2^s*w+1 bits at
w>=6, giving at most 32(w+1/2)2^q per coded block.
Preserve the raw and literal replies, 40 uploads, and full T/C cap.

## Whole-state funding

Find up to four disjoint dependencies. Start with the previous
one/two-family suffix and visit blocks from largest to smallest.
Try the largest available s first. Allocate all of that block's
new bank copies only if the full right state, Gold table plus
every suffix bank, remains <=38n. For w>=6 and s<=4 the exact
width is 2^s*w+1. Left remains the Gold table plus r raw bits.
Keep strict whole T under prior C; all choices depend on length.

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

For each projected bank V the preceding rule chooses it
from the projected mask y_P alone. Enumerate its actual
preimage Y on the small position set P. Try public syndrome
z in F_2^d. The right query reads the affine solution set
sum_i u_i y_i c_i=z at full rank; weight the raw correction
for selector a by (-1)^(a dot z). For K=2^(q-d), the signed
sum of addressed Walsh values divided by K equals
sum_a (-1)^(a dot z) f(i XOR (y AND c(a))). This follows
from orthogonality on the affine coset and division in the
odd ring. The a=0 coefficient is one. Subtract the remaining
words at left offsets y AND NOT c(a), with the same signs.
At deficiency y is a raw offset, so the raw target suffices.

For bank V a canonical u can occur only when, for some
y_P in Y, z plus the sum of c_i with i in P, u_i=y_i=1
lies in the span of c_i with i outside P, u_i=1. The
criterion is invariant on u+V because V annihilates every
masked row for this Y. It permits every valid full-rank
address, and may retain additional packets. Allocate exactly
the canonical representatives passing the criterion, sorted
by actual coordinate index. Derive their bank starts and
ordinals publicly; no retained metadata is stored. Select
the syndrome minimizing the total packet count, ties by
smallest integer. Count using all projected representatives
and the actual multiplicities of outside column spans.
Charge each retained coset at its full radix width. Preserve
the actual raw union and number of addressed full-rank
fields, 40 uploads and whole state and T/C selection guards.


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
