# Quadratic-phase two-server PIR with linear storage

Source: Alexandra Henzinger and Seyoon Ragavan, *Doubly-Efficient Private
Information Retrieval from Modular Forms*, arXiv:2611.11859v1, Section 6.
This submission instantiates that paper's elementary two-server construction.
It does not use its modular-form existence results or its succinct n+1-bit
compiler. The protocol and algebra needed here are proved below. Ordinary
fixed-width field records, packed input bits and bounded padding suffice for
O(n) storage under this challenge. No new PIR construction is claimed.
Relative to the included finite-difference reference, this changes the server
encodings and reconstruction and improves the claimed storage, setup and probe
envelopes. All bounds below concern worst-case bit operations, not field-operation
unit costs. Put a=811278125/1000000000.

## 1. Uniform parameters and bit representation

For each d in {2,6,10,...}, let p(d) be the smallest prime strictly greater than d,
b(d)=floor(log2 p(d)), and w(d)=ceil(log2 p(d))=b(d)+1. Select the smallest d
in this sequence for which 2^d b(d) >= n. Set p=p(d), b=b(d), w=w(d), N=2^d,
and ell=(d-2)/4. Integers, field elements and addresses use ordinary binary
representations. F_p elements are canonical residues 0,...,p-1 in exactly w bits.
Trial division through the candidate minus one decides primality uniformly.
The standard Bertrand postulate gives d<p<=2d for d>=2; no probabilistic prime
search is needed. Scanning d and trial division thus costs poly(d) bit operations.
This familiar elementary prime theorem is the only number-theoretic existence
fact used; no modular-form or prime-in-short-interval theorem is used.

Pad the n input bits with zeros to a string of N b bits, split into consecutive
b-bit records, and interpret each as its binary integer z_v<2^b<p. Records are
indexed by v in F_2^d in increasing binary order from 0 to N-1. Input bit i (one
based) belongs to record I=floor((i-1)/b), at offset (i-1) mod b. The client
recovers that record and returns that bit in the same fixed binary convention.
The padding, field and dimensions depend only on public n. They never depend
on DB or i. Nothing from preprocessing is sent privately to a client.

For x in F_2^d define pi(x)=|x| mod 2 and Q(x)=|x|(|x|+1)/2 mod 2.
Equivalently Q(x)=sum_{1<=j<=k<=d} x_j x_k over F_2. Write
B(x,y)=Q(x+y)+Q(x)+Q(y); this is bilinear and equals
< x,y > + pi(x)pi(y). All vector additions and exponents of -1 are in F_2;
all signed scalar sums/products and divisions below are in F_p.

Let W consist of vectors with weight <=ell or weight >=d-ell+1. Enumerate first
the low-weight vectors by increasing weight and lexicographic supports, then
the high-weight vectors as complements of vectors of weight <=ell-1 in that
same order. The second list is empty if ell=0. Lists are disjoint. Let V=|W|.
The implicit order fixes every reply position; no address labels are transmitted.

Define the field-valued function
G(x)=product_{j=1}^ell (1-(|x|+pi(x))/(4j)).
The empty product is one. Every denominator is invertible since 4ell=d-2<p.
Set c_u=2^(-d) sum_{x in F_2^d} G(x)(-1)^{<u,x>}. These coefficients depend
only on |u|, and only coefficients for u in W are needed. Section 4 specifies
poly(d)-time generation without enumerating all N points online.

## 2. Algorithms

Preprocess: For server t in {0,1}, form the N-entry field table
F_t(x)=sum_{v in F_2^d} z_v (-1)^{Q(x+v)+t Q(v)}.
Both tables are generally different. Store each entry in w consecutive bits,
ordered by its d-bit index. The persistent state on server t is exactly this
Nw-bit array plus at most O(d) public metadata if desired. Public n is an input
to Answer; the algorithm can regenerate all other parameters. The original DB,
padding and all intermediate arrays are discarded with charged erasure.
Section 4 gives an explicit fast transform for building both tables.

Query: Compute I and its d-bit vector. Choose d independent fair bits r.
Send q_0=r to server 0 and q_1=r+I to server 1. Retain r,I and the desired bit
offset for reconstruction only. There is no inter-request client state.

Answer_t: For each u in W, read the w individual bits at the field entry
F_t(q_t+u) and append those w bits to the reply. Do not read or write other
persistent data. No server randomness or further message is used. The table is
immutable. Generate addresses and all parameters in transient working memory.
Thus total online persistent probes are exactly 2wV, even when entries repeat
between the two servers. The two replies have exactly wV bits each.

Reconstruct: Decode the reply fields A_t(u). Generate c_u as in Section 4, and
compute in F_p

R=(1/2) sum_{u in W} c_u [ (-1)^{Q(q_1+u)} A_0(u)
             + (-1)^{Q(q_0+u)+Q(I)} A_1(u) ].

Return the specified bit of the b-bit binary representation of R. Correctness
below proves R=z_I<2^b, so this representation is always defined in honest
execution. No subsequent query or table read is allowed or needed.

## 3. Complete correctness and complete-view privacy

First establish a sparse cone identity. If Q(x)=0, then |x| is 0 or 3 modulo 4.
For nonzero such x, |x|+pi(x) is one of 4,8,...,4ell, because d=4ell+2.
Therefore G(0)=1 and G(x)=0 for every nonzero x on this cone.

For a bit z, z=(1-(-1)^z)/2 in F_p. Consequently
|x|+pi(x)=(d+1-sum_j (-1)^{x_j}-(-1)^{pi(x)})/2.
Expressing G using this identity makes it a polynomial of degree <=ell in the
characters X_j=(-1)^{x_j} and Y=(-1)^{pi(x)}. Reduce X_j^2=Y^2=1. A monomial
without Y is a character of weight <=ell; one with Y is the character of the
complement of a support of weight <=ell-1. Thus its Fourier support is contained
in W. Character orthogonality over F_p follows by pairing each vector with its
translate in a coordinate where a nonzero character has coefficient 1; the two
signs cancel. The zero character sums to 2^d, which is invertible since p is odd.
It proves Fourier inversion G(x)=sum_{u in W}c_u(-1)^{<u,x>}.

The bilinear identity gives Q(x+u)+Q(u)=Q(x)+<u,x+pi(x)1>.
If Q(x)=0, inversion therefore gives
sum_{u in W} c_u (-1)^{Q(x+u)+Q(u)} = G(x+pi(x)1).
If x has even weight, this equals G(x). If x has odd weight and Q(x)=0,
its weight is 3 modulo 4. Since d=2 modulo 4, its complement also has positive
weight 3 modulo 4, and G on that complement is zero. (The complement cannot
be zero since d is even.) At x=0 the expression is one. We have proved

sum_{u in W} c_u (-1)^{Q(x+u)+Q(u)} = 1[x=0], whenever Q(x)=0. (1)

Now expand the reconstruction formula using q_0=r,q_1=r+I and both table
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
long division O(h^2); conservative polynomial bounds cover extended Euclid.
No arbitrary-precision or field operation is unit cost. A data-memory probe
reads one bit. A field read costs w probes; addressing those bits uses explicit
O(d+log w)-bit addresses. Transient RAM indexing and counters are charged.

Efficient setup follows from the identity Q(x+v)=Q(x)+Q(v)+B(x,v).
Let M be the d by d matrix with zero diagonal and all off-diagonal entries one.
Then B(x,v)=<Mx,v>. Over F_2, M=Id+11^T; since d is even, M^2=Id, so M is
invertible and computable by parity and XOR in O(d) bit work. Form
h_t(v)=z_v (-1)^{(t+1)Q(v)}, perform the unnormalized Walsh transform
H_t(y)=sum_v h_t(v)(-1)^{<y,v>}, and store
F_t(x)=(-1)^{Q(x)}H_t(Mx). The transform is computed by d butterfly passes
(a,b)->(a+b,a-b) in F_p on the two coordinates differing in the pass bit.
Induction on processed bits proves the displayed Walsh sum, with no division
or approximate arithmetic. Signs, both transforms, layout permutation, padding,
input packing, both final copies and every erasure are charged.

For online coefficient generation, precompute Pascal binomial counts through d
using O(d)-bit integers. For each s in {0,...,d}, let
K_t(s)=sum_j (-1)^j binom(s,j) binom(d-s,t-j), where an invalid binomial is zero.
For fixed u of weight s, vectors x of weight t with exactly j ones in its support
number binom(s,j)binom(d-s,t-j). Therefore
c_s=2^(-d) sum_{t=0}^d [ product_{j=1}^ell (1-(t+(t mod2))/(4j)) ] K_t(s)
in F_p. This gives exactly the coefficients in Section 1, using polynomially
many O(d)-bit integer and O(log d)-bit field operations. Compute field inverses
by extended Euclid, or use repeated squaring to exponent p-2 (Fermat's theorem).
The ordinary elementary field and character identities used here need no
nonuniform lookup table. Conservatively all parameter/unranking/coefficient
work, scratch indexing included, takes O(d^12) bit operations and polynomial(d)
transient bits, on client and/or servers. This loose exponent is explicit,
fixed and independent of n. It need not be hidden in a field-operation model.

Enumerate W by combination iterators, not by filtering all N vectors. Each
emitted vector and complement requires O(d^2) bit operations including counters
and transient addresses. Query generation and target unranking are elementary
binary division and indexing. Each online server address is (q+u)w plus a bit
offset, in O(d+log w) bits; its formation, all w reads and reply appends cost
poly(d) operations per field. The client consumes every reply in order, computes
the signs from weights/parities, and updates one field accumulator per reply.
It does not perform a separate exponential computation per coefficient. Query
and all reconstruction, output extraction and client erasure are bounded by
O((V+1)d^12) bit operations. Both servers together obey the same bound. Temporary
server/client space can be O(Vw+poly(d)) with buffering and is discarded after
the query. It holds no uncharged persistent preprocessed database.

## 5. Parameters and the exact rational probe index

The elementary bound d=O(log n) follows by choosing the first d=2 mod 4 with
2^d>=n: b(d)>=1 and this d is at most ceil(log2 n)+4. For n sufficiently large,
minimality at d-4 gives 2^(d-4)b(d-4)<n. Since p(d-4)>d-4 and p(d)<=2d,
b(d-4) is bounded below by a positive constant times log2 d, while
w(d)<=log2(2d)+1=O(log d). It follows that
Nw=2^d w<16n w/b(d-4)=O(n).
This also proves d=Omega(log n), since n<=N b(d)<=2^d O(log d). Thus d is
Theta(log n). Finitely many small n use the same algorithms and have no effect
on any Big-O bound. Total storage on both servers is 2Nw+O(d)=O(n).

Set gamma=log2(4/3^(3/4)). Since ell<=d/4, the binomial theorem bounds the low
ball by (4/3^(3/4))^d=2^(gamma d); the high ball is no larger. Thus V<=2*2^(gamma d).
Here gamma is used only in this proof; the structured envelope has rational
exponent a. To prove gamma<a without relying on a numerical approximation,
let
A=2 sum_{j=0}^{31} (1/2)^(2j+1)/(2j+1),
B=2 sum_{j=0}^{31} (1/3)^(2j+1)/(2j+1)
     + 2(1/3)^65/(65(1-1/9)).
Integrating the geometric series gives ln((1+z)/(1-z))=2 sum_{j>=0}
z^(2j+1)/(2j+1), with remaining tail after j=31 at most
2 z^65/(65(1-z^2)). Consequently A<ln3 and ln2<B. The explicit rational
inequality

3A-4(2-a)B > 1/1000000000 > 0 (2)

is verified by ordinary integer multiplication by the positive common
denominator of the displayed finite sums. It implies gamma<a. No logarithm
value supplied by floating point is a premise.

Since d<=ceil(log2 n)+4, 2^(gamma d)=O(n^gamma). For each fixed c,
(log n)^c=O(n^(a-gamma)): to see this, set y=ln n and choose an integer k>c;
the exponential series exp((a-gamma)y)>((a-gamma)y)^k/k! eventually dominates
y^c. Therefore O((V+1)d^12)=O(n^a). This strict slack simultaneously absorbs
all online bit addressing, field bit widths and public-parameter costs. The
same reasoning gives 2wV+2d=O(n^a). No unrepresented n^{o(1)} factor is being
silently equated with n^gamma or with the rational scored envelope.

For setup, using the packing inequality Nw=O(n), there are O(Nd) transform
butterflies. Conservatively charge O(d w^2) bit work for each: schoolbook field
arithmetic takes O(w^2) logical bit steps, and charging O(d) for each such step
covers explicit persistent and transient bit-address updates, read/write costs,
and counters. This also covers the O(w) bits loaded/stored per operand, with
a separately formed O(d)-bit address for each bit. Thus the complete transforms
cost O(N d^2 w^2)=O(n d^2 w)=O(n d^3), since w=O(log d)=O(d).
Initialization, packing, permutation, both copies and erasure fit this bound:
each entry needs at most O(d w^2+d^2) work, and all n input bits cost at most
O(d^2) each with conservative indexing. The additive O(d^12) parameter work
is O(n d^3) because d=Theta(log n). Therefore total worst-case setup is
O(n(log2 n)^3). This includes all temporary memory accesses and both-server
computation; no oracle or free precomputation is used. Online persistent probe
accounting remains exactly 2wV.

## 6. Six joint envelopes and policies

For this one scheme and the same public parameter rule, the six full claimed
Big-O upper envelopes are T=n^a, S=n, C=n^a, P=n(log2 n)^3, U=n^a, L=n^a.
All are worst case over DB, index and every branch of client randomness.
S is the maximum per-server persistent bits; combined storage is also O(n).
Exact communication is 2d+2wV; even O(d) framing fits the envelope. Parameter
work is regenerated and charged, not an uncounted persistent advice string.
The family is one finite uniform program for all n>=2.

These envelopes satisfy S=O(n log^2n), P=O(n^3 polylog n), and the 0.9 exponent
caps for C,U,L, since a<0.9. Taking logarithms shows the growth indices in order
are a,1,a,1,a,a: log log n / log n tends to zero. All six original claims must
be accepted jointly for the primary score a to apply. These are upper-envelope
indices, not tight lower bounds or a constant-probe result. No constant-probe
milestone is claimed. A local format check, finite experiment or advisory
critique is not mathematical acceptance by the configured verifier.
