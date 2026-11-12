# Complete final hybrid protocol

Use packing.md's unchanged OLD16 guarded list. Read the definitions in order:
128 SMALL state/callbacks, binary h0 leaves, bounded mixed wire/client,
guarded1024 BIG selection/pruning, then guarded4096/16384 and FINAL guarded65536. BIG pruning
changes only BIG persistent fields/offsets; its mode choice, queries,
branches and complete replies remain identical. Earlier full-inner states
and unchunked/cache/setup expressions are reference facts. No reference
array is additionally stored. wide.md supplies the local64 facts.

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
wire/probe counts unchanged. Setup computes the same selected chirped transforms in temporary contiguous
arrays. Load each physical128-tuple into fixed scratch, output its two reachable64
field sets and larger codes sequentially, then discard input and temporary
representations. Lower levels keep their old setup. Fixed-size tuple work and
all fields/output bits are charged. Sequential pointers use the within-setup
ripple schedule, not free full addresses. All public generation is included,
so P=O(cells(A)d log^2(d+2)+d^5)=O(n(log2 n)^(101/100)). Bounded component work,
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

## Final h0 replacement: bounded affine-Hadamard batches

Keep the OLD16 list A, original capacity prefixes and h>=1 slices. For each
h0 slot let p be its original prefix and k=min(4,max(0,n-p)). Retain empty
slots' scalar reference protocol. Scan positive h0 slots in list order:
greedily batch up to FOUR consecutive slots, extending only when the next
actual interval starts exactly at the current actual interval's end. Stop
at four, a non-h0/empty slot, or a padding gap. Then restart. Thus each batch
contains g in[1,4] old slots, a contiguous actual DB interval [p,p+k), with
1<=k<=16. It is one actual encoding/query instance, placed at its LAST old
slot; its other g-1 old slots are only virtual framing positions below.
Every original index belongs to exactly one actual instance. All grouping,
routing and metadata depend only on n, never DB, target or coins.

For a batch let b_j=DB[p+j], m=k-1<=15 and delta_j=b_(j+1)+b_0 in F2.
Define H0(r)=dot(delta,r), H1(s)=b_0+dot(delta,s). Server0 stores numeric
H0(1)..H0(2^m-1), in that order; server1 stores H1(0)..H1(2^m-1).
H0(0)=0 is generated, never stored/probed. No persistent raw/F3/difference
copy exists. Setup uses fixed scratch and discards inputs/differences.
At k1 server0 stores nothing; nonempty reads never address empty components.
Each server's physical prefix sums use its OWN actual lengths(2^m-1,2^m)
and the unchanged higher block lengths, distinct from capacity prefixes.

For target j=i-1-p in[0,k), use shift z=0 if j=0, else unit vector e_(j-1).
All nontarget batches use z=0. Draw independent uniform m-bit r per batch;
queries are r,r+z, including the singleton empty mask. Server0 query0 returns
logical0 without a data-memory read; positive q reads FULL address B0+q-1.
Server1 reads FULL B1+s. Each emits ONE logical binary digit, including
server0's generated0. The client consumes both and XORs a target batch pair:

    H0(r)+H1(r+z)=b0+dot(delta,z)=b_j.

This holds for every DB, mask and target. Other targets use the unchanged
Fourier sum, consuming all nontarget replies. No F3 sum/cache is used inside
a batch. An empty slot cannot contain the target. The whole independent
query bundle is uniform in its actual public dimension q_new; server1's
translation is a bijection. Every complete local view, including zero tests,
read traces and output framing, is deterministic from its fixed state,
public n and whole query. This proves joint COMPLETE one-server-view privacy
without hints, secret setup or assumptions.

For comparison ONLY define REF as the same higher algorithm but one separate
zero-slot-omitting affine leaf per original positive h0 slot, with all its
virtual frames retained. Let q_ref be its dimension and D=sum_batches(g-1).
Since k=sum k_j, q_new=q_ref+D. Each batch has unchunked communication
2(k-1)+2=2k, equal to the sum2k_j of its REF leaves, hence <=8g as in scalar
h0. If g=1 probes are identical to REF. If g>=2 the new batch probes<=2,
whereas REF probes>=g on EVERY branch. Thus worst T cannot increase; the
higher reads are unchanged. Let T_star be the actual TOTAL unchunked logical
reply-bit budget, two bits per batch even when0 is generated. Every branch
T_actual=T_star-Z, with Z counting ALL batches whose server0 query is0.
Worst T=T_star-K1, where K1 counts k1 batches: all other masks can be
simultaneously nonzero. REF's logical budget is T_star+2D, so unchunked
2q_new+T_star=2q_ref+(T_star+2D); actual probes must not replace T_star here.

Each batch stores <=32768 bits/server, <=8192 times its original total
capacity (at least4). Combined storage may INCREASE relative to REF; no
pointwise storage improvement is claimed. This fixed factor with cells(A)<16n
and the higher-state bound proves S=O(n), including both servers and headers.
q_new<=sum_(h>=1 in A)d_h+4K=O(d²), K<=16L+1. Full prefixes/addresses,
15-bit zero tests/dot products, copies, control, scratch and all I/O cost
O(d*ceil(log2(d+2))²) per batch. Setup enumerates at most2^15 inputs, emits
at most65535 bits/batch and discards temporaries, all fixed charged work.
The constants remain independent of n. All public grouping/prefix/framing
metadata is regenerated by EVERY participant in setup and EVERY request.
With R>=K, these costs fit the existing U/L envelope and O(d^5) bookkeeping;
counted setup output/ripple work fits P. All six joint bounds remain valid.

## Final wire replacement: anchored whole-frame mixed radix

Earlier unchunked/cache clients are reference algorithms. Actual query/state/
reads are the batch scheme above; wire/client are defined here. No old frame
bits are additionally sent or stored. Root d=4L+2 is fixed from n, including
when A uses smaller blocks. REF has separate positive h0 leaves. Its virtual
ordered frames are block/rest/half/child order: Fourier frames have <=128
trits here, and each original positive h0 slot one binary digit. Later larger
codes replace Fourier frames, increasing the FIXED maximum arity only.

Ignore empty REF frames for counting but pay all callback/control steps.
Accumulate COMPLETE REF frames until their digit count first reaches d;
flush/reset, and flush any final nonempty REF remainder. Never split a frame.
Compute these SAME cuts even after batching. Each batch's answer occupies
its LAST old binary slot; erase its other g-1 slots from actual radix/value
streams. Erased slots advance the REF counter but transmit/decode nothing.
Do NOT recut the shortened stream or reconstruct deleted old leaf answers.
Every cut, radix and descriptor is public from n, regenerated by EVERY
participant in setup and EVERY request, independent of DB, target and coins.

For each actual chunk, with retained radices r_j in{2,3}, form

    M=product_j r_j, Z=sum_j v_j*product_(a<j)r_a,
    W=ceil(log2 M)=bitlength(M-1), W=0 if M=1.

Transmit EXACTLY W LSB-first bits of Z, including upper zeros. A wholly
erased chunk has no bits. There are no headers, markers, padding between
chunks, length words, extra queries/replies or rounds. Nonempty Fourier
callbacks may compute/decode their old bounded reference code and stream
ordered logical digits; no complete reply is accumulated. Multiplication by
2/3, addition, bit scans, all scratch/control and every output bit are paid.
A reference maximum arity B gives <=d+B-1 actual digits/chunk; B is a FIXED
constant. M<=3^(d+B-1)<=2^(2(d+B-1)), so accumulators have O(d) bits.

The client streams the identical virtual template/counters. It buffers only
retained nonempty descriptors (actual instance, rest prefix/weight, branch,
half/middle/subset), <=d+B-1 descriptors of O(d) bits, hence O(d²) scratch.
Empty frames and erased slots incur control work without value descriptors.
At each cut compute M/W, read exactly W bits from EACH reply, then divide
successively by the public next radix, recovering paired remainder digits.
Because0<=Z<M, positional induction gives unique exact inversion and no
residue remains. Consume ALL bits/digits, including nontarget instances.
XOR a target batch pair; for a target Fourier instance add its Section9
weighted summand. Ignore other values after consumption. Both input streams
are the same two reply messages, not another round. No persistent client
cache, uncharged boundary list or exponentially long chunk plan exists.

For each Fourier summand form its required XOR vectors and scan all d_h
bits, updating a two-bit weight-mod4 counter. Q(v)=wt(v)(wt(v)+1)/2 mod2,
with residues0,1,2,3 giving0,1,1,0. Coefficients/masks/target coordinates are
regenerated paid request state. Full bit accesses, copies, scratch indexing,
lookup, radix arithmetic and division cost O(d*b²) per digit/descriptor,
b=ceil(log2(d+2)). No free Q evaluator or value buffer of active-set size is
assumed. Paired decoding gives the actual batch or retained Fourier values,
so their exact XOR/sum reconstruction proves correctness for EVERY DB,
index and mask. Each server's codec/read trace is deterministic from its
fixed state, public n and whole query, preserving complete-view privacy.

A frame product is <=2^(its unchunked width). Multiplying and taking ceilings
proves each actual chunk width <=sum of retained unchunked frame widths.
Thus C_final=2q_new+2sum W<=2q_new+T_star. This uses LOGICAL reply bits,
not T_actual. More exactly, if delta_c binary slots were erased in chunk c,
M_ref=2^delta_c*M_actual with M_actual>=1. For every M>=1 and z>=0,
clog_2(2^z*M)=z+clog_2 M: powers-of-two upper bounds and their minimality
shift by z. Hence W_actual=W_ref-delta_c, sum delta_c=D. Since q_new=q_ref+D,
TOTAL C_final=C_REF exactly, separately for every higher-level template.
Both old BIG/SMALL wire guards therefore select the REF mode. Only lengths
agree: query dimensions and reply values/bitstrings may differ. PIRMixed
proves exact inversion, encode/product bounds and width subadditivity;
PIRBatch proves the exact binary shift, including empty actual chunks.

There are E3<=cells(A) Fourier digits and <=K binary batch digits/server,
with E3+K<=128R+K=O(R). Every actual/reference callback/control step is paid,
including empty ones; rest-group visits inject into the raw offset set.
The bounded codec/direct-Q work therefore keeps BOTH U,L within
O(R*d*b²+d^5)=O(v_L*d^4+d^5). T/S are the actual preceding batch bounds.
Setup regenerates all cuts/lengths with counted control/scratch/I/O; its
extra work is O(cells(A)*d*b²+d^5), as R<=cells(A). Combining transforms and
layout gives P=O(n*d*log²(d+2)+d^5)=O(n*(log2 n)^(101/100)), since log²d is
O(d^epsilon) for every fixed epsilon>0. Exact strict entropy slack absorbs
online dimension factors. All six envelopes hold jointly on EVERY branch,
without across-request amortization. Physical composition and work links
are written proofs; no end-to-end formal bit-RAM theorem is asserted.

## Final guarded1024 grouping

The preceding128 mixed-wire scheme is candidate SMALL. Candidate BIG changes
only levels h>=2, using FIXED1024 groups. h0/1 and queries are identical.
Compute EXACT complete mixed-wire lengths C_BIG,C_SMALL from their public
ordered frame arities using ROOT d. Choose BIG iff C_BIG<=C_SMALL, including
ties; otherwise use SMALL. This is separate from the unchanged OLD16 list
and its guard. EVERY participant regenerates BOTH catalogs/templates/lengths
and this guard in setup and EVERY request. Only the chosen database layout
is built/persisted. The guard needs no DB/query values, unbuilt table or oracle.
The following defines BIG completely; SMALL remains as proved above.

For d_h=4h+2>=10, split u=1024a+x. At rest weight t=0..d_h-10, X_t is the
set of x<1024 with active coefficient A_h(t+wt10(x)). Its size is k_t.
The eight old local128 patterns have rest weights t+wt3(z), z=0..7; write
c_t for the SUM of their old128 read prices. Direct BIG is used iff
w(k_t)=ceil(log2(3^k_t))<c_t; ties fall back. Form D by ALL1024 XOR
translations of EVERY actual direct X_t, remove duplicates and sort by binary
subset integer. Every physical1024 group stores this SAME complete catalog,
not merely fields selected by its own physical rest weight.

If ANY actual t falls back, put I_h=old actual reachable128 group stride H_h;
otherwise I_h=0. Each BIG group stores first eight COMPLETE actual128 LOCAL
group states of stride I_h, then one code for each D subset. Those states
are the reachable64/16 layout already proved, with their SAME level-wide
catalogs. No complete old global array is additionally stored. Direct codes
order field values by increasing physical position. Group stride is
G_h=8I_h+sum_(M in D)w(|M|), block size F_h=G_h*16^(h-2). Codes are complete;
there is no padding, raw shadow array or secret/setup hint.

Maintain full address G=B+G_h*((q>>10) XOR a). A changed rest bit updates it
by signed G_h*2^j, then flips that physical bit. For a direct branch read ALL
its code bits at G+8I_h+catalog_offset, decode physical positions, permute by
q mod1024 and form the logical frame. Otherwise loop logical z=0..7, use
physical middle ((q>>7) mod8) XOR z and base G+I_h*physical_middle. Invoke
ONLY the old LOCAL128 callback with low query q mod128 and rest weight
t+wt3(z), with its old direct128/two64 nested branches. This weight lies in
the old catalog range. Any fallback proves I_h equals the full old stride;
no missing field is read. Every stored bit is a separate probe, and all
lookups, offsets, full copies, decoder scratch and I/O are charged.

Let m=d_h-10. If m<=2h enumerate ALL m-bit rest vectors numerically ONCE
(h=2,3,4 give m=0,4,8), charge every changed coordinate, and restore zero.
Otherwise use the disjoint low<=h and high complements<=h-1 subset trees.
Every active offset occurs exactly once. Each visited group injects into
raw W using local x=0 on the low side or1023 on the high side; in the full
case choose low iff wt(a)<=h. Thus visits<=v_h. Reindexing an old rest7
vector as new rest10 plus three middle bits is bijective. Any extra middle
callback outside the old raw projection has NO active offset and cost0.
Hence sum c_t over new groups equals the old price, and min(w(k_t),c_t)
proves T_BIG<=T_SMALL for the unchanged list. Lossless codes and regrouping
give exactly the old field summands, proving correctness on every branch.

A direct BIG logical frame has k<=1024 trits; fallback emits the eight old
local frame sequences. Apply the SAME whole-frame mixed-radix wrapper,
now with maximum chunk size d+1023. The descriptor window/integers remain
O(d²)/O(d) bits because1024 is a FIXED constant. The paired inverse and
charged direct Q scans are unchanged. Chunk rounding across different frame
partitions need not be assumed monotone: the explicit global guard proves
actual C<=C_SMALL. It also preserves T<=T_SMALL. Complete-view privacy is
unchanged: public selection/layout and deterministic codecs compose with
the same independent uniform whole query or its translation.

There are at most2048 weight patterns times1024 translations in D. Each
width<=2k<=2048, so code bits<=2^32 and I_h<=8346848 give
G_h<=4361742080<2^33. Stride updates take at most33 shifted additions, with
all carries/materialized addresses charged. For every level,
4F_h<=17038055N_h; the retained h0/1 and SMALL states also satisfy this bound.
Summing selected capacities<=16n proves S=O(n) per server and jointly.
Finite storage constants CAN INCREASE; this is no pointwise storage saving.
PIRThousand checks widths, translated catalog coverage/budget, fallback
presence, stride/block bounds and the generic grouped min-price comparison.

Setup streams each fixed1024 tuple's chosen fields through paid scratch,
then discards input/temporaries. Public weight/translation searches,
sort/deduplication, offsets and levels cost O(d^5). Both guards/templates
are streamed with counted products, counters and control; no boundary list
persists. With b=ceil(log2(d+2)), added U/L=O(R*d*b²+d^5) and
P=O(n*d*b²+d^5) fit all six joint bounds on every branch, without amortization.

## Final BIG inner-field pruning

Retain EXACTLY the preceding BIG/SMALL guard, both ordered frame templates,
queries, branch predicates and logical values. SMALL is unchanged. Only BIG's
inner128 states/strides change here; preceding complete-inner states are the
reference for the following pointwise comparison.

Let Reach={t+wt3(z):t is ANY actual1024 FALLBACK rest weight, z<8}.
Every member w satisfies0<=w<=d_h-7. Filter the OLD actual128 component's
catalogs by these finite need predicates, with ALL indicated translations:

- D128': some w in Reach has a DIRECT128 branch and this key is its active
  low7 subset translated by some q<128.
- D64': some w in Reach, logical half z<2 and q<64 have FALLBACK128 at w,
  DIRECT64 at w+z and this translated active low6 subset.
- E16': some w in Reach, half z<2, middle v<4 and q<16 have FALLBACK128,
  FALLBACK64 at w+z, child size>2 and this translated child subset.
- Raw': OLD raw witness tags(w,z,v) with w in Reach; those tags already
  specify both fallbacks and nonempty child size1/2. R'=32 iff any remain.

These are bounded public witness searches, not field-value tests or an oracle.
ALL physical128 components share the same D128'/D64'/E16'/R' unions; both
physical64 halves and all physical16 children share their relevant unions.
Query translation can map any logical half/middle to any physical one, so
pruning by physical position/rest weight is forbidden. Do not assume only
raw fields are needed: e.g. later levels can require a full128 code. Generic
D64/E16 predicates also remain, without extrapolating finite empty catalogs.

Put J'=R'+bits(E16'), K'=4J'+bits(D64'), I'=2K'+bits(D128'). Each BIG1024
group stores eight such states and the UNCHANGED outer1024 catalog, with
stride H'=8I'+bits(D1024). If no outer fallback, Reach is empty and I'=0.
Physical block bases sum these ACTUAL lengths. Top address uses H' instead
of H; inner base is G+I'*(((q>>7) mod8) XOR logical_middle). Within an inner
state direct128 starts at base+2K'+NEW_offset128. Its physical64 half starts
at base+K'*physical_half; direct64 starts there+4J'+NEW_offset64. A physical16
child starts at halfbase+J'*physical_child; raw positions are2y,2y+1, and its
code starts at childbase+R'+NEW_offset16. All offsets are regenerated sorted
catalog prefix sums. There is no padding or division by a possibly zero stride.

Every called inner weight is in Reach by construction and in the OLD valid
range. For each actually read field its branch and actual low query give a
witness in the corresponding need predicate; old coverage puts it in the old
catalog and filtering retains it. A nonempty raw read gives a retained tag.
Hence every required field exists and equals its old physical tuple; zero-size
fields never justify a nonempty read. Predicates imply subsets of the old
catalogs/raw tags, so R', J', K' and I' never increase. When ANY outer fallback
exists, old I is its complete128 stride; otherwise both inner strides are0.
Thus H', block sizes, full selected-state sums and combined storage never
increase relative to the preceding guarded scheme. Headers are unchanged.

All actual callbacks still read exactly the same numbers of bits and emit
identical logical frames, including zero bits. Therefore BOTH exact wire
lengths, the global mode choice, every reply and T/C are unchanged for every
n, DB, target and mask. Complete-view privacy still composes with the unchanged
uniform query bundles and deterministic fixed-state local processing.

EVERY participant regenerates Reach, filtered fields/offsets, old reference
metadata and both guards/templates in setup and EVERY request: fixed
translations and all weight/level/arithmetic/scratch loops fit O(d^5).
Setup emits only chosen fields and discards input/temporaries. H'<=H<2^33
retains33-shift full addresses and paid codec/copy/control/I/O bounds, without
a persistent reference buffer. All six joint envelopes remain unchanged.

PIRThousandPruned checks actual Reach validity/membership/emptiness, generic
filtered-field presence/raw/weighted-width monotonicity and nested numeric
state monotonicity. The four predicates, their operational instantiation,
new prefixes and whole-layout comparison are the written proof above; no
complete formal operational interpreter is claimed.

## Retained guarded4096 grouping

Call the COMPLETE preceding batch/pruned1024 protocol PREV, including its exact
BIG/SMALL guard and anchored virtual cuts. Define candidate HUGE: h>=3 uses
FIXED4096 groups below, h2 uses preceding BIG1024, and h0/1 are unchanged.
Queries, actual instances and target routing are unchanged. Regenerate the
complete C_HUGE and C_PREV from both public ordered templates with ROOT d,
including queries and all anchored binary erasures. Use HUGE iff C_HUGE<=C_PREV,
ties included; otherwise use PREV. EVERY participant regenerates all THREE
catalog/template candidates and both guards in setup and EVERY request.
Build/persist ONLY the selected DB layout. No DB/query-dependent length,
unbuilt table, saved metadata hint or oracle is used to make this choice.

For h>=3 write d_h=4h+2, u=4096a+x, x<4096, and
X_t={x:A_h(t+wt12(x))=1}, k_t=|X_t|, for EVERY actual t=0..d_h-12.
Let c1024(t) be the preceding BIG LOCAL1024 read price at rest weight t:
its direct width or its eight nested128 prices, whichever is smaller, with
ties using fallback. Put c_t=sum_(z<4)c1024(t+wt2(z)). Use direct4096 iff
w(k_t)=ceil(log2(3^k_t))<c_t; ties fall back. Catalog D contains ALL4096 XOR
translations of EVERY direct X_t, deduplicated and sorted as subset integers.
Every physical4096 group stores this SAME outer catalog. Restrict only its
INNER fields as follows; the complete-inner version is a reference, never
also stored. Let Allowed={t+wt2(z):t is ANY actual4096 FALLBACK weight,z<4}.
Then0<=v<=d_h-10 for every v in Allowed. D1024' contains ALL1024 translated
active keys at v in Allowed with a DIRECT1024 branch. Put
Reach128={v+wt3(z):v in Allowed has FALLBACK1024,z<8}. Its weights are in
0..d_h-7 and form a subset of the preceding BIG Reach. Apply EXACTLY the
preceding four D128'/D64'/E16'/Raw' need predicates with Reach=Reach128,
including all logical halves/middles and ALL indicated query translations.
Every physical1024/128 component, half and child shares the corresponding
SAME public unions. Physical-position/rest-weight-specific pruning is forbidden.
Retain all generic predicates even where finite samples find empty fields.

Let R'=32 iff a raw witness remains, J'=R'+bits(E16'), K'=4J'+bits(D64'),
I'=2K'+bits(D128'), and I_h=8I'+bits(D1024'). Store FOUR such new LOCAL1024
states, followed by the UNCHANGED outer D codes: H_h=4I_h+bits(D),
F_h=H_h*2^(d_h-12). If Allowed is empty all inner lengths are0. All catalogs
are sorted by numeric subset key; offsets are their actual bit-prefix sums.
No padding, old global array or persistent raw/transform shadow is stored.

For rest vector a, materialize FULL G=B+H_h*((q>>12) XOR a). A rest-bit
flip updates by signed H_h*2^j, paying every carry/copy/address bit. Direct
reads ALL code bits at G+4I_h+catalog_offset, decodes physical positions,
permutes by q mod4096 and emits one ordered logical frame. Fallback loops
logical z=0..3: physical middle=((q>>10) mod4) XOR z, base G+I_h*middle.
Invoke ONLY LOCAL1024 with low query q mod1024 and weight v=t+wt2(z),
using SAME branches/prices/frames but these NEW strides/catalogs. A direct1024
code starts at localbase+8I'+NEW_offset1024; nested128 base is
localbase+I'*(((q>>7) mod8) XOR logical_middle). Within128/64/16 use the
preceding pruning section's physical formulas with these J',K',I',R' and
new offsets. Do NOT invoke a global traversal or reuse old physical strides.
Selected block bases sum ACTUAL per-server lengths, including unchanged h0
asymmetry. Every code is decoded physically then permuted to logical order.

An actual fallback v lies in Allowed and the old valid range. Its direct
key/query gives a D1024' witness; a nested128 call has weight in Reach128.
The four lower branch/query witnesses retain every required field/raw tag
by old coverage. Thus every read has the same old value and width. Empty
callbacks may run, but a zero-size component never supports a nonempty read.
Allowed's range and Reach128 subset imply all new fields/tags are subsets
of the old actual catalogs. Nonnegative width sums give J',K',I' and I_h
no larger than their complete-inner counterparts, hence H_h/F_h and BOTH
selected server arrays never increase. Header widths are unchanged. Logical frames,
queries, read counts, literal replies, all complete lengths and BOTH guard choices
are EXACTLY unchanged from the complete-inner4096 version. All physical
prefixes/offsets are nevertheless recomputed, paying full addresses, carries,
codecs, copies, scratch/control and I/O; no division by a zero stride is used.

Let m=d_h-12. If m<=2h enumerate ALL m-bit rest vectors numerically ONCE,
charge every changed coordinate and restore zero. Otherwise use the disjoint
low<=h and high complements<=h-1 subset trees. Every active offset occurs
exactly once. Each visited rest vector injects into raw W via local x=0 on
the low side or4095 on the high side; in the full case choose low when
wt(a)<=h. Thus visits<=v_h. Reindexing old rest10 as new rest12 plus two
middle bits is a bijection. Extra old callbacks outside their raw projection
have no active offset and cost0. Summing c_t therefore equals the preceding
BIG price, and min(w(k_t),c_t) proves T_HUGE<=T_BIG<=T_SMALL. This remains
true whichever mode PREV chose. Lossless physical-to-logical inversion and
regrouping retain exactly the old Fourier terms once, proving correctness
for every DB, target and mask. h0 batch recovery is unchanged.

Apply the anchored wrapper to HUGE frames, including one <=4096-trit direct
frame or the four old local frame sequences. Reference cuts use these
Fourier arities and the unchanged virtual h0 slots. Actual chunks contain
<=d+4095 digits; bounded reference code/scratch has <=8192 bits. These are
FIXED constants, so descriptor/accumulator bounds remain O(d²)/O(d). Chunk
rounding across modes need not be monotone: the exact guard gives actual
C<=C_PREV, while both modes have T<=T_PREV. Public selection and deterministic
local codecs preserve the independent uniform complete query/view privacy.

There are <=2^13 weight patterns and2^12 translations, each width<=2k<=2^13;
D code bits<=2^38. Since new I_h<=old I_h<2^33, H_h<2^39. At most39 shifted additions
materialize stride updates, all charged. F_h<2^27*N_h, hence4F_h<2^29*N_h;
retained old modes/batches satisfy this larger bound too. Summing capacities
<16n proves S=O(n) per server and combined, including headers. The inner restriction never increases storage
relative to complete-inner4096; its larger fixed upper bound remains valid.

Setup loads a fixed4096 tuple into paid scratch, emits only chosen fields,
and discards transform/input/temporary arrays. Every output bit and fixed
field/codec operation is charged. Explicitly enumerate actual rest weights,
all fixed translations, ALL Allowed/Reach/witness filters and sorted offsets;
regenerate ALL candidates/guards in every request and setup. Finite catalogs
and translation loops are constants independent of n, with coefficient/
weight/level/control work within O(d^5). Rest visits, field streaming and
bounded codecs fit the same U,L=O(R*d*b²+d^5); setup including all framing
fits O(n*d*b²+d^5), b=ceil(log2(d+2)). The strict entropy/logarithmic slack
therefore gives ALL SIX same joint declared envelopes on every branch,
without amortization. This final operational composition/cost proof is
written; the existing generic algebra/catalog/width facts remain formal.

## Reference guarded16384 grouping

PREV is the COMPLETE preceding protocol, including its guarded4096 mode,
all earlier guards, OLD16 list, binary batches and anchored wire. Candidate
NEW extends PREV's HUGE candidate: h>=3 uses FIXED16384 groups below;
h0/1/2 are unchanged from that candidate. Regenerate old templates/guards and NEW's complete wire length, with ROOT d
and each template's OWN reference cuts/virtual binary slots. Choose
NEW iff C_NEW<=C_PREV, ties included; otherwise use PREV. EVERY participant
regenerates all metadata/templates/guards in setup and EVERY request. The
choice uses only n; build/persist ONLY the selected database layout.

For d_h=4h+2, write u=16384a+x. For EVERY t=0..d_h-14 let
X_t={x<16384:A_h(t+wt14(x))=1}, k_t=|X_t|, w(k)=ceil(log2(3^k)), w(0)=0.
Let c12(v) be the preceding LOCAL4096 price: its direct width or four nested
LOCAL1024 prices, with ties falling back. Put c_t=sum_(z<4)c12(t+wt2(z)).
Use direct16384 iff w(k_t)<c_t. D contains ALL16384 XOR translations of EVERY
actual direct X_t, deduplicated/sorted as binary subset integers, with actual
bit-prefix offsets and width w(|M|). All physical16384 groups share this
SAME union, independent of physical position/rest weight. Codes order field
values by increasing PHYSICAL position. If ANY actual t falls back, set I_h
to the COMPLETE preceding ACTUAL pruned LOCAL4096 stride H_h; otherwise0.
Store four LOCAL4096 states of stride I_h, then D's codes. These retain ALL
preceding Allowed/Reach fields and offsets, not newly restricted subsets.
Group stride G_h=4I_h+bits(D), block length F_h=G_h*2^(d_h-14). No old global
array, padding, input database or raw/transform shadow also persists.

Maintain FULL base B+G_h*((q>>14) XOR a), paying every address bit/carry/copy.
Direct reads every code bit at that base+4I_h+offset, decodes physically,
then permutes by q mod16384 into ONE ordered logical frame. Fallback loops
logical z=0..3, physical middle=((q>>12) mod4) XOR z, invokes ONLY the old
LOCAL4096 callback at base+I_h*middle, with low query q mod4096 and rest
weight t+wt2(z). Use its COMPLETE old internal strides/offsets and branches.
This weight is in0..d_h-12; its entire old union is present. Selected block
bases sum ACTUAL server-specific lengths. Empty callbacks may run; an empty
component never supports a nonempty read and no zero stride is divided by.

Put m=d_h-14. If m<=2h enumerate ALL m-bit rest vectors numerically ONCE;
otherwise use the disjoint low<=h and high-complement<=h-1 subset trees.
Restore zero and charge each changed coordinate. Visits inject into raw W
using local0 on the low side and16383 on the high side; in the full case
choose low iff wt(a)<=h. Thus visits<=v_h. Splitting old rest12 into rest14
plus two middle bits is bijective. Every old nonempty callback occurs;
extra callbacks have no raw active offset and price0. Hence sum c_t equals
the old HUGE price and min(w(k_t),c_t) proves T_NEW<=T_HUGE<=T_PREV,
whichever old guard selected. Lossless inversion/regrouping returns EXACTLY
the same Fourier terms once, proving correctness on every DB/index/mask.

Wrap NEW's direct frame (<=16384 trits) or four old frame sequences in the
SAME anchored mixed-radix parser, now with <=d+16383 digits/chunk. Fixed
frame codecs need <=32768 bits, mixed chunk codes O(d)+32768 bits, and
windows O(d^2) scratch. Charge all digit copies, inversions and direct Q
scans. Coarsening frames need not preserve rounding: the EXACT outer guard
proves C<=C_PREV; both modes have T<=T_PREV. Queries/batches are unchanged.
Public deterministic layout/codecs preserve the old uniform COMPLETE view.

There are <=2^15 weight patterns times2^14 translations, each width<=2^15,
so bits(D)<=2^44. Since I_h<2^39, G_h<2^45 and F_h<2^31*N_h. Retained modes
and binary batches satisfy this larger bound too. Summed capacities<16n
therefore give linear per-server AND combined storage, including headers.
Storage constants CAN INCREASE; no pointwise storage saving is claimed.
At most45 shifted additions materialize each stride update, all charged.

Setup streams fixed16384 tuples through paid scratch, emits only chosen
fields and discards temporaries. Enumerate actual weights/ALL translations,
sort/deduplicate/offset all catalogs and regenerate all guards/templates.
All fixed loops/codecs have constants independent of n; public level/weight/
arithmetic/control work fits O(d^5). With b=ceil(log2(d+2)), new U,L fit
O(R*d*b^2+d^5), and P fits O(n*d*b^2+d^5), including setup framing passes.
The SAME strict entropy/logarithmic slack proves all SIX declared envelopes
jointly on EVERY branch, without amortization. New physical composition and
operation-cost links are written; existing generic Lean facts are retained.

## Reachable16384 prefix

Keep preceding complete16384 queries/prices/frames/reference cuts/wire guards. For h>=3 let B contain ALL actual
outer fallback weights and I the old COMPLETE LOCAL4096 stride. Define raw
iff B is nonempty, every t in B has k_t<=2, and32768<4I. Regenerate n-only metadata in setup/EVERY request; persist no flags.

If raw, replace four inner states by ALL16384 canonical two-bit records,
P=32768. Regenerate SAME old logical frames. For each
active label x read FULLbase+2*((q mod16384) XOR x), feed decoded VALUES to old frames/parser. Each frame arity s<=2 has old price2s, including
raw callbacks; frames partition k_t, hence c_t=2k_t. Counts/values/frames/replies are unchanged; addresses/bits may differ. Empty frames
need no read. Never store the replaced inner states as well.

Else prune inner states: For EVERY t in B and
EVERY4096 low query mask, regenerate the old LOCAL4096 callback tree. Include ALL four middle children t+wt2(z), z=0..3, with OLD decisions. At each local width j in{4,6,7,10,12}, collect the complete union
D'_j of physical direct-code subset keys reached in those trees, unioned over
ALL masks/children/weights independently of physical position. EVERY physical j-component uses this SAME union in numeric key order,
unchanged widths/value order and fresh consecutive offsets.
Set R'=32 iff any nonempty raw16 leaf is reached, otherwise0; if present it
stores ALL16 canonical records. Set S'_4=R'+bits(D'_4); recursively set
S'_j=2^(j-c)*S'_c+bits(D'_j), c=4,6,7,10 respectively. If B is empty use
P=0; else P=4S'_12. Callbacks keep old decisions/labels/widths and use the
NEW child strides, prefix offsets and physical keys. Unions cover every nonempty read; no zero-size division/read occurs.

Each D'_j is a subset of the preceding complete catalog and R'<=R.
Induction gives S'_j<=S_j, so this nonraw prefix is at most4I. The raw prefix is unchanged. Thus BOTH arrays and combined state never
increase versus this raw rule with old nonraw prefix4I. Codes/raw records recover the same values with the
same read counts/frame stream. Deterministic views from fixed DB/state and
the SAME uniform query bundle preserve correctness and complete-view privacy.

Keep outer D14/relative offsets and header format/widths. Set G'=P+bits(D14),
F'=G'*2^(d_h-14); recompute ALL full bases/stride updates. Direct starts at
FULLbase+P+offset. Setup builds ONLY these selected states and discards scratch.
FIXED local tree/mask loops over O(d) public weights fit O(d^5); sorting, descriptors, full addresses, codecs, control and all bit/copy/I/O fit preceding setup/online bounds. ALL SIX envelopes
hold jointly on EVERY branch without amortization. This composition/cost link
is WRITTEN; Lean is unchanged.

## Reference guarded65536 grouping

PREV is the COMPLETE reachable16384 scheme with ALL guards/list/batches. Candidate NEW uses FIXED65536 groups for h>=4;
lower levels use PREV's16384 candidate. Regenerate ALL templates/metadata in setup/EVERY request. Use NEW iff COMPLETE C_NEW<=C_PREV, ties included;
otherwise PREV. Persist ONLY chosen DB state. Queries unchanged.

For actual rest weight t in0..d_h-16 let k_t count active offsets among
ALL65536 local positions. Compare w3(k_t) with sum_z c14(t+wt2(z)), z=0..3,
where c14 is the preceding LOCAL16384 read price, unchanged by pruning/raw
storage. Direct iff STRICTLY smaller. D16 unions ALL65536 XOR translations of EVERY actual direct subset,
deduplicated/sorted numerically.
EVERY physical group stores this SAME union, codes in increasing physical
value order/consecutive offsets. Decode then invert the XOR
permutation into logical order. If ANY actual outer weight falls back, retain
four COMPLETE preceding LOCAL16384 states, unchanged internally, stride I;
otherwise I=0 and omit them. Set G=4I+bits(D16), F=G*2^(d_h-16).

FULL group base is B+G*((q>>16) XOR a). Direct starts at base+4I+offset.
Fallback calls each old LOCAL16384 at base+I*(((q>>14)mod4) XOR z),
with q mod16384 and t+wt2(z), within its actual range. Recompute ALL full block/server bases/updates; no old global traversal/stride.
Rest enumeration is full numeric cube if m=d_h-16<=2h, else low/high DFS
budgets h,h-1. Low local0/high local65535 witnesses inject visits into raw W.
Splitting old rest14 into rest16+middle2 is bijective; extra callbacks are
empty. Coverage/lossless recovery and min prices give
T_NEW<=T_16384<=T_PREV regardless old guards. Exact wire guard gives C_NEW<=C_PREV; no ceiling-monotonicity assumption. Fixed setup and SAME uniform whole query bundle give complete-view privacy.

Apply the SAME anchored wrapper with EACH template's reference cuts.
Max frame65536 trits, chunk d+65535, frame codec<=131072bits; mixed integers
use O(d)+131072bits. Charge ALL permutations/full addresses/Q scans/copies/descriptors/control/I/O/scratch. D16 has <2^33 fields of
<2^17 bits; old I<2^45, so G<2^51 and F<2^35*N_h. Catalog/guard regeneration
fits preceding O(d^5) metadata work; fixed-size encoding and paid traversal
give the SAME joint S/P/T/C/U/L envelopes on EVERY branch. Composition/cost links are WRITTEN; no new Lean bit-RAM theorem.

## Reference guarded65536 sparse prefix

h>=4: keep preceding queries/prices/frames/branches/guards. B contains ALL
actual outer fallback weights. Set raw iff B!=empty, EVERY t in B has k_t<=2,
and131072<4I. ALL regenerate this n-only flag in setup/EVERY request; persist
none. If raw REPLACE inner states by ALL65536 canonical two-bit records,
P=131072; else unchanged, P=4I. No shadow states; same headers/widths.
Keep D16/offsets; G'=P+bits(D16), F'=G'*2^(d_h-16). Recompute ALL full bases/
strides using G'; direct starts FULLbase+P+offset.

Raw fallback regenerates SAME old LOCAL16384 frame streams for four children.
For EACH active label x read FULLbase+2*((q mod65536) XOR x); feed decoded
VALUES to old frames/parser, not raw bits. Frames partition k_t; every arity
s<=2 has old price2s, including raw leaves. Counts/values/frames/COMPLETE
replies stay equal; addresses/read bits may differ. Empty frames read nothing.
P<=4I proves BOTH arrays/combined state nonincrease, strict in selected raw
groups. Same values/uniform query bundle with fixed setup give correctness/
privacy. Emit chosen states, discard scratch. Public scan/FIXED codecs/descriptors/ALL full addresses/control/copy/I/O fit joint bounds
EVERY request/branch. New cost link is WRITTEN.

## Reference guarded65536 restricted inner catalogs

Keep RAW16 flag based on OLD complete I, all prices/templates/queries/guards.
ONLY restrict14 states NESTED in NONRAW16 fallback; older GLOBAL modes stay.
R={t+wt2(z):t in ALL outer fallback weights,z=0..3}. D'14 unions ALL16384 XOR
translations of EVERY OLD14 DIRECT subset at R, SAME in EVERY physical14
component; numeric sort/fresh offsets, unchanged widths/value order.
Keep ENTIRE old prefix J before D14 iff some R weight has NONEMPTY old14
fallback; otherwise J'=0. Kept J'=J has UNCHANGED internals/strides.
I'=J'+bits(D'14); use P=4I', G'=P+bits(D16), F'=G'*2^(d_h-16).
Recompute ALL full bases/strides; direct16 starts FULLbase+P+offset.
Childbase=FULLbase+I'*(((q>>14)mod4)XORz). Direct14 starts childbase+J'+new
 offset; fallback invokes ONLY old PREFIX decoder at childbase, same internals.
Keep OLD branch decisions/frames. No zero component licenses reads/division.

Every actual child weight/mask is covered by R and the COMPLETE uniform union;
needed prefix calls have the COMPLETE prefix. D'14 subset D14, J'<=J give
I'<=I: BOTH arrays/combined state never increase. Same values/frames/widths
preserve EXACT counts/replies/correctness; fixed setup/SAME uniform query
bundle preserves complete-view privacy. RAW16 states stay unchanged.
Build ONLY selected states, discard scratch. Extra public weights/FIXED
translations/sort/codecs/full addresses/control/copy/I/O fit preceding joint
bounds EVERY request/branch. Composition/cost links are WRITTEN.

## Reference reachable14 sparse prefix

Keep preceding D'14/R, OLDRAW16 and ALL branches/prices. ONLY in NONRAW16,
B14 contains ALL r in R with NONEMPTY OLD14 fallback. Set raw14 iff B14
nonempty, ALL its k_r<=2 and32768<J' (preceding complete prefix).
If false unchanged; if true REPLACE that prefix in EVERY14 component by
ALL16384 canonical 2-bit records. No shadow states. Keep D'14/offsets;
use new J'=32768 in I'/P/G'/F' and recompute ALL full bases/strides.
Raw fallback regenerates SAME old PREFIX frames. For EACH active label x
read childbase+2*((q mod16384)XORx); feed VALUES to old frames, not bits.
Each arity s<=2 has old price2s: counts/values/frames/COMPLETE replies agree.
Empties read nothing.32768<J' gives BOTH arrays/combined state nonincrease.
Same uniform bundle/fixed setup preserves privacy/correctness. Emit selected
states only. Guard/frames/FIXED codecs/ALL full addresses/control/copy/I/O
fit preceding joint bounds EVERY branch. Cost link WRITTEN; Lean unchanged.

## FINAL adaptive raw-prefix reads

Only RAW16 and the preceding NEW reachable raw14 prefixes change.
Encode each value v=0,1,2 as two bits (v!=0,v==2), same slots/strides.
Read first bit; if0 return0 with ONE probe; otherwise read second and
return1+bit. Thus every record costs<=2 probes, strictly1 for v=0.
Regenerate SAME old frames, feed VALUES, retain ALL old prices/guards.
Every complete reply is unchanged; T_new<=T_old on EVERY DB/query/coin
branch, S and C unchanged. Do NOT use C=queries+actual T_new: wire uses
old frames. Fixed DB/uniform query gives complete-view privacy, including control.
ALL bit/control costs fit prior joint bounds. Zero DB gives strict savings
on nonempty raw callbacks. Index unchanged.
