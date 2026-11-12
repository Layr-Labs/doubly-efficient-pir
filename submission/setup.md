Actual final refined size code, forward-only parser and paid operations are specified in Section21 below; preceding sections define retained layouts and component routines.

# Paid blocked preprocessing: both servers in O(n log n) bit operations

This implements the two raw BASE fields F_t in proof.md Sections1--8 at
that component's selected EVEN dimension. Its cost applies per component;
proof.md Sections11--12 specify the actual guarded protocol and sum all
setup work, state copying, global headers and erasure. This section is a written algorithm and cost proof. The unchanged Lean
companions do not formalize this operational implementation. functional.py
checks finite functional identities; its Python integer operations are not
assumed to have unit target cost.

## Machine conventions and charged counters

Use the same bit-addressed RAM convention as proof.md. A one-bit indirect
load/store uses a NAMED maintained binary address register and reads/writes
one bit. The held register is the address operand; it is not copied afresh
for each memory access. Creating, copying, selecting/updating digits, loop
control and arithmetic on registers are charged. There is no field-word or
large-integer unit operation. Field F3 operations use fixed two-bit Boolean
circuits. Scratch register files have polynomial(d) bits. A computed digit
position, small-position arithmetic/comparison/reset, and access to that
file cost O(log(d+2)) bit operations. This includes constructing the small
file address, as in the predecessor's explicit pointer model.

An increment of a binary field of w bits, starting at digit position h of
a held address, is the ordinary bit loop: visit h,h+1,...; change each old1
to0 until changing an old0 to1, then return carry0. If all w digits were1,
change them to0 and return carry1 WITHOUT modifying any outside digit.
The w=0 case is a public one-iteration outer loop, handled separately.
For M increments, digit j is visited at most M/2^j+1 times. Thus total
visits are at most2M+O(w), including an overflow. Charge position calculations,
control, resets and wrap flags at O(log(d+2)) per visit/update. This gives
O((M+w)log(d+2)) bit work. These bounds are within ONE deterministic setup
execution, not amortization between databases or online requests. PIRCounter
supplies the generic ripple/charged-run facts; the physical application here
is written. Field boundaries, initialization and copies are all paid.

We use only a CONSTANT number of large named address registers, plus an
O(d)-bit temporary index and polynomial(d) public/control scratch. No growing
bank of address-register words is selected at unit cost. Arrays and tables
are aligned so an address is a fixed prefix followed by indicated binary
index fields. Every change to such fields is implemented by the bit loops
above, or an explicitly charged digit-by-digit copy. Alignment, padding and
all transient memory allocations/clearing count; total transient memory is
O(N+poly(d)) bits. Address widths are O(d), and digit positions have O(log d)
bits. State relocation, if used, is a sequential bit copy and is paid.

## Uniform tables, constructed and paid during setup

First suppose d>=16 and N=2^d. Put

 k=2^b, b=floor(log2(d/8)).

Thus 2<=k<=d/8 and k>d/16. Compute this public choice by elementary
bit algorithms in polynomial(d) time. Construct ONE table T with ALL 4^k
literal 2k-bit row indices. Row q contains k canonical two-bit cells a_z.
If any cell encodes 3, fill its output row with zero bits. Otherwise set

 T[q,y] = sum_(z=0)^(k-1) a_z*(-1)^(popcount(y AND z)) in F3,

for y=0,...,k-1. Each row has 2k bits, a power of two. Enumerate every
row, test validity, and compute its k outputs by direct k-term sums.
There is no table oracle, uncharged advice, or recursive transform in this
producer. Even full address construction, sign/popcount, loop controls,
zero initialization, writes and erasure cost a fixed polynomial(d) per
row, for example O(d^5). Thus the complete paid construction costs
O(4^k poly(d))=O(N^(1/4) poly(d))=O(N). This exponential absorption has a
uniform constant; no practical finite crossover is asserted. Each server
builds and pays for its own table during this setup.

The table length L=4^k*2k is a power of two and

 log2 L=2k+log2(2k)<=d/4+log2 d-2<=d/2-2,

using log2 d<=d/4 for d>=16. Hence L<=sqrt(N)/4. Put it at base 2N,
aligned to L. Use source/destination buffers of 2N bits at bases 4N and
6N, and a 2k-bit temporary pattern buffer at 3N. Input may occupy base0;
clear it after its last use in initialization, before placing the final
field there. After the Walsh passes erase T and the pattern buffer BEFORE
writing the public header at 2N. The constant number of arrays, all
padding and public/control scratch use O(N+poly(d)) transient bits. Every
physical address has O(d) bits. Any needed relocation is a charged
sequential copy. No temporary table survives into the persistent state.

## Full macro transform, ordinary tail, and exact invariant

For a full macro put M=N/k. Given array A, for x=0,...,M-1 read
A[z*M+x], z=0,...,k-1 into literal pattern q_x. Write

 B[x*k+y] = T[q_x,y], y=0,...,k-1.

Every input/output index occurs once. The source and destination arrays
are separate; exchange their roles after the pass. All looked-up rows are
valid by induction because field values are stored canonically.

After h bits have been processed, write the current index as (z,c), with
unprocessed input bits z and h processed frequency bits c. The invariant
is value(z,c)=sum_a f(a,z)*(-1)^(a dot c). A full macro transforms the next
b leading input bits and appends their frequency labels to c; substituting
the table formula proves the invariant for h+b. Execute floor(d/b) full
macros. For each of the r=d mod b remaining bits execute the ORDINARY pass

 B[2j]=A[j]+A[j+N/2], B[2j+1]=A[j]-A[j+N/2].

It proves the same invariant for h+1. At h=d this is the full unnormalized
Walsh transform with frequency bits in their original order. Only T_k is
built; the final small tail uses no smaller lookup tables.

## Full macro cost with explicitly paid complete addresses

There are N/k groups. At EACH group allow a fresh construction of the
constant number of O(d)-bit source, pattern, lookup and destination
addresses, costing O(d log(d+2)). This is affordable because k=Theta(d).
It avoids any assumption of a free word copy or a bank of k pointer words.

The source address has fields

 (source-base prefix | z[b bits] | x[d-b bits] | e[1 bit]).

Within a group one held register reads the two bits of each trit by
toggling/restoring e. Increment ONLY its high z field, starting at position
d-b+1, by the bounded ripple loop. Do not recompute the entire address per
trit. Across k increments its digit visits are O(k+b)=O(k), including
reset/overflow; x is fixed. Copy the arriving 2k bits individually into a
sequential temporary pattern buffer, with all cursor/digit work charged.

The aligned table address is constructed by copying the bit fields

 (table-base prefix | q[2k bits] | zero output offset[b+1 bits]).

This is a complete O(d)-bit construction and costs O(d log(d+2)); the
pattern is not shifted, multiplied or read as a unit-cost word. Construct
the destination address B_base+2*k*x in the same digit-by-digit fashion.
Read the 2k row bits and write the 2k destination bits with two held
monotone cursors. From an arbitrary initial address of width O(d), these
increments have O(k+d)=O(k) digit visits. Carries into a row prefix, if
any after its final bit, are paid; the address is discarded at the next
group. A binary loop counter terminates by overflow rather than a fresh
full-width comparison per bit. Pattern cursor writes and all record
loads/stores, digit positions and controls are included.

Thus each group costs O((k+d)log(d+2))=O(k log(d+2)), and a full macro
costs O(N log(d+2)+poly(d)). There are O(d/log(d+2)) full macros for
large d (b>=log2(d)/2 when d>=256). Their total is O(Nd+poly(d)). The
finite range 16<=d<256 is absorbed into a uniform larger constant.

One ordinary tail pass has two fixed source-half cursors and one output
cursor. All are monotone, so their total digit visits are O(N+d), with
constant-size field arithmetic per pair. Its cost is O(N log(d+2)+poly(d)).
There are fewer than b=O(log(d+2)) such passes, costing
O(N log^2(d+2)+poly(d))=O(Nd+poly(d)). If d<16 use only ordinary passes;
bounded d again gives O(Nd) with a fixed constant. This specifies a uniform
algorithm for every d, without a free small-block addressing assumption.
Together with the paid table, both full transforms cost O(Nd+poly(d)).

## Initial chirps and final L(x) conversion without per-record d-bit scans

These passes must also fit; optimizing the Walsh alone would not suffice.
Maintain a binary index x and a TWO-bit residue r=wt(x) mod4. Initialize x=0,
r=0. Every digit changed by its ripple increment is known: changing0 to1
adds1 modulo4 to r; changing1 to0 subtracts1. Each update is a fixed-size
Boolean operation. The invariant r=sum(index digits) mod4 follows after
every visited digit, including the final overflow. All digit visits over
the full N-element scan are O(N+d); residue/control cost is constant per
visit, with the same charged position access. No popcount oracle is used.

Parity(x) is r's low bit. Writing wt(x)=4a+r gives

 Q(x)=wt(x)*(wt(x)+1)/2 mod2 = r*(r+1)/2 mod2.

On r=0,1,2,3 the Q bit is0,1,1,0, the XOR of r's two bits. This follows
algebraically because the omitted terms8a^2+2a(2r+1) are even. Thus every
Q sign costs constant extra bit work after the charged index update.

Initialize A_t[x]=b_x*(-1)^((t+1)Q(x)) by one sequential input/output scan.
Read the n actual bits, then write zero padding to N. No full n-comparison is
performed per record: for a public positive run length R, initialize a
(d+1)-bit counter at2^(d+1)-R and increment until its ONE overflow after R
iterations. Use it separately for n and N-n; skip a zero-length padding run.
All initial subtractions/copies are polynomial(d), and both runs' ripple
visits total O(N+d). The index/weight counter spans both runs. Input bits,
all2N output bits, field/sign work, controls and padding are paid. This pass
costs O((N+d)log(d+2)+poly(d)). Original input copying/clearing, if needed,
has the same bound.

For even d, proof.md's L(x)=x+parity(x)*1^d. Therefore Lx equals x when its
weight is even and the d-bit complement of x otherwise. Keep TWO named
source cursors for H[x] and H[N-1-x], initially0 andN-1. On every index-digit
flip, update the corresponding reverse-cursor digit to its complement and
update the sequential destination index too. This is only a constant number
of additional bit writes per visited digit; no d-bit complement/copy occurs
per record. The reverse cursor stays exactly the bitwise complement of the
forward cursor. Select the appropriate fixed source register by the ONE
parity bit, read its two bits individually, apply the constant-size Q sign,
and write F_t[x] sequentially in its stored code (v!=0,v==2).
This is a fixed-size Boolean conversion, not a table lookup. Record-bit offsets are restored after use.
The maintained residue supplies both parity and Q. This exact conversion
costs O((N+d)log(d+2)+poly(d)), including all source/destination/control work.

Table indices depend on DB values, but setup is independent of the target;
the finished F_t values are the exact original definitions. Erase/discard
tables, temporary arrays and original input with charged sequential writes;
retain ONLY F_t plus the public n header/alignment. No client hint, key,
secret setup, external codebook or setup interaction is introduced. Both
servers' work is counted, even if each rebuilds its public tables separately.

## Joint conclusion and finite-check scope

Total setup is O(N*d+poly(d))=O(n log2 n): N<4n, d=O(log n), and every fixed
polynomial(d) is absorbed by the exponential N. This holds uniformly for
every database and, trivially, every later target/coin branch. Transient
storage is O(N+poly(d)); persistent per-server state is2N+O(d) and combined
state4N+O(d). Query/reply, correctness/privacy and all five other resource
arguments are exactly the raw scheme in proof.md, not the preceding packed
representation. Finite T/C constants can be larger than that predecessor's;
only the declared joint envelopes and this stronger P bound are claimed.

functional.py uses literal packed bits for fields/replies, complete paid table
contents, an independent ordinary Walsh reference, explicit binary digit
weight updates and a small subfield-address schedule checker. It checks all
DB/index/coin cases for n=2 through8, all cone points for even dimensions2
through12, full encodings and retrievals for larger sizes,
and forced small macro sizes to exercise ordinary tails. Forced table sizes
in those unit tests are not the scheme's public k choice. Python word-level
index calculations implement a FUNCTIONAL reference; the bit-RAM costs are
proved by the explicit digit algorithms above, not inferred from Python
wall time or counted as unit-cost arithmetic. Finite tests do not prove the
universal theorem. The submitted computation/check plans remain empty in
this protected proof-only dialect, so their structural phases do not run
functional.py or certify its mathematical claims.

For the ACTUAL guarded composition, proof.md Sections11--12 specify which
base tables are built, discard local headers, concatenate field bits with
paid sequential cursors, retain only one global header per server, and
charge all slicing/copying/erasure/planning work. Summing this base cost over
exact-size components gives O(n log n). This file supplies the base setup;
the composition and its complete persistent layout are specified there.

## 17. ACTUAL constant-depth padded-block selection

Compute EXACTLY the Section16 plan P0(n), called quarter_reference_plan.
If it is batch, KEEP it exactly and stop. Otherwise it is a full cube of
minimal even dimension d and N=2^d. Set best=P0. In the FIXED order2,3,4,
consider each level t with e=d-2t>=2. Let q=2^e=N/4^t and b=ceil(n/q).
Construct the SAME nonempty padded-component representation of Section16,
now with b components of size q, last padded explicitly, M=bq and r=0.
Regenerate all normalized coefficients/counts and compute actual prices

 S=ceil8(2M+H), T*=4bK(e)+2H, C*=2be+4bK(e).

Replace best by that candidate iff S,T*,C* are ALL no larger than the
CURRENT best prices, with at least one strict. Continue all three levels
and return best. These are comparisons against the current selected best,
not a weighted score or a comparison on only one resource. If no candidate
passes, retain the original full plan. Level1 was already tried by Section16;
no target or database information influences any candidate or comparison.
Actual guarded_plan uses fixed default include_levels=True; False is only
the exact Section16 reference helper. Every actual setup/query/server/client
call uses the default. Explicit plans prevent recursive price evaluation.

On the final returned list, execute EXACTLY the Section16 paid preprocessing,
state layout, original-n global headers, independent component query vectors,
filtered answers, full framing/consumption and target recovery. The new
selector changes no field primitive or padding convention. Each component
is nonempty in REAL input, of valid q>=4, with last real slice followed by
explicitly WRITTEN zero bits. No empty quarter, private hint or advice is
introduced. All requests query/answer EVERY final component, using local
target index or dummy1 and independent coins. The complete jointly uniform
product query distribution and deterministic whole-local-view argument in
Section16 prove perfect one-server privacy. Its component correctness proves
perfect recovery for every DB/index/coin vector. There are exactly two
physical servers, one round, stateless client and no secret setup or
computational assumption.

Finite monotonicity holds by induction over this fixed three-candidate loop.
A retained old batch is identical, including asymmetric raw tail and combined
storage. An old full state is symmetric. Every new candidate also has r=0
and symmetric server sizes, so each accepted S comparison implies combined
state2S nonincrease as well. Each accepted T*,C* comparison includes every
query, header, field access and emitted bit as before. Every component has
at least one REAL position, so a unit at the first real entry of each is a
legal DB and attains T*. These are exact maxima, not averaged bounds. No
pointwise all-DB probe comparison across changed field encodings is claimed.

The component-count constant is now256, not4: b<=N/q=4^t<=256 for t<=4.
For every eligible dimension q<N/4<n, so M=bq<n+q<2n. Final state sizes,
including global headers and byte padding and combined storage, remain O(n).
All new components have e<=d and V(e)<=V(d), hence raw traversal is at most
256V(d). Existing batches retain O(d)V(d). No inactive tree edge/node is
removed from this cost. All address/complement registers, global prefixes,
stack moves, active predicates, public coefficient generation, exact counts,
comparisons, loop control, framing/cursors, query coins, full replies and
scratch erasure are charged. At most THREE public candidate lists, each
with at most256 coefficient tables, are regenerated on EVERY request/setup,
with polynomial(d) BIT work. No planner result or active table persists.
Thus actual U,L remain O(V poly(d)+poly(d))=O(n^a), using the unchanged
strict gamma<a gap. Guards give T,C<=their Section16 envelopes O(n^a).

Actual setup writes/copies/erases every padding and real input bit and
executes the same paid transform per selected component, retaining only
its fields. M<2n and sum q*e=M*e<=O(n log n); all temporary local headers,
working tables, chirps, final copies/global headers and byte padding remain
paid. The three public candidate passes add only polynomial(log n). Total
BOTH-server P=O(n log n), without free zero initialization or amortization.
Together these prove all SIX unchanged declared ASTs for one actual scheme:
S=O(n) per server/combined, T,C,U,L=O(n^a), P=O(n log n).

At n=365 the old full plan has S2072, T302, C288. The new six q=64
components (last45 real bits plus19 zeros) have S792, T226, C264. Combined
query bits rise20 to72 and are INCLUDED in C. At n=6844 the new seven
q=1024 components (last700 real bits plus324 zeros) improve S32800 to14368,
T2290 to1926 and C2268 to2016. These are exact public counts, with legal
unit-per-component maxima as above. No primary exponent reduction is claimed.

The current Lean companion is now a17-input project:13 retained core theorem
files are unchanged, eight UNUSED legacy catalog/packed/planner files are
removed, and lakefile/Audit are updated and freshly built/audited. Earlier
sections'25-input reuse statements describe earlier reference revisions, not
this final project. This actual planner and all six operational links are
WRITTEN; trimming unused helpers supplies no new formal correctness theorem.

## 18. ACTUAL shorter self-delimiting headers

Let Gamma(n) be the existing gamma_bits encoding, length g=2L-1 for
L=bitlength(n). The model domain is n>=2, so every OLD Gamma(n) starts0.
The one-bit Gamma(1)=1 code was NEVER an allowed size. Define alternate

 A(n) = 1 || Gamma(L) || (the last L-1 binary digits of n).

Its length is h_alt=L+2 floor(log2 L)+1. Actual header_bits(n) returns A(n)
iff h_alt<g, otherwise Gamma(n), including ties. Thus h(n)=min(g,h_alt)
for EVERY allowed n, without adding a tag to the retained old branch.
The leading1 in A is already INCLUDED in the above size; no tag is free.

Prefix correctness: codewords starting0 are a subset of the original
prefix-free Gamma codes n>=2. Codewords starting1 are disjoint from them.
After the1, Gamma(L) is self-delimiting and exactly L-1 following bits
complete n's binary representation, hence the alternate family is also
prefix-free. Restricting it to sizes where it is shorter preserves that
property. All codewords therefore have a unique finite honest decode.
This uses the unused n=1 branch, not out-of-band size information.

The parser reads the first bit. If0, count gamma's leading zeros INCLUDING
that bit, consume the1 and that many suffix bits. If1, parse Gamma(L) from
the subsequent bits, then read L-1 suffix bits with leading binary1 to
recover n. Every header bit is read EXACTLY once. decode_header_at returns
both n and the consumed h. Full components read at state.width*N; the
physical batch servers read at2M+(r if server0 else0). The latter is the
ORIGINAL global-n header location, even for padded M>n. Raw tail/field
locations are unchanged. Honest setup always writes the chosen code;
asserted n>=2 is satisfied. No code for the forbidden n=1 is used.

ACTUAL layout is EXACTLY the preceding Section17 plan. Its full public
reference planner and all nested price comparisons retain the OLD Gamma
lengths and prices; these are computed transiently, not stored as an old
state. In code these helpers use layout_filtered_stats. layout_reference_plan
is the literal renamed preceding selected-plan function. The new guarded_plan
copies that selected plan, updates only its exact S and raw T accounting
for h, and retains every component/base/dimension/coin/query/field/tail
parameter. Actual filtered_stats adjusts T by2(g-h). Every actual encoder,
server parser and setup uses header_bits; no old header is read or kept.
This separation prevents changed byte padding from replanning components.

Actual local preprocessing uses the SAME input and transform, writes the
SAME field bits, but its temporary local-size header is also the shorter
code. In batch composition that temporary header is discarded as before;
only one new GLOBAL-n header remains per server. Final byte padding is
recomputed. Field bits, raw tail bits, all query vectors and ALL reply bits
are IDENTICAL to the immediate parent for the same DB/index/coin vector.
Only stored header/padding bytes and header-read traces can differ.

Perfect correctness follows from the unique header decode and identical
field/tail messages and algebra. Query vectors remain jointly uniform,
independent of target. For fixed DB and n the new states, parsers and whole
adaptive local traces/replies are deterministic functions of that vector;
complete one-server information-theoretic privacy is unchanged. There are
still exactly two physical servers, one round, stateless client, no private
hint, advice, correlated setup secret or computational assumption.

Exact finite comparison for EVERY DB/index/coins: both headers are always
read once, with h<=g and every other persistent field/tail probe unchanged.
Thus T_parent-T_actual=2(g-h) POINTWISE. Fixed C is IDENTICAL, including both
queries and entire replies. Each state is ceil8(payload_t+h) instead of
ceil8(payload_t+g), so each server size and their sum never increase. If
the byte rounding hides a saving, no strict state improvement is claimed.
Worst probes still attained by the legal unit-per-component databases,
with exact new maximum4K+r+2h. The public planner still pays its old prices
but these inequalities transfer all its resource envelopes to this scheme.

Header construction uses binary counters, the binary n already available
to the public uniform generation algorithm, Gamma(L) construction, copying,
length comparison and all padding writes/erasure. A literal bit algorithm
uses O((log n)^2) operations and O(log n) transient bits. Decoding gamma L
and rebuilding n by shifts/copies also takes O((log n)^2) BIT work; every
input bit, pointer increment, branch and copy is charged. It is not a
unit-cost word/length oracle. Repeated local component-header work has
at most O(d)+256 components, so all added public costs are polynomial(d).
No new persistent planner or code table is introduced.

S remains O(n), per server and combined. Pointwise T and fixed C retain
O(n^a). Both online server U and all client L retain O(V poly(d)+poly(d))
from the unchanged traversal plus paid parser/generator work, hence O(n^a)
by the unchanged strict gamma<a gap. Paid setup is the same sum of raw
transforms/input-padding/copies/erasures plus polynomial(d) header work,
so total BOTH-server P=O(n log n). These are all SIX unchanged declared
ASTs for ONE actual scheme, with no amortization across requests or DBs.

For n=65, L=7, g=13 and h=12: every request saves2 probes, including on
zero/unit/random DBs, while C is unchanged. At n=256, g=17,h=16: full-state
size drops536 to528 bits per server and every request saves2 probes. At
n=65536, g=33,h=26: state131112 to131104 and worst probes9026 to9012,
with total wire9072 unchanged. Small sizes and equality cases retain old
Gamma; n=2,3 raw-tail replies remain correct. No primary exponent reduction
is claimed. All17 formal inputs are unchanged57 and matching successful
build/Audit receipts are reused; no fresh58 compile or formal parser theorem
is claimed. This encoding/parser/composition and all actual cost links are
WRITTEN. The obsolete base helper driver remains omitted.

## 19. ACTUAL constant small-size prefix refinement

Keep the Section18 header for every n>=8. For the SIX constant smaller
allowed sizes, header_bits uses this finite code, part of one uniform
program and independent of DB/index/coins:

 n     2   3    4     5      6     7
 code 11  01  101  0010  10010  0011

Lengths2,2,3,4,5,4 are no larger than the preceding lengths3,3,5,5,5,5.
No size-dependent advice, database table or private information is used:
these six constants simply define the fixed public header grammar. Their
construction/dispatch comparisons, copies, bit reads and erasure are paid.
The selected public layouts and all field/tail/query/reply parameters remain
EXACTLY Section18. Its old-price planner helpers are unchanged; current
S and T accounting uses only the new actual header length.

Prefix proof for the INFINITE family: for n>=8 any retained Gamma(n)
starts000. A retained alternate starts1 Gamma(L), where L>=4. It is shorter
only for L=7 or L>=9 (L4,5,6 are not shorter, L8 is a tie). If L=7 that
prefix is100111; if L>=9, Gamma(L) has at least three initial zeros, giving
prefix1000. Thus all remaining large codewords lie in three disjoint
subtrees000,10011,1000. All six new small codewords are pairwise prefix-free
and disjoint from these subtrees. Within the subtrees the old prefix proof
still applies. These observations prove unique honest decode for all n>=2,
without adding an uncharged mode bit or modifying any larger codeword.

The actual parser reads FORWARD with no replay or persistent prefix cache.
Its explicit branches dispatch11->2,01->3,101->4,0010->5,10010->6,0011->7.
On prefix000 it resumes Gamma(n) with three leading zeros already consumed.
On1000 it resumes Gamma(L) with three zeros consumed, then reads L-1 n
suffix bits. On10011 it reads the final Gamma(L) suffix bit; honest codes
have L=7, then it reads the six n suffix bits. finish_gamma consumes the
delimiter and suffix exactly once. Every persistent header bit is read once;
no byte padding or earlier bit is read again. read_header and physical
batch header reads use the same field-width/global2M+tail positions as
before. Parsed sizes and framing are therefore correct on all honest states.

Every persistent field/raw-tail bit, query vector and reply bit is identical
to Section18 for the SAME DB/index/coin vector. The temporary local-q header
is also encoded by this rule, discarded after field copying, and erased
with paid work; its field transform is unchanged. No old header is kept.
The global original-n header remains one per physical server. Consequently
perfect correctness follows from unique honest header parse and identical
reconstruction. Whole-vector one-server privacy follows from the same joint
uniform queries and deterministic state/local-trace/reply argument, including
these public size codes. Two servers, one round, stateless client, no secret
setup, private hint, computational assumption or target-dependent mode remain.

Let h18 be the old length and h19 the new one. Exact POINTWISE probe saving
is2(h18-h19), for every DB/index/coins. Both fixed queries and replies, hence
C, are unchanged. Each server size ceil8(payload_t+h19) is no larger than
ceil8(payload_t+h18), so combined storage is nonincreasing. No strict state
saving is asserted where byte rounding hides it. Worst probes still attain
4K+r+2h19 on legal unit-per-component DBs. Examples: n2 total probes8->6,
n3 9->7, n4 14->10, n5 15->13, n7 17->15. n6 and all n>=8 have unchanged
header length; their code bytes may differ only at n6. Wire bits are identical.

The six-size grammar/forward dispatch adds constant control and at most a
constant number of binary-register operations. Resumed Gamma parsing and n
reconstruction retain the paid O((log n)^2) BIT algorithm and O(log n) scratch
bound of Section18; every address/counter/shift/copy/branch is charged. No
scratch read or code lookup is a free word operation. Repeated component
header setup is still polynomial(d). Actual P remains the paid sum of raw
transforms, explicit input zero padding, field/header copying, construction
and erasure, totaling O(n log n) for BOTH servers. U,L remain
O(V poly(d)+poly(d))=O(n^a) by strict gamma<a; pointwise T and unchanged C
are O(n^a), and S is O(n) per server/combined. These are ALL SIX unchanged
AST envelopes for ONE actual scheme, with no cross-request amortization.

This is a finite header/probe improvement, no primary exponent reduction.
The exact17 formal inputs still match57's successful build/Audit receipts;
no new59 compile or machine-checked prefix/parser theorem is claimed. The
final encoding/parser/full-view comparison and operational links are WRITTEN.
Earlier field-helper tests remain historical, not a fresh header run.

## 20. ACTUAL compression of unused nested length leaves

This section supersedes Section19 ONLY in the nested size header grammar and
its forward decoder. Keep its six fixed n2..7 codewords EXACTLY. For n>=8
let L=bitlength(n), and define a prefix code C on the eligible inner lengths
{7} union {9,10,...}: C(7)=0011, C(9)=000100, and C(L)=Gamma(L) for L>=10.
The actual header is the STRICTLY shorter of Gamma(n) and
1 C(L) suffix(n), with ties selecting Gamma(n). For ineligible L use the
previous 1 Gamma(L) suffix(n) comparison; it is never strictly shorter.
Here suffix(n) omits n's leading1 and has exactly L-1 bits. The fixed small
codes take precedence. No other format bit or persistent metadata is added.

Universal prefix proof: the old eligible Gamma(7)=00111 shares a parent
0011 only with Gamma(6)=00110, whose alternate was never selected. Likewise
Gamma(9)=0001001 shares parent000100 only with Gamma(8)=0001000, whose
alternate was never selected. Thus replacing the two leaves by their
parents preserves prefix freeness on ALL eligible lengths. Gamma(L) for
L>=10 lies outside these two shortened leaves. The alternate L7 subtree
still begins10011; all alternate L>=9 subtrees still begin1000. Retained
Gamma(n) for n>=8 still begins000. These three subtrees are disjoint from
all Section19 small codewords and each other. Fixed-length n suffixes
within each uniquely parsed L are prefix-free. This proves unique honest
decode for the entire infinite legal n>=2 domain, not only tested sizes.

The honest forward parser keeps Section19's small-code dispatch and000
Gamma(n) continuation. In branch10011 the length is now KNOWN L7 without
reading an additional old Gamma suffix bit; read the six n suffix bits.
In branch1000 three inner leading zeros are already consumed. Continue
counting zeros to the delimiter. If the count is3, read TWO inner suffix
bits x,y: 00 completes C(9), giving L9 immediately; otherwise read the
third bit z and set L=2*(4+2*x+y)+z (the old L10..15 Gamma values). For
zero count>=4 read the usual Gamma suffix, giving L>=16. Then read exactly
L-1 n suffix bits. Every header bit is probed once, in increasing order,
with no replay, prefix cache or padding read. Reconstruction, byte packing
and physical header offsets remain unchanged. All finite dispatch constants
are part of one public uniform program, independent of DB/index/coins.

Let h19,h20 be old/new actual header lengths. Exactly n64..127 (L7) and
n256..511 (L9), totaling320 legal sizes, shorten by ONE bit. All other
codewords are byte-for-byte unchanged. Layout selection uses the SAME old
reference prices as Section19; component sizes/dimensions/bases, explicit
last-block zero padding, two-field encoding, raw tails, query coins and
ALL field/query/reply bits remain identical for the same DB/index/coins.
Only actual header metadata and its parser change. Temporary local-q
headers also use this codec and are discarded/erased after field copying,
with work charged. No old header remains in persistent state.

Each physical server's size is ceil8(payload_t+h20)<=ceil8(payload_t+h19),
so the combined size is nonincreasing. T19-T20=2(h19-h20) POINTWISE for
EVERY same DB/index/coin vector; worst probes are4K+r+2h20 and still
attainable by legal unit-per-component DBs. All transmitted bits C are
identical. Strict state saving occurs only when byte rounding permits;
for example n257 has server0 payload512+rawtail1, so its old16-bit header
requires536 bits, while new15-bit header requires528. Server1 is528 in
both. This example saves8 combined persistent bits and2 server probes,
with identical communication. No strict saving outside the two intervals
is claimed and no primary exponent improvement is claimed.

Perfect correctness for all n/DB/index/coins follows from unique honest
header parse and identical field/tail replies and reconstruction. Complete
one-server-view privacy follows from the SAME independent uniform product
queries with local target/dummy1 rules: state, new size parse, local trace
and reply are deterministic functions of public n, fixed DB and that
uniform query vector. Exactly two servers, one round, a stateless client,
no secret/correlated setup, private hint, nonuniform advice, computational
assumption or target-dependent mode remain. Every component is queried
and answered on every request. No target-dependent length is transmitted.

ALL SIX jointly uniform bounds apply to this ONE actual scheme. The two
finite inner-code replacements and forward dispatch add constant public
control. Bit comparisons, shifts, copies, address arithmetic, scratch
accesses, branches, final byte padding and erasure are charged; no free
word or persistent/public table lookup is used. Literal parsing and n
reconstruction remain O((log n)^2) bit operations and O(log n) scratch.
Planner/coefficients/tree traversal/inactive nodes/address complements,
query generation, full reply consumption and reconstruction keep their
paid polynomial(d) overhead. Repeated component headers cost polynomial(d).
Both-server preprocessing, including explicit zero padding, all raw
transforms, field/header copies, temporary states/tables and erasure,
remains O(n log n). S is O(n) per server AND combined; T and C are O(n^a);
U,L are O(V poly(d)+poly(d))=O(n^a) using the SAME strict gamma<a gap.
All six AST envelopes are unchanged. No inter-request amortization,
Python unit-cost argument, omitted lookup or uncharged setup is assumed.

The exact17 formal inputs are unchanged from Section17's successful
build/Audit receipts. No fresh60 Lean compile or formal codec theorem is
claimed; this universal encoding/parser/privacy/resource composition is
WRITTEN. Historical base-helper runs are not fresh60 evidence. The final
functional reference, independent same-request comparison and standalone
header tests are finite evidence, not substitutes for these universal
proofs or the paid bit algorithms.

## 21. ACTUAL closure of the remaining outer prefix branch

Retain Section20's inner-length codec and all six fixed small-size codes.
For n128..255 ONLY (L=bitlength(n)=8), replace Gamma(n) by SIX zeros
followed by n's seven-bit suffix. This13-bit code replaces the old15-bit
Gamma(n); every other n codeword remains EXACTLY Section20. Layout/field,
raw-tail, preprocessing inputs, query coins and all messages are unchanged.
The actual header_reference_plan/reference_filtered_stats now expose the
immediate Section20 parent. Nested historical old-price layout calculations
remain unchanged. guarded_plan/filtered_stats change only actual S/T metadata.

Universal prefix proof: in the outer000 subtree the ONLY retained Gamma(n)
lengths are L4,5,6 and8. L7 uses the alternate and ALL L>=9 use alternates.
Their respective Gamma prefixes are0001,00001,000001 and00000001. The
new L8 prefix000000 occupies a disjoint sibling of000001 and is disjoint
from0001/00001. Its128 suffixes all have exactly seven bits. Thus the new
finite branch is prefix-free internally, disjoint from all retained outer
branches, and disjoint from Section20's alternate10011/1000 subtrees and
six small leaves. This covers EVERY legal n>=2, not just finite tests.

The new parser retains every Section20 branch except outer000. After its
three zeros, it reads forward until a delimiter1 or a sixth total zero.
An earlier delimiter means ordinary Gamma(n) with L4/5/6, followed by L-1
suffix bits. On the sixth zero L8 is known immediately, without any
further delimiter; read exactly seven n suffix bits. The parser thus reads
all13 bits once, strictly forward. No old delimiter, cached prefix, replay,
byte padding bit or extra persistent size information is accessed. All
other sizes execute exactly the previous parsing grammar. Honest values,
header locations and logical field/raw-tail layout remain unchanged.

Let h20,h21 be old/new header lengths. Exactly128 sizes have h20-h21=2;
otherwise the difference is0. Each physical server has one global header,
read once, so EVERY same DB/index/coin execution saves exactly
2(h20-h21) persistent probes, hence4 probes for n128..255. Queries and
replies and therefore C are identical. Each physical persistent size is
ceil8(payload_t+h21)<=ceil8(payload_t+h20), so both and combined sizes
are nonincreasing; byte rounding can hide a saving. All field/tail payload
bits are identical. Temporary component headers use the same grammar,
are copied/discarded/erased with paid work, and do not persist as shadows.
Worst T remains4K+r+2h21, attained by the same legal unit-per-component DBs.

For every n/DB/index/coins, unique honest size decode and identical reply/
reconstruction bits prove perfect correctness. The same jointly uniform
independent component query vector and deterministic state/local-trace/
reply argument proves perfect complete one-server-view privacy. Every
component is queried/answered on every request with local target/dummy1
rules, so no target-dependent mode or length is added. There remain two
physical servers, one round, a stateless client, no secret/correlated setup,
private hint, computational assumption or n-dependent nonuniform advice.
This finite public grammar is part of one fixed uniform program.

ALL SIX joint uniform bounds hold for THIS SAME actual scheme. Explicit
bit comparisons, counters, shifts, copies, scratch accesses, addresses,
branches, header creation/packing, final byte padding and erasure are paid.
The finite sixth-zero dispatch is constant control. Parsing/reconstruction
remain O((log n)^2) bit operations and O(log n) scratch. The retained
planner, coefficient regeneration, raw traversal including inactive nodes,
address/complement maintenance, query generation, full reply consumption
and reconstruction retain polynomial(d) overhead. Component headers add
polynomial(d) work. Both-server setup includes input/last-block zero
padding, raw transforms, field/header copies and all temporary state/table
construction and erasure, totaling O(n log n). S is O(n) per server AND
combined; T,C are O(n^a); U,L are O(V poly(d)+poly(d))=O(n^a) using the
same strict gamma<a. No amortization across requests, free lookup/word
operation or Python timing bound is used. All six ASTs and exact a remain
unchanged; this is a finite probe/storage improvement, no primary reduction.

The17 formal input files still match Section17's successful build/Audit
receipts. No fresh61 Lean compile or formal codec theorem is claimed.
The codec, universal protocol/privacy composition and complete operational
six-bound accounting are WRITTEN. Separate final finite reference checks
are implementation evidence, not substitutes for these universal proofs;
historical base-helper tests are not fresh61 evidence.
