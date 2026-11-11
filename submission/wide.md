# Sixty-four-record local component and reference bound

This file defines the pruned64 component used INSIDE wider.md's submitted
128-record state. Its whole-block prices and bounds refer to the64 reference
protocol; the actual final128 state, addresses, frames and counts are in
wider.md. No additional global64 database array survives alongside that state.
Retain packing.md's selected list, computed using OLD16 reference prices and
guard. The local field tables, input intervals and masks are those in proof.md.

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
smaller layout. No ADDITIONAL old full child state, separate uncompressed
table or padding survives.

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

## Local wire frames

Direct callbacks reencode their LOGICAL tuple into one fixed w(k)-bit frame;
fallback emits four logical16 frames in middle order. All bits are LSB-first,
including upper zeros, with zero-width frames and no headers/markers/padding.
Physical sorted codes are never forwarded as logical values. Known-width
binary/radix inversion recovers every value with its unique local offset.
At h1 the client holds at most64 decoded values in fixed scratch before its
fixed64-coordinate Gray cycle, applying the proved parity/quadratic flips and
restoration, including inactive positions. h0 uses scalar recovery. All copies,
indexes, codecs, cache changes and I/O bits are charged. Higher-level message
composition, client128 scratch/cache and complete privacy are in wider.md.

## Reference price and inherited comparison

For h>=1 the exact per-server64 reference price is

    a_h=sum_(t=0)^(d_h-6) binom(d_h-6,t)*min(c(m_h(t)),w(k(m_h(t)))); a_0=2.

The rest4=rest6+two-middle-bit bijection sums four16 costs to the old s_h;
extra projected children have no active offset and cost0. h1 has one group,
not two overlapping projections. Hence a_h<=s_h, with checked prices2,13,115
at levels0..2. Generate the Pascal row, O(d)-bit counts/width sums and all
reference lengths in charged setup and EVERY request by EVERY participant
within the existing O(d^5) public budget. Reference T_64=2sum a_h and C_64=2q+T_64 obey packing.md's
old-plan T/C bounds. Every actual local callback returns the same unique
underlying field values, and each output bit corresponds to one stored read.
The final128 algorithm in wider.md supplies each physical64 half base and
logical rest weight and invokes ONLY that callback, not this reference's
whole-block traversal. All actual prefixes, full address arithmetic, setup,
complete message parsing, cached reconstruction and six joint operation
bounds are specified there. No second whole-level64 representation persists.

The formal companions prove algebra, mask/catalog/pruning facts, finite widths,
planner structure and analytic expressions. Complete physical composition,
framing/regrouping and operation-to-cost links remain the written proof, not
complete operational bit-RAM certification.
