# Fixed-F3 Fourier PIR with packed ternary group reads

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

Sections1--8 establish a base-cube construction, including its exact addresses
and online implementation. Section9 defines the submitted construction on the
original database using their tables and traversals on public blocks chosen
only from its length, with zero-coefficient callbacks omitted from the replies. The final subsection
of Section9 specifies its redundant ternary group storage and packed reads;
all six declared claims refer to that final physical implementation.
The per-block base cube may be fully padded with zeros, including a block with
only one original bit: it is an instance on a full 4*16^j-bit input and uses
the proved base-cube algorithms at that capacity.

Put a=81127812445913287/100000000000000000. The six proved worst-case envelopes
are T,C,U,L=O(n^a), S=O(n), P=O(n (log_2 n)^(11/10)). The index a is strictly above
H_2(1/4); its decimal is exactly 0.81127812445913287. A floating-point display
may round it, but the fraction is the mathematical claim. The online algorithms
below enumerate the same offsets by a subset tree, keep their query addresses
in maintained registers, and update both client quadratic signs after each
single-bit change. Writing b=ceil(log_2(d+2)), their finer worst-case work is
U,L=O(V_d b^2+d^4), improving the preceding V_d d^2+d^4 implementation.
For the final scheme write R for the sum of the selected blocks' raw tail
volumes, E for the sum of their active reply counts, and d for the root
dimension. Section9 chooses blocks by their exact active prices, proves
E<=V_d and R<=(16L+1)V_d, and charges
U,L=O(R*ceil(log2(d+2))^2+d^5). Its unpacked-reference probes 4E never exceed the
preceding zero-filtered raw-volume planner's count. Communication, storage
and traversal work can increase at particular lengths; their six envelopes
remain jointly valid. The final packed execution uses T=2 sum_b p_(h_b)<=4E, where p_h is the
per-server group-read price below. It retains the same block plan, queries
and replies, but increases persistent storage from2 to16 bits per local
input coordinate. The primary index remains a.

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

The two parts are disjoint. Use Section8's depth-first increasing-insertion
subset-tree order for sizes at most l, followed by complements in that same
tree order for sizes at most l-1. If l=0 the second pass is absent. The
children at each node are visited in increasing coordinate order. Its size is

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
identity, so it remains valid modulo3 with no division. Section10's companion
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

Answer_t. Use the depth-first subset traversal specified in Section8, first
for subsets of size at most l starting at u=0, and, when l>0, for complements
of subsets of size at most l-1 starting at u=1^d. At every emitted node read
and return the two-bit record F_t(q_t+u). The same traversal order is used by
both servers and the client. The reply is exactly 2V_d bits, with implicit
positions and no labels. Addresses are maintained during the traversal; no
scan of all N addresses or regeneration of a full mask at each node occurs.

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
Since b=O(d), V_d b^2+d^4=O(V_d d^2+d^4)=O(n^a), and all online
envelopes below follow jointly.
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

Online subset traversal. Fix d and a maximum subset size k. Use a shared
mutable subset mask S, its maintained query address A=q+u, a depth counter h,
and a stack of at most k+1 frames containing O(b)-bit loop indices. Initially
S is empty and h=0. The following uniform recursive procedure defines the
order; it is implemented by the explicit bounded stack, without copying S
or A into frames:

    Visit(start):
        emit the record at the current address A
        if h < k:
            for j = start,...,d-1:
                flip bit j of the shared mask and address
                h := h+1
                Visit(j+1)
                h := h-1
                flip bit j of the shared mask and address back

On the low pass take k=l, u=S and A=q. On the high pass, present only if l>0,
take k=l-1, u=1^d+S and initialize A=q+1^d. In the latter pass a newly added
element of S removes a one from u; the same one-bit address toggle applies.
Each pass resets its mask, stack and root registers with O(poly(d)) work.
Every callback emits its current subset, including internal tree nodes and
the empty root; it is not a leaf-only traversal.

The children of S are exactly S union {j}, where j exceeds every element of
S and |S|<k. Every nonempty subset of size at most k has a unique such parent,
obtained by deleting its largest element. Repeated deletion reaches the empty
root. Consequently the traversal emits every subset of size at most k once,
has B_d(k)=sum_{j=0}^k binom(d,j) nodes and B_d(k)-1 edges, and toggles a bit
exactly twice per edge. This is a direct output-size count; there are no long
unary paths that contribute additional visits without emissions. Every loop
iteration corresponds to an edge, and each eligible node contributes one
final loop test, so loop tests, calls, returns and callbacks are O(B_d(k)).
The two passes produce W without overlap and have exactly V_d nodes in total.
PIRTraversal checks the parent identities, membership and cardinality of this
subset tree, its edge count, and the mask/address insertion identity.

Here is the explicit bit accounting. The maintained-register RAM convention
already specified for setup also applies online: the binary address register
is reused as the operand of a one-bit load/store, and its creation, copying,
digit selection and updates are charged. It is never a free newly supplied
address. The d-bit query address and mask are initialized once per pass;
thereafter an edge changes only their digit j. A computed digit position and
its address in the O(poly(d))-bit scratch register file have O(b) bits. Read,
compare, increment, save or restore a b-bit loop index by elementary bit
algorithms, charging O(b) work to select each bit, for O(b^2) per stack or
index operation. Frames contain indices only, with O(db) total stack bits.
Thus all control, per-edge changes and callback scratch indexing cost
O(B_d(k) b^2+poly(d)) per pass. This bound deliberately allows bit-by-bit
copies of stack indices and does not use unit-cost word arithmetic.

The record address A is not treated as a one-probe field-word lookup. Keep
a maintained (d+1)-bit data-address register D=2A with low bit zero. An edge
toggling digit j of A toggles digit j+1 of D. At a callback read the bit at D,
set its low bit to one and read the second bit, then restore that low bit to
zero. These are exactly the two persistent bit addresses 2A and 2A+1. Creating
D is charged once per pass and each subsequent digit change is charged.
Each callback thus makes exactly two persistent data-bit reads for its two-bit
F_3 record and appends two bits to the reply. Use a maintained binary output
cursor of width O(d), since V_d<=2^d. Over one complete response its monotone
increments cost O((V_d+d)b) by the ripple-counter bound above, including
computed digit positions and resets. Initialization and copying are charged.
This aggregate bound is inside each deterministic request on every branch;
it is not averaging over databases, masks or requests. No other persistent
DB-dependent locations are accessed online. Total server work, including
parameter generation, root construction, address and stack operations,
record reads, response formation and cursor updates, therefore satisfies

    U=O(V_d b^2+d^4)=O(n^a).

Client. Regenerate the coefficients as in Section3, at O(d^4) bit cost, then
run the same two subset passes and consume the two replies in that order.
Instead of evaluating Q afresh at every offset, keep the d-bit vectors
x_0=r+v_i+u and x_1=r+u and cache (parity(x_t),Q(x_t)) for each. At each pass
root, initialize the vectors and caches by direct O(poly(d)) bit algorithms.
If an edge toggles coordinate j of either current vector x, read its old
bit x_j and update, over F_2,

    p_new=p+1,       Q_new=Q_old+p+x_j+1,

then flip that vector bit. Polarization gives this formula because
Q(e_j)=parity(e_j)=1 and B(x,e_j)=x_j+parity(x). The same rule handles the
return toggle, using the then-current bit. Thus both cached signs used in
(5) always equal the displayed quadratic values. PIRTraversal proves these
identities and the two-toggle restoration of the cache. The table lookup
c_|u| uses |u|=h in the low pass and |u|=d-h in the high pass, with O(b)-bit
index arithmetic; it costs O(b^2) conservatively. Fixed-field sign selection,
addition, multiplication and accumulation cost O(1) further bit operations.
The extra constant sign Q(v_i) is computed once per request.

All cached vector-bit accesses, stack control and coefficient accesses fit
O(b^2) per edge/callback. Maintain the two sequential reply cursors just like
the server output cursors, charging O((V_d+d)b) for their complete within-request
runs and charging every received bit. Finally output the resulting bit and
discard all request state. Including query generation, cache initialization,
coefficient generation and reconstruction gives

    L=O(V_d b^2+d^4)=O(n^a).

Server and client transient storage, including buffered replies, maintained
addresses, caches and the subset stack, is O(V_d+poly(d)) bits and is discarded.
The stack is request-local, not persistent preprocessing state. Bounds on
U and L hold for every database, index and randomness branch. Probe count,
communication, persistent storage and setup bounds are as established above.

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

## 9. Final protocol: active-price public block selection

This section first defines the retained logical tables, active-price plan
and filtered query/reply contents using the unpacked reference representation.
Its last subsection replaces the physical storage and execution by redundant
ternary group packs. That last subsection defines the final implementation
for all six claims, including its actual probe, storage and setup counts.
Sections1--8 supply its logical tables, coefficients and traversal identities.
Let c_j=4*16^j, d_j=4j+2, v_j=sum_{w=0}^j binom(4j+3,w). Choose the least L
with c_L>=n, put d=4L+2, so c_L<16n. Before planning, generate the actual
normalized F3 coefficients c_(j,w) of Section3 for EVERY candidate level
0<=j<=L. Define the nonnegative integer active price

    e_j = sum_{w=0}^{d_j} binom(d_j,w)
          * indicator[(w<=j or w>=d_j-j+1) and c_(j,w)!=0 in F3].

PIRPruned proves these are the actual coefficients by weight, that e_j is
exactly the active-offset cardinality, and e_j<=v_j. These are computed
public quantities, not a supplied oracle. Their full generation cost is
charged in setup and in each participant's computation on EVERY request.

For an arbitrary nonnegative integer price function p define cost_p(B) as
the sum of p_h over the list B, with multiplicity. The following uniform
planner compares exact integers and chooses the parent on a tie:

    A_p(j,0) = []
    A_p(0,m) = [0]                   if 1<=m<=4
    for j>=1 and m>0:
        a = floor(m/c_(j-1)); r = m mod c_(j-1)
        B = repeat(a,j-1) concatenated with A_p(j-1,r)
        A_p(j,m) = [j]               if p_j <= cost_p(B)
                     B              otherwise

Only the single remainder recurses; the repeated full children remain
unsplit base cubes. The submitted list is A=A_e(L,n), with K entries.
The previous zero-filtered construction instead used A_v(L,n). All choices
are public functions of n and use no data or query coins.

For every price p and 0<=m<=c_j, induction proves

    cost_p(A_p(j,m)) <= p_j,
    m <= cells(A_p(j,m)) <= c_j,     cells(B)=sum_{h in B} c_h,
    every h in A_p(j,m) satisfies h<=j,
    length(A_p(j,m)) <=16j+1,
    A_p(j,m) is nonincreasing.

For the split option, capacity is a*c_(j-1)+cells(A_p(j-1,r)), at least m.
If r=0 it equals m; otherwise a<=15 and it is at most 16*c_(j-1)=c_j.
There are at most16 full children and one recursive remainder, giving the
length bound; all their levels are <=j-1 and in descending order. The parent
satisfies the same structural properties. Taking the minimum gives the cost
bound and exact minimum recurrence, regardless of price monotonicity.

There is also a useful comparison for ANY two prices p,q:

    cost_p(A_p(j,m)) <= cost_p(A_q(j,m)).

Induct on j. If the q-planner chooses its parent, the left side is at most
p_j. If it chooses its split, the p-planner's minimum is at most
 a*p_(j-1)+cost_p(A_p(j-1,r)); apply induction to the remainder. Base and empty
cases are identical. Consequently the new active count E=cost_e(A) never
exceeds the previous actual count cost_e(A_v(L,n)). This comparison is about
this specified recursion, not optimality over arbitrary partitions.

Write R=cost_v(A) for raw traversal volume. It need NOT be <=v_L. Since v_j
is nondecreasing (termwise binomial monotonicity and range inclusion), the
level and length bounds instead give

    E<=e_L<=v_L,     E<=R,     R<=K*v_L<=(16L+1)*v_L.

PIRPricedBlocks checks the generic planner, both-price comparison, all five
structural bounds, raw bound and their active-price instantiation. Its
plan_volume theorem identifies A_v exactly with the retained PIRBlocks.plan.

Reference storage and preprocessing. For each b let N_b=c_(h_b), d_b=4h_b+2 and let
p_b=sum_{a<b} N_a. Define the fully padded local database on its N_b coordinates
by DB_b[x]=DB[p_b+x] when p_b+x<n, and zero otherwise, using zero-based original
indices in this section. The intervals [p_b,p_b+N_b) partition [0,cells(A)),
which contains [0,n). Every original bit belongs to a unique block. This
also defines any wholly padded block unambiguously. Each physical server t
computes the base table F_(t,b) for every block and concatenates its two-bit
records in public block order. It discards all input databases and temporary
transform arrays. Parameters are public; the layout can be recomputed from n,
so no stored list or precomputed volume oracle is needed online. At most
O(d) public header bits for n and the root parameters are retained.

The physical table has exactly 2*cells(A) bits per server, no alignment gaps.
Indeed the levels are nonincreasing, so every earlier capacity N_a is a
multiple of N_b. Thus p_b is a multiple of N_b and its bit base 2p_b is a
multiple of 2N_b=2^(d_b+1). PIRPricedBlocks checks the capacity divisibility, sorted
prefix alignment, bit-address alignment and the last power-of-two identity.
A block's local record address x has absolute bit addresses 2p_b+2x and
2p_b+2x+1. Build that absolute maintained register once per block, with the
fixed high prefix for 2p_b and its d_b+1 low local bits. Changing local query
coordinate j toggles digit j+1 of the absolute register. Its high prefix
never changes and no full addition is needed at each callback. The two actual
bit reads and low-bit restoration are exactly as in Section8.

Queries. The public layout determines all message boundaries. Convert the requested one-based user index to its zero-based value i<n,
then find the unique block b* with p_(b*)<=i<p_(b*)+N_(b*).
For each b independently draw d_b fresh uniform bits r_b. Set z_b=i-p_b when
b=b*, and z_b=0 otherwise, interpreted as a d_b-bit vector. The two physical
query messages are the concatenations of (r_b)_b and (r_b+z_b)_b respectively.
Use independent masks for all blocks; reusing one mask across blocks is not
the algorithm. Both physical servers traverse every selected block, using that
block's same depth-first low/high tree from Section8. At a callback for offset
u they read and append the field record only if the actual public coefficient
c_(h_b,|u|) is nonzero in F_3. At a zero coefficient they make no data probe,
append no bits and leave the output cursor unchanged. They still execute all
edge toggles and traversal control, including children of zero-coefficient
nodes. They concatenate these filtered replies in public block order and
are not told b* or i.

Public filtering and lengths. Before processing replies, both servers and
the client regenerate the coefficient tables for ALL candidate levels 0..L
before planning, using the same exact fixed-field generator in Section3. These tables
are request-local scratch, not persistent state or free public advice. For a
level h put d_h=4h+2 and define

    W*_h = {u in W_h : c_(h,|u|) !=0 in F_3},
    e_h = sum_{w=0}^{d_h} binom(d_h,w)
          * indicator[(w<=h or w>=d_h-h+1) and c_(h,w)!=0].

Symmetry and the signed-shell identity of Section3 prove that c_(h,w) is the
actual normalized coefficient for every vector of weight w. Hence e_h=|W*_h|,
and 0<=e_h<=v_h. Each participant computes e_h from its regenerated table and
binomial row, so all reply boundaries and filtered positions are implicit from
n. No extra length labels are transmitted. The predicate is not a test of a
DB-dependent table value: it is computed before any such record is read.
PIRPruned.coefficient_by_weight and active_card check the coefficient identity
and this exact shell-count formula over F_3, including its normalization.

Reconstruction. The client consumes all received bits and uses only block b*'s
two filtered replies in the base reconstruction sum. It uses the already
regenerated coefficient table for that level, initializes its two sign caches
and follows the raw subset-tree order. At a zero coefficient it consumes no
reply slot; at a nonzero coefficient it consumes the next two field records
and adds their weighted summand. Cache and address updates are performed on
every edge. The other blocks' reply bits are consumed and discarded using
their computed lengths. Output that block's result and discard every table
and all other request state. There are still two servers, one query message
to each, one reply message from each, and no other round or communication.

Perfect correctness. DB_(b*)[i-p_(b*)] is precisely the original bit DB[i].
The base-cube correctness identity holds for every fully padded local database,
all local indices and all masks, including d_b=2. Deleting terms whose factor
c_(h_b,|u|) is zero in F_3 leaves that sum unchanged, independently of both
returned table values. The remaining records are exactly the filtered replies,
with their original signs and order; caches are updated even at omitted nodes.
PIRPruned.recover_filter and concrete_pruned_correct check this equality and
correctness for every local database, mask and index. Apply it to b* to obtain
that original bit. Neither the dummy indices in other blocks nor the public partition
can alter its table or reconstruction sum. This proves correctness for every
original database, index and randomness branch without an error probability.

Perfect complete-view privacy. Fix either physical server and the original
DB. Its full setup state consists of the concatenated tables and public
parameters and is independent of the later index. Flatten all block masks
into a vector of q=sum_b d_b bits. Their independence makes that whole vector
uniform. Server0 receives it directly; server1 receives its translation by the
fixed, possibly index-dependent concatenation of the z_b. Translation is a
bijection of F_2^q. Consequently the joint distribution of all of one physical
server's block queries is uniform and independent of i, including the identity
of b*. All of that server's regenerated public coefficient tables, omitted callbacks,
addresses, probed bits, traversal state, intermediate work and output are
deterministic functions of public n, this fixed state and its whole query
bundle. The omission predicate and all reply lengths are independent of the
requested index and of the random masks. Their complete joint view is therefore independent of i. This
argument protects against a physical server seeing all of its blocks together;
separate privacy claims for individual virtual instances would not suffice.
There is no private client hint, secret setup correlation or computational
assumption. The generic uniform-translation view count already proved in
PIRQuadratic applies with dimension q; the padding/layout composition itself
is described and justified here.

Uniform public computation. All candidate levels 0..L have dimension <=d.
Use Section3's division-free Krawtchouk row scan and Pascal arrays to generate
each coefficient table, conservatively O(d^4) bit operations per level, hence
O(d^5) total. Generate binomial shell counts and active prices with O(d)-bit
integer sums: all counts are at most2^d. Scratch indices have O(log(d+2))
bits in a polynomial-size workspace, and their access/copy costs are included.
The O(d^2) field coefficients and O(d) prices are request-local scratch.
No exponential Fourier evaluator, persistent price/coefficient table or free
public preprocessing service is used. The same complete generation is paid
in setup and by both servers and the client on every request, even for
candidate levels not ultimately selected. Discard scratch after each use.

Capacities are powers of two; compute the one remainder path, at most16 full
children per level, exact shifts/divisions, comparisons, partial costs and
selected list using O(d)-bit elementary arithmetic. Carry each recursive
cost/list once, rather than repeatedly expanding its formula. With O(d)
levels and O(poly(d)) scratch this bookkeeping costs O(d^4), within the
O(d^5) public generation budget. All participants recompute the same list
from n. Computing prefixes and message boundaries fits this budget too.

Unpacked reference resource bounds. There are exactly two data bits read for each
active record on each physical server, and no other DB-dependent persistent
online accesses. Therefore

    T(n)=4E <=4*cost_e(A_v(L,n)) <=4v_L = O(n^a).

This never increases actual data-bit probes relative to the previous
zero-filtered raw-volume planner. It can strictly decrease them: at n=8449,
the previous list is eight level2 blocks, four level1 blocks and one level0
block, with active count569. The new list is [3], with active count560.
Thus T falls from2276 to2240. PIRPricedBlocks.active_plan_example checks the
560-versus569 counts in the Lean kernel. The normalized prices at levels
0,1,2,3 are1,8,67,560. No smaller asymptotic probe index follows from these
finite improvements.

The query length to one physical server is q=sum_b d_b<=K*d=O(d^2).
Both filtered replies together have4E bits, so

    C(n)=2q+4E=O(d^2+v_L)=O(n^a).

Although T never increases, q and C can increase because the chosen list can
change. For example at n=137621 the previous list [4] has E=5036,q=18,
C=20180; the new list has eight level3, six level2, six level1 and six level0
blocks, E=4936,q=220,C=20184. Its raw volume is5064>v_4=5036.
This illustrates why neither pointwise communication improvement nor the
old raw-volume bound is assumed in the new resource proof.

Unpacked reference storage per physical server is 2*cells(A)+O(d)<=2*c_L+O(d)=O(n).
Total storage across both servers is twice this quantity. All tables, headers,
input disposal and temporary arrays are accounted for; no copies of the original
DB survive setup. Preprocessing runs the retained chirped transforms separately
for each block. Since d_b<=d, their total bit work is at most a fixed constant
times cells(A)*d*log(d+2), plus O(d^5) public coefficient/price generation and planning.
Input slicing, zero padding, aligned-base construction and inter-block control
are included in this bound. With c_L<16n and d=O(log n), this is
O(n log n loglog n+d^5)=O(n(log_2 n)^(11/10)); the additive fixed logarithmic
power is O(n) by the same exponential-series domination used in Section7.
The loglog absorption and constant choices are as in Section8. All setup,
public parameter generation and work by both servers are charged.

For online server work use the maintained aligned addresses and subset stacks
in each block. The root register file, absolute prefixes, all query components
and cursor widths occupy O(poly(d)) request-local bits; computing and copying
all of them costs at most O(K*d^2)=O(d^3), within O(d^4). On each block edge,
only its local low address digit changes; digit addressing and index-word work
cost O(ceil(log2(d+2))^2), using the root d to bound the scratch-file address
length. Every raw callback checks its already generated coefficient in transient
scratch; that indexed two-bit test fits the same per-node bound. Keep a monotone
output cursor over the complete filtered reply. Its width is O(d), since
E<=v_L<=2^d. The within-request ripple estimate charges
O((E+d)log(d+2)) for its increments. Traversal still visits all R raw nodes,
not merely the E emitted nodes. Public planning costs O(d^4), and regenerating
all coefficient tables costs O(d^5), yielding

    U(n)=O(R*ceil(log2(d+2))^2+d^5)=O(n^a).

For the client, public planning, locating b*, generating q=O(d^2) independent
coins and the query bundles, and initializing other retained request state
fit O(d^4). Regenerating all required coefficient tables and filtered lengths
costs O(d^5) as charged above. Reconstruct only the target block by walking its
raw tree and updating its caches, consuming field records only at nonzero
coefficients. Consume every bit of all other filtered replies too, using the
complete monotone response cursors at O((E+d)log(d+2)) work. Therefore

    L(n)=O(R*ceil(log2(d+2))^2+d^5)=O(n^a).

Here R<=(16L+1)*v_L=O(d*v_L). The extra factor d in raw work is
essential; R need not be at most the root volume. Since ceil(log2(d+2))=O(d),
the total work is bounded by a fixed constant times v_L*d^3+d^5. Apply
PIRGrowth.dimension_polynomial_absorbed with b=3 and
PIRGrowth.pure_dimension_polynomial with b=5, using the strict entropy gap
gamma<a. It absorbs every fixed polynomial in d, proving both complete
online envelopes jointly. Storage, setup and online work can increase at
particular lengths. At n=8449 the new table capacity is16384 versus8452
previously; both are within c_L<16n. No pointwise bound for these resources
relative to the predecessor is asserted. No bound proportional only to E for
the raw traversal work is claimed.

All parameter, stack, input/output, address and coefficient operations are
uniform and worst-case on every randomness branch; the counter aggregate is
within each complete request. Transient space on either side is
O(R+poly(d)) bits and is discarded. The exact declared six envelopes in
bounds.json are jointly valid for this one public-block protocol: T,C,U,L=n^a,
S=n, P=n(log_2 n)^(11/10). Their growth indices and admission caps are exactly
as computed in Section8. No constant-probe guarantee or smaller primary index
is inferred from the smaller actual counts at some lengths.

### Final physical implementation: redundant ternary group packs

Keep EXACTLY the active-price list A=A_e(L,n) above, its original-index
intervals, independent masks and logical filtered replies. The change here
is a storage representation and deterministic grouping of those replies.
All formulas earlier in this section using two unpacked bits per record
are reference counts; the final actual probe/storage counts are below.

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

Exact ternary decoding and this offset bijection prove the final replies
contain exactly the logical values used in the proved reconstruction.
PIRPacked.grouped_sum checks regrouping a field sum over arbitrary finite
groups. Commutativity makes the weighted reconstruction unchanged, proving
perfect correctness for every original database, index and mask. The complete
query bundles and index-independent setup remain as above. The new packed
addresses, pack choices, bits read, decoded values and work are deterministic
functions of that server's fixed state, public parameters and its whole query.
Therefore the same uniform-bundle argument proves perfect complete-view
privacy for the final physical implementation, including all redundant state.

Final exact probe formula. Let A_h(w) be1 if that weight is in the two tails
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
The mathematical p_h formula is not a runtime price oracle: the final planner
still uses e_h, and computes all coefficients and active prices as already
charged. At each visited group, X is computed with four constant-size tests.

On the unchanged list A, the final total actual probes and communication are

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

The final persistent storage is16*cells(A)+O(d) bits per physical server;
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
Thus final U,L=O(R*ceil(log2(d+2))^2+d^5)=O(n^a), including both server work,
client cache updates, all public computation and every transmitted bit. The
existing R<=(16L+1)v_L and dimension-polynomial lemmas apply unchanged.
All six numeric envelopes remain jointly valid for this final implementation.
The code and grouping theorems do not assert a compiled bit-RAM interpreter;
the maintained-register execution and its bit-cost link are written here.

## 10. Companion Lean proof and its scope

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
then proves Big-O bounds for the unpacked base-cube probe expression 4|W|, the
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
Streaming Walsh implementation cost, coefficient-generator bit cost, subset-stack
cost and transient representation charges remain written arguments. The
formal evaluator's full Fourier sums are mathematical definitions; the
implemented client uses Section3's Krawtchouk algorithm. The proof-only
verifier plan remains empty. The reported local Lean build is supplementary
execution, not a hosted candidate experiment or a configured provider
judgment. The preprocessing envelope remains n(log n)^(11/10); all six
numeric envelopes and the exact probe index are retained.

The online traversal additionally has checked subset-parent reconstruction and
uniqueness, the binomial node count and twice-per-edge toggle bound, mask/address
updates, and the cached parity/quadratic update and restoration identities in
PIRTraversal. The depth-first stack implementation, callback/control count,
maintained-register bit-cost model and I/O cursor accounting are written
arguments above; the new module is not a formal bit-RAM interpreter. The
numeric online envelopes still follow from the already checked polynomial
work surrogate since b=O(d).

PIRBlocks checks the exact public planner, its cost bound and minimum recurrence,
coverage and upper capacity, level/length/query-bit bounds, descending order,
prefix bit alignment and power-of-two block size. The checked examples include
n=5 and n=65. The original-index slicing, target-block selection, physical-server
composition, generation-cost accounting and final resource bounds remain the
complete written arguments in Section9. The per-block algebra and cached
traversal are the earlier checked components, rather than a formal bit-RAM
execution of the entire composed scheme.

PIRPruned identifies the actual normalized field coefficient by Hamming weight,
proves equality of full and zero-filtered reconstruction, and proves correctness
for all local inputs and masks using only the active offsets. Its shell-fiber
count gives the exact activePrice, activePrice_le_volume and activeCost_le_cost
bound every selected list, and selected_active_bound connects it to the root
volume. The level3 and full-cube closed examples check560 active versus576 raw
records. Their finite calculation uses kernel reduction (`decide +kernel`),
not native_decide, an external solver or a trusted compiler evaluation. The
request-local coefficient generator, filtered callback execution, bit-costs
and physical block composition remain the written arguments in Section9.

PIRPricedBlocks generalizes all planner structure to arbitrary prices, proves
plan_comparison against a second price policy, and instantiates the actual
activePrice. raw_plan_bound includes the necessary factor16L+1. Its closed
8449-bit example is kernel checked. Price computation, composition and
bit-operation accounting remain the explicit written algorithms above.

PIRPacked adds exact five/seven-bit ternary-code bounds and decoding,
per-group and aggregate probe comparisons, grouped cardinality/sum identities
and closed packed-price examples. Its regrouping statements are abstract
finite-set facts. The binary-coordinate split, packed layout, maintained
absolute registers and operational bit accounting are supplied in Section9.
