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

## Whole selection and asymptotic bounds

Compute the inherited complete quote first. At the six
fixed lengths compare T=2048L and C=T+40. Select the optional
head only on strict reduction in the whole probe charge and
within the earlier complete communication ceiling. The
finite storage price of this option follows its separate
38n per-role bound. All other lengths use the inherited
exact-state protocol. The six lengths are fully uniform,
using arithmetic in a fixed five-bit field, with no advice.

Setup charges two full Walsh transforms and all 32 layouts
per role. For each orientation, putting the N=2^20 residues
into cells costs O(N poly(b)) bit operations, since each
packet uses 32 digits of b+1 bits. Every physical bit write
is included. Server addressing per cell and client unpacking,
signs, multiplication and summation cost poly(b+20) per
cell. Uniform mask generation is exactly 20 fair bits. These
finite branches change none of the eventual inherited
O(n^theta polylog n) bounds, preprocessing envelope, or
eventual n-bit storage bound. Ordered comparison, masks
and recovery are given in apn_packed_price.py and the native
scope in apn_packed_replay.cpp.

The quadratic phase translation and sparse-cone formulation
are related to two-server quadratic phase PIR. Here the
finite chart uses the explicit five-bit trace derivative
and mask-indexed contiguous radix packets at these six
lengths. See https://arxiv.org/abs/2611.11859 and
https://arxiv.org/abs/2608.23888.

## Gold heads followed by a reciprocal subfield suffix

Keep both inherited menus. For n=b*2^20+r, b=2..7 and
1<=r<=65535, extend the original packed head by the true
suffix. The literal option appends r bits to the second role.
At r>=64 also try the thin q6 suffix of thin-head.md. It
gets the lowest three mask bits from each 10-bit half.
Surjective projection commutes with both relative swaps.
Pad a suffix word into those slots for its query displacement.
Head word targets use the full true displacement. Literal
targets use zero. Both views are deterministic given the
uniform full masks and each role's packed state.

After the inherited complete quote, for 40960<=r<=65535
try the selected reciprocal F64 layout on those r bits.
Its true payload may include the nested thin tail and
the bundled radix cells described in inverse-f64.md.
Use the lowest six bits from each full 10-bit coordinate
to project to the reciprocal pair. The smaller projection
from that pair to its thin suffix is unchanged. Both maps
commute with the swaps and are surjective. The requested
head word uses its full address. A word in the reciprocal
head uses its address padded back into the large pair.
A word in the innermost thin component pads twice.
For a literal choose address zero. Each role returns a
single deterministic concatenation from its own uniform
20-bit mask. The client decodes the target component using
its own phase and the appropriate projected pair.

Every packed segment has exact public bit lengths. Append
the selected reciprocal state after each original Gold
state and use its exact packet addresses. Across both replies
charge 2048L for the Gold head and the complete reciprocal
probe bill, which already includes its labels and literal
tails. The wire adds precisely the two 20-bit masks.
The state charge retains both full Gold tables and every
reciprocal orientation and direct copy. It fits 38b*2^20
bits for the head and 38r for the suffix per role. Keep
a new option only for strict whole T under the current C.
The largest finite input is (7*2^20)+65535, and all six
eventual bounds stay as declared.

## Direct-field Walsh suffixes through the full next-width gap

At widths b=2..7 and 65536<=r<2^20, additionally try the
same Gold head with a rank-priced suffix on precisely r bits.
For each even width w=6..32, partition its floor(r/w) words
into descending dyadic blocks plus the true r mod w literals.
The first role appends all r actual bits. Each coded dimension
q block uses its greedy chart with rank d from max(1,d0−1)
through min(q,d0+2), where d0 is the usual base dimension.
A rank-zero option in this menu sends the original block from
the first role. For a coded block, store all 2^q canonical
Walsh residues modulo 2^w+1 in w+1-bit fields on the second
role and no per-field metadata. Its full probe cap is
w|E|+(w+1)2^(q−d), with raw union E from the actual chart.
Choose the best block under its truly billed probes, keeping
the literal block available. Among widths minimize total
suffix T, then right state and the public layout description.

For each block use the low q bits of the original full masks.
On a suffix word at local index j of that block, put J20(j)
in the full Gold address slot, where j is zero-padded to
20 bits. The right mask differs from the left by that local
j, as required by the ordinary diagonal protocol. On a
Gold target retain its original displacement. On a literal
target use zero. A direct suffix block sends all its words.
For a coded block the first role sends actual raw offsets
x+E. The second returns its addressed annihilator fields at
full masked rank and sends no fields for a deficient mask.
The client recovers via the ordinary signed average and
raw subtractions, or the true raw word at deficiency.
The private view at either role is a deterministic function
of its one full uniform mask and its packed state.

The whole worst-case T adds the raw suffix literals and each
block cap to the Gold charge 2048L. Complete C adds 40 mask
bits, with variable lengths parsed from the public shape and
query. The right suffix stores at most (7/6)r bits, while the
left suffix uses exactly r bits. Each combined role state
fits 38n. Test the complete tuple against the predecessor
with strict T and none of its wire cap exceeded. The finite
menu in this subsection ends below 8*2^20, preserving all six eventual bounds.


## Radix suffix packets via disjoint column dependencies

Keep the prior Gold menu and reprice its chosen dyadic suffix
shape with optional packets. A coded binary chart of rank d
on q positions has columns c_i. Find a smallest nonempty
column dependency I by deterministic subset order. The
family comprises its unit vectors e_i and its full indicator
u_I, deduplicated. For any right mask y, if y_i=0 for any
i in I, e_i is in the annihilator S_y. Otherwise the full
indicator lies there because the columns sum to zero.
Find a second smallest dependency on disjoint positions if
its product of family sizes is at most 32. Use one family
otherwise, or the unbundled fields if there is no dependency.

Store one right bank per tuple of directions, covering each
coset of their span by an exact radix-Q packet. The directions
have disjoint supports, so they are independent and have
distinct leading bits. A canonical representative has those
bits zero and is ranked by deleting them. With s=1 or2
directions, use exactly L_s=ceil(log2(Q^(2^s))) bits for each
packet, containing the existing spectrum fields in the fixed
span traversal order. For each mask choose the first available
direction from each family. At full rank they lie in S_y, so
the addressed cosets partition its actual fields. The client
unpacks all digits and applies the existing signed recovery.
A deficient reply still uses the true raw word. Query masks
and deterministic complete marginal views are unchanged.

For b-bit local words, Q=2^b+1 and b>=6 give L_s=2^s b+1.
This bills L_s 2^(q−d−s) bits for the right reply in place of
(b+1)2^(q−d), with the same raw offsets and true literals.
Count all h<=32 banks at h L_s 2^(q−s) bits per block, at
most 38 b2^q. The appended left state is still the r actual
bits. Every role remains within 38n. Offer the bundled shape
for strict whole T under the complete prior C ceiling, with
the same forty full upload bits. All six bounds stay unchanged.


## Wider radix packets using whole-state funding

Reprice the selected dyadic suffix by the same disjoint
column-dependency rule, extending the greedy list to four
circuits. Start with the preceding one/two-family shape.
For the true blocks in descending dimension, try the greatest
number of additional disjoint circuits first. All selected
directions are independent, continue to lie in the actual
annihilator, and the same canonical representatives apply.
Every new bank and its exact radix fields are allocated.
For s<=4 and b>=6, Q=2^b+1 gives L_s=2^s b+1, since
(1+2^(-b))^(2^s)<2. Each additional circuit reduces the
remaining one-bit packet capacity charge without changing the
digits, query, raw corrections, or true suffix.

A wider local packet bank can exceed the old per-suffix-copy
budget. Charge the head's exact state L*2^20 first, and only
allocate a larger bank if the total right state including all
other actual suffix banks remains at most 38n. The left
state remains the Gold head plus r literal bits. The public
allocation may keep earlier choices in any block. The choice
of s and banks depends only on length, never on target or data.
Use the same forty upload bits. Switch only for strict whole T
within the current complete C. The window and six eventual
envelopes are invariant.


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
