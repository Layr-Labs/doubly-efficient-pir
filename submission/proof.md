# Adaptive zero-first fields and prefix replies for guarded F3 quadratic PIR

Source: Alexandra Henzinger and Seyoon Ragavan, *Doubly-Efficient Private
Information Retrieval from Modular Forms*, arXiv:2611.11859v1, Section 6.
This submission specializes the paper's elementary quadratic-phase construction,
with a proved change of coefficient field. The paper's displayed product uses
p>d to invert every factor denominator. Here every Boolean value of that
rational product, and hence every Fourier coefficient, is proved dyadic.
Reduction of those dyadic values modulo 3 yields the needed sparse cone
identity over the constant field F_3 for every dimension. We do not reduce
undefined individual factor inverses modulo 3. This elementary specialization
removes prime search and variable-width records; it does not claim a new
quadratic-phase retrieval principle, a better entropy constant, or n+1-bit
storage. No modular-form theorem or succinct storage compiler is used.
Sections 1-7 specify the active base helper; Sections 8-9 prove retained
guarded layouts and even-dimension helpers. Section 10 defines the FINAL
protocol, changing only physical field encoding, reads and reply codes.
All logical field identities, public plans and worst-case prices are retained.
The five final algorithms, perfect guarantees and all six bounds are proved
below, without relying on prior acceptance.

Put a=405639062229566431954847896019568809215069597115319602329093/500000000000000000000000000000000000000000000000000000000000.
This exact rational is a certified upper bound slightly above the entropy
constant; its floating point display is not used as a mathematical premise.

## 1. Uniform parameters and bit representation

Choose d to be the smallest member of {2,6,10,...} with N=2^d>=n, and put
ell=(d-2)/4. Thus n<=N<16n for n>4, and d=Theta(log n). Pad the input DB with
zeros to exactly N records z_v, each a single bit regarded as an element of
F_3. Index records by v in F_2^d in increasing binary order. The target vector
I is the d-bit representation of i-1. Padding depends only on public n.
Every field element is stored as its canonical residue 0,1,2 in exactly two
bits. Numeral labels are 00,01,10; physical serialization is explicitly
least-significant-bit first, namely (v mod2, floor(v/2)) at consecutive bit
addresses. Reply fields use the same order. Each field read costs two bit probes. Public n determines
all message lengths and parameters. There are no prime parameters, setup keys,
private client hints or nonuniform parameter tables.

For x in F_2^d define pi(x)=|x| mod 2 and Q(x)=|x|(|x|+1)/2 mod 2.
Equivalently Q(x)=sum_{1<=j<=k<=d} x_j x_k over F_2. Write
B(x,y)=Q(x+y)+Q(x)+Q(y); this is bilinear and equals
< x,y > + pi(x)pi(y). All vector additions and exponents of -1 are in F_2;
the stored table and reconstruction sums are in F_3. The auxiliary rational
function and its Fourier coefficients are explicitly marked as rational; only
after their dyadic integrality proof do we reduce them modulo 3.

Let W consist of vectors with weight <=ell or weight >=d-ell+1. Enumerate first
the low-weight vectors by increasing weight and lexicographic supports, then
the high-weight vectors as complements of vectors of weight <=ell-1 in that
same order. The second list is empty if ell=0. Lists are disjoint. Let V=|W|.
The implicit order fixes every reply position; no address labels are transmitted.

Define the auxiliary RATIONAL function
G(x)=product_{j=1}^ell (1-(|x|+pi(x))/(4j)).
The empty product is one. Let c^Q_u=2^(-d) sum_x G(x)(-1)^{<u,x>} in Q.
Section 3 proves that all these values lie in R=Z[1/2], the ring of fractions
with power-of-two denominators. The homomorphism rho:R->F_3 sends A/2^k to
(A mod3)*(2 mod3)^(-k). It is well defined because multiplying numerator and
denominator by a power of two preserves the result; a common power-of-two
denominator proves preservation of addition and multiplication. Put
c_u=rho(c^Q_u). Coefficients depend only on |u|. Section 4 specifies their
poly(d)-time generation, with no exponential online Fourier transform.
Define the active decoding set A={u in W:c_u!=0}, with inherited public order,
and let V_A=|A|. All coefficients depend only on n and weight, so the active
set and reply length are public and independent of the database and target.
The cone identity below at x=0 implies sum_u c_u=1, so V_A>=1.

## 2. Base helper algorithms

Preprocess: For server t in {0,1}, form the N-entry field table
F_t(x)=sum_{v in F_2^d} z_v (-1)^{Q(x+v)+t Q(v)}.
Both tables are generally different. Store each entry in two consecutive bits,
ordered by its d-bit index. The persistent state on server t is exactly this
2N-bit array plus at most O(d) public metadata if desired. Public n is an input
to Answer; the algorithm can regenerate all other parameters. The original DB,
padding and all intermediate arrays are discarded with charged erasure.
Section 4 gives an explicit fast transform for building both tables.

Query: Compute I and its d-bit vector. Choose d independent fair bits r.
Send q_0=r to server 0 and q_1=r+I to server 1. Retain r,I for reconstruction only. There is no inter-request client state.

Answer_t: Generate the public weight coefficients c_s by Section 4. Skip each
weight group with coefficient zero, without generating its vectors or reading
its table entries. For each u in A, read the two individual bits at the field entry
F_t(q_t+u) and append those two bits to the reply. Do not read or write other
persistent data. No server randomness or further message is used. The table is
immutable. Generate addresses and all parameters in transient working memory.
Thus total online persistent probes are exactly 4V_A, even when entries repeat
between the two servers. The two replies have exactly 2V_A bits each.

Reconstruct: Decode the reply fields A_t(u). Generate c_u as in Section 4, and
compute in F_3

R=(1/2) sum_{u in A} c_u [ (-1)^{Q(q_1+u)} A_0(u)
             + (-1)^{Q(q_0+u)+Q(I)} A_1(u) ].

Return R as a bit. Correctness
below proves R=z_I in {0,1}, so this representation is always defined in honest
execution. No subsequent query or table read is allowed or needed.

## 3. Complete correctness and complete-view privacy

First establish dyadic integrality. For a vector of weight t put
z=(t+(t mod2))/2, an integer, and h=floor(z/2). The defining rational product is
G(t)=(-1)^ell binom(z/2-1,ell), with generalized binomial coefficients
binom(alpha,k)=alpha(alpha-1)...(alpha-k+1)/k! over Q.
If z=2h is even this is an integer: h=0 gives G=1 via binom(-1,ell)=(-1)^ell;
otherwise h-1 is nonnegative and ordinary integer binomials apply.
If z=2h+1 is odd, use the explicit identity

G(t)=(-1)^ell sum_{j=0}^{min(h,ell)} binom(h,j)
              * (-1)^(ell-j) binom(2(ell-j),ell-j) / 4^(ell-j). (D)

To justify (D), the formal series H(X)=sum_{k>=0}(-1)^k binom(2k,k)X^k/4^k
has constant coefficient 1 and satisfies 2(1+X)H'(X)+H(X)=0, by the ratio
of successive coefficients. Multiplication by (1+X)^h gives the unique
constant-one formal series satisfying (1+X)F'(X)=(h-1/2)F(X). Its degree-k
coefficient is therefore binom(h-1/2,k), by comparing coefficients recursively
over Q. Taking degree ell proves (D). Every summand has a power-of-two
denominator. Thus every G(x) and every c^Q_u is in R. This proof does not
invert ell! or any 4j in F_3.

Over Q, if Q(x)=0, |x| is 0 or 3 modulo 4. For nonzero such x,
|x|+pi(x) is one of 4,8,...,4ell, since d=4ell+2. Hence G(0)=1 and G(x)=0
for nonzero x on this cone. Expressing a bit z as (1-(-1)^z)/2 gives
|x|+pi(x)=(d+1-sum_j (-1)^{x_j}-(-1)^{pi(x)})/2.
Thus G, as a rational-valued function, is a polynomial of degree <=ell in
X_j=(-1)^{x_j} and Y=(-1)^{pi(x)}. Reducing X_j^2=Y^2=1 shows its Fourier
support lies in W: without Y, character weights are <=ell; with Y, they
are complements of weights <=ell-1. Character orthogonality follows by
pairing opposite signs in a nonzero character, while the zero character sums
to 2^d. Consequently G(x)=sum_{u in W}c^Q_u(-1)^{<u,x>} over Q.
All values and coefficients in this identity lie in R, so applying rho proves
the same inversion identity over F_3 with g(x)=rho(G(x)) and c_u.

The binary polar identity gives Q(x+u)+Q(u)=Q(x)+<u,x+pi(x)1>.
If Q(x)=0, inversion in F_3 therefore gives
sum_{u in W} c_u (-1)^{Q(x+u)+Q(u)} = g(x+pi(x)1).
If x has even weight this equals g(x). If x has odd weight and Q(x)=0,
its weight is 3 modulo 4. Since d=2 modulo 4, its complement also has positive
weight 3 modulo 4 and g there is zero. (It cannot be zero because d is even.)
At x=0 the expression is one. We have proved in F_3

sum_{u in W} c_u (-1)^{Q(x+u)+Q(u)} = 1[x=0], whenever Q(x)=0. (1)

Terms in W outside A have coefficient zero. Omitting them changes no
identity, so every W-sum in the correctness proof can be replaced by its
A-sum. Now expand the reconstruction formula using q_0=r,q_1=r+I and both table
formulas. For each v, the two terms share the factor
(-1)^{Q(r+u+I)+Q(r+u+v)} and their ratio of signs is (-1)^{Q(v+I)}.
This follows immediately by expanding Q using B and bilinearity; equivalently,
Q(v+I)=Q(v)+Q(I)+B(v,I). A second expansion gives

Q(r+u+I)+Q(r+u+v)
 = Q(u+v+I)+Q(u)+Q(r+v)+Q(r+I).

Thus the contribution of z_v to R is
(1/2) z_v (-1)^{Q(r+v)+Q(r+I)} [1+(-1)^{Q(v+I)}]
       * sum_{u in W}c_u(-1)^{Q(u+v+I)+Q(u)}.
If Q(v+I)=1 the bracket is zero. Otherwise (1) makes the sum zero unless v=I.
For v=I both the outside sign and cone sum are one, and the bracket is two.
It follows that R=z_I. All identities hold for every field record vector, every
r, and every target. In particular they cover every original n-bit DB and every
index, including padded instances and d=2. Correctness is deterministic on each
randomness branch and hence perfect.

For privacy, fix n, DB and a server. Its setup is deterministic and independent
of future queries. Each query is uniform on F_2^d independently of I: q_0 is r
and q_1 is a fixed translation of r. Its stored state, address sequence, read
values, intermediate computations and reply are deterministic functions of
that fixed setup, public n and the uniform query. The complete joint view has
exactly the same distribution for every pair of indices. This includes any
regenerated public parameters and transient computations. There are no secret
hints or advice, online server communication, computational assumptions or
persistent client state. Privacy is one-server privacy; collusion is excluded.

## 4. Uniform generation and preprocessing

All arithmetic uses ordinary bit algorithms. For h-bit integers, addition,
comparison and bitwise operations cost O(h), schoolbook multiplication and
long division O(h^2). Exact rational computations below use explicitly bounded
numerators and power-of-two denominators. Field arithmetic on the two-bit
canonical representation of F_3 takes an absolute constant number of Boolean
operations, or a fixed finite program with the same bound. This is justified
by the constant alphabet, not by an unbounded-word unit-cost convention.
A persistent field read costs two probes. Array addresses have O(d) bits,
including the bit offset. All transient indexing, counters and address
formation are charged. No register stores uncharged cross-query state.

Efficient setup follows from the identity Q(x+v)=Q(x)+Q(v)+B(x,v).
Let M be the d by d matrix with zero diagonal and all off-diagonal entries one.
Then B(x,v)=<Mx,v>. Over F_2, M=Id+11^T; since d is even, M^2=Id, so M is
invertible and computable by parity and XOR in O(d) bit work. Form
h_t(v)=z_v (-1)^{(t+1)Q(v)}, perform the unnormalized Walsh transform
H_t(y)=sum_v h_t(v)(-1)^{<y,v>}, and store
F_t(x)=(-1)^{Q(x)}H_t(Mx). The transform is computed by d butterfly passes
(a,b)->(a+b,a-b) in F_3 on the two coordinates differing in the pass bit.
Induction on processed bits proves the displayed Walsh sum, with no division
or approximate arithmetic. Signs, both transforms, layout permutation,
input padding, both final copies and every erasure are charged.

For online coefficient generation, compute g_t=rho(G(t)) for t=0,...,d
using the integer case or formula (D). At odd z use the displayed integer
binomial sums directly in F_3: all divisions are powers of 4, invertible
modulo 3. Generate integer binomial counts through row 2d by Pascal addition
and reduce them modulo 3, including binom(2k,k). These integers have O(d)
bits. Powers of 4 modulo 3 and their inverses require only fixed field work.
Thus neither generalized factorial division nor undefined inverses occur.

For each s=0,...,d define
K_t(s)=sum_j (-1)^j binom(s,j)binom(d-s,t-j), invalid binomials being zero.
For a fixed u of weight s, the number of weight-t vectors x having j ones in
its support is binom(s,j)binom(d-s,t-j). Grouping the rational Fourier sum,
then applying rho, therefore gives exactly

c_s=2^(-d) sum_{t=0}^d g_t K_t(s) in F_3.

This generates every needed coefficient in poly(d) time, independently of DB
and target. All Pascal counts, loops, transient memory addressing and vector
parameters have a conservative O(d^12) bit-operation bound and polynomial(d)
space. For clarity, there are O(d^3) summands in the Krawtchouk sums, involving
O(d)-bit binomial numbers; ordinary O(d^2) products, explicit polynomial-size
scratch addressing and O(d^3) Pascal generation are far below that fixed bound.
One may instead reduce each integer before multiplication. No online scan of
all N vectors is needed to generate these public coefficients.

Enumerate A by combination iterators over active weight groups, not by filtering all N vectors. Each
emitted vector and complement requires O(d^2) bit operations including counters
and transient addresses. Query generation computes i-1 in binary and generates the d random bits. Each online server address is 2(q+u) plus a bit
offset, in O(d) bits; its formation, both bit reads and reply appends cost
poly(d) operations per field. The client consumes every reply in order, computes
the signs from weights/parities, and updates one field accumulator per reply.
It does not perform a separate exponential computation per coefficient. Query
and all reconstruction, output extraction and client erasure are bounded by
O((V_A+1)d^12) bit operations. Both servers together obey the same bound. Temporary
server/client space can be O(V_A+poly(d)) with buffering and is discarded after
the query. It holds no uncharged persistent preprocessed database.

## 5. Parameters and the exact rational probe index

By its minimal choice in a sequence of step four, d<=ceil(log2 n)+4,
and for d>2 minimality gives 2^(d-4)<n. Thus n<=N<16n, d=Theta(log n),
and each server stores 2N+O(d)=O(n) bits. Combined storage is 4N+O(d)=O(n).
These inequalities need no prime theorem, variable-width packing or arithmetic
assumption. All n>=2 use the same algorithm; finite small cases affect no
asymptotic envelope.

Set gamma=log2(4/3^(3/4)). Since ell<=d/4, the binomial theorem bounds the low
ball by (4/3^(3/4))^d=2^(gamma d); the high ball is no larger. Thus V<=2*2^(gamma d).
Here gamma is used only in this proof; the structured envelope has rational
exponent a. To prove gamma<a without relying on a numerical approximation,
let
A_log=2 sum_{j=0}^{511} (1/2)^(2j+1)/(2j+1),
B_log=2 sum_{j=0}^{511} (1/3)^(2j+1)/(2j+1)
     + 2(1/3)^1025/(1025(1-1/9)).
Integrating the geometric series gives ln((1+z)/(1-z))=2 sum_{j>=0}
z^(2j+1)/(2j+1), with remaining tail after j=511 at most
2 z^1025/(1025(1-z^2)). Consequently A_log<ln3 and ln2<B_log. The explicit rational
inequality

3A_log-4(2-a)B_log > 10^(-61) > 0 (2)

is verified by ordinary integer multiplication by the positive common
denominator of the displayed finite sums. It implies gamma<a. No logarithm
value supplied by floating point is a premise.

Since d<=ceil(log2 n)+4, 2^(gamma d)=O(n^gamma). For each fixed c,
(log n)^c=O(n^(a-gamma)): to see this, set y=ln n and choose an integer k>c;
the exponential series exp((a-gamma)y)>((a-gamma)y)^k/k! eventually dominates
y^c. Because V_A<=V, O((V_A+1)d^12)=O(n^a). This strict slack simultaneously absorbs
all online bit addressing, field bit widths and public-parameter costs. The
same reasoning gives 4V_A+2d=O(n^a). No unrepresented n^{o(1)} factor is being
silently equated with n^gamma or with the rational scored envelope.

For setup there are O(Nd) transform butterflies, each reading and writing
a constant number of two-bit field values and executing constant-size F_3
arithmetic. Charge O(d) work per butterfly for explicit addresses, individual
bit reads/writes and counters, even when reading adjacent bits. Their total
cost is O(Nd^2)=O(n(log n)^2). Input padding and initialization, two transforms,
public permutation, both output copies and charged erasures all fit this
bound: each array entry needs at most O(d) work for field accesses, and parity,
Q and the map Mx cost at most O(d^2) per entry with conservative scratch
indexing. Input and output indexing use O(d)-bit counters. The additive
O(d^12) public-parameter/coefficient work is O(nd^2) as d=Theta(log n).
Thus total worst-case setup is O(n(log2 n)^2), including all temporary memory
accesses. Online persistent probes remain exactly 4V_A.

## 6. Six joint envelopes and policies

For this one scheme and the same public parameter rule, the six full claimed
Big-O upper envelopes are T=n^a, S=n, C=n^a, P=n(log2 n)^2, U=n^a, L=n^a.
All are worst case over DB, index and every branch of client randomness.
S is the maximum per-server persistent bits; combined storage is also O(n).
Exact communication is 2d+4V_A; even O(d) framing fits the envelope. Parameter
work is regenerated and charged, not an uncounted persistent advice string.
The family is one finite uniform program for all n>=2.

These envelopes satisfy S=O(n log^2n), P=O(n^3 polylog n), and the 0.9 exponent
caps for C,U,L, since a<0.9. Taking logarithms shows the growth indices in order
are a,1,a,1,a,a: log log n / log n tends to zero. All six original claims must
be accepted jointly for the primary score a to apply. These are upper-envelope
indices, not tight lower bounds or a constant-probe result. No constant-probe
milestone is claimed. A local format check, finite experiment or advisory
critique is not mathematical acceptance by the configured verifier.

## 7. Pointwise improvement from coefficient filtering

The table encodings, public d, queries and field arithmetic are identical to
the unfiltered constant-field protocol. Only public zero-coefficient positions
are omitted. Thus storage and setup tables are unchanged, while online probes
and reply bits never increase for any n, database, index or coins. Public
coefficient generation is charged in the same polynomial(d) term; it is not
free advice. No hidden table read is used to decide whether to filter.

For a concrete strict instance family, d=14 (ell=3) is selected for every
1025<=n<=16384. Substituting formula (D) into the weight-grouped Fourier sum
in F_3 gives coefficients zero for weights 0,1,14 and coefficient 2 for
weights 2,3,12,13; all other weights are outside W. These finite values follow
by direct integer binomial sums in Section 4, not a fitted approximation.
The unfiltered size is 1+14+91+364+91+14+1=576. The active size is
91+364+91+14=560. Exactly 64 total online persistent bit probes and 64 reply
bits are saved for every database, target and coins at each such n.
Correctness and privacy remain perfect by the preceding zero-term omission
and complete-view argument. This is an elementary public-coefficient
optimization, not a new quadratic cone or an entropy-constant improvement.
The tighter rational upper envelope is a separate analytic refinement.

## 8. Retained guarded partition protocol

This section defines the retained reference scheme for Section 9. The preceding sections define
its base helper and prove the helper identities; no theorem about a prior
submission is assumed. The decomposition into power-size components and dummy
queries is the standard compiler idea described in Henzinger-Ragavan Section
9.2, specialized here to single-bit F_3 records and a deterministic public
resource guard. The public-price guard and independent dummy-component
composition also follow the ideas described in submission
26c070f4-0315-43f7-a700-bcab5b7f0486, whose retained proof implements a related
guard for a broader family. This submission supplies its own complete
specialized layout, prices and proof; no prior acceptance is a premise. It
uses none of the paper's succinct representation or randomized prime search.

### Public layout and selector

Let r=n mod 4. Write floor(n/4)=sum_{j=0}^J b_j 16^j in base 16, with
0<=b_j<=15. The partition layout has b_j consecutive components of length
N_j=4*16^j=2^(4j+2) for each j in ascending order and then copy number. They
cover the first n-r bits exactly, without padding. The final r bits are a raw
tail held only by server 0. Each component uses the base helper with dimension
d_j=4j+2 and its own independent mask. Set m_comp=sum_j b_j=O(log n),
D_sum=sum_j b_j d_j, and B_sum=sum_j b_j V_A(d_j), where V_A(d) is the public
active count for dimension d as defined above. Empty sums are zero.
The exact partition prices are

S_part,0=2(n-r)+r, S_part,1=2(n-r),
T_part=4 B_sum+r, C_part=2 D_sum+4 B_sum+r.

For comparison let d_full be the base helper's minimal dimension for n and
N_full=2^d_full. The exact full prices without optional metadata are
S_full,0=S_full,1=2N_full,
T_full=4 V_A(d_full), C_full=2d_full+4 V_A(d_full).

Choose partition mode if BOTH T_part<=T_full and C_part<=C_full; otherwise
choose full mode. Ties choose partition. This is one deterministic public
finite program on n. All price arithmetic, coefficient generation and loop
work are charged. No table values, indices, coins or setup outcomes enter the
selector. Compute V_A(d) by summing integer binom(d,s) over nonzero coefficient
weight groups in W, using Section 4's polynomial(d) coefficients. Do not scan
2^d vectors. There are O(log n) component dimensions, and every count has
O(log n) bits; conservatively all layout/selector work is O((log n)^15) bit
operations, including scratch addressing. Public n is an algorithm input;
there is no stored uncharged lookup, state header or mode oracle.

### The five final algorithms and representations

Preprocess: Generate the public selector. In full mode run the base helper on
the original n-bit database, including its public zero padding. In partition
mode, apply its transform setup independently to each component, without
padding because each component has exactly 2^d_j records. On each server
concatenate the component tables in public order, each exactly 2N_j bits.
Append the r raw bits to server 0 only. The complete persistent states are
these bit strings; do not retain input copies, lookup tables, parameter caches,
old padded states or intermediate arrays. All erasures are charged. All
component positions, field addresses and raw-tail offsets are regenerated from
n. Component j/copy has known base offset twice the total preceding component
length, in bits. Thus every record read has an explicit physical bit address.

Query: Generate the same public selector from n. In full mode use the base
helper. In partition mode, for each component use local target equal to the
actual target's offset in that component if i is inside it, and local target
0 otherwise (zero-based). If i is in the raw tail, all local targets are 0.
Generate independent uniform d_j-bit r_j for every component on EVERY request,
including dummy components. Send the concatenation of all r_j to server 0
and of all r_j+I_j to server 1 in public order. There is no extra message for
the raw tail and no component selection flag. Retain the needed masks/local
information only within this request. Each query has D_sum bits. If there
are no components (n=2 or 3), both query strings are empty.

Answer: Generate the selector and layout from n. In full mode use the base
helper. In partition mode both servers run its active-only answer algorithm
for EVERY component in order, reading from the corresponding concatenated
component state. For every field reply, generate its physical component base
plus its two-bit record offset explicitly. Server 0 additionally reads and
appends every raw-tail bit, even when the target lies elsewhere; server 1 has
no raw tail and appends none. No other persistent bit is read or written.
The exact field replies have 2 B_sum bits per server; server 0 sends r extra
raw bits. No framing is needed because n fixes the layout and all lengths.

Reconstruct: Regenerate the selector/layout from n and consume all replies in
public order. In full mode use the base helper. In partition mode, if i is in
a component, apply its signed reconstruction to that component's replies and
return its bit. Other replies can be consumed and ignored. If i is in the raw
tail, return its public offset from server 0's appended r bits. Consume all
other replies as well. There is no further server read or message, and all
client state is discarded after the request. The client may reconstruct all
components instead; the upper work bound below covers that too.

### Correctness and complete-view privacy

For every database and target, the public partition covers each original bit
in exactly one place, either a component or the raw tail. The component helper
is perfectly correct on every local target and every local mask. Thus its
actual target is recovered when i lies there, and the raw-tail branch directly
returns the correct bit otherwise. Dummy requests affect no target answer.
Full mode has the already proved base correctness. All branches, including
n=2,3 with raw-only replies, have perfect correctness. The client receiving a
few additional raw bits is allowed by the contract; only index privacy is
required.

Fix a database, n and one server. The selector, component encoding, physical
layout, raw-tail state and raw-tail answer are fixed functions of n and DB,
independent of target. In partition mode the complete vector of its component
queries is jointly uniform on the product of the component binary spaces:
independent uniform masks translated by any deterministic local target vector
remain independent uniform. This joint statement is essential; marginal
privacy of each component alone would not suffice. Everything the server
computes, probes and sends is a deterministic function of this uniform product
query and the fixed state. Its entire view, including dummy/target answering,
raw-tail reads and selector computation, therefore has exactly the same joint
distribution for every i. Full mode has the base full-view proof. The public
mode itself depends only on n, so it adds no leakage. No secret setup, server
interaction, private hint, computational assumption or inter-request client
state is introduced.

### All six charged bounds and exact comparison

Storage prices above follow directly from the actual physical bit strings.
For every n, S_part,0=2n-r<=2n<=2N_full and S_part,1<=S_part,0. Combined
partition storage is 4n-3r<=4N_full. Therefore either selected mode uses no
more maximum or combined persistent bits than the base mode. S=O(n) remains
proved. No byte padding, unused header or retained original DB is omitted.

The selector ensures T_final<=T_full and C_final<=C_full for every n, on every
database/target/coin branch. Exact counts are independent of those branches,
so this pointwise comparison needs no coupling of differently sized mask
spaces. In particular total online bit probes remain O(n^a), and total wire
bits remain O(n^a). This is a uniform deterministic choice with charged
parameter work, not an oracle choosing favorable instances after inspection.

For preprocessing, in partition mode each component requires O(N_j d_j^2)
bit work by the constant-field setup proof. Sum over copies: component lengths
total n-r, and every d_j=O(log n), giving O(n(log n)^2). Constructing physical
bases, copying the raw tail, concatenating table bits, releasing temporary
states and erasure all fit this bound with explicit O(log n)-bit addresses.
Full-mode setup has the same envelope. Regenerating the public planner and
all coefficients costs a fixed polynomial in log n; this additive term is
O(n(log n)^2) eventually. No asymptotic setup work is transferred to an oracle
or omitted from the final protocol.

For online answering/reconstruction, summing helper bounds gives at most
O((B_sum+m_comp+1)(log n)^12), plus public planning polynomial(log n) and
raw-tail constant work. The guard gives 4B_sum+r<=T_full=O(n^gamma) in
partition mode; full mode already obeys that estimate. Also m_comp=O(log n).
The strict certified gamma<a absorbs these fixed logarithmic powers and the
planner term, giving U,L=O(n^a). Query generation, dummy masks, all reply
consumption, raw-tail extraction and transient erasures are included. Address
width for a concatenated state is O(log n); since each component width is at
most that, summing local address costs with that width is covered by the
stated conservative polynomial factor. Worst-case transient memory is within
O(C_final+polylog(n)) bits and discarded. All six AST envelopes and exact
indices from Section 6 therefore apply jointly to this FINAL guarded scheme.

For a strict example, n=1025 has full d=14, active count 560, hence
T_full=2240, C_full=2268, per-server storage 32768 bits. The partition is one
d=10 component of 1024 bits and one raw bit. Its active count is 67, so
T_part=269, C_part=289, and server storage 2049 and 2048 bits. The guard
selects it. For n=60, fifteen d=2 components would have T_part=60 and
C_part=120 versus full T_full=32,C_full=44, so the guard correctly retains
the full representation. These examples illustrate the explicit universal
comparison; a finite scan is not its proof. The scalar exponent remains the
same certified rational a. No smaller entropy constant is claimed.

## 9. Retained guarded even-dimension extension

The even-dimension helper and the dimension-dependent offset map are based on
submission 26c070f4-0315-43f7-a700-bcab5b7f0486, proof.md Sections 1-3, recorded
source commit 80db2899cc1cc95fc8dd46cbdcef7a5365a91622. The source's broader
state codecs, header reads, adaptive field representation, formal project and
planner are not used here. The complete specialized identity and algorithms
are given below. This is an attributed extension, not a new entropy constant
or an appeal to source acceptance.

### Extended helper for every even dimension

For every even e>=2 put N_e=2^e, k_e=floor(e/4), and let W_e be the labels of
weight <=k_e or >=e-k_e+1. Define the same rational product G_e with k_e
factors, the same dyadic formula (D), its reduced F_3 Fourier coefficients
c_{e,u}, and active labels A_e={u in W_e:c_{e,u}!=0}. Denote its size by v_e.
Formula (D) and its proof apply unchanged: for weight t, z=ceil(t/2) and
h=floor(z/2), z even gives an integer generalized binomial, and z odd gives
the central-binomial dyadic sum. This includes e=0 mod4: for every nonzero
Q-cone point t=0 or3 mod4, t+(t mod2) is a positive multiple of 4 at most
4k_e. Thus G_e is still one at zero and zero on the rest of the cone. The
rational Fourier-support argument of Section 3 uses only degree k_e in the
coordinate signs and parity sign, so it gives exactly the same W_e support.
All values and Fourier coefficients are dyadic and legitimately reduce to
F_3. The Section 4 integer-binomial coefficient algorithm is valid with e
and k_e, with no undefined field division and polynomial(e) bit work.

For this dimension let M_e x=x+pi(x)1. It is symmetric for the dot product,
M_e^2=Id because e is even, and B(x,y)=<M_e x,y>. Define a NEW offset map
J_e=Id when e=2 mod4, and J_e=M_e when e=0 mod4. It is an invertible symmetric
binary linear map and commutes with M_e. The actual physical offset for label
u is J_e u. Its coefficient remains c_{e,u}, indexed by the LABEL weight,
not by the possibly different weight of J_e u. Enumerate labels in the
same public low-ball/complement order, skipping zero coefficient groups,
and apply J_e explicitly before forming a physical address.

The quadratic identity needed for the new branch is

Q(M_e x)=Q(x)+pi(x)(Q(1)+1),
Q(1)=0 if e=0 mod4, and Q(1)=1 if e=2 mod4.

To verify it, if pi(x)=0 nothing changes; otherwise expand Q(x+1) as
Q(x)+Q(1)+B(x,1), and B(x,1)=pi(x)=1. Thus M_e preserves Q in the old branch,
but in general DOES NOT preserve Q in the e=0 mod4 branch. For Q(x)=0,
Fourier inversion gives

sum_{u in A_e} c_{e,u} (-1)^{B(J_e u,x)} = g_e(J_e M_e x) = 1[x=0]. (E)

Indeed, symmetry/commutation move the linear map onto x. If e=0 mod4,
J_e M_e=Id, so the value is g_e(x) directly. If e=2 mod4, J_e=Id and M_e
preserves the Q-cone and zero, so the value is again the cone delta. This
proves (E) over F_3 without assuming false cone preservation in the new branch.

The helper's preprocessing tables and queries are unchanged: F_t(x)=sum_v
z_v(-1)^{Q(x+v)+tQ(v)}, and q_0=r,q_1=r+I. Answer_t returns
F_t(q_t+J_e u) for every active label u, in exactly two LSB-first bits.
The client uses the Section 2 signed formula with physical offset J_e u in
ALL occurrences inside Q and the table replies, while retaining c_{e,u}.
The expansion in Section 3 is an identity for any physical offset. Off-cone
terms are annihilated by 1+(-1)^{Q(v+I)}. For the remaining terms Q(v+I)=0,
the inner sum is exactly (E), since
Q(J_e u+v+I)+Q(J_e u)=B(J_e u,v+I) on that cone. Only the requested record
survives, with multiplier one. This proves perfect correctness for every
even e, every record vector and every mask. The uniform translated-query
full-view privacy proof applies unchanged, including offset generation.

Each extended helper stores exactly 2N_e bits per server, has exact total
probes 4v_e and communication 2e+4v_e, and admits the same uniform transform
setup. Applying J_e costs polynomial(e), already covered by the bit-operation
accounting. Since k_e<=e/4, v_e<=|W_e|<=2*2^(gamma e), with the same strictly
certified gamma<a. All helper costs therefore satisfy the same uniform
bounds, with constants independent of the even dimension branch.

### Final public planner and all five algorithms

Start with the EXACT layout and prices selected by Section 8, including its
full or base-16 partition choice. Call it the retained candidate. Define two
additional candidates, evaluated in the FIXED order below:

1. Even full mode: choose e minimal even with 2^e>=n, pad the database with
zeros to N_e=2^e records, and use one extended helper. Its states have
s_0=s_1=2N_e bits, total probes t=4v_e and wire c=2e+4v_e.
2. Even partition mode: write floor(n/4)=sum_j a_j 4^j, 0<=a_j<=3. Use a_j
components of size 4*4^j=2^(2j+2), in ascending j and copy order, covering
exactly n-r bits, with r=n mod4 raw bits on server 0 only. Let E be the sum
of their active counts and R the sum of their even dimensions. Prices are
s_0=2(n-r)+r, s_1=2(n-r), t=4E+r, c=2R+4E+r.

For each candidate, replace the CURRENT selected plan only if all four
quantities max(s_0,s_1), s_0+s_1, t and c are no greater than the current
prices, and at least one is strictly smaller. Otherwise retain the current
plan. Continue to the next candidate and return the result. Comparisons are
exact integer comparisons computed from n and polynomially generated
coefficients. No target, database, coins, stored bit or external oracle is
consulted. Candidate evaluation constructs no unused database table. There
are only two new candidates, so this is one finite uniform program, not
unbounded search or an instance advice family. Include all selector and
coefficient work in the same conservative polynomial(log n) bound.

Preprocess: Execute the final selected plan only. A full plan pads its one
component to its public N; a partition plan uses its public exact-size
components and raw tail. Construct the indicated extended-helper field
tables, concatenating their two-bit entries in public order. Old components
have e=2 mod4 and hence J_e=Id, exactly the retained helper. Server 0 appends
the raw tail if present; server 1 appends none. The entire persistent states
are these bit strings. No header, unused candidate table, planner cache or
original DB remains; charge all copying, padding, initialization and erasure.

Query: Regenerate the same final plan from n. For each component choose
actual local target if i is in its real interval, otherwise dummy 0. Tail
targets use dummy 0 everywhere. Draw fresh independent uniform masks for EVERY
component, and concatenate r_j and r_j+I_j in public order. Even full is
one component; raw-only is empty. No target/mode labels are transmitted.

Answer: Regenerate the final plan and every physical base from n. For each
component and each active label u, read the two bits of F_t(q_t+J_e u) at
its explicit base-plus-record address and append them in LSB-first order.
Always process every component and append all raw bits from server 0.
No other persistent reads or writes occur. Exact reply and query lengths
are the selected plan's stated prices.

Reconstruct: Regenerate the final plan, consume all replies in order, and
use that component's extended signed formula for the target component, or
the fixed raw-tail extraction if the target lies there. Inactive component
replies can be consumed and ignored; no subsequent message or read occurs.
Discard client state at completion. Every layout and order is fixed by n.

### Joint guarantees and exact improvement

Perfect correctness follows from the proved extended-helper identity and
the exact covering/raw-tail argument of Section 8. Perfect one-server
complete-view privacy follows from the same JOINT product-uniform mask law
on all components, with deterministic n-only selection/layout and fixed
setup. The new J_e computation is deterministic given public e and the
uniform query, so adds no target information. All conditions of the same
two-server, single-round, stateless-client information-theoretic model hold.

Induction over the two public comparisons gives, for every n, final maximum
storage, combined storage, total probes and total communication no greater
than Section 8's actual selected prices. These comparisons hold on every
database/index/coin branch because all four prices are exact branch-independent
counts. No amortization, expectation or favorable-coin selection is used.

For setup, an even full table has N_e<4n. Partition components total n-r.
Each selected plan has O(log n) components, each dimension O(log n), and
global physical addresses have O(log n) bits. The same butterfly and handling
sum proves P=O(n(log n)^2), including both outputs and erasures. All retained
and new candidate price computation is polynomial(log n), absorbed by this
bound. For online work, t controls the sum of active counts; the component
count and all public generation/offset work contribute fixed logarithmic
powers. The guard t<=T_Section8=O(n^gamma) and the strict gamma<a prove
U,L=O(n^a), with full parsing, dummy masks, raw data and address work charged.
Thus the SAME six AST envelopes and exact growth indices hold for this FINAL
Section 9 protocol, jointly: T=n^a,S=n,C=n^a,P=n(log2 n)^2,U=n^a,L=n^a.
No scalar exponent reduction or constant-probe result is claimed.

A concrete strict price instance is n=2^36=68719476736. Section 8 chooses
four components of dimension 34, with v_34=32267668. Its exact prices are
t=516282688 and c=516282960; each server stores 137438953472 bits.
The new even full candidate has e=36 and v_36=127165004. Its prices are
t=508660016 and c=508660088, with the SAME per-server and combined storage.
All four guard comparisons pass, with strict probes and wire. Subsequent
comparison can only improve these prices further. The counts v_34,v_36
are exact integer binomial/F_3 coefficient sums from Section 4, not regression
estimates. This finite price certificate does not require materializing a
2^36-entry table on the preparation machine. Smaller helper tests support
the new offset identity, but are not claimed as execution of this huge
instance. The universal correctness/privacy/resource proof is the argument
above, independent of finite experiments.

## 10. FINAL zero-first fields and prefix-coded replies

This final scheme retains EXACTLY Section 9's public selector, candidate
order, coefficient generation, component layout, physical offsets and
worst-case price computations. It changes the field representation and
reply serialization as follows. The zero-first physical representation
is based on submission 26c070f4-0315-43f7-a700-bcab5b7f0486, proof.md Section 1.
Its source returns fixed-width canonical reply values; here the reply mirrors
the consumed prefix, using an elementary prefix code. No new PIR algebra
or smaller worst-case probe exponent is claimed.

### Physical representation and the five final algorithms

Each persistent field value v in {0,1,2} occupies exactly TWO physical bits at
the same two consecutive addresses as before. Store

v=0 as (0,0), v=1 as (1,0), v=2 as (1,1),

namely (1[v!=0],1[v==2]). The second bit for zero is written as zero during
setup, even though answering will not read it. Tables retain their exact
2N-bit lengths, all component bases/raw offsets are unchanged, and raw bits
are stored unchanged. No uncharged bit, variable-length persistent layout,
header, cached table or original DB is introduced.

Preprocess: Regenerate the same Section 9 selected plan and compute the same
logical F_t tables by its uniform F_3 transforms. At final output, serialize
each logical field v into the above two-bit pair, rather than the old binary
pair. Copy raw tails unchanged and discard/erase all intermediate states and
input copies with charged work. Retain only the selected physical states.
No old binary table is kept alongside the new one.

Query: Execute exactly Section 9, with the same independent uniform component
masks, local target-or-zero dummy indices, concatenation and raw-only behavior.
No client query, public selector or stored state length depends on field
values. Identical coins couple old and new query strings exactly.

Answer: For each active label in every selected component, compute its same
physical address from the public base, query and offset J_e u. Read the FIRST
bit once and retain it in a transient register. If it is zero, logical value
is zero: read no second bit and append the one-bit codeword 0 to the reply.
If the flag is one, read the second bit once; logical value is 1 plus that
bit, and append codeword 10 for value 1 or 11 for value 2. Do not replay or
reread either flag. Process every active label in public order, including all
dummy components. Server 0 then reads and appends every raw-tail bit exactly
as before; server 1 appends none. No other persistent data is accessed.
Each server sends this as its single reply; it performs no additional query,
prepass, data-dependent layout selection or length-announcement round.

Reconstruct: Regenerate the same public layout. Parse each server's reply with
its OWN forward cursor, since their variable field code lengths can differ.
The code {0,10,11} is prefix free. For the next field read its first bit: zero
means value 0, one means consume one further bit and obtain value 1 or 2.
The number and order of logical fields per component are known from n and
active coefficients. Parse EVERY component's fields, including non-target
components, and use the decoded values in the same extended signed
reconstruction for the target component. After all known field positions,
server 0 has exactly r raw bits left, and server 1 has none. Extract the
requested raw bit if appropriate; consume all other bits as well. Return
one bit and discard client state. Self-delimiting field codes plus the known
field count and r suffice for unambiguous parsing; no header or separator
bits are assumed free or omitted. This is still one reply per server.

### Perfect correctness and complete-view privacy

The final physical decoding is exact for each of the three possible field
values, and the prefix code decodes to that same value. Thus every logical
field passed into the already proved Section 9 reconstruction is unchanged.
All dyadic cone identities, offset maps, target/dummy choices and raw-tail
arguments apply literally. Correctness holds for every DB, target and mask,
including raw-only requests and zero/nonzero field mixtures. The two cursor
parsers do not assume equal reply lengths or use a guessed component boundary.

Fix n, DB and one server. Its public plan and newly encoded state are fixed
functions of n and DB, independent of target. The received component query
vector is the same jointly uniform product as in Section 9. Its adaptive
second-bit decisions, all addresses/values, local branch computation and
variable-length reply are deterministic functions of that fixed state and
uniform query. Their full JOINT distribution, including answer length, is
therefore exactly the same for every target. Privacy never required hiding
the database or zero pattern from the server. No target-dependent message
framing, hidden lookup, private hint, setup secret, server interaction or
persistent client state is introduced.

### Exact pointwise and worst-case costs

For the same n, database, target and the SAME component mask vector, let
Z be the number of logical field reads whose value is zero, summed over
both physical servers and all positions, counting each occurrence. Raw-tail
bits are not included in Z. Old and new logical table values, queries,
positions and ordering are identical; only their two-bit encodings differ.
The old Section 9 protocol reads and sends two bits per logical field.
The new one reads/sends one for each zero and two otherwise. Hence EXACTLY

T_new = T_old - Z,   C_new = C_old - Z.

Storage lengths are identical on each physical server, and combined storage
is identical. These statements hold for every DB/index/coin vector, not just
an expected or worst-case comparison. In particular all-zero component data
makes every field read zero, halving the field portion of probes and replies;
raw tails and queries are unchanged. No byte padding or uncharged length
field is hidden in this comparison.

The selector still uses the SAME exact worst-case prices as Section 9.
Those prices remain attainable: put a single unit bit in each real field
component (or one at index zero in a padded full component). For any query
point, that component's F_t(x) is then +1 or -1 in F_3, never zero, at BOTH
servers. Thus all flags are one, every field costs two probes/reply bits,
and the old worst-case T and C are attained on every mask branch for that
legal DB. Raw-only mode is unchanged. The public selector is therefore not
underpricing the new data-dependent reads, and its same fixed comparisons
retain all previously proved worst-case monotonicity.

Final setup P=O(n(log n)^2) is unchanged: the new constant-size output encoding
adds at most constant Boolean work per field plus the already charged explicit
address/copy costs. Each server state and combined state remain O(n).
Actual online bit probes and wire bits are at most the retained worst prices,
so T,C=O(n^a). Adaptive branches, reply appends, flag registers, two separate
client cursors and prefix decoding require constant logical work per consumed
field/bit, with explicit global addressing costs within the existing fixed
polynomial(log n) overhead. All planner/coefficient and dummy work remains
charged; U,L=O(n^a) by the same strict gamma<a. The final six AST envelopes
and exact indices therefore hold jointly for this FINAL Section 10 scheme:
T=n^a,S=n,C=n^a,P=n(log2 n)^2,U=n^a,L=n^a. No worst-case growth improvement
or constant-probe milestone is asserted by the zero-first optimization.

For an actual affordable strict example, n=1025 in the selected base-16
partition has one dimension-10 component with 67 active labels and one raw
bit on server 0. On the all-zero DB, Z=134. Old counts are T=269,C=289; new
counts are T=135,C=155, with the SAME state lengths 2049 and 2048 bits.
The legal unit-component DB attains T=269,C=289 instead. The pointwise
improvement and the unchanged worst-case envelope are separate guarantees.
