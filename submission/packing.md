# Four-record fallback and sixteen-record final storage

This file is part of the complete Section9 protocol evidence. Keep the exact
active-price list A_e, logical field tables, independent query bundles,
original-index slicing and active coefficients in proof.md. The first part
below specifies the retained four-record reference/helper. Its16N-bit stride
and probe counts are reference quantities. The second part defines the
SUBMITTED final512N-bit layout and sixteen-record execution. All six claims
refer to that final execution. It can call the first part's raw/quad helper
under its new block base, with the same relative field locations.

## Four-record reference and fallback

Keep EXACTLY the active-price list A=A_e(L,n) above, its original-index
intervals, independent masks and logical filtered replies. The change here
is a storage representation and deterministic grouping of those replies.
All formulas earlier in this section using two unpacked bits per record
are reference counts; the four-record reference actual probe/storage counts are below.

Split a block's d_h-bit local address as x=4g+y, with y in {0,1,2,3} its
first two (least significant) coordinates, and g the remaining d_h-2 bits.
For each physical group g, retain the four unpacked two-bit field values.
In addition store all four triples and the full quadruple in fixed-width
ternary packs. Map each field value to its canonical integer0,1,2. The code
of a tuple (v_0,...,v_(k-1)) is sum_j 3^j v_j. A triple has code<=26<32,
so occupies five bits, and a quadruple has code<=80<128, so occupies seven.
Read exactly that many separate data bits and recover each value as
floor(code/3^j) mod3. These are fixed constant-size Boolean circuits, not
arbitrary-precision operations. PIRPacked proves bounds and exact decoding
for every tuple of three/four field values. All codes are LSB-first bit
strings; the raw two-bit records retain the earlier encoding.

Let N=N_b=2^(d_h), p=p_b be the earlier logical capacity prefix. Reserve
EXACTLY16N physical bits per block per server, with absolute base16p:

    offsets 0..2N-1: raw records, record x at2x and2x+1;
    offsets 2N..8N-1: unused padding, counted in storage;
    offsets 8N..16N-1: N/4 consecutive 32-bit group slots.

In group g's 32-bit slot, the five-bit triple omitting physical low value m
occupies positions5m..5m+4 for m=0,1,2,3; the seven-bit quadruple occupies
positions20..26. Tuples are ordered by increasing physical y. Positions27..31
are unused padding, counted in storage. Initialize padding deterministically
to zero. It is never read online. All raw and packed fields are DB-dependent
persistent state and ALL are included in S, even though a request reads only
one representation of a given group. No original database copy survives.

The nonincreasing list makes 16p a multiple of16N. Thus the block stride is
power-of-two aligned with no missing physical storage outside the counted
padding. The packed region starts at the fixed half-block offset8N. Its
absolute group address is

    P=16p+8N+32*(q_rest+u_rest),

where + within the parenthesis is XOR. A corresponding raw address with local
offset's low bits zero is D=16p+2*(q+(4*u_rest)). Both are maintained binary
registers. A flip of rest coordinate j toggles digit j+5 of P and j+3 of D.
The fixed high prefixes never change. Initialize/copy the registers once per
pass and charge their digit indexing/control exactly as in Section8.
To read a raw value, toggle the at-most-two low query-coordinate bits of D
by the XOR difference between q_low and desired y, read its two actual data
bits, and restore them. To read
a pack, change P's five low slot-position bits to the appropriate consecutive
five/seven positions and restore them, charging all changes and reads.
No full-width addition or fresh address operand is hidden at a group callback.

Enumerate projected offset groups before reading. Write u=4a+x, with x two
low bits and a the rest. The projection of the raw two-tail set is exactly

    |a|<=h   OR   |a|>=d_h-h-1.

For h>=1 these are disjoint and are enumerated by the increasing-insertion
subset trees on d_h-2 coordinates with limits h and h-1 (complement the
second). For h=0, d_h-2=0 and there is just one low group. The same depth-first
stack and twice-per-edge register updates apply. Every visited group has
at least one raw tail offset: choose x=0 for its low projection and x=3 for
its high projection. Distinct groups give distinct witnesses, so the number
of raw group visits is at most v_h. Return-edge updates restore both registers.

At a group of rest weight t, compute the set

    X={x in {0,1,2,3}: the offset weight t+|x| has an active coefficient}.

Its size k is at most4. If k=0, make no data probe or reply. If k=1 or2,
read exactly the needed unpacked records, two data-bit reads each. If k=3,
read the five-bit pack whose physical omitted coordinate is the unique
missing element of {q_low+x:x in X}. If k=4, read the seven-bit full pack.
Decode it and associate the values with those physical low positions.
Append the k resulting field records in increasing LOGICAL x order. The
physical subset is a translation of X, so it has the same size and the
appropriate pre-stored triple exists for every q_low. The server needs its
own query and public coefficients only, not the requested target.

The reply order is now projected-group preorder, then increasing logical x.
Both physical servers and the client use this same public offset order;
q_low affects which stored pack is read, not the logical order or length.
It enumerates exactly the active offsets once, so it is a permutation of
the previous filtered replies. Its E field records still use2E transmitted
bits per physical server. Every field value is decoded exactly before being
sent. The client uses the same weighted sum with the same coefficient and
phase at each offset, in this new order. For efficient phases keep caches
at low offset x=0 for each rest group. Traverse the four local x values in
increasing order by at most two coordinate flips per transition, including
inactive local positions, then restore x=0. This is a constant number of
cache/register updates per group. The rest-tree edge flips use the earlier
cached parity/quadratic identities. Thus no full quadratic is recomputed
per emitted record. The client consumes all other blocks' replies as before.

Exact ternary decoding and this offset bijection prove the four-record reference replies
contain exactly the logical values used in the proved reconstruction.
PIRPacked.grouped_sum checks regrouping a field sum over arbitrary finite
groups. Commutativity makes the weighted reconstruction unchanged, proving
perfect correctness for every original database, index and mask. The complete
query bundles and index-independent setup remain as above. The new packed
addresses, pack choices, bits read, decoded values and work are deterministic
functions of that server's fixed state, public parameters and its whole query.
Therefore the same uniform-bundle argument proves perfect complete-view
privacy for the four-record reference physical implementation, including all redundant state.

Reference exact probe formula. Let A_h(w) be1 if that weight is in the two tails
and its actual normalized F3 coefficient is nonzero, and0 otherwise. For a
rest group of weight t put

    k_h(t)=A_h(t)+2A_h(t+1)+A_h(t+2),
    b(0)=0, b(1)=2, b(2)=4, b(3)=5, b(4)=7,
    p_h=sum_(t=0)^(d_h-2) binom(d_h-2,t)*b(k_h(t)).

There are exactly binom(d_h-2,t) rest assignments of weight t, and their
active low positions have multiplicities1,2,1. Every active offset uniquely
splits into its rest vector and two low bits, so e_h is the same sum with
k_h(t) in place of b(k_h(t)). Since b(k)<=2k, p_h<=2e_h. The count is independent
of DB, target and coins: q only permutes groups and physical local positions.
PIRPacked proves the per-group cost bound, cardinality of grouped active
positions and the aggregate bound for arbitrary finite groups. The connection
to these concrete binary coordinates is the explicit splitting above.
The mathematical p_h formula is not a runtime price oracle: the four-record reference planner
still uses e_h, and computes all coefficients and active prices as already
charged. At each visited group, X is computed with four constant-size tests.

On the unchanged list A, the four-record reference total actual probes and communication are

    T(n)=2 sum_(h in A) p_h <=4 sum_(h in A) e_h=4E=O(n^a),
    C(n)=2q+4E=O(n^a).

The first never exceeds the predecessor's actual count on any input or
randomness branch, and communication is identical because the plan, message
lengths and field contents are retained. At levels0,1,2,3 the per-server
packed prices are2,15,124,1029, respectively, versus2,16,134,1120 previously.
PIRPacked.packed_examples checks all four formulas by Lean kernel reduction.
At n=65 this reduces total probes36 to34. At n=16384 it reduces2240 to2058.
These are worst-case exact logical data-bit counts, not expected compression
for favorable database values. No smaller asymptotic index is inferred.

The four-record reference persistent storage is16*cells(A)+O(d) bits per physical server;
across both physical servers it is32*cells(A)+O(d). With cells(A)<=c_L<16n,
S=O(n), although its actual main table constant is eight times the reference.
Preprocessing computes the raw field tables as before and then writes every
fixed-size triple/quad code and zero padding with charged sequential pointers.
This costs O(cells(A)*log(d+2)+d^2) additional bit work, using ripple counters
within the deterministic setup run. Every tuple encoding is a constant-size
circuit and every persistent/padding bit written is counted. Together with
all candidate coefficient generation and transforms, setup remains
O(cells(A)*d*log(d+2)+d^5)=O(n(log2 n)^(11/10)). Temporary input arrays and all
request-local scratch are discarded; the raw records, packed codes and counted padding persist.

Raw group visits are at most R=sum_(h in A)v_h. There are O(1) local address,
coefficient and decoding operations per group or record. Pack reads use five
or seven separate data-bit accesses, never one unit-cost multi-bit probe.
Stack words, coordinate/digit indices and five-bit slot-control updates fit
the same O(ceil(log2(d+2))^2) charge per group; per-block register initialization
and complete request cursors are within the already charged polynomial work.
Thus four-record reference U,L=O(R*ceil(log2(d+2))^2+d^5)=O(n^a), including both server work,
client cache updates, all public computation and every transmitted bit. The
existing R<=(16L+1)v_L and dimension-polynomial lemmas apply unchanged.
All six numeric envelopes remain jointly valid for this four-record reference implementation.
The code and grouping theorems do not assert a compiled bit-RAM interpreter;
the maintained-register execution and its bit-cost link are written here.

## Final implementation on groups of sixteen

Retain EXACTLY the A_e block plan and query bundles. For h=0 keep the
four-record helper, under the new block base specified below. For h>=1,
d_h>=6. Split a local offset into four low bits x in0..15 and d_h-4 rest
bits a, so u=16a+x. Define A_h(w) as above. At rest weight t the five-bit
shell pattern m has bit j equal to A_h(t+j), j=0..4. Its logical needed set is

    X_m={x in0..15: bit(m,weight_4(x))=1},
    k(m)=sum_(j=0)^4 binom(4,j)*bit(m,j).

Here bit(v,j)=floor(v/2^j) mod2. The four-record fallback cost for this group is

    c(m)=sum_(r=0)^2 binom(2,r)*b(bit(m,r)+2bit(m,r+1)+bit(m,r+2)).

Indeed its two middle bits have weight r with multiplicity binom(2,r), and
each sub-group's last two bits have multiplicities1,2,1. Query translation
only permutes those four physical sub-groups, so c(m) is independent of coins.
Let w(k)=ceil(log2(3^k)), with w(0)=0. For k=0..16 these exact integer widths are

    0,2,4,5,7,8,10,12,13,15,16,18,20,21,23,24,26.

They are verified by the integer inequalities3^k<=2^w(k). A tuple with k
ternary values has code below3^k, so it fits w(k) bits and decodes exactly
by repeated division/modulo3. PIRRadix.encode_bound, decode_encode,
width_spec and encode_width prove these statements uniformly for all such
tuples. The tuple length never exceeds16, hence all code arithmetic is a
fixed Boolean circuit on at most26 bits; no large arithmetic is unit cost.

Use a direct sixteen-record code only if w(k(m))<c(m); otherwise execute
the four-record helper separately on the four sub-groups. This guarantees
at most c(m) reads for this whole group. A direct code must exist for the
physical needed set Y={q_low XOR x:x in X_m}. Generate a public catalog as
follows, WITHOUT database or query advice:

    enumerate all m=0..31 and all q_low=0..15;
    keep pairs satisfying w(k(m))<c(m);
    form their16-bit physical subset masks Y;
    remove duplicates and sort the masks as nonnegative integers;
    for each mask M, assign width w(popcount(M));
    assign consecutive offsets by cumulative width in that sorted order.

This finite algorithm yields203 distinct masks with total code width2940.
PIRNibble.catalog_certificate checks both exact integers by Lean kernel
reduction; its catalog_needed proves every beneficial pattern/translation
is included. mask_certificate checks, for all32 patterns and16 translations,
that the result is a16-bit mask with exactly k(m) set positions. The finite
algorithm and its checked results specify the entire catalog, not a supplied
external lookup file or a heuristic list. Setup and EVERY participant on
EVERY request regenerate the catalog, sorted offsets and lookup metadata.
This is an explicitly charged finite n-independent computation, O(1), within
O(1+d^5). A lookup can scan all203 entries with ordinary fixed16-bit tests;
all indexing and copying are charged. The table is transient, not persistent
advice. Fixed constants may be large; no practical-constant claim is made.

Final physical layout. Reserve EXACTLY512N bits for each block per physical
server at base B=512p, where p is its logical capacity prefix. Keep raw records
at relative offsets0..2N-1 and the four-record helper's packed region at
8N..16N with exactly the same relative32-bit slots. Reserve the NEW region
256N..512N for N/16 slots of4096 bits when h>=1. In each such slot, encode
all203 catalog subsets using the corresponding canonical PHYSICAL low
positions in increasing order and the catalog's consecutive widths/offsets.
Their codes occupy2940 bits; the remaining1156 bits are padding. Every other
bit of the512N-bit block outside the raw/helper/new fields is counted padding
initialized to zero. At h=0 the new region is wholly padding, since N=4;
use only the retained helper. All raw fields, helper codes, catalog codes,
unused space and padding are charged in persistent storage and setup writes.

Since512p is a multiple of512N, blocks are power-of-two aligned. The new
region starts at the fixed half-block bit256N=2^(d_h+8). A new group has
4096-bit stride and absolute maintained address

    P16=B+256N+4096*(q_rest XOR a).

The corresponding helper and raw addresses at zero logical low coordinates are

    P4=B+8N+32*((q>>2) XOR (4a)),
    D=B+2*(q XOR (16a)).

Initialize all three registers once per pass, with charged copies/operations.
Changing rest coordinate j toggles digit j+12 of P16, j+7 of P4 and j+5 of D.
The unchanged high prefixes and alignment ensure these are actual absolute
bit addresses. The catalog code offset plus any code bit index is below4096,
so a callback alters at most the twelve low P16 bits for each of at most26
separate reads and restores them. All those digit changes and memory accesses
are charged; constant twelve-bit control is not a free full-width address.

For fallback, loop over the two middle logical bits v=0..3. Their local raw
and helper register changes are XOR(v<<3) in D and XOR(v<<5) in P4, respectively.
Use the first part's exact k<=2 raw, k=3 triple or k=4 quadruple rule on the
remaining two low coordinates, with the physical translated subset. Restore
both registers after the four sub-groups. Each local loop has fixed size and
fits the retained digit/control cost. A direct-code branch instead forms Y,
finds its catalog entry, reads exactly w(k) data bits, and decodes its k
values in physical sorted order. Permute them back to increasing LOGICAL x
order using q_low XOR x. In either branch append the same needed records in
that logical order. No other persistent DB-dependent access is made.

Enumerate rest groups by the same subset-tree procedure, now on d_h-4 bits:
low weight<=h, followed by high complements of weight<=h-1. These sets are
disjoint for h>=1. They are exactly the projection of the original raw tails:
for the high group choose all four low bits equal to1, and for the low group
choose all four equal to0. This gives an injective raw-offset witness for each
visited group, hence at most v_h group visits. Each rest edge changes the
three maintained register digits above and restores them on return. The
h=0 helper has its earlier single projected group. Every active offset has
one unique rest/local decomposition and is emitted exactly once. Thus the
two physical replies share an index-independent logical offset order despite
using different physical subsets and branches.

For the client, keep its two sign caches at local x=0 on each rest group.
Visit local x=0..15 in increasing order with at most four single-coordinate
flips per transition, then restore zero. Update caches on all flips, including
inactive positions, using the already proved parity/quadratic identities.
Rest edges flip the corresponding global coordinate j+4. This is a fixed
number of local updates per group; it does not recompute a full quadratic.
Decode/reconstruct only the target block and consume every other reply bit.
Exact tuple decoding and the unique offset decomposition prove the resulting
weighted field sum is a permutation of the same sum already proved correct.
The complete physical setup is independent of the later index. All added
addresses, reads, catalog work, branches and values are deterministic functions
of this fixed setup, public parameters and the physical server's whole uniform
query bundle. The original complete-view privacy proof therefore applies to
ALL new persistent state and computation. No extra round or private hint is used.

All final counts. Put s_0=2 and, for h>=1,

    s_h=sum_(t=0)^(d_h-4) binom(d_h-4,t)*min(c(m_h(t)),w(k(m_h(t)))),

where m_h(t) has the five active-shell bits specified above. Grouping the
four-record traversal by the same four low bits shows that its p_h equals
the identical sum with c(m_h(t)) in place of the minimum. This follows from
the unique split of the two middle and two low bits, with multiplicities
binom(2,r), independently of q. Consequently s_h<=p_h for EVERY level.
PIRNibble.readCost_le verifies the per-pattern inequality; the concrete
coordinate and binomial grouping are the explicit bijections just given.
The final exact total across both physical servers is

    T=2 sum_(h in A) s_h <=2 sum_(h in A) p_h <=4E=O(n^a).

This is independent of data values and coins and never increases the preceding
four-record candidate's actual count on the unchanged A_e plan. The closed
prices s_0,s_1,s_2,s_3=2,14,116,962 are checked by PIRNibble.price_examples.
Thus n=65 uses32 probes instead of34, and n=16384 uses1924 instead of2058.
All field-record contents and counts are retained, with a new deterministic
offset permutation, so exact communication remains C=2q+4E=O(n^a).

The larger actual persistent storage is512*cells(A)+O(d) per physical server
and1024*cells(A)+O(d) across both. This is32 times the preceding main table
constant, and cells(A)<=c_L<16n still gives S=O(n). Setup writes every one
of these bits, including padding and all redundant fields. For each fixed-size
physical group, generating the203 variable-width codes is a fixed number of
Boolean operations and writes. Sequential maintained input/output cursors,
with the retained within-setup ripple bound, charge O(cells(A)*log(d+2)+d^2)
additional bit work, with its full finite constant including512-fold padding.
All public catalog and coefficient/active-price generation is paid. Together
with the retained transforms this gives P=O(cells(A)*d*log(d+2)+d^5), hence
P=O(n(log2 n)^(11/10)). Scratch and input copies are discarded, not hidden.

Online visits are at most R=sum_(h in A)v_h. All new local loops, catalog
lookups, slot/index changes, code arithmetic, permutations and cache updates
have fixed maximum sizes independent of n. Their bit-addressing charges fit
the same O(ceil(log2(d+2))^2) per group; complete cursors and register
initialization fit the paid polynomial work. Regenerating the constant catalog
and all candidate coefficients/prices is charged to both servers and the
client on EACH request. Therefore final U,L=O(R*ceil(log2(d+2))^2+d^5)=O(n^a)
using R<=(16L+1)v_L and the retained strict entropy gap/dimension-power lemmas.
All six envelopes and their indices hold jointly for this one final scheme.
The archive makes no smaller exponent, constant-probe or operational RAM
formalization claim; the large linear-storage constant is disclosed in full.
