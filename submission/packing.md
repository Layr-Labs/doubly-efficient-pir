# Retained public plan and sixteen-record reference facts

This file defines the public list used by the submitted protocol and the
sixteen-record reference facts used by wide.md's pruned64 component.
wider.md is the complete final128 physical implementation. No reference
representation in this file is an additional persistent database copy.
The field tables, normalized coefficients and independent whole-bundle
query construction are those proved in proof.md Section9.

## Exact public policy, unchanged by wider packing

Let c_h=4*16^h, d_h=4h+2, e_h the actual normalized-F3 active offset count,
and s_h the sixteen-record price defined below. Choose least L with c_L>=n.
For any nonnegative natural price p define cost_p(B)=sum_(h in B)p_h and
use the following recursion, with parent on ties:

    A_p(0,0)=[], A_p(0,m)=[0] for1<=m<=4;
    A_p(j,0)=[];
    for j>=1,m>0:
       a=floor(m/c_(j-1)); r=m mod c_(j-1);
       B=repeat(a,j-1) ++ A_p(j-1,r);
       A_p(j,m)=[j] if p_j<=cost_p(B), otherwise B.

Full repeated children remain unsplit; only the remainder recurses. Compute
A_e=A_e(L,n) and A_s=A_s(L,n) using the SIXTEEN-record prices. Write
q(B)=sum_(h in B)(4h+2), C_16(B)=2q(B)+2cost_s(B). The selected list is
A=A_s iff C_16(A_s)<=C_16(A_e), else A_e. Never substitute the larger64/128
prices into this policy. All choices depend only on public n, not DB, target
or masks. Only A's original-index slices and final physical state are built.

PIRPricedBlocks proves, for any price and m<=c_j: coverage m<=cells(A_p),
cells(A_p)<=c_j, every level<=j, length<=16j+1 and descending order. Its
pairwise price comparison is cost_p(A_p(j,m))<=cost_p(A_q(j,m)). Apply it
with p=s,q=e. Either selected branch therefore satisfies

    T_16(A)=2cost_s(A)<=2cost_s(A_e)<=4v_L,
    C_16(A)<=C_16(A_e)<=2(16L+1)d+4v_L,
    n<=cells(A)<=c_L<16n,  K<=16L+1,
    q(A)<=Kd, R=sum_(h in A)v_h<=K*v_L,

where d=4L+2 and v_h is the raw tail volume. Do NOT assume cost_e(A)<=e_L;
the selected list need not minimize active coefficient count. The reference
A_e does have cost_e(A_e)<=e_L<=v_L. PIRWirePlan proves both guard branches,
structural/raw/query bounds and the strict8333 example. At that length the
old active-price list has eight level2, two level1 and four level0 blocks;
A=[3]. Its reference T_16 decreases1928 to1924 and C_16 decreases2128 to1952.
Actual final128 counts are given in wider.md and are no larger.

Generate all candidate coefficients, e_h,s_h, both catalogs used by the
components, actual frame lengths, plans and guard in setup and EVERY request
by EVERY participant. Both one-remainder paths are computed once, carrying
their costs/lists without recursive reexpansion. Shifts, O(d)-bit arithmetic,
comparisons, prefixes and scratch indexing cost O(d^4), inside the O(d^5)
public-generation budget. No list, coefficient or framing oracle is supplied.
The original-index capacity prefixes partition[0,cells(A)); zero pad every
slice beyond n. Each target belongs to one slice. Draw fresh independent
uniform masks for every selected block and use the local target offset only
in its block, zero elsewhere. The whole-vector translation argument in
proof.md protects each complete physical-server bundle and applies unchanged.

## Constant tuple inverse and reference sixteen-record price

Represent field values by canonical integers0,1,2. For a logical tuple v_j
use code=sum_j3^j*v_j. PIRRadix.encode_bound and decode_encode prove
code<3^length and exact recovery by repeated remainder/division by3. For
k=0..16 its binary widths w_16(k)=ceil(log2(3^k)), w_16(0)=0, are

    0,2,4,5,7,8,10,12,13,15,16,18,20,21,23,24,26.

width_spec/encode_width certify the binary bound. Fixed-width inversion
retains every upper zero bit. All tuple/cursor work is fixed circuitry, not
unit-cost unbounded arithmetic. The same general inverse covers larger
fixed tuples in the subsequent components.

Let A_h(w) indicate raw-tail membership and nonzero actual F3 coefficient.
For a rest weight t on d_h-4 coordinates define a five-bit mask m with bit
j=A_h(t+j), j=0..4. Define

    X_m={y<16:bit(m,weight_4(y))=1},
    k(m)=sum_(j=0)^4 binom(4,j)*bit(m,j),
    c(m)=sum_(r=0)^2 binom(2,r)*
          b(bit(m,r)+2bit(m,r+1)+bit(m,r+2)),
    b(0..4)=0,2,4,5,7.

PIRPacked retains this reference four-record cost and b(k)<=2k.
PIRTailored.readCost_eq_width checks all32 patterns: min(c(m),w_16(k))
is exactly w_16(k). fallback_small checks that when a direct code is not
beneficial, k<=2. Thus a local16 callback needs raw records only for k<=2;
every k>2 has its beneficial direct tuple code. No quartet helper fields
are stored by any final component.

Set s_0=2. For h>=1 the exact reference per-server price is

    s_h=sum_(t=0)^(d_h-4) binom(d_h-4,t)*w_16(k(m_h(t))).

Split u=16a+y. This is a bijection for all offsets; outside projected raw
tails the pattern is empty and its term is zero. Each active offset occurs
in one group. The explicit width table gives w_16(k)<=2k, hence s_h<=2e_h. This proves the reference
T/C comparisons used by the guard. PIRNibble.nibblePrice uses the equivalent
min formula; price_examples checks2,14,116,962 at levels0..3. The reference
price itself does not depend on query, DB or target. Generate its Pascal
row and O(d)-bit count/width sums for every candidate level within the same
charged O(d^5) public work. Its mathematical Fourier definition is not an
exponential online coefficient evaluator.

## Catalog coverage used by the actual pruned local states

For each candidate h, enumerate all rest weights t=0..d_h-4 and all16 low
query translations q. Keep pairs with w_16(k(m_h(t)))<c(m_h(t)), form
Y={q XOR y:y in X_m}, deduplicate and sort masks by sum_(y in Y)2^y.
This defines C_h, with cumulative offsets and width w_16(|Y|).
PIRTailored.catalogAt_needed proves coverage for every required translated
subset, and catalogAt_subset embeds C_h in the universal catalog from all32
patterns and16 translations. The kernel certificate gives203 universal masks
and2940 total code bits. Each needed physical tuple is stored in increasing
physical position order. Decode that order, then permute by the low query
bits to logical y order. Never treat a physical sorted code as an already
logical wire tuple.

The FULL reference state for a physical16 group would have32 raw bits then
all C_h codes, H_h^16=32+bits(C_h)<=2972. It is NOT necessarily stored.
wide.md specifies the actual branch-tailored child catalog E_h subset C_h
and raw width R_h in{0,32}, with child stride J_h^16=R_h+bits(E_h)<=H_h^16.
Its raw/code coverage is proved in PIRWidePruned. Every physical child uses
the complete required union, because query translation can send any logical
middle to any physical child. An omitted field is never replaced by uncharged
DB-dependent advice or a temporary persistent copy.

At a local16 FALLBACK call, its surrounding component supplies the full
physical child base B and logical rest weight. With low query q, k<=2
reads each raw value at B+2*(q XOR y), B+2*(q XOR y)+1; a nonempty such call
implies R_h=32. For k>2 locate the translated mask in E_h and read its
w_16(k) separate bits at B+R_h+NEW_offset(Y)+j. All base calculations,
lookup/copy work, carries, raw/code addresses and decodings are charged by
the surrounding algorithm. No alignment or XOR-address shortcut is assumed.
A zero tuple reads nothing. Logical wire reencoding emits exactly w_16(k)
fixed LSB-first bits, including all zero bits. Public branches/widths give
zero-width framing without markers. Local codecs and physical-to-logical
permutations are fixed-size operations and every I/O bit is charged.

The hypothetical reference whole-level lengths/costs in PIRTailored are useful
bounds, not an additional stored database. Full physical composition,64/128
traversals, actual strides, complete message parsing, cached reconstruction,
setup scheduling and all six joint resource envelopes are in wide.md and
wider.md. proof.md supplies the underlying algebra and original-index privacy
composition. Formal certificates prove values/counts/expressions; these files
supply the explicit operation-to-cost links, without claiming a completely
formal operational bit-RAM implementation.
