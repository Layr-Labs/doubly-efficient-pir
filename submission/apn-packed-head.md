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

### Width eight in the upper half of the next head window

After selecting the full incumbent, consider b=8 and 2^19<=r<2^20.
The same 32-digit radix-(2^8+1) packets use exactly 257 bits.
The suffix uses its own public width, projected masks and funded
banks as before. The left length is 257*2^20+r<=38n and the
allocation tests the right length against 38n including every
bank. Each radix field represents the sum of eight-bit words
modulo 257, so the desired packed cell and queried bit follow
from the same Gold cancellation. The container uses five
64-bit limbs and reads precisely 257 stored bits per head packet.
Complete T is 2048*257 plus the suffix T, and C=T+40.
Retain only strict whole T reductions satisfying incumbent C.
The branch ends below 9*2^20 and has no effect on the uniform
bound. At n=9437183 the new quote is
(634781,634821,357395412), versus (664752,645653,9296473).


### Optimize funded suffix allocations jointly

For head widths two through seven permit 8192<=r<2^20.
This also competes with the actual thin and reciprocal
suffixes below 65536 against the selected complete price.
The width-eight window is unchanged. Try integer suffix
widths 6 through 32. The dyadic partition at
each width remains fixed. Each block may be literal, ranked
with single residues, or ranked with an initial segment of
its four greedy disjoint dependency families. Try the same
positive ranks as before. The cost of each choice is the
exact right size and the full-mask T including its raw union.
A rank-d block uses 2^{q-d} spectral fields at full rank.
With k families it reads 2^{q-d-k} packets of the exact
radix width in the induced bank. Deficiency can only lower T.

At fixed width begin with the true final bits charged to T.
Add block T and right sizes, discarding a prefix if its size
exceeds 38n minus the head right table. Retain the least T at
each size and remove rows weakly dominated by smaller size.
All future choices add nonnegative public charges independently
of prefix choices, so pruning retains an optimal completion.
Take the least T across widths, breaking ties by smaller right
size and then deterministic tuple order. The left state is
still the exact head table plus all true suffix bits. The masks,
annihilator decoder and charged upload bits are inherited.
Compare the complete offer, including the head, to the selected
predecessor by strict T and weak C. Search costs are finite because
the head windows and candidate sizes are fixed. All six eventual
envelopes are unchanged.


### Two widths for the funded suffix

In the same windows also try each width b in 6..32 for the
first cube. Its size is b*2^q bits with q=floor(log2(floor(r/b))).
Try each of its exact nondominated state/probe possibilities.
For the true remaining r-b*2^q bits, use the preceding
single-width optimizer with the first cube charged to the
right cap. Its frontier prices every feasible remaining
budget. Distinct cubes may use different odd moduli and are
decoded independently at their real offsets. Both use the
same projected queries. Left length and full uploads are
unchanged. Require strict complete T under the incumbent C.
This changes only the bounded selector.


### Projected annihilator banks

For the fixed projection menus in PROJECTIONS, restrict
the masked rows to the listed positions. All restricted
kernels have dimension >=k: masking columns never increases
rank above the unmasked restricted rank. Enumerate the
small projected masks and visit distinct kernels by increasing
dimension, then lexicographically. If a previously allocated
k-dimensional bank lies in the kernel, reuse it. Otherwise
keep the span of its first k null-basis vectors. Lift each
bank on the same positions into the true q-dimensional
annihilator. Row-reduce to distinct leading pivots.

For each lifted bank store all canonical coset packets,
one per tuple of free nonpivot coordinates. Charge every
bank copy at 2^(q-k) actual packets of width
ceil(log2((2^b+1)^(2^k))). At each full mask choose the
first contained bank and read precisely 2^(q-d-k) packets
covering the real annihilator. Deficiency keeps raw recovery.
Add these choices to both parts of the two-width selector.
The public cap and strict complete improvement test are
unchanged. Every database, mask and target uses an actual
charged layout with finite public planning.
