# Complete sixty-four-record physical implementation

This file, proof.md and packing.md define one complete protocol. Keep EXACTLY
packing.md's selected list A, computed using its sixteen-record reference
prices s_h, both generic plans and its reference communication guard. Do not
substitute the new prices below in that selection. Thus original-index slices,
zero padding, field tables, query dimensions and independent masks are unchanged.
The following physical state, traversal and wire algorithm replace the
sixteen-record reference implementation. All six claims apply jointly to this
implementation, with no reliance on acceptance of a predecessor.

## Public prices and catalogs

For positive h write d=4h+2 and split an offset as u=64a+x, 0<=x<64.
Let A_h(w) be the public active-coefficient predicate from Section9. At rest
weight t use the seven-bit pattern m with bit j=A_h(t+j), j=0..6. Define

    X_m={x<64: bit(m,weight_6(x))=1},
    k(m)=|X_m|=sum_(j=0)^6 binom(6,j)*bit(m,j),
    w(k)=ceil(log2(3^k)), w(0)=0, 0<=k<=64,
    c(m)=sum_(r=0)^2 binom(2,r)*
           w_16(sum_(j=0)^4 binom(4,j)*bit(m,r+j)),
    b(m)=min(c(m),w(k(m))).

Here w_16 is packing.md's width table. Its four-record fallback comparison
is already closed by readCost_eq_width. Split x=16z+y with z<4,y<16.
For each z its logical sixteen-tuple has the inner cardinality above at
r=weight_2(z); there are binom(2,r) such z. Consequently c(m) is EXACTLY the
four local reference read counts, including zero-length tuples. Use the
direct wide branch iff w(k)<c(m), with ties going to the four local fallbacks.
The branch and widths depend only on h,t, never on DB, target or query.

A tuple v_j in {0,1,2} has code sum_j3^j*v_j. PIRRadix proves it is below
3^length and that successive division/remainder by3 recovers every digit.
PIRWide.width_spec proves 3^k<=2^w(k) through64 and width_cap gives w<=102.
Fixed-width binary inversion then recovers the integer, including upper zero
bits. These are fixed-size circuits on at most64 digits and102 bits; every
operation and copy is charged, not an unbounded unit-cost arithmetic step.

For each candidate h enumerate t=0..d-6 and q=0..63. If its branch is direct,
form the physical subset Y={q XOR x:x in X_m}. Remove duplicate subsets,
sort them by the integer sum_(y in Y)2^y, and give each width w(|Y|) and a
cumulative code-bit offset. Call this catalog D_h and its total width J_h.
The complete D_h is stored in EVERY physical sixty-four-record group, regardless
of that physical group's own weight. Queries can translate any logical rest
group into any physical one. PIRWide.catalogAt_needed proves coverage and
catalogAt_subset embeds it into the universal128-pattern/64-translation image.
XOR is injective, preserves cardinality, and keeps these coordinates below64.
Therefore at most8192 distinct masks occur and each width is at most102:
J_h<=835584. This safe bound, proved in PIRWide, does not rely on the sharper
finite enumeration3491 masks/187052 bits used only as supplementary evidence.

Generate all OLD sixteen-record catalogs C_h and new D_h, offsets, prices,
frame lengths and lookup metadata for EVERY candidate level in setup and on
EVERY request by EVERY participant. Both catalogs have constant maximum size
independent of n. For each level there are O(d) candidate rest weights and
constant many translations/positions. Sorting, deduplication, membership,
coefficient tests and copies are charged; bounded catalog operations and all
O(d)-bit prefix/count arithmetic fit O(d^4), within the existing O(d^5) public
budget including coefficient generation. No persistent advice or framing
oracle is assumed. Discard request scratch after use.

## Branch-tailored persistent state and setup

The old sixteen-record catalog C_h and width H_h^16=32+bits(C_h) are
REFERENCE metadata. They determine fallback values/prices, not all stored
fields. For each actual t=0..d-6 whose wider branch is FALLBACK, and each
logical middle z<4, form its sixteen-position active set. If its size is1
or2, set a public raw-needed flag. If its size exceeds2, add all16 low-query
translations of that set to a new child catalog E_h. Deduplicate/sort E_h
and assign cumulative width offsets. Skip all direct-branch patterns. Set
R_h=32 iff the raw flag is set, else0; let J_h^16=R_h+bits(E_h).

EVERY physical child stores this SAME E_h and raw flag layout. Do not prune
by physical middle position or physical rest weight: query translation can
map any logical middle to any physical child. The public raw/code presence
rules cover every fallback: k=0 reads nothing, k=1/2 implies R_h=32, and k>2
has its translated code in E_h. PIRWidePruned.raw_needed/catalog_needed prove
these facts. Writing t4=t+weight_2(z) puts each old child pattern in the
original dimension's range0..d-4. The old finite fallback_small certificate
makes every k>2 subset beneficial in the old16 rule. Thus E_h is a subset of
C_h, as proved by catalogAt_subset; R_h<=32 gives J_h^16<=H_h^16.

Generate flag, E_h and new offsets for EVERY candidate level in setup and on
EVERY request by EVERY participant, along with the other charged metadata.
There are O(d) rest weights, four middle positions and16 translations with
constant-size sets. All tests, deduplication, sorting and copies fit the
existing O(d^5) public budget. Retain no flag/catalog advice between requests.

Each positive physical group now stores four consecutive child states:
R_h raw bits followed by exactly E_h codes, with increasing physical tuple
order. If R_h=0 no raw bits exist; if J_h^16=0 the child state has no fields.
Follow these states immediately with exactly D_h codes as above. The stride
is H_h=4J_h^16+bits(D_h)<=4H_h^16+bits(D_h)<=847472<2^20. The direct catalog
and tuple contents are unchanged; recompute all actual offsets for this
smaller layout. No old full child state, uncompressed table or padding survives.

A positive level has N_h/64=16^(h-1) groups, so F_h=H_h*16^(h-1); F_0=8.
Physical bases B_b=sum preceding F_h differ from original-index prefixes.
Use the same O(d)-bit public header as before, with all new metadata regenerated.
PIRWidePruned proves group/block/list table storage never increases against
the complete-child wide representation, and4F_h<=52967N_h. Summing with
cells(A)<=N_L<16n proves linear storage per server; combined state is twice
that amount. At h=1 every actual callback is direct: R_1=J_1^16=0 and
F_1=832 rather than1472, kernel checked by level_one. No zero-length child
is read there. There is no pointwise improvement claim against the older
sixteen-record implementation, only against the complete-child wide state.

Setup computes the same chirped Walsh transforms on temporary contiguous
arrays for the SELECTED original-index slices. For each physical group, load
its64 values into fixed scratch, output its four pruned child states,
then all D_h codes, sequentially. h=0 writes just8 bits. All encodings, output
bits, pointer operations and temporary memory are charged. Fixed-size tuple
work per group is a uniform constant, even for the safe large catalog bound.
Maintained sequential pointers use the proved within-setup ripple schedule,
not random full-width address construction for each output bit. Discard the
input, transform arrays and tuple scratch after construction. Together with
all candidate public generation and both plan paths, total preprocessing is
O(cells(A)*d*log(d+2)+d^5)=O(n(log2 n)^(11/10)), for both physical servers.

## Complete online reads and addresses

At h>=2 enumerate rest subsets of d_h-6 coordinates in the same public
preorder subset-tree algorithm: low weights<=h, followed by complements of
subsets of weight<=h-1. These ranges are disjoint because d_h-6=4h-4 and
2h<4h-3. At h=1 there are ZERO rest coordinates: invoke the sole group ONCE,
not twice. The two projected tails overlap there. Every active offset is in
one enumerated group, and each group has a raw-tail witness x=0 or63;
the number of groups is at most v_h. Each active offset has a unique split
(a,x); there are no omitted or repeated required values.

For a server query q maintain physical g=(q>>6) XOR a and full base
G=B_b+H_h*g. On rest edge j inspect the OLD physical bit g_j, including the
query contribution. Add H_h*2^j if0 or subtract if1, then flip g_j and a_j.
Do the same on return, restoring all registers. Since H_h<2^20, at most20
shifted-power-of-two additions implement this step. Charge all carry/borrow
digits, full address materialization/copy and scratch indexing. There is no
XOR alignment shortcut. Constants do not suppress the O(d) address width;
the conservative cost is O(d*ceil(log2(d+2))^2) per group/edge.

At a direct callback compute the logical X_m and physical sorted subset
Y={(q mod64) XOR x:x in X_m}. Its stored code is guaranteed by D_h coverage.
Read its w(k) separate persistent bits at G+4J_h^16+offset(Y)+j. Decode into
physical sorted values, then permute to logical increasing x order.

Otherwise loop logical z=0,1,2,3. The physical child number is
((q>>4) mod4) XOR z, with local base G+J_h^16*physical_child. Its logical
sixteen-position set is {y<16:A_h(t+weight_2(z)+weight_4(y))}. Use exactly
packing.md's raw k<=2 or covered C_h-code algorithm with query q mod16,
relative to THIS child base. A code starts at R_h+its NEW cumulative E_h
offset; raw bits exist exactly when needed. Read every required bit separately;
all child-base multiplications, additions, full copies, codec and control
work are charged. A zero set does no data read. The loop may examine empty
children, a fixed constant cost. Its total reads are c(m). Stored codes are
decoded physically and permuted into logical increasing y order, then labeled
by x=16z+y. At h=0 read its raw queried field value using two probes.
No database-dependent information is retained in uncharged scratch across requests.

## Replies, reconstruction and privacy

Direct callbacks reencode their LOGICAL tuple into one frame of exactly w(k)
LSB-first binary bits, including every leading zero. Fallback callbacks emit
four LOGICAL sixteen-tuple frames in z order, each with packing.md's exact
w_16(k_z) bits, including zero-width frames. Never forward a physical sorted
code as a logical reply. The complete reply concatenates blocks and public
rest callbacks in the specified order. h=0 emits its one width-two logical
value. No header, marker, opcode, extra round or alignment padding is used.

All participants know the branch and frame widths from public coefficients.
Generate each actual level reply length in the charged public work: for h>=1
it is

    a_h=sum_(t=0)^(d_h-6) binom(d_h-6,t)*b(m_h(t)),   a_0=2.

Retain/generate the required Pascal row with O(d)-bit counts, multiply by
constant widths and sum, within O(d^5). h=1 correctly has one binomial term.
Known-width concatenation and binary/radix inversion prove parsing every
frame, even zero-width frames among nonempty ones. The client consumes the
exact public length of every nontarget block from BOTH replies. At its target
it parses every frame and recovers the identical F_t values labeled by their
unique offsets. It first holds the callback's at most64 decoded field values
in fixed-size scratch, with every copy/index charged, so wire order need not
be the cached traversal order. It visits the64 local coordinates in the fixed subset/flip
schedule with cached quadratic/parity signs, including inactive coordinates
and return edges. This is a fixed-size local loop; the general coordinate
flip/restoration identities already proved apply unchanged. Rest-tree updates
use the same caches on d_h coordinates. h=0 uses the proved d=2 scalar case.
All cursor, input, decoder, scratch and sign operations are charged in L.

Splitting the previous rest4 coordinates into rest6 and two middle bits is
a bijection. Summing c(m) over rest6 groups equals the old sixteen-record
price s_h: extra projected middle children have no active offsets and cost0.
For h=1, the single sixty-four group contains every old required group once.
Thus a_h<=s_h for all h. This regrouping reorders callbacks but emits each
active offset exactly once. Commutativity of the weighted field sum and lossless
codecs give exactly the already proved pruned reconstruction for every DB,
target and mask. Zero padding and selected original-index intervals are the
same, proving perfect correctness.

The public list, catalogs, branches, frame lengths and setup do not depend on
target or masks. Both complete query bundles are the same uniform independent
mask vector or its translation as before. The new addresses, stored bits,
all control/codec work and answers are deterministic functions of fixed state,
public parameters and that server's whole query. Thus the full physical-server
view is index independent, with exact privacy and no computational assumption.

## Exact counts and all joint envelopes

Each branch emits exactly as many bits as it probes. Therefore

    T=2sum_(h in A)a_h<=2sum_(h in A)s_h<=4v_L,
    C=2q(A)+T<=C_16(A)<=2(16L+1)d+4v_L.

These comparisons hold for every input and randomness branch, with the same
selected list, not just in expectation. PIRWide checks a_0,a_1,a_2=2,13,115.
At n=65, T decreases32 to30 and C48 to46; table storage per server increases
648 to840 bits. At mixed n=137621 the tested counts are T16952 versus16976,
C17392 versus17416, state3689392 versus3583792 bits. Finite examples do not
lower the primary exponent. Actual code/storage tables are charged in full.

R=sum_(h in A)v_h<=(16L+1)v_L still bounds group visits; each callback handles
at most four old local states and fixed-size64-digit circuits. With all dense
address work, codecs, input/output, both catalog generators, framing, unchanged
plans and all scratch charged, BOTH U and L remain
O(R*d*ceil(log2(d+2))^2+d^5)=O(v_L*d^4+d^5). The proved strict gap above
H_2(1/4) absorbs the fixed polynomials, giving T,C,U,L=O(n^a). Storage is
O(n) as above and P=O(n(log2 n)^(11/10)). All six envelopes refer to this
same uniform stateless single-round protocol; constants are independent of
DB, target and randomness. No across-request amortization or free advice is used.

Against the complete-child wide state, n=65 stores840 instead of1480 bits
and mixed137621 stores3689392 instead of3803824, with identical T/C, fields
and wire order. Fewer fields and all charged pruning work preserve setup
and online bounds; changed full addresses are charged by the same bit bound.

The formal companions prove algebra, finite widths, mask/cardinality/catalog
bounds, planner structure, example prices and analytic expressions. Concrete
layout mapping, binomial regrouping, complete framing and the link from
operations to costs are written proofs here, not a complete operational
bit-RAM formalization. Finite executable tests are supplementary evidence.
