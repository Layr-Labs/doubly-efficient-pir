# Completed size-prefix PIR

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
The ACTUAL protocol is setup.md Section21. It retains Section20's layout/query/field/tail scheme and nested code, compressing only the outer size128..255 branch. Earlier sections are references. proof.md Section21 points to the final universal prefix proof, pointwise comparison and all six BIT bounds. The exact17-input Lean scope and reused receipts remain as formal.md states.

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

## 8. Base-component worst-case bit accounting and joint bounds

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
raw d=2 mod4 construction. All six BASE bounds bind this same base component. Section12 establishes
the complete actual guarded construction.

## 9. Companion and executable scope

formal.md states the exact retained Lean scope. The raw algebra, support,
entropy and generic counter/traversal facts are supported by their stated
theorems. Earlier revisions retained unused legacy packed/planner modules;
current formal.md lists the retained core and removed modules. No such helper
formalizes the new operational setup. setup.md supplies that written
algorithm/proof. functional.py is a packed-array functional reference and
finite checker; Python integer convenience operations are not unit-cost
target RAM operations or a full resource certificate.



## 10. Inherited even-dimension base-component comparison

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

## 11. Unfiltered reference guard and retained state/query layout

The preceding sections are a fully proved base component. The unfiltered reference
selects between that component on the whole input and the direct sum
below. All selection and layout arithmetic is PUBLIC and independent of DB,
i and coins. No price oracle, empirical profile or nonuniform table is used.

Let H=2 floor(log2 n)+1. For the full component, obtain d,N,l,V as above.
Its exact worst-case prices are

 S_F=8 ceil((2N+H)/8), T_F=4V+2H, C_F=2d+4V.

The S price is the maximum per-server state, including byte padding. Its
combined state is2S_F. These T and C prices count both physical servers.

For the candidate batch, write the ordinary base4 expansion of n as exact
blocks of sizes N_j=4^k, k>=1, in descending order, repeated according to
the digits0,1,2,3, followed by r=n mod4 leftover bits,0<=r<=3. Let
M=n-r, so sum_j N_j=M. Component j uses d_j=log2 N_j (even), l_j=floor(d_j/4),
V_j=sum_(a=0)^l_j binom(d_j+1,a), and DB interval starting at b_j=sum_(h<j)N_h.
There are at most3 floor(log4 n) components. Put E=sum_j V_j and R=sum_j d_j.
For n=2,3 there are no field components and r=n. Define

 S_B0=8 ceil((2M+r+H)/8), S_B1=8 ceil((2M+H)/8), S_B=S_B0,
 T_B=4E+r+2H, C_B=2R+4E+r.

These are literal state sizes and exact worst-case probe/wire counts for
the batch algorithm below, not heuristic estimates. Since2M+r=2n-r<=2N,
S_B<=S_F by monotonicity of ceiling; S_B1<=S_B0. The combined batch state
is S_B0+S_B1, also at most2S_F.

Choose batch iff S_B<=S_F, T_B<=T_F and C_B<=C_F and at least ONE inequality
is strict. Otherwise choose full. All prices are exact nonnegative integers.
This defines one deterministic public algorithm for every n>=2. No mode
flag is stored or transmitted: every party computes the same choice from n.
The full branch is exactly Sections1--8, including its same physical states,
queries, replies, header reads and reconstruction. The extra public planning
work is charged in Section12.

Batch preprocessing and persistent layout. For EACH component and physical
server t, compute the base F_t field table for that component's N_j actual
bits. There is no padding within a component. Concatenate its2N_j indicator
bits (v!=0,v==2) at positions2b_j through2(b_j+N_j)-1. Server0 then stores
ALL r raw tail bits at positions2M through2M+r-1. Server1 stores no tail
copy. Append one public gamma n header: at2M+r on server0 and2M on server1;
pad the final byte with zeros. These are exactly the S_B0,S_B1 sizes above.
No component headers or component labels persist. Each component's public
parameters come from the global n and base4 plan. A literal implementation
may construct the base component including its temporary local header, copy
ONLY its field bits, then erase that entire temporary state; all such work
is paid. Erase/discard input DB copies, transform buffers, temporary fields,
local headers, public/control scratch and all other setup state. Retain only
the described bit strings. The distinction between temporary local headers
and the ONE persistent global header per server is essential to the counts.

Batch queries. Map i to its component/local index if i<=M; otherwise it is
tail position i-M. Draw R independent uniform bits, split into independent
r_j in F2^(d_j), one per field component. Define local index k_j=i-b_j in
the target component and k_j=1 in EVERY other component. For a tail target
all field components use k_j=1. Send q_0,j=r_j and q_1,j=r_j+(k_j-1),
concatenated in the public component order. Each query is exactly R bits,
with no labels or target-component indicator. Even on tail requests EVERY
field component is queried and answered. If R=0, both queries are empty.
The client retains only i and these coins during this request.

Batch answers. Each physical server reads its ONE global n header once,
charging H bit probes. It then processes EVERY field component using its
base-label traversal and dimension-specific physical offset A_j(w), reading
the indicator field at2[b_j+q_t,j+A_j(w)]. Its nonzero-first decoder returns
the same canonical field value, in exactly2V_j reply bits. The local component
header-read step is OMITTED, since no such header is persistent and its
parameters were derived publicly from n. Server0 finally reads and returns
ALL r raw tail bits, on EVERY request, in fixed order; server1 returns no
tail bits. This is not a target-dependent direct read. Each reply has fixed
length2E+r for server0 and2E for server1. No server modifies its persistent
state. There are no further messages or interaction.

Batch reconstruction. Consume the complete replies with the fixed component
lengths, including all dummy-component bits. If the target is in a field
component, apply that component's Section4 reconstruction to its two reply
segments, its local index and its r_j. All necessary coefficients are
regenerated on this request. If the target is in the tail, output its fixed
position in server0's r-bit tail segment. Return no other output and retain
nothing between requests. Returning all at most3 tail bits is permitted:
the privacy requirement hides the target from each server; it does not
require the client to learn no extra database bits.

Perfect correctness follows from the already proved base component in the
selected field block, or the literal copied tail bit. It holds for every DB,
i and all coin vectors, including empty coins for n=2,3. Full mode has the
base proof. There is no average-case branch or permitted failure probability.

Complete-view privacy. Mode, partition, layouts and all message lengths are
functions only of n. Fix DB and either server. In batch mode its ENTIRE
field-query vector is uniform in F2^R: the r_j are independent, and the other
query is their translation by a fixed vector determined by i. This proves
JOINT uniformity, not just marginal uniformity of each component. The server
processes every component and all its prescribed tail bits regardless of i.
Its state, probe decisions, intermediate work, counters and replies are thus
a deterministic function of that fixed DB and its uniform query vector.
Their joint distribution is identical for every i. Empty-vector/raw-only
cases have the same argument with a singleton query space. Full mode uses
the base proof. No correlated hint, secret setup, additional server or
computational assumption is introduced by this composition.

## 12. Unfiltered reference joint resources and finite guard

Public planning is charged. Base4 digits, component lengths/bases, dimensions,
volumes, byte ceilings and guards have elementary binary algorithms using
polynomial(log n) bits and operations. For example compute Pascal rows
through d+1 with O(d)-bit entries, then the at-most O(d) component sums.
All large integers here have O(d) bits and no arithmetic is unit cost.
A conservative O(d^6) bit bound covers these public operations, comparisons,
index-to-component search, copies and loop controls. Recompute as needed on
setup and on EACH request; no persistent public-plan table or advice is free.

Persistent storage is EXACTLY the S price above. Per-server maximum and
combined state are bounded by S_F and2S_F by the guard, hence O(n). Every
DB-dependent bit is in the retained arrays; no input/shadow cache survives.
The reference T price is also exact. A field reply costs one probe if its value
is zero, two otherwise; the r tail reads occur only on server0. Thus
T_batch=4E-Z+r+2H<=T_B, where Z counts zeros over all field slots on both
servers. Choose a DB having a1 at the FIRST position of EACH field block
and zeros at its other positions. Each field F_t is then(-1)^Q(x), never
zero, so Z=0 for all queries; the tail always costs r regardless of values.
This attains T_B. Full mode attains T_F by its single-unit DB. Since the
choice is DB independent, the selected maximum is the true worst-case T
for that n. Communication is exactly C_B or C_F. Consequently the guard
never increases S, combined storage, C or WORST-CASE T relative to the
immediate full-cube predecessor, and selects a strict improvement in at
least one of S/T/C whenever batch is chosen. No all-DB pointwise probe
comparison between the different encodings is asserted.

The T guard implies E<=V, because4E+r<=4V. Therefore both reference branches
satisfy T=O(V+d), C<=C_F=O(V+d), S=O(n). The base entropy proof gives
V=O(n^gamma) and the unchanged exact rational gamma<a. All declared ASTs
for T,S,C,P,U,L consequently remain the same six envelopes, not a claimed
new primary exponent.

Both-server preprocessing: construct each selected component by its paid
blocked setup, copy its literal field bits, discard its local header and
temporary table, and append the small raw tail/global headers. The base
bound sums to O(sum_j N_j*d_j+poly(d))<=O(n*d+poly(d))=O(n log n).
All table construction and erasure are still paid per physical server.
The temporary local headers total O(d^2) bits and work. Sequential global
copying, DB slicing/clearing and fixed raw-tail copying add O(n log(d+2))
bit work using maintained cursors, hence fit this bound. Setup transient
space is O(n+poly(d)), and all is discarded as specified. Full mode retains
the base setup plus charged public planning.

Online addresses have no hidden full-word addition per record. Components
are in descending power4 size. Every earlier2N_h is a multiple of the current
2N_j, so bit base2b_j is aligned to2N_j. Initialize the global address as a
fixed component-base prefix followed by its local d_j-bit query/mask and
one record-bit offset. Local subset edges toggle only the corresponding
low digit(s), preserving the base prefix. In the d_j=0 mod4 branch the two
held addresses share that prefix and complement ONLY local coordinates.
Select between these two fixed registers using local depth parity. Copies,
position calculations, public bases, resets and all per-component root
initialization are charged in polynomial(d) work. This uses a constant
number of live large address registers, not a unit-cost growing bank.
After each component reset its stack/cursors and proceed to the next.
Raw-tail and global-header reads are charged sequentially at their exact
addresses. All reply bits use maintained output cursors.

There are O(d) components with d_j<=d and sum V_j=E<=V. Thus server work is
O(V*poly(d)+poly(d)), including all component initializations and public
planning. Client work for coins, queries, target mapping, consuming BOTH
complete replies, component parsing, phase/offset generation, coefficient
generation and reconstruction has the same conservative form. They are
O(n^a) by the strict entropy gap. Client coins R=O(d^2), and the target
component is never sent as metadata. Request-local memory, stacks, reply
buffers and plan arithmetic are O(V+poly(d)) and discarded; no client hint
or server cache persists. These bounds hold jointly on EVERY DB/index/coin
branch, not through amortization across requests or any random expectation.

For an executed example, n=65 selects one64-bit field block and one raw tail
bit. Compared with the immediate full cube, state drops528 to144 bits per
server, worst combined probes210 to59, and communication200 to45 bits.
At n=1025 these prices are8216 to2072 bits,1554 to311 probes, and1536 to289
wire bits. The guard retains the full cube when its competing prices are
better, such as n=63; it is not an assumption that partitioning always helps.
The executable uses the same formulas and primitive fields; its finite tests
are functional evidence, while the full resource proof is written here.

## 13. Fixed-guard filtered reference protocol and bounds

Retain the EXACT Section11 public guard computed with its UNFILTERED volumes
V and E, plus its chosen mode, component list, persistent states, global
headers, preprocessing, raw tail and queries. This fixed-guard REFERENCE
does not replan with active counts; the actual Section14 extension does. For each field component dimension d_j regenerate
its normalized F3 coefficients c_j,w by Section3, on EACH request. Define

 K_j=sum_(w=0)^d_j binom(d_j,w)
        * indicator[(w<=l_j or w>=d_j-l_j+1) and c_j,w !=0 in F3].

For full mode there is one component with d_j=d, n_j=n and K=K_j. For batch
mode put K=sum_j K_j, and retain the same R and r. The zero test uses the
ACTUAL normalized F3 coefficient, not a characteristic-zero surrogate.
The tested w is the BASE Fourier-label weight. In the d_j=0 mod4 branch
physical offset A_j(w_vector) may have another weight; its physical weight
must NOT replace the base weight in this predicate.

Actual answer override. Read the same ONE stored global n header per physical
server, with H probes. Visit EVERY base subset-tree node of EVERY chosen
component, including internal nodes and nodes with zero coefficient. Execute
all mask/address/stack edge updates exactly as in the reference, preserving
both held local-complement addresses where applicable. At a node with zero
normalized coefficient, perform NO persistent field read, emit NO field bits
and do NOT advance the reply cursor, but still traverse all its descendants.
At a nonzero node perform the same one/two-probe indicator decode and emit
its canonical two-bit value. Server0 still reads and emits ALL r tail bits
in batch mode, with the same stored addresses and fixed order. Server1 emits
no tail. No persistent layout, header address or data value changes.

Thus actual replies have2K bits each in full mode, and2K+r /2K bits in batch
mode. Concatenate component active slots in BASE traversal order. All lengths
and segment boundaries come from n and regenerated public coefficients; no
label, mode bit, active-set encoding or private advice is transmitted/stored.
In raw-only cases K=R=0 and the same fixed r-bit server0 reply remains.

Actual reconstruction override. Regenerate coefficients/K_j to parse the
shorter segments. Visit the same base labels; skip zero-coefficient labels
without consuming a field slot. At every nonzero label consume the next
field value and use its original coefficient and ACTUAL offset A_j(w) in
the original phase formula. The tail begins at reply position2K on server0;
its persisted position is unchanged at2M. Consume the entire actual replies,
select the same target component or raw tail, and discard request state.
No coefficient or header is taken from a persistent cache.

Correctness is identical algebraically: every removed summand has coefficient
zero in the actual field F3, hence contributes zero for EVERY DB, target and
coin vector. All nonzero summands and raw tail values are identical. The
base dyadic lift and decoder proof supply the coefficients; no division by a
factorial multiple of3 is introduced. Correctness therefore holds on every
branch, not merely when omitted table values happen to be zero.

Privacy is the same complete-view proof. Query vectors, randomness, setup
and selected public mode are identical to the reference. Filtering depends
only on public dimensions and base labels. For a fixed DB each server's
entire new trace and response is a deterministic function of the same
jointly uniform query vector, independent of the global target. The at-most3
tail bits remain returned on EVERY request. No interaction, hint or secret
setup is added.

Exact probe/wire comparison. Let E0 be the selected reference field volume:
V in full mode or sum_j V_j in batch mode. Let s=0 in full mode and s=r in
batch mode. For Z active zero-valued slots across both servers, the actual
combined count is

 T=4K-Z+s+2H,     C=2R+4K+s.

The exact worst-case probe count is4K+s+2H, attained by a unit at the first
position of EACH field component as before. Since K<=E0, C drops by exactly
4(E0-K) bits relative to the SAME selected reference plan. More strongly,
for EVERY DB/target/coin vector, with identical preprocessed states and
queries, the new protocol deletes only the two servers' reads at omitted
labels. Each omitted field value previously cost one or two probes on each
server. Therefore

 2(E0-K) <= T_reference-T_actual <=4(E0-K).

Headers and raw tail reads are identical. In particular this is now a
POINTWISE probe improvement relative to the immediately preceding guarded
scheme, not just a comparison of maxima across different layouts. If any
coefficient vanishes on an emitted shell, the saving is strict on every
request at that size. No strict reduction is claimed at sizes whose selected
components have no zero coefficient.

Persistent state and setup procedures are unchanged: same guard, same chosen
field tables, same global header, same input erasure and same temporary
copies. All preprocessing still costs O(n log n); S and combined S are exactly
the reference sizes. No active coefficient table persists. The actual bounds
T,C are no larger than the already bounded reference, so they remain O(n^a).
All six declared ASTs and exact primary exponent remain unchanged.

Online work must count the skipped-node traversal and new public arithmetic.
Regenerate every needed coefficient table on EACH request for BOTH servers
and client, using the Section3 fixed-field bit algorithm. Repeated dimensions
may be regenerated too: at most O(d) components of dimension<=d give a fixed
polynomial(d) bound. Compute all K_j, message boundaries and prefix offsets
with ordinary binary algorithms, charging comparisons, binomial sums,
coefficient scratch reads, copies and controls. At a traversal callback its
base weight is the maintained depth or d_j-depth; looking up the two-bit
public coefficient and testing zero costs polynomial(log d) bit work.
The same full reference tree/edges still run, including all descendants of
omitted nodes; there is no uncharged jump or skipped address update.

The fixed reference guard still implies E0<=V for batch mode, and equality
in full mode. Thus server and client work including complete actual reply
consumption is O(V*poly(d)+poly(d))=O(n^a) by the same strict exact entropy
gap. Request scratch is O(V+poly(d)), all discarded. All header, label/phase,
coin, pointer, parser, output and planning costs remain charged on EVERY
branch with no cross-request amortization. This establishes the complete
joint T,S,C,P,U,L bounds for THIS actual filtered scheme.

For examples, a selected d=4 field component has V=6 but K=5; a d=8 component
has V=46 but K=37; d=12 has V=378 but K=287. For n=17 the selected batch's
worst probes drop43 to39 and wire bits33 to29 with unchanged48-bit state.
For n=257 they drop219 to183 and201 to165, with unchanged536-bit state.
For n=4097 they drop1563 to1199 and1537 to1173. Sizes such as n=65, whose
selected d=6 component has no zero coefficient, retain the reference counts.
These follow exact public counts; the executable additionally verifies the
literal two-version state/query equality and pointwise probe inequalities.

Public coefficient filtering already appeared in earlier lineage40; it is
explicitly credited rather than claimed as a new technique. This application
keeps the new even-dimension BASE-label/physical-offset distinction and exact
base4/global-header/raw-tail wrapper, all with the paid nlogn setup.

## 14. Active-price reference guard extension

Let P0(n) be the exact public plan returned by Section11's UNFILTERED guard.
It is the selected plan of the filtered reference in Section13. For ANY
specified full or exact-batch plan P, let K(P) be its active field volume,
R(P) its per-server query length, s(P)=0 in full mode or r in batch mode,
and S(P) its literal maximum byte-aligned state size. Compute its ACTUAL
filtered worst-case prices using regenerated normalized F3 coefficients:

 T*(P)=4K(P)+s(P)+2H, C*(P)=2R(P)+4K(P)+s(P).

These are the attained maxima and fixed wire lengths proved in Section13,
not the unfiltered volumes in the old selector. All calculations use binary
integers and the same exact coefficient generator, never a table oracle.

Actual plan selection is this one deterministic algorithm from public n:

  1. Compute P0 by the retained Section11 unfiltered selector.
  2. If P0 is batch, KEEP it exactly and stop selection.
  3. Otherwise build the same exact base4 batch candidate B of Section11.
  4. Regenerate active counts for P0 and B. Select B iff
       S(B)<=S(P0), T*(B)<=T*(P0), C*(B)<=C*(P0),
     with at least ONE strict inequality. Otherwise retain P0.

This is an EXTENSION of eligible batches, not an assertion that every batch
helps. It never replaces an old batch by a full cube. In the functional
reference, reference_plan is the literal old selector and guarded_plan is
this actual extension. Calls to filtered_stats within the new selector pass
an EXPLICIT plan; they do not recursively call the selector. Termination and
public uniform generation follow from bounded digit/Pascal loops.

Once the plan is selected, use EXACTLY its Sections11/13 physical states,
preprocessing, product query vector, filtered bare-component answers,
one global header per server, fixed server0 raw-tail segment, and active
reconstruction/parser. Every field component is still queried/answered on
EVERY request, with independent coins and dummy local index1 off target.
No mode, target component, active-set data or price is sent as extra metadata;
all parties recompute the same plan from n. Client remains stateless.

Perfect correctness and complete one-server privacy follow for each chosen
plan from the common component/composition/filter proofs. Selection depends
only on n, not DB, index or coins. The ENTIRE query vector has the appropriate
joint uniform distribution at that plan's fixed length. Fixed tail responses
and all adaptive indicator reads remain included in the deterministic local
view argument. There are still exactly two physical servers, one round,
no private hint, no correlated setup secret and no computational assumption.

Finite monotonicity relative to the IMMEDIATE filtered reference: old batch
plans are identical, so their states/counts are identical. A newly selected
batch has all three prices no larger by the explicit guard and one strict.
The old full state has identical size S(P0) at EACH server; batch server1
has no tail copy and its size is <=S(B). Thus combined new state is also no
larger than old combined2S(P0). The T* price is attained by a unit at the
first position of each selected component and all tail bits always read.
Therefore maximum S, combined S, fixed C and WORST-CASE T never increase
for ANY n, with a strict improvement when a new batch is accepted. The
changed encoding/query dimensions prevent a claimed pointwise all-DB T
comparison; Section13's pointwise statement concerned its fixed reference
plan, not this new cross-plan choice.

Both-server setup includes NEW public planning/coefficient generation before
choosing a layout. The O(d) candidates/components have dimensions<=d. Pascal,
normalized coefficient, active count, prefix and price calculations have a
fixed polynomial(d) bit bound, conservatively O(d^6). Every comparison,
loop, copy and digit operation is charged. No active table persists. The
chosen full cube still costs O(Nd+poly(d)); a chosen batch costs
O(sum_j N_j*d_j+poly(d))<=O(n log n). Input copying/erasure, all paid small
Walsh tables, temporary local headers, global field copying, fixed raw tail,
global headers and byte padding remain counted as before. Thus actual
P=O(n log n); claiming identical complete setup work would omit the new
public computations, so only its proved envelope is retained.

Raw traversal needs a NEW bound. The original unfiltered guard implied E<=V
for its selected batch. An added active-priced batch need NOT satisfy that
inequality. Do NOT infer raw work from the shorter active replies. Instead
there are at most O(d) components with d_j<=d and l_j<=l. Termwise binomial
monotonicity gives V_j<=V for EVERY component. Hence sum_j V_j<=O(d)*V.
Both server trees still traverse ALL those raw nodes/edges, even inactive
ones. All field/global-prefix addresses, two local-complement registers,
stack operations, zero tests, output cursors, repeated coefficient generation
and component resets are charged. The extra factor d is a fixed polynomial
and gives O(V*poly(d)+poly(d)) work. Client plan/coin/query generation,
complete reply consumption, active framing, coefficient/phase reconstruction
and discarded scratch have the same conservative form.

The unchanged entropy certificate proves V=O(n^gamma), gamma<a. Thus actual
U,L remain O(n^a) on EVERY branch despite that raw-work factor. Actual T,C
are no larger than the already bounded filtered reference prices, and S
(including combined state) is no larger, hence T,C=O(n^a), S=O(n).
Together with P above these are the SAME six declared ASTs for ONE actual
scheme. No primary exponent reduction is claimed. Public query coins total
R=O(d^2); request scratch is O(d*V+poly(d)) and discarded. No state/cost is
amortized over databases, masks, targets or requests.

For n=304 the old selector keeps a full d=10 cube. The extension accepts
256+16+16+16: active K=37+5+5+5=52, R=8+4+4+4=20. State drops2072 to632
bits per server, worst probes302 to242 and wire bits288 to248. The larger
query (40 instead of20 combined bits) is INCLUDED in that wire comparison.
For n=5888 the extension accepts4096+1024+256+256+256. Its raw volume583 is
GREATER than the full cube's576, so the old E<=V argument would be false.
Its active K=287+67+37+37+37=465 nevertheless gives state32800 to11808,
worst probes2290 to1910 and wire2268 to1952. This illustrates both the
resource improvement and the need to charge the full raw traversal.

The executable main tests distinguish actual new-protocol retrievals from
source-identical base-helper receipts reused from52. Python word operations
are functional conveniences; all uniform bit-cost links above are WRITTEN.
Public active-price guarded selection already appeared in earlier lineage40
and is explicitly credited rather than presented as a new generic technique.

## 15. Exact-size reference block refinement

Compute the EXACT public Section14 plan P0(n), called active_reference_plan
in the functional reference. If it is full/cube and n<N, KEEP it unchanged.
If it is full/cube and n=N, regard it as one exact block with M=n and no
raw tail; inspect that original block once. If no split is made, retain
its original full mode. If it is batch, inspect each ORIGINAL selected
block exactly once. A block of
dimension d and size2^d can be replaced by its four contiguous equal
quarters of dimension d-2 ONLY if d>=4 and

  4 K(d-2)<=K(d),
  16 K(d-2)+8(d-2)<=4 K(d)+2d.

Here K is the same regenerated normalized F3 active count. If the test
fails, keep that block. If it passes, replace it by four blocks with bases
base+i*2^(d-2), i=0,1,2,3, in that order. Do NOT recurse on these new blocks.
The fixed raw tail, total field length M, global n headers and byte padding
remain the same. Recompute all component dimensions, raw volumes, query
length R and active lengths from this final ordered list. Both servers and
the client independently derive this list from public n every request;
there is no mode label, n-indexed advice, saved planner table or secret.

Each block's worst probe contribution is4K(d), whereas its total wire
contribution INCLUDING BOTH queries is4K(d)+2d. The replacement contributes
16K(d-2) probes and16K(d-2)+8(d-2) wire bits. The two inequalities therefore
prove simultaneous nonincrease of both prices. They are applied independently
on disjoint original blocks; summing them proves total worst T and total C
never increase from Section14. Storage still has exactly2M field bits,
the same server0 tail/global headers and padding, so both server sizes and
combined size are exactly equal. The raw field contents can differ: this
is NOT a pointwise all-DB probe comparison between encodings.

Use exactly the Sections11/13 state, setup, query, filtered-answer and
reconstruction algorithms on the FINAL list. All quarters are queried on
EVERY request with independent uniform coins. The local target/dummy1 rule
and fixed raw tail are unchanged. Contiguous quarters partition the old
block without overlap or loss; the target quarter uses its correct local
index. Consequently perfect component correctness, zero-summand omission,
field/raw-tail parsing and complete-vector one-server privacy apply just
as before. The final whole-vector length/distribution depends only on n.
Different targets translate independent masks in the fixed selected vector;
all complete adaptive local traces/replies are deterministic functions of
that vector and the deterministic database state. No component-selection
signal is sent and no marginal-only privacy argument is used.

There are at most FOUR times as many final field components as in Section14,
hence O(d) for full comparison dimension d. Every component dimension is
at most d, and its raw volume at most V by the same binomial monotonicity.
Thus total RAW traversal remains O(d)V, including ALL inactive nodes and
edges. Public active counts/refinement comparisons, prefixes, both physical
address registers, stack transitions, framing, output cursors, scratch
coefficient lookups, coin generation and full reply consumption retain the
written O(V poly(d)+poly(d)) bit bound, with a different fixed polynomial.
The extra pass through the O(d) original blocks uses binary integer
arithmetic and recomputed coefficients, conservatively O(d^6) bit work.
No extra data survives a request. The existing strict gamma<a certificate
absorbs every fixed polynomial(d) overhead, so actual U,L=O(n^a).

Setup is genuinely run on the NEW quarter blocks, not claimed byte-identical
to its parent. Use the same paid nlogn raw transform on each new component,
copy only its raw fields into the final global state and erase temporary
headers/tables/input/scratch. The sum of final component sizes is still M
and sum size_j*dimension_j<=n log n. Public selection/refinement adds only
poly(d), including count/price arithmetic and all copying/control. Therefore
total BOTH-server P=O(n log n). Persistent S is unchanged O(n), combined too.
The guarded probe/wire sums above are at most their Section14 bounds, so
actual T,C=O(n^a). Together these establish the SAME six declared ASTs for
ONE uniform two-server, one-round, perfectly correct/private actual scheme.
There is no amortization over requests, coins, targets or databases.

Strict finite examples: at n=4097 the original batch has one exact d=12
block with K=287 and one raw tail bit.
Four d=10 quarters have total K=268. Global H=25 gives worst probes1199
versus1123, and total wire1173 versus1153; each state remains8224 bits.
Every declared maximum is attained by a unit at the first entry of EACH
FINAL component. Query bits rise from24 to80 combined and are INCLUDED.
At n=65537 its d=16 exact block has K=2534 versus4K(14)=2240; the replacement
saves1176 worst probes and1096 total wire bits. Any noneligible block is
kept. No primary exponent reduction is claimed.

All25 formal inputs remain unchanged from49/50/51/52/53; prior matching49
build/Audit receipts are reused without asserting a fresh compile. This
one-level guard/composition and its operational bounds are WRITTEN. The
functional experiment explicitly distinguishes actual refined-protocol
retrievals from reused source-identical base helpers. Generic guarded block
selection/composition is established lineage, not claimed as a new idea.

The exact-size full extension above is the final actual rule. The previous
batch-only refinement is precisely exact_reference_plan(n,include_exact=False);
actual requests always use the fixed default True. This flag exposes a
REFERENCE helper for comparison, never a query input or private hint. For
all previous batch plans, final plans/algorithms are identical. For previous
full plans with n<N they are identical too. Only full n=N can be changed.
There the logical one-block representation has identical field length,
header, no tail, one query dimension and active prices as the full cube.
The same two split inequalities therefore prove exact nonincrease of S,
combined S, worst T and fixed C against the immediate batch-only parent.
Four quarters cover ALL actual n entries; no padded/dummy block convention
is needed. The preceding complete correctness/product-privacy/setup and
O(d)V raw-work arguments apply unchanged with at most four exact components.
At n=4096 this newly eligible full plan now splits: S remains8224 bits,
T drops1198 to1122 and C drops1172 to1152, including query rise24 to80.
This is a finite full-plan improvement, with the same six declared bounds
and no pointwise all-DB probe or primary exponent reduction claim.

## 16. Padded-quarter reference extension

Compute the EXACT Section15 reference plan P0(n), called
exact_reference_plan. If it is batch, KEEP it. For a full plan of dimension
d<4 keep it too. Otherwise N=2^d, q=N/4, e=d-2 and b=ceil(n/q).
Construct b contiguous components of PUBLIC padded size q at bases jq,
0<=j<b. Every component has at least ONE real DB bit. Its local database
is DB[jq:min((j+1)q,n)] followed by q-minus-its-length EXPLICIT zero bits.
There are NO wholly empty components. Let M=bq and r=0. Compute V(e),
K(e) by the same normalized coefficient generator. Candidate prices are

 S=ceil8(2M+H), T*=4bK(e)+2H, C*=2be+4bK(e).

Compare these with P0's literal S and filtered T*,C*. Accept iff all three
are no larger with at least one strict. Otherwise keep P0. The actual
function quarter_reference_plan uses default include_padded=True; False is only the
public Section15 reference helper, not a query input or private hint.
Explicit plan arguments to filtered_stats prevent recursive selection.

If accepted, use exactly the common state/query/filtered-answer/parser code
on this FINAL list, with ONE global original-n header per server, no raw
tail and final byte padding. The local primitive is run on q bits including
explicit padding; its TEMPORARY q-header is discarded after copying only
field records. Persistent field length is M, which CAN exceed n, not n-r.
Header reads start at2M; the client uses original n and these public sizes.
The last actual target has local index<=its real length<=q. All components
are queried on EVERY request with independent coins and off-target dummy1.

Correctness for every DB/index/coins follows from the established primitive
on these q-bit databases, which contain the actual requested bit unchanged.
Every padded zero is a public constant, not advice or a zero-read oracle.
Complete one-server privacy follows from the ENTIRE fixed-length jointly
uniform product query vector and deterministic DB state/trace/reply argument.
Choosing/padding the list depends only on n. Raw fields, all active reads,
headers, queries/replies and local adaptive views remain charged. There
are still two servers, one round, stateless client and no secret setup.

At least one real bit per component makes the unit at EACH component's
first real position a legal n-bit DB. Its fields are all nonzero, so the
stated T* is attained. Thus S, combined S, worst T and fixed C never increase
against Section15 by the explicit guard. No pointwise same-DB T claim is
made. Existing batch plans and all failed full candidates are identical.

Minimal even d gives n>N/4=q. Hence b<=4 and M<n+q<2n; also M<=N. Both
server states including headers/padding and combined storage are O(n).
All accepted components have e<=d and V(e)<=V(d), so raw traversal is at
most4V(d). Existing branches retain their O(d)V bound. Regeneration,
selection, address/prefix/stack moves, zeros, framing and full consumption
retain O(V poly(d)+poly(d)) BIT work; the strict gamma<a gap absorbs it.
Both U,L=O(n^a), and guarded T,C=O(n^a). No public table persists.

Setup ALLOCATES/COPIES the real local input and WRITES every padding zero,
then executes the paid transform/copy/header-erasure procedure. Erasing
all temporary buffers, original input and public working tables is paid.
Padding/copying/erasure costs O(M) bit work; sum q*e=M*e=O(n log n).
Public planning is poly(d). Total BOTH-server P=O(n log n), with no free
zero initialization or amortization. All six declared ASTs are unchanged.
At n=185 this accepts three q=64 components (last has57 real bits): S528
to400, T178 to126, C164 to132. Both queries are included. Formal inputs
remain the same25; this actual extension is WRITTEN. The obsolete helper
test driver is omitted; external52 helper receipts bind unchanged component
functions, not a fresh helper execution. Actual main reports zero such runs.

## 17. ACTUAL constant-depth padded-block selection

The complete final algorithm, perfect correctness/whole-view privacy proof,
finite S/combined S/T*/C guard comparisons and ALL SIX uniform bit-cost
bounds are in setup.md Section17, titled ACTUAL constant-depth padded-block
selection. It is part of the evidence for every claim, not an external
assumption. That section takes the Section16 plan above as reference,
keeps every old batch, and considers exactly three public padded levels
on remaining full plans, with at most256 nonempty components. All component,
header, zero-initialization and filtering definitions remain as specified
above. Current formal.md records the fresh17-input companion scope.

## 18. ACTUAL shorter self-delimiting headers

The complete final size encoding/parser, unchanged-layout specification,
perfect correctness/whole-view privacy, exact pointwise probe/storage
comparison and all SIX uniform bit-cost bounds are setup.md Section18.
Both files are evidence for every claim. This definition is authoritative
over the retained earlier gamma-header references.

## 19. ACTUAL refined size header

setup.md Section19 specifies the final constant six-size prefix refinement,
forward-only parser, complete perfect correctness/privacy argument, exact
pointwise probe comparison and all SIX uniform bit-cost bounds. Both files
are evidence for every claim. It is authoritative over earlier header
references. Sizes>=8 retain exactly the Section18 codeword, and all final
layouts/field/tail/query/reply parameters remain the same.

## 20. Operative nested size header compression

The ACTUAL scheme uses setup.md Section20, which supersedes Section19's
nested length grammar and parser. It supplies the universal prefix proof,
perfect correctness/complete-view privacy, pointwise S/T/C comparison and
ALL SIX jointly uniform charged bit bounds for this ONE scheme. All field,
query and reply operations remain the retained preceding construction.

## 21. Operative completed size-prefix grammar

The ACTUAL protocol is setup.md Section21, supplying the full new prefix
grammar/parser, universal correctness and complete-view privacy composition,
pointwise S/T/C comparison and all six paid joint bounds. Retained fields,
query/reply operations and preprocessing are specified in preceding sections.
