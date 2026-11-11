# Complete128-record implementation with reachable fallback fields

This file is the final physical algorithm for all six claims. Keep EXACTLY
packing.md's public list A, computed using OLD16 prices and its reference
communication guard. Input slices, padding, field functions, query masks and
original-index selection remain unchanged. wide.md defines the pruned64 LOCAL
component used below, not an additional global persistent database copy.

## Uniform larger codes and actual state

At h>=2 put d=4h+2 and split u=128a+x, x<128. At rest weight t form an
8-bit pattern m with bit j=A_h(t+j), j=0..7, where A_h is actual active
coefficient membership. Let X_m={x<128:bit(m,weight_7(x))=1} and
k=|X_m|=sum_j binom(7,j)bit(m,j). Write b_64(m7) for wide.md's exact local64
price, min(its four16 costs,its direct width). Define

    c(m)=b_64(m mod128)+b_64(floor(m/2) mod128),
    w(k)=ceil(log2(3^k)), w(0)=0,
    b_128(m)=min(c(m),w(k)).

Split x=64z+y with z=0,1 and y<64. Its two local64 patterns are exactly
m mod128 and floor(m/2) mod128, so c(m) is their total read/frame cost.
Use the direct128 branch iff w(k)<c(m); ties use both64 callbacks.
PIRWider.price_le certifies the comparison. The general radix inverse
recovers every canonical field tuple; width_spec bounds it by w(k) bits,
and width_cap gives at most203 bits through128 values. All integer/digit
operations and copies use fixed-size circuits, not unbounded unit-cost words.

For every candidate h>=2 enumerate t=0..d-7 and q_low=0..127. For direct
patterns form Y={q_low XOR x:x in X_m}, deduplicate/sort by sum_(y in Y)2^y,
and assign width w(|Y|) and cumulative offset. Call this catalog D_h^128.
Store its COMPLETE union in EVERY physical128 group, never a subset chosen
by physical rest weight or half. XOR is injective, preserves cardinality and
stays below128. PIRWider proves actual coverage/subset, at most256*128=32768
universal masks and at most6651904 code bits J_h. These safe bounds do not
require trusting an external enumeration. Each code orders its physical tuple
by increasing position; physical order is decoded then permuted for the wire.

Only128 FALLBACK callbacks can reach the old64 fields. Generate new unions
for h>=2 as follows. For each actual t=0..d-7 with outer branch fallback,
and each logical half z=0,1, put t64=t+z. If its inner64 branch is direct,
add all64 low-query translations of its subset to D_h^64*. Otherwise loop
logical16 middle w<4: a child size1/2 sets a raw flag, and size>2 adds all16
translations to E_h*. Deduplicate/sort both unions with NEW cumulative offsets.
Do not assume E_h* is always empty: some abstract8-bit patterns require its
codes. This construction handles all actual patterns without that assumption.

EVERY physical64 half stores the SAME D_h^64* and child layout, and EVERY
physical16 child uses the SAME raw/E_h* union. Query bit6 can translate either
logical half into either physical half, and bits4/5 do the same for middles;
pruning separately by physical position or rest weight would be wrong.
Let R_h*=32 iff the reachable raw flag is set, otherwise0. Define

    J_h*=R_h*+bits(E_h*),   K_h=4J_h*+bits(D_h^64*).

A nonempty small reachable fallback implies R_h*=32. Each larger child code
and each direct64 code is present by the respective union definition.
PIRWiderPruned proves all three coverage facts. Since t+z<=d-6, these are
subsets of the older64 reference catalogs; any new raw witness also sets the
old raw flag. Thus J_h*<=old J_h and K_h<=old H_h^64, formally checked.

Each physical128 group stores two such reachable64 field sets, then exactly
its unchanged D_h^128 codes. Each half has four child states (R_h* raw bits
then E_h* codes) followed by D_h^64* codes. Its actual stride is
H_h=2K_h+J_h<=the complete-child reference stride<=8346848<2^23.
No ADDITIONAL old state, raw array, uncompressed table or padding survives.
A zero-length child/half has no fields and is never used for a nonempty read;
coverage proves availability, and the algorithm never divides by a stride.

For h>=2, F_h=H_h*8*16^(h-2). h1/0 retain the OLD832/8-bit states; the new
outer-pruning sets are not substituted into those lower cases. Physical
bases B_b=sum preceding F_h differ from logical capacity prefixes. The SAME
O(d)-bit public header is retained; new metadata is regenerated. Generic
child/half/group/block/list comparisons prove pointwise storage nonincrease
against the complete-child128 representation. The inherited4F_h<=260839N_h
and cells(A)<=N_L<16n give linear per-server storage; combined state is twice
that amount. No claim of improvement against all older representations is made.

All candidate coefficients, OLD16 policy prices, both older component
catalogs/flags/offsets, new128 and reachable16/64 catalogs/flags/offsets/prices/frame lengths, both plans and
guard are generated in setup and on EVERY request by EVERY participant.
There are O(d) rest weights per level and constant128 translations/positions;
maximum catalog size is a fixed constant independent of n. The reachable
unions add only two halves/four middles and bounded translations per rest
weight, still within the same charged polynomial. All sorting,
deduplication, comparisons, copies, O(d)-bit counts, prefixes and scratch
indexing fit the existing O(d^5) public budget. No advice or framing oracle
is free. Generate new reply lengths from the Pascal row on d_h-7 coordinates:

    a_h^128=sum_(t=0)^(d_h-7) binom(d_h-7,t)b_128(m_h(t)) (h>=2).

At h0/1 use the old64 prices2/13. All row counts have O(d) bits; multiply
by fixed widths and sum within that charged budget. Public lengths need no
header bits. Discard request metadata after use.

## Actual traversal, reads and complete frames

At h>=3 enumerate rest7 low subsets of weight<=h, followed by complements
of subsets of weight<=h-1, in the proved subset-tree preorder. They are
disjoint: the rest dimension is4h-5 and2h<4h-4. At h2 there are only3 rest
coordinates: the projected tails overlap, so enumerate ALL8 vectors in
numeric order ONCE. Between consecutive vectors flip each changed coordinate,
and restore zero afterwards; at most3 changes occur per transition, a fixed
charged cost. At h1 use wide.md's sole64 group once; h0 uses scalar recovery.
Every active offset has one unique split and callback. Outside these rest
ranges the active pattern is empty. Each enumerated group has a raw-tail
witness x=0 or127; at h2 choose x=0 for rest weight<=2 and127 otherwise.
The distinct witnesses bound group visits by v_h, including the special cases.

Maintain g=(q>>7) XOR a and G=B_b+H_h*g. On each rest coordinate flip j
inspect OLD physical g_j, including the query bit, add H_h*2^j if0 or subtract
if1, then flip physical/logical bits. Return restores them. At most23 shifted
additions implement the stride. Full copies, materialization, carries/borrows,
stack/control and scratch indexing are charged O(d*ceil(log2(d+2))^2) per
edge/group. There is no XOR alignment shortcut or unit-cost large address.

A direct callback looks up Y={(q mod128) XOR x:x in X_m}. Read its w(k)
individual persistent bits at G+2K_h+offset(Y)+j. Decode the physically
sorted tuple, permute to logical increasing x, and emit one LOGICAL radix
frame of exactly w(k) LSB-first bits, including every upper zero bit.

Otherwise loop logical z=0,1. The physical64 half is((q>>6) mod2) XOR z,
with base B64=G+K_h*physical_half. Use the reference64 BRANCH predicate at
rest weight t+z and query q mod64, but read the REACHABLE state just defined.
An inner direct code belongs to D_h^64*; read its fixed bits at
B64+4J_h*+NEW_offset64+j. Otherwise each logical16 middle w has physical
child((q>>4) mod4) XOR w and base B16=B64+J_h*physical_child. Size1/2 uses
raw positions2y,2y+1 with R_h*=32; size>2 reads its E_h* code at
B16+R_h*+NEW_offset16+j; size0 reads nothing. Use low query q mod16 for its
physical y translation. Each code is decoded physically and permuted to
logical order. Every stored bit is separately probed. Half/child base math,
full copies, lookups, codecs and I/O are charged. No global64 traversal or
reference array is invoked inside a half. Every reachable field gives the
same table value, frame order and read count as the complete-child algorithm.

Concatenate public blocks/rest callbacks/halves in that order. h0/1 retain
their old logical frames. The entire nested template is public from h,t,z
and active coefficients; no opcode, marker, extra round or alignment padding
is sent. Known-width binary/radix inversion and append induction parse all
frames, including empty ones, with all zero bits retained. The client holds
at most128 decoded field values in constant scratch before its fixed local
Gray cycle, updating parity/quadratic caches on every single-coordinate flip
and restoring them. The general proved cache identities apply on all7 local
and rest coordinates; lower levels use their old64/scalar cases. It reconstructs
only its target block and consumes ALL nontarget bits from BOTH replies.
Every input, output, scratch and cache/cursor operation is charged in L.

Splitting old64 rest coordinates into new rest7 plus one middle bit is a
bijection. Summing c(m) over new groups gives exactly the old64 price: any
extra child outside the old raw projection has no active offset and costs0.
At h2 both expansions cover the full rest cube; h1/0 are retained exactly.
Thus a_h^128<=a_h^64. Callbacks are reordered but every active weighted term
occurs once. Lossless codes give the same underlying F_t values; commutativity
of the field sum and the closed pruned reconstruction prove correctness for
every DB, target and mask, including original-index slicing and zero padding.

## Joint bounds, setup and privacy

Each direct/fallback branch emits exactly as many bits as it probes:

    T=2sum_(h in A)a_h^128<=T_64(A)<=T_16(A)<=4v_L,
    C=2q(A)+T<=C_64(A)<=C_16(A)<=2(16L+1)d+4v_L.

The selected list is NOT optimized with new prices. Its unchanged guard and
generic structure give these reference comparisons, cells(A)<=N_L<16n,
K<=16L+1 and R=sum v_h<=K*v_L; no E(A)<=e_L assumption is used.
PIRWider checks prices110/925 at levels2/3; pruning leaves them and all
wire/probe counts unchanged. At n16384, T1850/C1878 are unchanged and table
state decreases2834432 to2441216 bits per server. At n150001, T16534/C16570
are unchanged and state decreases109838336 to83886080 bits. These finite
savings do not lower the primary index.

For a small explicit state example, level2 has active weights0,1,2,9,10.
At rest t=0,1,2,3 the direct128 widths are46,13,4,13 and two64 costs47,14,4,14.
Only t2 falls back; its two inner callbacks are raw singletons. Thus R*=32,
E*=D64*=empty, J*=32,K=128. The defined128 catalog has7552 bits (128 translated
29-tuples of width46 and128 translated8-tuples of width13), giving F2=62464.
These are written finite arithmetic and executable examples, not a separate
closed Lean example. The all-level coverage/storage comparisons are formal.

Setup computes the same selected chirped transforms in temporary contiguous
arrays. Load each physical128-tuple into fixed scratch, output its two reachable64
field sets and larger codes sequentially, then discard input and temporary
representations. Lower levels keep their old setup. Fixed-size tuple work and
all fields/output bits are charged. Sequential pointers use the within-setup
ripple schedule, not free full addresses. All public generation is included,
so P=O(cells(A)d log(d+2)+d^5)=O(n(log2 n)^(11/10)). Bounded component work,
full nonaligned addresses, codecs, all I/O and regenerated metadata give BOTH
U,L=O(R*d*ceil(log2(d+2))^2+d^5)=O(v_L*d^4+d^5). The exact strict entropy gap
absorbs fixed dimension polynomials, proving T,C,U,L=O(n^a) with the same
rational a. S=O(n) was proved above. No across-request amortization is used.

Setup/layout, branch predicates and all lengths are public or fixed before
the target is known. Whole query bundles remain a fresh independent uniform
vector or its translation. Every new address/value, metadata/control/codec
operation and answer is deterministic from fixed state, public parameters and
that physical server's entire query. This proves perfect complete-view privacy
jointly across all blocks, without hints or assumptions. The six bounds hold
for this SAME uniform stateless single-round protocol on every randomness
branch, with constants independent of DB, target and coins.

Formal companions prove algebra, reachable-field coverage/subset/storage, widths, catalog and planner
facts, examples and analytic expressions. Complete physical mapping, regrouping,
nested framing and links from operations to costs are written proofs here,
not a fully formal operational bit-RAM. Finite tests are supplementary evidence.
