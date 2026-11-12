# Even-dimension raw PIR with less padding

The base is Henzinger and Ragavan's quadratic Fourier protocol,
*Doubly-Efficient Private Information Retrieval from Modular Forms*,
arXiv:2611.11859v1 Section6. Its needed variant is proved here, not assumed.
Dyadic lifting permits F3 despite factorial multiples of3. Entropy method: submission79260245-44d9-4d99-b205-1c0826fb3b9c.

All SIX claims concern ONE uniform stateless-client single-round protocol
with two physical servers, for every n>=2, n-bit DB, i in[n] and EVERY coin
branch: perfect correctness and perfect COMPLETE one-server-view privacy,
without assumptions, private hints or secret setup. All persistent state,
full addresses, bit operations, scratch/control and I/O are charged jointly.
Set a=7520430552529828574906441356056916836440843379523818538573180567/9269854968101831272075969142328821118659846194446517878133936074>H2(1/4). The SAME scheme has
T,C,U,L=O(n^a), S=O(n) per server and combined, P=O(n log2 n).
The ACTUAL protocol is the single padded cube of Sections1--8, with the
blocked preprocessing implementation in setup.md. It uses raw field records
and raw replies. The public dimension branch determines the physical offset
map below. Functional checks are in functional.py.

## 1. Parameters, representations and basic algebra

For every n>=2 choose the smallest EVEN d>=2 with N=2^d>=n. Write
l=floor(d/4), so d=4l or4l+2. Then N<4n and d=O(log n): if d>=4,
minimality gives2^(d-2)<n; for d=2, N=4<4n. Index the padded database by x in V=F_2^d, using
the ordinary d-bit representation of i-1 for the i-th requested database bit.
Set b_x=DB[x+1] for x<n and b_x=0 otherwise, viewed as elements of F_3.

Vector addition, inner products and exponents of -1 use F_2. Values, stored
records and sums of records use F_3. Each persistent field record for value v has bits
(v!=0,v==2) at addresses2x,2x+1. Read the first bit; a zero ends
the access with value0, otherwise read the second to obtain value1 or2.
Each record costs one or two bit probes; replies use canonical binary values.
A public self-delimiting n header follows the2N table bits; all header and
byte padding bits count toward S and header reads count toward T. Indices and all
parameters are public. No setup key or private hint is used.

Define pi(x)=sum_j x_j in F_2, 1=(1,...,1), and

Q(x)=sum_{1<=j<=k<=d} x_j x_k,   B(x,y)=Q(x+y)+Q(x)+Q(y).

Expanding the quadratic gives

B(x,y)=x dot y+pi(x)pi(y)=x dot L(y),  L(y)=y+pi(y)1.

Since d is even, pi(1)=0 and L^2=I. Also B(x,1)=pi(x), while
Q(1)=0 when d=0 mod4 and1 when d=2 mod4. Consequently

 Q(L(x))=Q(x)+pi(x)*(Q(1)+1).

Thus L preserves Q in the old d=2 mod4 branch; it need not do so in the
new d=0 mod4 branch. Define the public involution A=I when d=2 mod4,
and A=L when d=0 mod4. This branch is crucial, not an assumption that
Q(L(x)) always equals Q(x). In both branches we will use
G(L(A(x))) as a cone-delta. If w=|x|, Q(x)=w(w+1)/2 mod2, whose zero
weights are precisely w=0 or3 mod4.

Define the offset set

W={w in V: |w|<=l} union {w in V: |w|>=d-l+1}.

The two parts are disjoint. Use Section8's depth-first increasing-insertion
subset-tree order for sizes at most l, followed by complements in that same
tree order for sizes at most l-1. If l=0 the second pass is absent. The
children at each node are visited in increasing coordinate order. Its size is

V_d=sum_{j=0}^l binom(d,j)+sum_{j=0}^{l-1}binom(d,j)
   =sum_{j=0}^l binom(d+1,j).

W is the BASE Fourier-label set. The actual physical offsets are Omega=A(W),
with the same cardinality and base-label traversal order, since A is bijective.
The coefficient attached to label w is c_|w| even if |A(w)| differs. All
message lengths, A and this ordering are determined by n.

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

The cone values are still1 at zero and0 elsewhere. For Q(x)=0,

 sum_{w in W} c(w)*(-1)^B(A(w),x)
   = sum_{w in W} c(w)*(-1)^(w dot A(L(x)))
   = G(A(L(x))) = 1 if x=0, and0 otherwise.                         (3)

Indeed L is symmetric for the dot product and A is I orL, so it is also
symmetric and commutes with L. If d=2 mod4, A=I and L preserves Q, giving
the old cone argument. If d=0 mod4, A=L and A L=I, so the value is G(x)
DIRECTLY, without assuming Q preservation. This proves the new branch.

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
identity, so it remains valid modulo3 with no division. This coefficient comparison proves the recurrence directly in the field.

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

Server t stores the N records F_t(x), each in the two-bit format (v!=0,v==2) for v=0,1,2,
and at most O(d) public metadata. It discards the input database and every
other database-dependent setup array. Setup is deterministic.

To construct these tables efficiently, form A_t(v)=b_v(-1)^[(t+1)Q(v)] and
compute its unnormalized Walsh transform
Ahat_t(z)=sum_v A_t(v)(-1)^(z dot v) in F_3 by setup.md's blocked algorithm.
Then write F_t(x)=(-1)^Q(x) Ahat_t(L(x)). The quadratic identity in Section1
proves this equality. Each butterfly maps two records (a,b) to (a+b,a-b).

Query. Convert i-1 to vector v_i in V, draw exactly d independent uniform bits
r, send q_0=r and q_1=r+v_i, and retain (r,v_i) only for this request. Each
query has exactly d bits.

Answer_t. Read/decode the stored public Elias-gamma n header once,
charging all its H bits, and use the depth-first subset traversal specified in Section8, first
for subsets of size at most l starting at u=0, and, when l>0, for complements
of subsets of size at most l-1 starting at u=1^d. At every emitted BASE label w, put u=A(w) and first read the nonzero bit of F_t(q_t+u). If it is0,
return canonical00 immediately without reading the second stored bit. If it
is1, read the second bit h and return the canonical two-bit encoding of1+h.
Thus the stored code is (0,0),(1,0),(1,1) for values0,1,2; wire encodings
remain canonical (0,0),(1,0),(0,1). The same traversal order is used by
both servers and the client. The reply is exactly 2V_d bits, with implicit
positions and no labels. Addresses are maintained during the traversal; no
scan of all N addresses or regeneration of a full mask at each node occurs.

Reconstruct. Regenerate c_0,...,c_d from (1),(4), and parse a_t(w) as the returned
F_3 value. Compute in F_3

R=(1/2) sum_{w in W} c_|w| [
       (-1)^Q(r+v_i+A(w)) a_0(w)
       +(-1)^[Q(r+A(w))+Q(v_i)] a_1(w) ].                              (5)

The inverse of2 is2 in F_3. Output the bit corresponding to R=0 or1; the
correctness proof ensures R is never2 on an honest execution. Retain nothing
between requests. There are no further messages or accesses to server data.

## 5. Perfect correctness

Expand (5) using the two table definitions, and fix one database coefficient
b_v. In the term labelled w put u=A(w). Write x=v+v_i. The difference of the two phase exponents multiplying b_v
is Q(x), by bilinearity of B and Q(a+b)=Q(a)+Q(b)+B(a,b). Thus their sum equals

a common sign times [1+(-1)^Q(x)].

More explicitly, the common sign is
(-1)^[Q(r+v_i)+Q(r+v)+B(u,x)]. This follows by expanding
Q(r+v_i+u)+Q(r+v+u) and cancelling the two Q(u) terms. The second exponent
differs from this by Q(v+v_i), as a direct expansion of its four quadratic
terms shows. Therefore R equals

sum_{v:Q(v+v_i)=0} b_v (-1)^[Q(r+v_i)+Q(r+v)]
                    sum_{w in W} c_|w| (-1)^B(A(w),v+v_i).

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

ell=2 sum_{j=0}^{249} 1/[(2j+1)2^(2j+1)],
u=2 sum_{j=0}^{249} 1/[(2j+1)3^(2j+1)] + 2*9/[501*3^501*8].

Then ln3>ell>0 and 0<ln2<=u. Direct rational arithmetic gives

ell-(4/3)(2-a)u =
1221355091433344567830911165813123995547833245704437096884037806041243903377888380074969422157057544349189782569814652593862154338355419908300327730580374704367150785056312312011782272257108005934782877507598325020387564304207527084325984440478569653848858011769525279345788543434249741434923542799315173231173853316931855889578401955947414511317098714284734202704443419700716667052137172826846012035486288146940458017976314530166167016340622059652877399794491529248817721431695018177435605504512332027889961256639581699122921321546301 /
50958518631111249230592646889413129294808651135079511446824988623288837960455620136765427535927210544059456768317946482032848430016565995835752586751700259681768297024258044558857230405584581562119093467022966879569248404404611807370401073213738613564996120229152119704715203311314134230777361179891147168761059018192382366704754631583200613943172131361128483402119779265701593919174546927468095997496373923250983071053968497774549679376346419690475750714541062233350949094391000455321219164770736070839798384484454257136970038859053786187877377204741764520765657846180627568586257159157043166772990260533980221877681077967725132266742708337766368607832375296000
>0.

This identity involves just the two explicitly specified finite sums and can
be checked by clearing denominators. Therefore log_2 3>ell/u>(4/3)(2-a),
proving gamma<a. Also0<gamma<1 by raising 1<4/3^(3/4)<2 to the fourth power.

For M=d+1 and l<=M/4, the binomial theorem gives

V_d=sum_{j=0}^l binom(M,j)
 <=3^(M/4) sum_{j=0}^M binom(M,j)3^(-j)
 =(4/3^(3/4))^M=2^(gamma(d+1))=O(n^gamma),

using N=2^d<4n. Let delta=a-gamma>0. For every fixed b>=0,
(log_2 n)^b=O(n^delta): with x=log_2 n and integer B>b, the exponential-series
term [delta ln(2) x]^B/B! lower-bounds 2^(delta x) and eventually dominates x^b.
For the online index width w=ceil(log2(d+2))=O(d),
V_d w^2+d^4=O(V_d d^2+d^4)=O(n^a), and all online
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
maximum S=2N+O(d)=O(n), and total storage is4N+O(d)=O(n).
Header/byte alignment padding adds at most O(d) bits; no input/shadow survives. All other DB-dependent
state, including the original database, is discarded after setup. Public
coefficient generation is transient and independent of DB.

Preprocessing. setup.md specifies a uniform paid-tabulation implementation
of the SAME F_t fields. All tables are constructed during setup and erased;
all memory accesses, address/counter updates and I/O are bit charged. Its
macro-stage invariant proves the unnormalized Walsh values exactly. Its
maintained mod4 weight counter supplies Q(x), and forward/reverse pointers
supply Lx without fresh d-bit scans for every record. Its total BOTH-server
cost is O(N*d+poly(d))=O(n log2 n). The original DB, all tables and temporary
arrays are cleared/discarded. Only the final records/public header persist.
This setup algorithm and its operation-to-cost link are WRITTEN, not a new
operational Lean theorem.

Probes. Each reply entry uses one data-memory bit read when its value is0,
and two otherwise. In particular it never uses more than its predecessor's two reads.
Decode/read the public n header once per request; an Elias-gamma n header
has H=2*floor(log2 n)+1<=2d+1 bits. This adds H probes per server and no
DB-dependent online writes. If Z counts zero-valued emitted records across BOTH servers, then the exact
total is T=4V_d-Z+2H<=4V_d+2H=O(n^a). For the all-zero DB every F_t record
is0, so Z=2V_d and the bound is strictly improved by2V_d probes on that
branch for every n. Relative to two unconditional reads at this SAME d,
reply values, lengths, order and reconstruction are unchanged. This is a
pointwise probe saving at that dimension; Section10 separately compares
different dimensions without claiming pointwise monotonicity across them.

Communication. Two d-bit queries and two 2V_d-bit replies give exact
C=2d+4V_d=O(n^a). Public n determines all lengths; no per-query setup or labels
are sent. O(d) framing bits, if included, also fit.

Online subset traversal. Fix d and a maximum subset size k. Use a shared
mutable subset mask S, a maintained BASE query address J=q+w, a depth counter h,
and a stack of at most k+1 frames containing O(w)-bit loop indices. Initially
S is empty and h=0. The following uniform recursive procedure defines the
order; it is implemented by the explicit bounded stack, without copying S
or J into frames:

    Visit(start):
        emit the record at q+A(w), using the held register specified below
        if h < k:
            for j = start,...,d-1:
                flip bit j of the shared mask and address
                h := h+1
                Visit(j+1)
                h := h-1
                flip bit j of the shared mask and address back

On the low pass take k=l, w=S and J=q. On the high pass, present only if l>0,
take k=l-1, w=1^d+S and initialize J=q+1^d. In the latter pass a newly added
element of S removes a one from w; the same one-bit address toggle applies.
Each pass resets its mask, stack and root registers with O(poly(d)) work.
Every callback emits its current subset, including internal tree nodes and
the empty root; it is not a leaf-only traversal.

Children are S union {j}, j>max(S), |S|<k. Removing the largest element gives
each nonroot subset its UNIQUE parent; repeated removal reaches empty root.
Thus every size<=k subset appears once: B_d(k) nodes, B_d(k)-1 edges and two
toggles/edge. Each loop iteration is an edge and each eligible node adds one
final test, so ALL tests/calls/returns/callbacks cost O(B_d(k)). The two passes
are disjoint with V_d nodes. PIRTraversal checks parent/membership/cardinality,
edge count and mask/address insertion identities.

Explicit bit accounting. Reuse maintained address registers for BIT loads/
stores; charge creation/copy/digit selection/updates. Query/mask initialize
once/pass; an edge changes digit j. Scratch is polynomial: computed positions/
addresses use O(w) bits. ALL w-bit index read/compare/increment/save/restore
cost O(w^2), including bit selection/copies. Frames hold indices, O(dw) stack
bits. Control/edges/callback scratch cost O(B_d(k)*w^2+poly(d))/pass; no unit-
cost word arithmetic.

For d=2 mod4 use one held bit-address register D0=2J, low bit0,
exactly as before. For d=0 mod4 additionally maintain D1=2(J+1^d), also
low bit0. Initialize/copy both O(d)-bit addresses once per pass. Each
base-mask edge flips digit j+1 in BOTH registers, a constant number of
charged digit writes. The base label has parity h mod2 on either pass,
because d is even. If its parity is0 choose named register D0; if1 choose
D1. This is exactly the address2(q+L(w)), hence2(q+A(w)). Selecting between
TWO fixed held registers does not copy an address word or index a growing
pointer bank. Reading its first nonzero bit, and conditionally its second
bit with low-offset toggle/restore, costs one or two persistent probes.
The selected register always finishes with low bit0. All branches, parity
reads, controls, initialization, and both digit updates are charged. No full
complement is recomputed per emitted record. Charge construction once/pass and EVERY digit update. Append the two canonical reply bits using
a maintained O(d)-bit output cursor (V_d<=2^d). Its monotone increments, digit
positions/resets, initialization/copies cost O((V_d+d)w) by ripple charging
WITHIN EACH deterministic request, never across DBs/masks/requests. The public header
is the only additional persistent read, costing O(d) probes/operations. Including parameter generation,
roots, addresses/stack, reads, output and cursor work, total server work satisfies

    U=O(V_d w^2+d^4)=O(n^a).

Client: regenerate coefficients in O(d^4), consume BOTH replies,
scan d-bit Q signs and sum weighted terms. Charge ALL coordinates/cursors/
scratch/copies: O(V_d*d^6+d^8)=O(n^a). Even fresh full-address formation
and simple exact integer coefficient routines fit this conservative bound.

Server and client transient storage, including buffered replies, maintained
addresses, caches and the subset stack, is O(V_d+poly(d)) bits and is discarded.
The stack is request-local, not persistent preprocessing state. Bounds on
U and L hold for every database, index and randomness branch. Probe count,
communication, persistent storage and setup bounds are as established above.

These bounds jointly have the six envelopes stated in the introduction,
with correctness/privacy for every n>=2. Since a<9/10, S=O(n) and setup
index1, they meet the protected caps. Declared monomial-log indices are their
n powers because loglog n/log n tends to0. The setup guarantee remains
O(n log n). Section10 compares the finite bounds with the immediately prior
raw d=2 mod4 construction. All six bounds bind this SAME raw scheme.

## 9. Companion and executable scope

formal.md states the exact retained Lean scope. The raw algebra, support,
entropy and generic counter/traversal facts are supported by their stated
theorems. Legacy packed/planner modules remain as true unused helper facts;
none is a proof of this new operational setup. setup.md supplies that written
algorithm/proof. functional.py is a packed-array functional reference and
finite checker; Python integer convenience operations are not unit-cost
target RAM operations or a full resource certificate.



## 10. Exact finite comparison with the prior raw protocol

Let d_old be the smallest d>=2 congruent2 modulo4 with2^d>=n. Either the
new d=d_old or d=d_old-2. In the former case every protocol parameter,
actual offset and record value is exactly the old one. In the latter case
d=4l and d_old=4l+2 for the SAME l>=1. Then N=N_old/4. The raw payload
is one quarter as large; the gamma n header and byte padding are unchanged
(2N is byte aligned for every d>=2). Hence persistent bits strictly decrease
on those intervals and never increase elsewhere. In particular the public
padding guarantee strengthens from N<16n to N<4n.

For the same l, the volume sum_(j=0)^l binom(d+1,j) strictly increases with
d when l>=1. Thus the exact communication2d+4V strictly decreases on the
new intervals. The exact WORST-CASE combined probe count is4V+2H, rather
than merely bounded by it: put a single1 in the first database position and
zeros elsewhere. Then F_0(x)=F_1(x)=(-1)^Q(x), always nonzero, so every record
requires both bits for every query. Therefore the worst-case count strictly
decreases on the same intervals. This is not a claim of pointwise probe
monotonicity between different-dimension traces on every database.

For example n=65 changes d10 to8, payload2048 to512 bits per server,
header/aligned state2064 to528 bits, worst combined probes294 to210,
and communication288 to200 bits. The primary exponent and all six declared
AST envelopes stay unchanged. The new d=0 mod4 offset pullback, coefficient
labels, two held online addresses and their full costs are written here;
retained specialized d=2 mod4 Lean helpers alone do not prove that branch.
