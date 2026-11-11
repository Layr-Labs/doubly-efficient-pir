# Fixed-F3 Fourier PIR with streaming Walsh preprocessing

This construction is based on the quadratic Fourier protocol in Henzinger and
Ragavan, *Doubly-Efficient Private Information Retrieval from Modular Forms*,
arXiv:2611.11859v1, Section 6. We give the algorithms and proof here without
using that theorem as an unproved premise. The qualification developed below
uses dyadic integer lifting to work over the fixed field F_3, including when
3 divides a factorial in the usual rational decoding polynomial. Thus field
records have two bits and storage is O(n), with simple constant-factor padding.
No n+1-bit storage claim, new probe exponent below the published entropy rate,
or novelty/priority claim is made. The exact entropy certificate and exponent-gap
accounting are carried forward from our earlier submission
79260245-44d9-4d99-b205-1c0826fb3b9c. All arguments needed for these claims are
included here; no prior-result reference is an acceptance premise.

Put a=81127812445913287/100000000000000000. The six proved worst-case envelopes
are T,C,U,L=O(n^a), S=O(n), P=O(n (log_2 n)^(11/10)). The index a is strictly above
H_2(1/4); its decimal is exactly 0.81127812445913287. A floating-point display
may round it, but the fraction is the mathematical claim.

## 1. Parameters, representations and basic algebra

For every n>=2 choose the smallest d>=2 with d=2 mod4 and N=2^d>=n. Write
l=(d-2)/4. Then N<16n and d=O(log n): if d>=6, minimality gives 2^(d-4)<n;
the d=2 case is immediate. Index the padded database by x in V=F_2^d, using
the ordinary d-bit representation of i-1 for the i-th requested database bit.
Set b_x=DB[x+1] for x<n and b_x=0 otherwise, viewed as elements of F_3.

Vector addition, inner products and exponents of -1 use F_2. Values, stored
records and sums of records use F_3. Each field record is two bits: 00 for0,
01 for1, 10 for2. Reading a record costs two bit probes. Indices and all
parameters are public. No setup key or private hint is used.

Define pi(x)=sum_j x_j in F_2, 1=(1,...,1), and

Q(x)=sum_{1<=j<=k<=d} x_j x_k,   B(x,y)=Q(x+y)+Q(x)+Q(y).

Expanding the quadratic gives

B(x,y)=x dot y+pi(x)pi(y)=x dot L(y),  L(y)=y+pi(y)1.

Since d is even, pi(1)=0 and L^2=I. Since d=2 mod4, Q(1)=1 and
B(x,1)=pi(x). Consequently Q(L(x))=Q(x). If w=|x| is an ordinary integer,
Q(x)=w(w+1)/2 mod2; its zero weights are precisely w=0 or3 mod4.

Define the offset set

W={w in V: |w|<=l} union {w in V: |w|>=d-l+1}.

The two parts are disjoint. Enumerate the first in increasing weight then
lexicographic order, followed by complements of vectors of weights0,...,l-1
in the same order. If l=0 the second part is empty. Its size is

V_d=sum_{j=0}^l binom(d,j)+sum_{j=0}^{l-1}binom(d,j)
   =sum_{j=0}^l binom(d+1,j).

All message lengths and this ordering are determined by n.

## 2. A dyadic decoder over the fixed field F_3

We first reason over Q, solely to prove an integer identity; the actual
algorithms use only F_3 and binary integers of polynomially many bits in d.
For a Boolean vector x of integer weight w, put s=w+(w mod2), and define

G_Q(x)=product_{j=1}^l (1-s/(4j)),

with empty product1. If Q(x)=0, then s=4k, where k=0 only at x=0 and
1<=k<=l at every other cone point. Hence G_Q(0)=1 and G_Q(x)=0 at every
nonzero cone point.

The apparent divisions by3,6,... cause no obstruction. Define an integer
H(w) as follows. If s=0 mod4, set H(0)=4^l and H(w)=0 for w>0. If s=2 mod4,
write s=4k+2 with k>=0 and set

H(w)=sum_{a=0}^{min(k,l)} (-1)^a 4^a binom(k,a) binom(2(l-a),l-a).       (1)

Then for every Boolean weight0<=w<=d,

H(w)=4^l G_Q(x).                                                     (2)

To prove (2) in the second case, use
G_Q=(-1)^l binom(k-1/2,l). The coefficient of z^l in
(1+z)^k(1+z)^(-1/2) gives the convolution of binom(k,a) and
binom(-1/2,l-a). The identity
binom(-1/2,b)=(-1)^b binom(2b,b)/4^b follows directly from the consecutive
coefficient ratio -(2b+1)/(2b+2), starting at b=0. Multiplying the convolution
by (-1)^l 4^l gives exactly (1). The formal binomial series multiplication
identity follows either by coefficient recurrence or by the ordinary binomial
identity, which is a polynomial identity in its top arguments for each fixed
coefficient. In the first case (2) follows from the roots just established.
Thus every value of G_Q has denominator a power of2, uniformly for all l.

For u in V define its rational Fourier coefficient

c_Q(u)=2^(-d) sum_{x in V} G_Q(x)(-1)^(u dot x).

These coefficients vanish outside W. Indeed, if X_j=(-1)^(x_j) and
Y=(-1)^pi(x), then s=(d+1-sum_j X_j-Y)/2. Therefore G_Q is a polynomial of
degree at most l in X_1,...,X_d,Y. Reduce X_j^2=Y^2=1. A monomial without Y
is a character of weight at most l. A monomial with Y is the complement of
a character of weight at most l-1. These are exactly the two allowed tails.
Character orthogonality on the Boolean cube proves the stated support claim.

By (2), the integer

D(u)=sum_{x in V} H(|x|)(-1)^(u dot x)

satisfies c_Q(u)=D(u)/(4^l 2^d). In particular, D(u)=0 as an INTEGER outside
W. Reduce these integers modulo3 and define

c(u)=D(u)*(4^l 2^d)^(-1) in F_3,   G(x)=H(|x|)*(4^l)^(-1) in F_3.

Both denominators are powers of2 and invertible in F_3. Finite Fourier
orthogonality, now over F_3, gives

G(x)=sum_{u in W} c(u)(-1)^(u dot x).

The cone values are still1 at zero and0 elsewhere. Since L is a bijection
preserving Q, we conclude for every x with Q(x)=0 that

sum_{u in W} c(u)(-1)^B(u,x) = G(L(x)) = 1 if x=0, and0 otherwise.      (3)

This establishes the decoder over characteristic3 for every dimension in the
family, without dividing by l! in F_3 or assuming 3>d.

## 3. Uniform generation of public decoding coefficients

The coefficients depend only on t=|u|. For0<=t,j<=d define the integer

K_j(t)=sum_h (-1)^h binom(t,h) binom(d-t,j-h),

where terms outside valid binomial ranges are zero. Counting x of weight j
by their overlap with a fixed u of weight t shows

c_t=(4^l 2^d)^(-1) sum_{j=0}^d H(j) K_j(t) in F_3.                   (4)

Compute Pascal's triangle through row d modulo3. Formula (1) computes all H(j)
modulo3 using O(d^2) constant-field operations. Generate the Krawtchouk rows
with a division-free recurrence, instead of separately evaluating every
binomial convolution. The starting row and the row-zero entries are

    K_j(0)=binom(d,j),       K_0(t)=1.

For t<d and j>=1 use

    K_j(t+1)=K_j(t)-K_(j-1)(t)-K_(j-1)(t+1).                         (4a)

Indeed P_t(X)=(1-X)^t(1+X)^(d-t) has coefficient K_j(t), and
(1+X)P_(t+1)=(1-X)P_t. Comparing coefficients proves (4a) as an integer
identity, so it remains valid modulo3 with no division. Section9's companion
also proves this identity and the exact connection to the decoder coefficients.

Maintain two arrays of d+1 field entries. At row t, form c_t by the dot
product in (4). If t<d, set the new row's entry0 to1, then scan j=1,...,d
in increasing order, using the old entries j,j-1 and the already computed
new entry j-1 in (4a). Exchange the array roles and continue. There are d^2
updates, and all d+1 dot products take O(d^2) operations in total. Thus the
whole coefficient generation, including Pascal and H, uses O(d^2) field
operations. All entries are reduced modulo3 throughout; the algorithm does
not perform unit-cost arithmetic on growing integer binomial coefficients.

The Pascal table uses O(d^2) field cells. It can be discarded after H and
the initial K row are prepared; subsequent rows require only two O(d)-cell
arrays, H and the output c. All indices have O(log(d+2)) bits. Allowing naive
binary index multiplication, loop control and explicit scratch addressing
conservatively bounds the entire generation by O(d^4) bit operations and
O(d^2) transient bits. No database is read. The client regenerates the
coefficients each request; no persistent client state or free lookup table
is assumed. This improves the previous cubic-field-operation method while
retaining the same declared pure-power client envelope.

## 4. The five algorithms

Preprocess. For t=0,1 construct the server-local table of F_3 records

F_t(x)=sum_{v in V} b_v (-1)^[Q(x+v)+t Q(v)].

Server t stores the N records F_t(x), each in the canonical two-bit format,
and at most O(d) public metadata. It discards the input database and every
other database-dependent setup array. Setup is deterministic.

To construct these tables efficiently, form A_t(v)=b_v(-1)^[(t+1)Q(v)] and
compute its unnormalized Walsh transform
Ahat_t(z)=sum_v A_t(v)(-1)^(z dot v) in F_3 by the ordinary butterfly algorithm.
Then write F_t(x)=(-1)^Q(x) Ahat_t(L(x)). The quadratic identity in Section1
proves this equality. Each butterfly maps two records (a,b) to (a+b,a-b).

Query. Convert i-1 to vector v_i in V, draw exactly d independent uniform bits
r, send q_0=r and q_1=r+v_i, and retain (r,v_i) only for this request. Each
query has exactly d bits.

Answer_t. For every u in W in the fixed order, read and return the two-bit
record F_t(q_t+u). Use combination iterators for weights0,...,l and then for
complements of weights0,...,l-1. Do not scan all N addresses and filter them.
The reply is exactly 2V_d bits, with implicit positions and no labels.

Reconstruct. Regenerate c_0,...,c_d from (1),(4), and parse a_t(u) as the returned
F_3 value. Compute in F_3

R=(1/2) sum_{u in W} c_|u| [
       (-1)^Q(r+v_i+u) a_0(u)
       +(-1)^[Q(r+u)+Q(v_i)] a_1(u) ].                              (5)

The inverse of2 is2 in F_3. Output the bit corresponding to R=0 or1; the
correctness proof ensures R is never2 on an honest execution. Retain nothing
between requests. There are no further messages or accesses to server data.

## 5. Perfect correctness

Expand (5) using the two table definitions, and fix one database coefficient
b_v. Write x=v+v_i. The difference of the two phase exponents multiplying b_v
is Q(x), by bilinearity of B and Q(a+b)=Q(a)+Q(b)+B(a,b). Thus their sum equals

a common sign times [1+(-1)^Q(x)].

More explicitly, the common sign is
(-1)^[Q(r+v_i)+Q(r+v)+B(u,x)]. This follows by expanding
Q(r+v_i+u)+Q(r+v+u) and cancelling the two Q(u) terms. The second exponent
differs from this by Q(v+v_i), as a direct expansion of its four quadratic
terms shows. Therefore R equals

sum_{v:Q(v+v_i)=0} b_v (-1)^[Q(r+v_i)+Q(r+v)]
                    sum_{u in W} c_|u| (-1)^B(u,v+v_i).

The factor1/2 cancels the value2 on this cone; all terms outside the cone
vanish. By (3), the inner sum is zero unless v=v_i, where it is1. The remaining
sign is (-1)^[2Q(r+v_i)]=1. Hence R=b_{v_i}=DB[i] for every database and index,
on every randomness branch. This also covers d=2,l=0, with its empty products
and one-offset replies. No failure probability or random-database assumption
is used.

## 6. Perfect one-server complete-view privacy

Fix n, DB and either server. Its entire local setup state is a deterministic
function of DB, independent of the later requested index. Its received query
is uniform on V: r is uniform and translation by any v_i is a bijection.
All addresses, probed bits, intermediate computations and outgoing bits are
deterministic functions of this fixed state and its uniform query. Their joint
distribution is therefore exactly the same for every i. This proves the full
view property, including the two-bit representation. The pair of queries can
reveal v_i, which is why the servers must not collude. There are no private
hints, computational assumptions, correlated setup secrets or online server
communication.

## 7. Exact rational entropy certificate and online envelope

Let gamma=log_2(4/3^(3/4))=2-(3/4)log_2 3. We prove gamma<a using only an exact
finite rational certificate. For0<z<1 and integer K>=1, integrate the finite
geometric expansion of 2/(1-z^2) to obtain

ln((1+z)/(1-z))=2 sum_{j=0}^{K-1} z^(2j+1)/(2j+1)+R_K(z),
0<R_K(z)<=2 z^(2K+1)/[(2K+1)(1-z^2)].

The remainder is 2 integral_0^z t^(2K)/(1-t^2) dt; replacing its denominator
by1-z^2 gives the bound. Put

ell=2 sum_{j=0}^{29} 1/[(2j+1)2^(2j+1)],
u=2 sum_{j=0}^{29} 1/[(2j+1)3^(2j+1)] + 2*9/[61*3^61*8].

Then ln3>ell>0 and 0<ln2<=u. Direct rational arithmetic gives

ell-(4/3)(2-a)u =
3252649940257512791935754416598813865415426444548326874882289339 /
579808004986900703431077351159803968955071515045438984070103040000000000000000000
>0.

This identity involves just the two explicitly specified finite sums and can
be checked by clearing denominators. Therefore log_2 3>ell/u>(4/3)(2-a),
proving gamma<a. Also0<gamma<1 by raising 1<4/3^(3/4)<2 to the fourth power.

For M=d+1 and l<=M/4, the binomial theorem gives

V_d=sum_{j=0}^l binom(M,j)
 <=3^(M/4) sum_{j=0}^M binom(M,j)3^(-j)
 =(4/3^(3/4))^M=2^(gamma(d+1))=O(n^gamma),

using N=2^d<16n. Let delta=a-gamma>0. For every fixed b>=0,
(log_2 n)^b=O(n^delta): with x=log_2 n and integer B>b, the exponential-series
term [delta ln(2) x]^B/B! lower-bounds 2^(delta x) and eventually dominates x^b.
Thus V_d d^2+d^4=O(n^a), and all online envelopes below follow jointly.
The constants and asymptotic thresholds can be extremely large because the
fixed gap is small. No practical finite-size constants, tight exponent or
constant-probe milestone are claimed.

## 8. Worst-case bit accounting and joint bounds

Use a uniform bit-addressed RAM with explicit binary addresses and ordinary
bit algorithms. Field operations on two-bit F_3 encodings are constant-size
Boolean circuits. Address generation, counters, loop control and copying are
charged; no arbitrary-precision arithmetic is unit cost.

Storage. Each server stores exactly2N table bits and O(d) metadata. Hence the
maximum S=2N+O(d)=O(n), and total storage is4N+O(d)=O(n). All other DB-dependent
state, including the original database, is discarded after setup. Public
coefficient generation is transient and independent of DB.

Preprocessing. Use the following streaming Walsh algorithm. Arrays hold N
records over F_3, each represented by two bits. For each of d stages, use a
source array A and a destination B, and perform, for j=0,...,N/2-1,

    B[2j]   = A[j] + A[j+N/2],
    B[2j+1] = A[j] - A[j+N/2],

then exchange the array roles. Every displayed field operation has its
constant-size Boolean implementation. The equations specify record indices;
the implementation below maintains bit addresses and performs each record
read/write as two separate bit-memory operations.

This stage transforms the first index bit and rotates it to the last index
position. After h stages, write a current index as (z,b), with d-h unprocessed
bits z followed by h processed frequency bits b. Its value is

    sum_{a in F_2^h} (-1)^(a dot b) f(a,z).

Initially h=0. Splitting the next input coordinate into its two possibilities
and taking their sum/difference gives the same formula for h+1, with output
index (z_without_first,b,new_frequency_bit). This proves the invariant by
induction. At h=d the resulting array is exactly the full Walsh transform,
in the original frequency-coordinate order. Thus these stages compute the
same two chirped transforms used to produce F_0 and F_1 in Section4.

Here are the bit costs of a uniform pointer implementation. A one-bit indirect
RAM load/store uses a named, maintained binary address register and reads or
writes one addressed bit. Creation, copying, digit access, arithmetic and
changes to those registers are charged explicitly. The register operand is
used directly for the memory operation. All register arithmetic is carried
out by bit algorithms; field records remain two-bit records.

Use O(1) address registers of w=d+O(1) bits. Their digits and loop counters
occupy a register file of O(d) bits. An individual digit access with a
computed digit position, a digit-position comparison, or a reset of that
O(log(d+2))-bit position variable costs O(log(d+2)) bit operations. This
conservative bound includes computing the digit's address in that small
register file. Incrementing a maintained w-bit binary address visits its
trailing ones and the following zero, with an overflow flag when appropriate.
If it visits k digits, its cost is O((k+1)log(d+2)), including digit indexing,
control and the position-variable reset. This is an explicit ripple-carry
procedure, not unit-cost word arithmetic.

In a monotone run of M increments of a w-bit counter, the total number of
digit visits is at most 2M+O(w): bit t changes at most M/2^t+1 times. The same
bound covers the single wrap of a fixed-width loop counter. Consequently a
run of M increments costs O((M+w)log(d+2)) bit operations. This aggregate
bound holds for the complete deterministic run, for every database. It is
not amortization over different PIR requests. PIRCounter formalizes the
LSB-first ripple update, overflow and value arithmetic and proves at most
2M+w digit visits (at most2M from zero). Its charged_run_bound proves
a run costs at most price*(3M+w), under the explicit hypothesis that each
update costs at most price*(visits+1). The RAM digit-indexing argument
above supplies price=O(log(d+2)); this link to machine operations remains
a written argument, rather than an assumption-free formal RAM theorem.

For one stage, initialize source pointers at the first bits of the two
contiguous halves, and a destination pointer at the first destination bit.
They respectively advance by N, N and 2N bit positions during the stage.
Each record's two source bits and four total destination bits are accessed
in that fixed order, incrementing the respective pointer after every bit.
A (d-1)-bit loop counter stops after its single overflow at N/2 iterations;
its carry flag supplies termination. Initializing the array bases/pointers
and exchanging roles costs O(d log(d+2)) per stage. The preceding digit-visit
bound therefore gives O((N+d)log(d+2)) bit operations per stage, including
all data reads/writes, pointer updates, loop control and field operations.
All d stages cost O(Nd log(d+2)), using N=2^d>=d.

Initialize the two chirped input arrays from the padded database by a single
scan. For each public index x, computing Q(x) by its d-bit prefix-parity scan
and testing the padding boundary costs O(d log(d+2)) with explicit digit
indexing. After each transform, produce F_t(x)=(-1)^Q(x) H_t(Lx) using the
idle array as destination. Forming Lx by copying/complementing d bits,
forming the source bit address with ripple-carry additions, computing Q(x),
and writing its two output bits cost O(d log(d+2)) per x. This final pass
may use arbitrary source addresses, which are constructed and charged afresh.
Both initialization and final conversion thus fit O(Nd log(d+2)).

The transforms use two O(N)-bit buffers; while constructing the second final
table, retain the first table as well. Clearing discarded buffers and the
original input by sequential bit writes fits the same bound. Public parameter
and pointer initialization costs polynomial(d) and is absorbed by the stated
exponential-in-d setup bound for sufficiently large d. Only the final two
server tables and O(d) public metadata persist. Coefficient generation remains
transient client work and is not required during setup.

It follows that total setup bit operations for both tables satisfy

    P=O(Nd log(d+2))
     =O(n log n loglog n)
     =O(n (log_2 n)^(11/10)).

For the last rational envelope use log(d+2)<=20*d^(1/10) for d>=2:
log x<=x^e/e for e>0, d+2<=2d and 2^(1/10)<=2 give this inequality.
Together with d=O(log n), it proves the declared bound. More generally the
same algorithm has P=O(n(log n)^(1+e)) for every fixed 0<e<=1; the
constant may depend on e, while the submitted envelope fixes e=1/10.
This strengthens the preceding n(log n)^(3/2) envelope without changing
the algorithm or claiming O(n log n). Transient setup memory is
O(N+poly(d)) bits.

Probes. Each reply entry uses exactly two data-memory bit reads per server.
There are no other persistent DB-dependent reads or writes online. Thus exact
total T=4V_d, and the proved envelope is O(n^a).

Communication. Two d-bit queries and two 2V_d-bit replies give exact
C=2d+4V_d=O(n^a). Public n determines all lengths; no per-query setup or labels
are sent. O(d) framing bits, if included, also fit.

Online servers. A combination iterator emits each required offset using at
most O(d^2) bit operations, including the mask and its counters. Complementing
a mask and producing q_t+u cost O(d^2) conservatively; the two data reads and
copying reply bits are charged. Parameter generation is polynomial in d and
fits a conservative total U=O(V_d d^2+d^4)=O(n^a). There is no scan of N
points. Transient buffered reply space is O(V_d+poly(d)) bits and is discarded.

Client. Generating r and the two queries costs poly(d). Coefficient generation
costs O(d^4) by Section3. Iterate W and consume both replies in order; compute
Q, weights, the two signs and constant-field accumulation at O(d^2) or less per
offset, allowing explicit scratch addressing. Total
L=O(V_d d^2+d^4)=O(n^a). Even charging all received bits and buffering them
fits this bound. Client memory is O(V_d+poly(d)) transient bits, with no state
between requests. Every operation bound is worst case on every randomness
branch; there is no amortization across requests.

For the same scheme and parameters, all six full upper envelopes are:

| Resource | Envelope | Exact polynomial growth index |
| --- | --- | --- |
| T, both servers' data-bit probes | n^a | a |
| S, maximum persistent bits per server | n | 1 |
| C, all communication bits | n^a | a |
| P, total setup bit operations | n (log_2 n)^(11/10) | 1 |
| U, both servers' online bit operations | n^a | a |
| L, client bit operations | n^a | a |

Each row denotes a Big-O bound for all sufficiently large n; correctness and
privacy hold for every n>=2. Since a<9/10, all online and communication caps
hold. S is within n log^2 n and P within n^3 polylog n. For n^r(log n)^s the
specified limsup growth index is r, using log log n/log n ->0. Atomic acceptance
of all six original claims is required for the score a. Relative to our earlier
finite-difference submission, this construction improves the full S and P
bounds while keeping the same exact declared probe index; it makes no claim
of improving that primary index beyond the entropy certificate already used.

## 9. Companion Lean proof and its scope

The files in formal/ give a checked algebraic companion to Sections1--7
and to the streaming stage correctness argument in Section8.
The pinned project and exact theorem mapping are documented in formal.md.
PIRReduction.concrete_tail_protocol_correct proves reconstruction from only W
for every l>=0, every F_3 database on F_2^(4l+2), every target and every mask.
Its hypotheses do not assume Fourier support or a cone-kernel identity: those
are proved from the explicit integer lift in the preceding modules.
PIRReduction.complete_view_independent proves equality of complete-view
preimage counts for every deterministic local-view function under uniform
query shifts. PIRFormal.entropy_below_rational checks the strict logarithmic
inequality for the same rational a. The antidiagonal lift in the formal code
is proved equal to the finite sum in Section3.

PIRVolume.offsets_card_bound injects the actual W into a Hamming ball in
one more dimension and bounds |W| by V_d. PIRGrowth proves the weighted
binomial bound, the least block-count padding rule, d=O(log n), and absorption
of every fixed logarithmic power using the strict entropy gap. PIRResources
then proves Big-O bounds for the actual probe-count expression 4|W|, the
communication expression 4|W|+2d, and the storage/setup and polynomial-work
expressions specified in formal.md. streaming_setup_fixed_slack proves the
setup expression has the stated logarithmic envelope for each fixed 0<e<=1,
including the submitted e=1/10. The declared primary exponent remains a.

PIRStreaming.stages_invariant proves the recursive partial Walsh identity.
Its final_transform_physical_order proves the full transform after d passes;
flat_source_addresses and flat_destination_addresses prove the source and
destination address formulas of the streaming layout. The nested-bit/list
representation, reversal convention and exact theorem mapping are given in
formal.md. This adds checked streaming correctness evidence without changing
any declared resource envelope.

PIRKrawtchouk proves the signed weight-shell identity, the exact binomial
K_j(t) formula, and its use for the actual field-decoder coefficients in (4).
kernel_step and nextRow_field_spec check the division-free recurrence (4a)
over the integers and F3. Its mathematical row function does not certify
the two-array implementation's memory accesses or bit-operation count.

These facts support the written proof; they do not replace Section8's bit
RAM semantics or the link between the algorithms and their operation counts.
Streaming Walsh implementation cost, coefficient-generator bit cost, iterator
cost and transient representation charges remain written arguments. The
formal evaluator's full Fourier sums are mathematical definitions; the
implemented client uses Section3's Krawtchouk algorithm. The proof-only
verifier plan remains empty. The reported local Lean build is supplementary
execution, not a hosted candidate experiment or a configured provider
judgment. The preprocessing envelope is tightened to n(log n)^(11/10);
the other five numeric envelopes and the exact probe index are unchanged.
