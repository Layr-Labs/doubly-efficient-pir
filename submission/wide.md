# Local64 reference facts

This supplies the64 value/cost upper bound for wider.md, not an additional
persistent database array. Use proof.md's field tables/slices/masks and
packing.md's unchanged OLD16 guarded list. Final actual layout is in wider.md.

For u=64a+x and rest weight t, let m's seven bits be A_h(t+j), j0..6.
Write X_m={x<64:bit(m,wt6(x))=1}, k=|X_m|, and

    c(m)=sum_(r=0)^2 binom(2,r)*w16(sum_(j=0)^4 binom(4,j)bit(m,r+j)),
    b64(m)=min(c(m),w64(k)), w64(k)=ceil(log2(3^k)), w64(0)=0.

The radix3 code/inverse is exact. Width<=102 through64 values is formal.
Direct64 is used iff w64(k)<c(m); ties run all four16 callbacks, including
empty ones. c is EXACTLY that four-middle read/frame cost, since middles
of weight r have multiplicity binom(2,r).

D64 unions every actual rest t0..d_h-6 and every64 low-query translation
of each direct X_m. Deduplicate/sort by binary subset integer; assign widths
and cumulative offsets; codes order physically increasing positions.
PIRWide proves XOR/cardinality/coordinate/coverage facts and the bound
8192 masks*102 bits=835584 bits, using128 patterns*64 translations.

For every64 FALLBACK rest weight and logical middle z<4, form the child16
active set at t+wt2(z). Size1/2 sets a raw flag, size>2 adds ALL16 translated
masks to E16. Each physical child stores the SAME union, since query-middle
XOR can send any logical middle to any physical child. R=32 iff raw needed,
else0; J=R+bits(E16). Each needed field is covered. fallback_small and the
valid child rest range imply E16 subset of the old16 catalog. Thus J<=2972.
The complete local64 reference has four children followed by ALL D64,
H64=4J+bits(D64)<=847472<2^20, with no padding/raw shadow copy.
PIRWidePruned certifies these presence/subset/state comparisons.

At supplied full base B, direct64 reads B+4J+offset64, decodes physical order
and permutes by q mod64. Fallback logical z uses physical middle
((q>>4) mod4) XOR z and child base B+J*physical_middle. Its size1/2 reads
raw two-bit records; size>2 reads child+R+offset16. Return logical tuples.
Reference wire is one direct64 frame or four16 frames, LSB-first with upper
zeros/empty frames and no headers/padding. All codecs/copies/indices/I/O are
charged. Actual restricted catalogs/strides and final wire/client are in
wider.md; no complete reference array is additionally retained.

At h1 there is ONE rest group, avoiding overlapping projected tails. All
callbacks are direct and J1=R1=0, D64 state832 bits (kernel checked). h0's
scalar reference state is8 bits. The reference block sizes are F0=8 and
Fh=H64*16^(h-1);4Fh<=52967Nh. Unbatched REF h0 leaves are smaller or equal.

Reference price a_h64=sum_t binom(d_h-6,t)b64(m_h(t)), a_0=2. For h>=2
low<=h/high-complement<=h-1 projections are disjoint; h1 runs once; outside
projection all active sets are empty. Rest4=rest6+two middle bits is bijective
and extra empty children cost0, so a_h64<=s_h. Hence reference T64=2sum a_h64
and C64=2q+T64 inherit the OLD16 guard bounds. Lossless regrouping preserves
every weighted field term. All metadata/flags/prices/offsets/lengths and
Pascal counts are uniformly regenerated in setup and EVERY request by EVERY
participant, with arithmetic/scratch within O(d^5). Setup outputs chosen fields
sequentially from fixed64 scratch and discards input/temporaries. Complete
physical composition and operation-to-cost links remain written proofs.
