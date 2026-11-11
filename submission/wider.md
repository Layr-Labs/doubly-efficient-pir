# Complete128-record implementation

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

Let H_h^64 be wide.md's actual PRUNED64 stride, bounded by847472. Each
physical128 group stores two complete64 component states consecutively in
increasing physical half order, followed immediately by all D_h^128 codes.
Thus H_h=2H_h^64+J_h<=8346848<2^23. Each component contains exactly its
pruned16 fields and complete D_h^64, with no uncompressed/raw array elsewhere.
No alignment padding or separate whole-level64 state survives.
For h>=2 the block has N_h/128=8*16^(h-2) groups and length
F_h=H_h*8*16^(h-2). At h1 retain the single pruned64 block,832 bits; at h0
retain8 raw bits. Actual block bases B_b=sum preceding F_h differ from
logical input-capacity prefixes. The O(d)-bit public header and BOTH servers'
complete states are counted. PIRWider proves4F_h<=260839N_h at every level.
Summing cells(A)<=N_L<16n proves S=O(n), with twice this storage jointly.
Storage can increase against the64 protocol; no contrary comparison is claimed.

All candidate coefficients, OLD16 policy prices, both older component
catalogs/flags/offsets, new128 catalogs/prices/frame lengths, both plans and
guard are generated in setup and on EVERY request by EVERY participant.
There are O(d) rest weights per level and constant128 translations/positions;
maximum catalog size is a fixed constant independent of n. All sorting,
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
individual persistent bits at G+2H_h^64+offset(Y)+j. Decode the physically
sorted tuple, permute to logical increasing x, and emit one LOGICAL radix
frame of exactly w(k) LSB-first bits, including every upper zero bit.

Otherwise loop logical z=0,1. The physical64 half is((q>>6) mod2) XOR z,
with base G+H_h^64*physical_half. Run the LOCAL64 callback of wide.md with
low query q mod64 and logical rest weight t+z. Its direct64 code or four
pruned16 fallbacks use exactly their specified J_h^16/R_h/new catalog offsets
relative to THIS half base. Every stored bit is separately probed. The same
old64 catalogs cover these weights, because t+z<=d-6. Permute/reencode all
values in logical order and emit that callback's one64 or four16 frames.
No global64 traversal or array is invoked inside a half. All half/child base
arithmetic, decoding, reencoding, copies and I/O are charged. Empty tuples
emit zero-width frames and do no data read; their control work still counts.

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
PIRWider checks new prices110 and925 at levels2/3. At n16384 T=1850 instead
of1924 and C=1878 instead of1952; per-server state is2834432 versus425984
bits. At n150001 T=16534 versus17108, C=16570 versus17144 and state109838336
versus53215232 bits. These finite savings do not lower the primary exponent.

Setup computes the same selected chirped transforms in temporary contiguous
arrays. Load each physical128-tuple into fixed scratch, output its two complete
pruned64 states and larger codes sequentially, then discard input and temporary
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

Formal companions prove algebra, widths, mask/catalog/storage and planner
facts, examples and analytic expressions. Complete physical mapping, regrouping,
nested framing and links from operations to costs are written proofs here,
not a fully formal operational bit-RAM. Finite tests are supplementary evidence.
