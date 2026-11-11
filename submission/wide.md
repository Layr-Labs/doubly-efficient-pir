# Sixty-four-record reference and local callback facts

This file supplies the64 reference price, state and value/codec facts used by
wider.md. The submitted actual128 state stores only fields reachable through
its outer fallback. It does NOT retain this complete reference database
alongside its actual state. The public list remains packing.md's OLD16-price
guarded list; field tables, slices and masks are those in proof.md.

## Local64 branches and catalog

For positive h split u=64a+x, x<64. At rest weight t form a seven-bit pattern
m with bit j=A_h(t+j), j=0..6. Define

    X_m={x<64:bit(m,weight_6(x))=1},
    k(m)=sum_(j=0)^6 binom(6,j)bit(m,j),
    c(m)=sum_(r=0)^2 binom(2,r)*
           w16(sum_(j=0)^4 binom(4,j)bit(m,r+j)),
    b64(m)=min(c(m),w64(k(m))).

w64(k)=ceil(log2(3^k)), w64(0)=0, through64 values. The general radix code
sum_j3^j*v_j is below3^length and decoded exactly by successive remainder/
division by3. PIRWide.width_spec/cap give binary width<=102. All circuits,
copies and I/O are fixed-size and charged. Split x=16z+y. There are binom(2,r)
logical middles z of weight r, so c(m) is EXACTLY their four16 read/frame
costs from packing.md. Direct64 is used iff w64(k)<c(m), with ties falling
back to all four local16 callbacks, including empty ones of cost0.

D_h^64 enumerates every actual t=0..d_h-6 and all64 low-query translations.
For direct patterns form Y={q XOR x:x in X_m}, deduplicate/sort by sum2^y and
assign width w64(|Y|) and cumulative offset. Each code stores its physically
sorted tuple. PIRWide proves translated-mask injectivity/cardinality and
positions, actual coverage and inclusion in the128-pattern/64-translation
universal image. At most8192 masks of width102 give at most835584 code bits.
These are safe formal bounds; sharper finite enumerations are supplementary.

## Complete local64 reference state

The16 child state in this REFERENCE is already pruned by the64 branch:
for every actual t whose64 branch is fallback and every logical middle z<4,
form its16 active set at t+weight_2(z). A nonempty size1/2 sets a raw flag;
size>2 adds all16 translated subset masks to E_h. Deduplicate/sort E_h and
assign new cumulative code offsets. Each of the four physical children uses
the SAME union: query-middle translation can send any logical middle to any
physical child. Raw width R_h is32 iff the flag is set, otherwise0.

Every needed raw field is present by PIRWidePruned.raw_needed. Every k>2
fallback code is in E_h by catalog_needed. The old fallback_small certificate
makes each such subset beneficial in the old16 rule, and t+weight_2(z) is in
its rest4 range. Thus E_h subset C_h, proved by catalogAt_subset. With
J_h=R_h+bits(E_h), rawBits_bounds and width sums give J_h<=H_h^16<=2972.
The complete64 reference group has four consecutive such child states, then
ALL of D_h^64, with stride H_h^64=4J_h+bits(D_h^64)<=847472<2^20. It has no
padding or extra uncompressed copy. This is a reference upper bound; the
final128 algorithm can omit further fields as specified in wider.md.

At h1 the only rest group is invoked ONCE: projecting two tails to zero rest
coordinates makes them overlap. Every actual callback is direct, J_1=R_1=0
and the group has832 D64 bits, kernel checked by level_one. h0 retains its
four raw records,8 bits, and scalar d=2 recovery. For the hypothetical whole64
reference block F_h=H_h^64*16^(h-1) at h>=1, F_0=8; the proved bound is
4F_h<=52967N_h. Only h1 retains this exact state; wider.md replaces nonempty h0 leaves.

## Reference local values and wire frames

At a supplied full physical64-group base and logical rest weight, direct64
reads its covered D64 code, decodes physically sorted values and permutes by
q mod64 to logical x. Fallback returns the four16 tuples in logical middle
order, with physical middle(q>>4) XOR z and the raw/code state just defined.
Packing.md proves each local16 tuple inverse and cost. The complete reference
state supplies every requested field; actual reachable offsets are in wider.md.

Direct64 emits one logical fixed-width radix frame; fallback emits four16
frames. All bits are LSB-first, including upper zeros and zero-width frames,
without headers/padding. At h1 the client holds at most64 decoded values in
fixed scratch before its64-coordinate Gray cycle and proved cache restoration;
h0 is scalar. All codecs, copies, indexes, cache steps and I/O are charged.
Higher levels use the final128 scratch/cycle and full addresses in wider.md.

## Reference price and uniform work

The exact whole-block per-server price is

    a_h64=sum_(t=0)^(d_h-6) binom(d_h-6,t)b64(m_h(t)) for h>=1; a_0=2.

Low rest weights<=h and high complements<=h-1 are disjoint for h>=2; h1 has
one group. Outside these projected ranges every active set is empty. The
bijection rest4=rest6+two-middle-bits sums c(m) to the old16 price s_h, with
extra empty children contributing0. Hence a_h64<=s_h, with checked prices
2,13,115 at levels0..2. Reference T64=2sum a_h64 and C64=2q+T64 inherit
packing.md's guard bounds. Unique active offsets and lossless tuple decoding
preserve the weighted field reconstruction from proof.md.

All reference coefficients, catalogs/flags/prices, Pascal counts and lengths
are regenerated with the paid metadata in setup and EVERY request by EVERY
participant, within O(d^5) including binary arithmetic and scratch indexing.
Reference local fields can be output sequentially from64 values in fixed
scratch. The actual global setup writes only wider.md's reachable fields,
counts all work and discards input/temporaries; no second64 array persists.
Formal algebra, masks, widths, catalog/pruning and analytic facts support the
written final framing/composition and operation-to-cost proof in wider.md,
not a completely formal operational bit-RAM or an uncharged reference copy.
