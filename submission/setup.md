Actual final padded-block planner and paid padding/copy/erasure are specified in Section17 below; earlier setup supplies component routines.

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
