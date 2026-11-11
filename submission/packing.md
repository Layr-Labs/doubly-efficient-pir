# Dense ternary storage and final physical execution

This file is part of the complete Section9 proof. Retain EXACTLY its
active-price list A_e, local field tables, original-index intervals, independent
query bundles and normalized active coefficients. The final physical encoding
and all its actual resource counts are specified here. No predecessor acceptance
or external algorithm is a premise.

## Small tuple codes and fallback

Represent a canonical F3 value by its integer0,1,2. For a tuple use the code
sum_j3^j*v_j, LSB-first. PIRRadix.encode_bound proves code<3^length;
decode_encode proves successive modulo/division by3 recover every entry.
For lengths k=0..16, width_spec and encode_width certify the exact widths
w(k)=ceil(log2(3^k)), with w(0)=0:

    0,2,4,5,7,8,10,12,13,15,16,18,20,21,23,24,26.

These tuple lengths and widths are fixed constants. Their arithmetic uses
fixed Boolean circuits on at most26 bits, not unit-cost unbounded operations.
A triple fits5 bits and a quadruple7; PIRPacked also proves both decodings
and bounds directly for every tuple.

A physical quartet has four consecutive values indexed by its two low bits.
Store each of its four triples (omitting physical position m=0,1,2,3) in
increasing physical order, and its full quadruple. Their27-bit helper region
places triple m at positions5m..5m+4 and the quadruple at20..26, without holes.
If a query needs k values from that quartet, read raw two-bit records for
k=1 or2, the appropriate five-bit triple for k=3, seven-bit quadruple for
k=4, and nothing for k=0. Thus b(k)=0,2,4,5,7 for k=0..4 and b(k)<=2k.
All bits are separate data-memory probes. Decode exactly before sending the
same two-bit field records. No bit of unused redundant state is read.

## Complete catalog on sixteen positions

At level h>=1, d_h=4h+2>=6. Split each offset as u=16a+x, with four low bits
x in0..15 and d_h-4 rest bits a. Let A_h(w) indicate both raw-tail membership
and nonzero actual normalized F3 coefficient at weight w. At rest weight t,
let m be the five-bit pattern with bit j=A_h(t+j), j=0..4. Define

    X_m={x in0..15: bit(m,weight_4(x))=1},
    k(m)=sum_(j=0)^4 binom(4,j)*bit(m,j),
    c(m)=sum_(r=0)^2 binom(2,r)*
            b(bit(m,r)+2bit(m,r+1)+bit(m,r+2)).

Here bit(v,j)=floor(v/2^j) mod2. The k(m) needed positions have four-low-bit
weights0..4 with the displayed multiplicities. To get c(m), split those four
bits into two middle and two low bits. Each middle weight r occurs binom(2,r)
times, and its quartet needs the indicated1,2,1 low-weight multiplicities.
Translation by the low query bits only permutes physical quartets/positions,
so c(m) is their total fallback cost independently of coins.

Use one direct sixteen-position code only if w(k(m))<c(m); on a tie use the
quartet fallback. The physical needed set is Y={q_low XOR x:x in X_m}.
Generate the complete public catalog with this uniform finite algorithm:

    enumerate all32 patterns m and16 translations q_low;
    keep pairs with w(k(m))<c(m);
    form the16-bit physical masks of Y;
    deduplicate and sort those masks as integers;
    assign mask M width w(popcount(M));
    assign consecutive offsets by cumulative width in that sorted order.

The result has203 masks and2940 total code bits. PIRNibble.catalog_certificate
checks both exact integers by kernel reduction. catalog_needed proves every
beneficial request's mask belongs; mask_certificate checks every pattern and
translation has a valid16-bit physical mask of exactly k(m) positions.
These definitions supply the entire catalog, not an external oracle or an
unverified selected list. Its offsets and widths are uniquely specified.

Setup and EACH participant on EVERY request regenerate the catalog, sorted
offsets and lookup metadata, charging all comparisons, sorting, copies and
indices. This finite n-independent computation is O(1), within O(1+d^5).
A lookup may scan all203 fixed16-bit masks. All scratch is transient. Fixed
constants can be large; no free public preprocessing, persistent coefficient
advice or practical-constant claim is made. Each stored code orders values
by increasing PHYSICAL position; decode and permute them back to increasing
logical x using q_low XOR x.

## Dense final layout and exact lengths

For h>=1 store each physical group of sixteen consecutive values in EXACTLY
3080 bits. Relative to its start G, place:

    offsets0..31: sixteen raw two-bit records, value y at2y,2y+1;
    offsets32..139: four27-bit quartet helpers;
                    physical quartet v starts at32+27v, v=0..3;
    offsets140..3079: all203 catalog codes in cumulative catalog order.

There is no padding in these groups:32+4*27+2940=3080, as also checked by
PIRDense.catalog_group_end. All raw fields, helpers and catalog codes are
DB-dependent persistent state and counted, even when a request reads only
one representation. A level h>=1 block has N_h/16=4*16^(h-1) such groups and
therefore exactly770*16^h=(385/2)N_h bits. PIRDense.positive_group_capacity
checks this identity. These contiguous groups fill the block without gaps.

At h=0, N_h=4 and the only active offset is zero. Store ONLY its four raw
two-bit records,8 bits total; no helper/catalog fields or padding are needed.
The server reads the two raw bits at its local query q. Thus define

    F_h=8 if h=0, and F_h=770*16^h otherwise.

PIRDense.blockBits_bound proves2F_h<=385N_h; cells_bound sums this for every
finite list. Allocate each block contiguously after its predecessors, at
physical base B_b=sum_(a<b) F_(h_a). These bases are public, computed from the
retained A_e list with all bit arithmetic charged. They need not be aligned
to powers of two. This changes no ORIGINAL index interval: the local databases
still use the logical capacity prefixes p_b in proof.md, not B_b. Every input
bit and field table value therefore retains exactly its proved meaning.

All raw/coded fields and the complete states of both physical servers are
charged. Input databases, transform arrays and all temporary public tables
are discarded after setup; only these compact fields and O(d) public header
bits persist. At n=16384 the main table is3153920 bits per server instead of
the preceding padded layout's8388608; at n=65 it is12328 instead of34816.
PIRDense.examples checks the first positive-block and full level3 counts.
No n+1-bit storage or smaller growth index is inferred.

## Projected traversal and charged address arithmetic

For h>=1 the projection of the raw tails onto the d_h-4 rest coordinates is
exactly |a|<=h OR |a|>=d_h-h-3. Enumerate low subsets of size<=h and high
complements of size<=h-1 in the increasing-insertion DFS order from Section8.
The sets are disjoint for h>=1. A low group's x=0 and a high group's x=15 give
a raw-tail witness; distinct groups have distinct witnesses, so there are
at most v_h raw group visits. Each active offset has one unique pair(a,x).
The h=0 case has the earlier single active offset and no rest traversal.

Maintain the physical rest vector g=q_rest XOR a and an absolute group-start
register G=B_b+3080*g. Initialize it once per pass by explicitly charged
binary multiplication/addition. On a rest edge j, read g_j before flipping
it. If it is0, the new G is G+3080*2^j; if1 it is G-3080*2^j. Flip the logical
rest mask and g_j and update G accordingly. The sign depends on the old
PHYSICAL g_j, including its query bit, not merely the logical a_j. On return
perform the same rule with the current old bit, restoring both registers.
PIRDense.stride_decomposition checks

    3080*2^j=2^(j+11)+2^(j+10)+2^(j+3).

Implement the update by three ordinary shifted-power-of-two additions or
subtractions, with all carry/borrow digits visited and charged. There is no
one-digit XOR shortcut for this dense stride. The endpoint remains inside
the block; group_range verifies its full3080-bit interval is contained for
every valid group index. Full address widths are O(d) for the root dimension.

At a callback compute the active pattern and physical low subset. A direct
code at catalog offset o uses addresses G+140+o+j, j=0..w(k)-1. Copy G into a
work address register and perform the required ordinary addition for each
bit address; EVERY full-width copy and carry operation is charged. Decode
the w(k) individually read data bits and permute to logical x order.

For fallback, loop over two middle logical bits v=0..3. Their physical
quartet is z=q_middle XOR v. Its helper starts at G+32+27z. Its raw value y
is at G+8z+2y,G+8z+2y+1, where physical y=q_low2 XOR logical_low2. Apply the
b(k) rule above, selecting the triple by the physical missing low position.
All offsets, including helper slots, are fixed-size integers below3080.
Materialize their full bit addresses with charged copies/additions too.
Restoring a work address, or simply copying G anew, is charged; no maintained
full-width operand or address oracle is treated as newly available for free.
At h=0 use the explicitly charged B_b+2q and B_b+2q+1 raw addresses.

For a conservative cost, a digit/index operation within the O(poly(d))-bit
scratch file costs O(b^2), b=ceil(log2(d+2)), as in Section8. Each O(d)-bit
address copy/addition therefore costs O(d*b^2). There are at most a fixed
number of addresses and code operations per sixteen-record group, and three
such additions per edge. This replaces the padded representation's finer
O(b^2) per-group address work by the DISCLOSED O(d*b^2) bound. No claim of
pointwise server-time improvement is made. All costs remain worst-case on
every branch, with no across-request amortization.

## Reply order, client and security

In either branch return the same active values in increasing LOGICAL x order.
Both physical servers enumerate the same offset groups despite different
physical query translations. The complete reply order is rest-group preorder,
then logical x. For the client, initialize its two parity/quadratic caches at
local x=0. Visit x=0..15 with at most four one-coordinate flips per transition,
including inactive positions, then restore zero. Rest edges flip the
corresponding global coordinate j+4. Apply the proved cache identities on
every flip. This is fixed local work per group and does not recompute a full
quadratic per record. Reconstruct only the unique target block and consume
all other received field records, with charged complete I/O cursors.

Each direct code and helper returns exactly the underlying local table values.
The tuple proof and offset bijection show this is the same active weighted
field sum as in proof.md, merely permuted. Its already proved reconstruction
therefore gives the original bit for EVERY database, index and mask. Input
zero padding and original-index capacity intervals are retained unchanged.

Both physical query bundles are the same independent uniform mask vector
and its translation. The new compact state is independent of the later
index. Every copied address, carry, catalog operation, read bit, branch,
decoded value and output is a deterministic function of that fixed setup,
public parameters and the physical server's whole query. Thus the complete
joint view remains perfectly index independent. The proof protects the
whole physical-server bundle, not only its virtual blocks. No new round,
private hint, hidden preprocessing or computational assumption is introduced.

## Exact probes, storage and all joint envelopes

Let p_h denote the four-record price, and let s_0=2 and for h>=1

    s_h=sum_(t=0)^(d_h-4) binom(d_h-4,t)*min(c(m_h(t)),w(k(m_h(t)))).

The same rest/middle/local bijection gives p_h as the identical sum with
c instead of min, so s_h<=p_h. PIRNibble.readCost_le checks the per-pattern
comparison and price_examples checks s_0,s_1,s_2,s_3=2,14,116,962. Relocating
every field into the dense layout changes NEITHER which code bits are read
nor their counts. The exact final total is

    T=2 sum_(h in A) s_h <=2 sum_(h in A) p_h <=4E=O(n^a).

It equals the preceding sixteen-record candidate's count for every n, DB,
index and coins; n=65 uses32 probes and n=16384 uses1924. The same active
field-record contents, order and counts are retained, so exact communication
remains C=2q+4E=O(n^a). Each stored code bit read is one data probe. Address
arithmetic and Boolean decoding are charged in U, not mislabeled as data probes.

Persistent storage per physical server is sum_b F_(h_b)+O(d), with

    2 sum_b F_(h_b)<=385*cells(A)<=385*c_L.

Across both servers it is twice that amount. With c_L<16n, S=O(n).
PIRDense.blockBits_lt_previous proves each compact block is smaller than
its preceding512N-bit block. The smaller actual constant is disclosed
without a different polynomial storage index or tight n+1-bit claim.

Setup first computes the retained chirped streaming transforms in temporary
contiguous arrays. For each physical sixteen-record group, read its sixteen
field values into fixed-size scratch, then output its32 raw bits, four27-bit
helpers and2940 catalog bits consecutively. Every field is generated by fixed
circuits and every output bit is written. At h=0 output just its eight raw
bits. Sequential maintained input/output pointers use the retained within-run
ripple estimate; no random dense-stride full-address construction is needed
per setup bit. This costs O(cells(A)*log(d+2)+d^2) additional bit work with all
finite tuple constants included. The temporary uncompressed arrays are
discarded, not retained outside S. Generate all candidate coefficients/active
prices and the complete catalog as explicitly charged above. Total setup is
still O(cells(A)*d*log(d+2)+d^5)=O(n(log2 n)^(11/10)), for both servers.

Online group visits are at most R=sum_(h in A)v_h<=(16L+1)v_L=O(d*v_L).
Address copies, arithmetic, stack/control, local decoding/permutations,
catalog lookup, caches and all I/O are charged. Per-block initialization
and physical-prefix arithmetic fit the polynomial overhead. With the more
conservative dense-address cost, BOTH server and client totals satisfy

    U,L=O(R*d*ceil(log2(d+2))^2+d^5).

The client actually needs no DB address accesses and retains its smaller
cache/cursor work; this common bound includes it. Since b=O(d), the displayed
expression is O(v_L*d^4+d^5). PIRDense.dense_work_bound applies the retained
strict entropy gap through PIRGrowth.dimension_polynomial_absorbed4 and
pure_dimension_polynomial5 to prove O(n^a). All catalog and coefficient/price
generation is paid in setup and on EVERY request by EVERY participant, with
no persistent advice. The exact six numeric envelopes and indices remain
jointly valid. Dense packing improves actual storage while preserving T/C;
its address-work increase is fully charged rather than silently omitted.

The formal companions prove algebra, finite counts, tuple/certificate facts,
length identities and analytic expressions. The concrete coordinate mapping,
physical packing, address algorithm and its cost link are the written proof
here, not a claim of a completely certified operational bit-RAM program.
