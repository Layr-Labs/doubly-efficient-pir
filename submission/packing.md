# Guarded public list and sixteen-record reference component

This file defines the public list and the sixteen-record REFERENCE component
used by wide.md. Its physical lengths, probes and wire format refer to that
component; the submitted complete physical implementation is in wide.md.
Retain its local field
tables, normalized active coefficients and whole-bundle query construction.
Use the following public selected list A for original-index intervals, queries
and every actual stored block. No unselected state survives preprocessing.

## Final public block policy

Let e_h be the actual active-coefficient count of Section9 and s_h the packed
read price defined below. Generate both for every candidate h=0..L in setup
and on EVERY request by EVERY participant. Use Section9's same generic
parent-versus-unsplit-full-children recursion, with parent on ties, to obtain
A_e=A_e(L,n) and A_s=A_s(L,n). For any list B define

    q(B)=sum_(h in B)(4h+2),   c(B)=2q(B)+2cost_s(B).
    A=A_s if c(A_s)<=c(A_e), and A=A_e otherwise.

Both plans and the guard are public functions of n, independent of DB, target
and masks. plan_comparison with p=s,q=e gives cost_s(A_s)<=cost_s(A_e).
Thus either branch has

    T(A)=2cost_s(A)<=2cost_s(A_e),   C(A)=c(A)<=c(A_e).

For A_e, s_h<=2e_h gives T(A_e)<=4cost_e(A_e)<=4v_L, and
c(A_e)<=2(16L+1)d+4v_L. This proves the same joint T/C envelopes for A.
Do NOT assume cost_e(A)<=e_L: the selected policy need not minimize e.
For all other resources use the generic structural facts for each of the
two possible plans: n<=cells(A)<=N_L<16n, every level<=L, descending levels,
K<=16L+1, q(A)<=Kd and R=cost_v(A)<=K*v_L. These are enough for all bounds
below, regardless of the selected branch. PIRWirePlan checks the guard,
comparisons, both structural branches and raw/query bounds.

Compute both one-remainder paths once, carrying each cost/list without
reexpansion, and compute the guard by ordinary O(d)-bit arithmetic. Two such
paths, list sums, comparisons, prefixes and scratch indexing cost O(d^4),
within the existing O(d^5) public-generation budget. Neither price is advice.
Preprocessing constructs ONLY A's database slices and physical tables. Every
participant discards the unselected list after charged public calculation.
Queries use fresh independent masks for A's blocks; slice the original index
by A's capacity prefixes and zero pad exactly as in Section9. The proof of
correctness and joint physical-server privacy applies to either public list.

At n=8333, A_e=[2,2,2,2,2,2,2,2,1,1,0,0,0,0], but A=[3]. Probes decrease
from1928 to1924 and communication from2128 to1952 bits. PIRWirePlan.strict_example
kernel checks the price and communication comparisons. Table storage per
server increases from230688 to425984 bits in this example; this policy claims
pointwise T/C improvement, not pointwise storage improvement. The same linear
storage bound below holds for every selected list. Its primary index is unchanged.

## Small tuple codes and fallback

Represent a canonical F3 value by its integer0,1,2. For a tuple use the code
sum_j3^j*v_j, LSB-first. PIRRadix.encode_bound proves code<3^length;
decode_encode proves successive modulo/division by3 recover every entry.
For lengths k=0..16, width_spec and encode_width certify the exact widths
w(k)=ceil(log2(3^k)), with w(0)=0:

    0,2,4,5,7,8,10,12,13,15,16,18,20,21,23,24,26.

These tuple lengths and widths are fixed constants. Their arithmetic uses
fixed Boolean circuits on at most26 bits, not unit-cost unbounded operations.
The same general list inverse covers triples in5 bits and quadruples in7.

For comparison with the earlier four-record rule, define b(k)=0,2,4,5,7
for k=0..4. These are its exact raw/triple/quadruple read counts; PIRPacked
proves b(k)<=2k; the general radix inverse supplies tuple identities. Those helper codes are NOT stored
in the final scheme below. The finite five-shell pattern calculation shows
that every case needing them instead has a strictly smaller direct code.
For cases with at most two values, use only the raw two-bit records.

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

The reference sixteen-position rule uses cost min(c(m),w(k(m))).
PIRTailored.readCost_eq_width checks for EVERY one of the32 patterns that
this equals w(k(m)). fallback_small checks that a nonbeneficial pattern
(w(k)>=c(m)) always has k<=2. The width table gives w(k)=2k for k=0,1,2.
Consequently the final server can use raw records if k<=2 and direct codes
otherwise, with EXACTLY the same data-probe count as that reference rule.
It needs no quartet-helper state. All comparisons are exact integer facts,
checked by kernel reduction, not hypotheses about typical coefficients.

For a fixed level h>=1, generate its actual catalog C_h as follows:

    enumerate t=0..d_h-4 and all16 low query translations q_low;
    form the five active-shell bits m_h(t);
    keep pairs with w(k(m_h(t)))<c(m_h(t));
    form physical subset Y={q_low XOR x:x in X_(m_h(t))};
    deduplicate the16-bit physical masks and sort them as integers;
    assign each mask width w(popcount(mask)) and cumulative offsets.

Store ALL of C_h in EVERY physical group of that level. Do not choose codes
by a group's physical rest weight: query translation can map every logical
rest weight into any physical group. This level-wide union covers all queries.
PIRTailored.catalogAt_needed proves membership of every beneficial actual
pattern/translation. activePattern_bound proves the generated pattern is
below32. The physical tuple is ordered by increasing physical positions.
After decoding, permute back to increasing logical x using q_low XOR x.

For a uniform size bound, define C by the same procedure on ALL32 patterns
and16 translations. PIRNibble.catalog_certificate checks that C has203
masks and2940 total code bits; mask_certificate checks all translated masks'
range and size. This universal C is a mathematical bound, not a supplied
runtime oracle. catalogAt_subset proves C_h⊆C, and catalogBits_bound proves
its total width<=2940. No characterization of the coefficients' asymptotic
zero pattern is assumed. The finite generation algorithm defines the complete
catalog and offsets without an external lookup file.

Generate C_h and metadata for EVERY candidate level h=0..L in setup and
again by EVERY participant on EVERY request, before the public plan is used.
At h=0 it is empty. All actual coefficient tables are already regenerated by
the charged Section3 algorithm. Per level there are O(d) rest weights,16
translations and16 local positions, with masks of16 bits. Maintain a deduplicated
list of at most203 masks, and sort it by ordinary comparisons. Indexed scratch
accesses, coefficient tests, sorting, offsets and copies are charged; a
conservative total O(d^4) bit bound over all levels fits the existing O(d^5)
public generation budget. A lookup may scan all203 entries, with all bit work
charged. These tables are transient, not persistent coefficient/catalog advice.

## Final layout and exact lengths

Let H_h=32+sum_(M in C_h)w(popcount(M)), so32<=H_h<=2972<4096 by
PIRTailored.groupBits_bounds. A positive-level group of sixteen consecutive
physical table values has EXACTLY H_h bits:

    offsets0..31: sixteen raw two-bit records, physical y at2y,2y+1;
    offsets32..H_h-1: exactly the C_h codes in public cumulative order.

There are no quartet fields or padding. Every raw and coded bit is
DB-dependent persistent state and counted, even if a request reads only one
representation. Sorted cumulative widths partition the code interval with
no overlaps or gaps. A level h>=1 block has N_h/16=4*16^(h-1) groups, so its
exact physical length is F_h=H_h*(4*16^(h-1)). At h=0, N_h=4, only offset zero
is active and the server stores only its four raw records: F_0=8 bits.

PIRTailored.blockBits_bound proves4F_h<=743N_h uniformly, including h=0.
cells_bound sums it over every finite level list. These lengths are no
larger than the prior3080-bit-group layout by explicit group arithmetic;
the inequality is strict for every positive level because H_h<=2972<3080.
The kernel-checked group lengths H_1,H_2,H_3 are160,448,416 bits. Their
catalog-code widths are128,416,384, respectively. storage_examples checks
8 bits for[0],648 for[1,0],425984 for[3]. Thus n=65 uses648 instead of12328
bits per physical server, and n=16384 uses425984 instead of3153920.
These are smaller actual constants, not a lower polynomial storage index.

Allocate blocks consecutively at physical bases B_b=sum_(a<b)F_(h_a),
computed from the public catalogs and selected A list with all bit arithmetic
charged. They need no power-of-two alignment. These B_b do NOT replace the
original-index logical prefixes p_b: local input DB_b[x] still means original
DB[p_b+x] below n and zero otherwise. All original indices and field-table
meanings therefore remain unchanged. All server state, raw records, catalog
codes and O(d) public header bits are included; input and setup scratch are
discarded. No uncompressed copy or helper table survives elsewhere.

## Projected traversal and charged address arithmetic

For h>=1 the projection of the raw tails onto the d_h-4 rest coordinates is
exactly |a|<=h OR |a|>=d_h-h-3. Enumerate low subsets of size<=h and high
complements of size<=h-1 in the increasing-insertion DFS order from Section8.
The sets are disjoint for h>=1. A low group's x=0 and a high group's x=15 give
a raw-tail witness; distinct groups have distinct witnesses, so there are
at most v_h raw group visits. Each active offset has one unique pair(a,x).
The h=0 case has the earlier single active offset and no rest traversal.

Maintain the physical rest vector g=q_rest XOR a and absolute group-start
G=B_b+H_h*g. Initialize it once per pass by explicitly charged binary
multiplication/addition. On a rest edge j read the OLD physical g_j. If0,
add H_h*2^j; if1, subtract it, then flip g_j and the logical rest bit. The
same rule on return restores both registers. The sign includes the query bit,
not merely the logical a_j. Since H_h has at most twelve bits, implement its
shifted product by at most twelve shifted-power-of-two additions/subtractions,
iterating those public stride bits. All copies, digit tests, carries and
borrows are charged. There is no single-digit XOR address shortcut or
unit-cost wide multiplication. PIRTailored.group_range bounds a complete
H_h-bit group for every valid index; total address widths are O(d).

At a callback form X and k from the public coefficients. If k<=2, read the
two raw bits for each physical y=q_low XOR x at G+2y,G+2y+1. If k>2,
fallback_small implies its pattern is beneficial, so catalogAt_needed supplies
its physical subset code. At cumulative offset o, read the w(k) separate bits
at G+32+o+j, j=0..w(k)-1, decode the physical sorted tuple and permute back to
logical x. Copy G into a work register and perform the ordinary addition for
EVERY full bit address, charging the complete copy and arithmetic. The field
end follows from the cumulative width sum. No quartet-helper read is made.
At h=0 use the charged raw B_b+2q,B_b+2q+1 addresses. Work-register restoration
or copying G anew is charged, not an implicit free full-width reset.

For a conservative cost, a digit/index operation within the O(poly(d))-bit
scratch file costs O(b^2), b=ceil(log2(d+2)), as in Section8. Each O(d)-bit
address copy/addition therefore costs O(d*b^2). There are at most a fixed
number of addresses and code operations per sixteen-record group, and at most twelve
such additions per edge. This replaces the padded representation's finer
O(b^2) per-group address work by the DISCLOSED O(d*b^2) bound. No claim of
pointwise server-time improvement is made. All costs remain worst-case on
every branch, with no across-request amortization.

## Packed reply frames, client and security

The persistent layout and data probes are EXACTLY those specified above.
A group callback first obtains its k field values in increasing LOGICAL x
order, as in the preceding algorithm. Instead of emitting two bits per field
value, encode that logical tuple by the base-three integer code and append
EXACTLY w(k) bits in LSB-first order, including every leading zero. This
applies to raw k<=2 groups as well as direct-code groups. At k=0 append zero
bits and advance the public traversal. At h=0 encode its single field value
as the same two-bit integer code. There is no byte alignment, inter-frame
padding, opcode, length label or termination marker. These are bitstrings.
The two physical replies concatenate frames in block order and projected-group
preorder. Both servers use the same logical x order, independently of their
physical query translations.

The server already decodes/permutates any stored physical tuple into these
logical values. The extra logical base-three encoding has at most16 digits
and26 bits, so it uses fixed Boolean circuits and charged transient registers.
It never rereads a persistent field. Raw input record bit order and wire-code
bit order need not match; the server forms the canonical integer value first.
Every output bit, transient copy and cursor update is charged in U. Integer
base-three coding uses ordinary bounded integer division/arithmetic, not an
inverse of3 in F3.

Frame widths are PUBLIC: the active pattern at h,a fixes X,k and w(k),
independently of field values and queries. The same public data determine
each block's total reply length s_h. Generate these lengths for every candidate
level in setup and on EVERY request by EVERY participant. Given the already
regenerated coefficients, compute the row binom(d_h-4,t) and sum its O(d)-bit
counts times the constant width w(k_h(t)). Capture that row during the
existing Pascal generation, with all copies charged. Pascal rows, all products/sums,
copies and indexed accesses fit O(d^5) over all levels. At h=0 s_0=2.
No free framing/length oracle or stored advice is supplied.

The client knows each block length and all its group widths. It consumes and
discards the s_h bits of each nontarget block from EACH reply. Within its
target block it follows the projected group traversal, reads exactly w(k)
bits from each physical reply, reconstructs the integer code and decodes its
k canonical field values in logical x order. Honest code values are below
3^k<=2^w(k). The ordinary padded binary representation is inverted by
summing bit_j*2^j; PIRRadix.decode_encode then recovers every tuple entry.
Known widths give unique boundaries: remove the first prescribed w bits,
then repeat on the remaining public template. Induction proves parsing of
the concatenation returns exactly its frames. Zero-width frames advance that
template without reading any bit, so cause no ambiguity or unbounded scan.
All leading zero bits are essential and are sent, not omitted.

For h=0 apply the proved d=2 reconstruction to its single decoded value
from each server. For h>=1 keep the two parity/quadratic caches at local x=0.
Visit x=0..15 with at most
four one-coordinate flips per transition, including inactive positions, then
restore zero; rest edges flip global coordinate j+4. Apply the proved cache
identities on every flip. Weight the decoded values using the same coefficients
and signs as before, reconstructing only the unique target block. All received
bits, metadata, decoding, cache work and cursor operations are charged in L.
The wire codec does not recompute a full quadratic per field.

Every stored code/raw read obtains exactly the underlying table values.
Decoding the logical wire frames recovers those same values in the same order.
Thus the client evaluates the same proved active weighted field sum and
returns the original bit for EVERY database, index and mask. Original-index
capacity intervals and input zero padding use the selected A throughout. No error probability
or random-database assumption is used.

Both physical query bundles use the selected list's independent uniform mask vector
and its translation. The new compact state is independent of the later
index. Every copied address, carry, catalog operation, read bit, branch,
decoded value and output is a deterministic function of that fixed setup,
public parameters and the physical server's whole query. Thus the complete
joint view remains perfectly index independent. The proof protects the
whole physical-server bundle, not only its virtual blocks. No new round,
private hint, hidden preprocessing or computational assumption is introduced.

## Exact probes, storage and all joint envelopes

Let p_h denote the reference four-record price, and let s_0=2 and for h>=1

    s_h=sum_(t=0)^(d_h-4) binom(d_h-4,t)*min(c(m_h(t)),w(k(m_h(t)))).

The same rest/middle/local bijection gives p_h as the identical sum with
c instead of min, so s_h<=p_h. PIRNibble.readCost_le checks the per-pattern
comparison and price_examples checks s_0,s_1,s_2,s_3=2,14,116,962. The finite readCost_eq_width identity and the small raw cases show that
removing helper fields and unused codes changes neither returned values nor
the number of data bits read. The exact final total is

    T=2cost_s(A)<=2cost_s(A_e)<=4cost_e(A_e)<=4v_L=O(n^a).

It never exceeds the A_e predecessor's count for any n, DB, index or coins,
and is strictly smaller at8333. n=65 uses32 probes and n=16384 uses1924. Since readCost_eq_width and the
small raw cases give exactly w(k) reads per group, each physical reply now
has sum_(h in A)s_h bits. Exact total communication is therefore

    C=2q(A)+2cost_s(A)<=c(A_e)<=2(16L+1)d+4v_L=O(n^a).

This never increases against the preceding two-bit-per-value replies, and
is strictly smaller in the displayed examples. At n=65 it is48 instead of52;
at n=16384 it is1952 instead of2268. These examples select the same blocks; other n can change query bits. Each persistent
code bit read is one data probe; transient logical reencoding and all I/O are
charged in U/L, not counted as new persistent reads or treated as free work.

Persistent storage per physical server is sum_b F_(h_b)+O(d), with

    4 sum_b F_(h_b)<=743*cells(A)<=743*c_L.

Across both physical servers it is twice that amount. With c_L<16n this
proves S=O(n). For a FIXED list, tailored storage is no larger than the
reference dense layout by its explicit per-group lengths. Selection can
increase storage against A_e, as the
8333 example discloses; only the uniform linear bound is claimed here.
No n+1-bit or optimal storage claim is made.

Setup computes the retained chirped transforms in temporary contiguous arrays.
For each physical group read its sixteen values into fixed-size scratch and
output its32 raw bits followed by exactly the C_h codes, consecutively. At
h=0 output just its eight raw bits. Every field is generated by fixed-size
circuits and every output bit is written. Maintained sequential input/output
pointers use the within-setup ripple bound, not a fresh random full address
per setup bit. This adds O(cells(A)*log(d+2)+d^2) work with all finite tuple
constants included. Discard temporary uncompressed arrays and original input.
All candidate coefficient/active-price and catalog generation is also paid,
including the O(d^4) level-specific catalog work. Total setup remains
O(cells(A)*d*log(d+2)+d^5)=O(n(log2 n)^(11/10)) for both physical servers.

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
jointly valid. For each fixed list, logical wire reencoding preserves storage
and probes. The new selected list never increases T/C against A_e, while
storage may increase. All address, codec and selection work is charged.

The formal companions prove algebra, finite counts, tuple/certificate facts,
length identities and analytic expressions. The concrete coordinate mapping,
physical packing, address algorithm and its cost link are the written proof
here, not a claim of a completely certified operational bit-RAM program.

For clarity, the protocol always reencodes LOGICAL tuples for the wire, rather
than forwarding query-dependent physical tuple order. Client parsing therefore
needs only the public active positions and widths, with no subset identifier.
The returned canonical values and weighted reconstruction are unchanged.
