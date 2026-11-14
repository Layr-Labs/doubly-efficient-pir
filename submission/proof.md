# Core algebra for FINAL U73

This file,protocol.md,codec-foundations.md,rank-refinements.md,query-profiles.md,weighted-query-profiles.md,dyadic-query-partitions.md,exact-mask-directories.md,carried-rank-directories.md,general-carry-partitions.md,bidirectional-local-scans.md,shared-local-scans.md,conditional-local-storage.md and resource-accounting.md completely define and prove the submitted construction. The quadratic PIR principle is attributed to Henzinger and Ragavan,arXiv2611.11859v1 Section6;the dyadic cone proof and all required details follow. No previous acceptance or external proof is a premise.

## 1. Binary vectors and the original radial kernel

External requests use i in [n]={1,...,n}. The client Query and Reconstruct algorithms set
h=i-1, the zero-based input position. All component starts, intervals, record
labels and raw offsets below are zero-based. Target membership and extraction
use h; the helper target I is zero-based. Computing h costs O(log n) bit work.

All vector operations and exponents of -1 use F_2. Stored logical fields and
signed scalar operations use the commutative ring R_B=Z/(2^B+1) for a positive public integer B. Its modulus m_B is odd, so 2 is a unit. Write rho for the canonical homomorphism Z[1/2]->R_B. Fix any even e>=2, N=2^e, k=floor(e/4).
A helper input consists of EXACTLY N arbitrary records z_v in R_B, indexed by the e-bit vector v. Its target I is any zero-based index below N. The bit-database conversion in protocol.md uses no padded helpers. Let pi(x)=|x| mod2 and
Q(x)=|x|(|x|+1)/2 mod2 = sum_{1<=j<=h<=e} x_j x_h.
The polar form is B(x,y)=Q(x+y)+Q(x)+Q(y)=<x,y>+pi(x)pi(y).
Define Mx=x+pi(x)1. It is symmetric, M^2=Id for even e, and
B(x,y)=<Mx,y>. In particular B(Mu,x)=<u,x>. M is not assumed to preserve the cone.

Let W_e be the labels u with |u|<=k or |u|>=e-k+1. Its public order is the
low-weight labels by increasing weight and lexicographic support, then the
complements of labels of weight <=k-1 in that same order. The second part is empty when k=0. A label u is queried at physical offset M u;its coefficient stays attached to u.

For Boolean x define the auxiliary rational function

G_e(x)=product_{j=1}^k (1-(|x|+pi(x))/(4j)).

For the empty product use one. Define rational Fourier coefficients
c^Q_u=2^(-e) sum_x G_e(x)(-1)^{<u,x>}. The next section proves they and all
G_e values are in Z[1/2], so they can be reduced to R_B. Write g_e and c_u
for the reductions. Use A_e=W_e, INCLUDING any coefficients that reduce to zero, and v_e=|W_e|. These public labels depend only on e. Their order is the displayed sparse combination order, which does not scan the whole cube.

## 2. Dyadic values, sparse support, and the cone identity

For weight t put z=(t+(t mod2))/2 and h=floor(z/2). Over Q,
G_e(t)=(-1)^k binom(z/2-1,k), using generalized binomials. If z=2h is even,
this is an integer: h=0 gives one via binom(-1,k)=(-1)^k, and otherwise
ordinary integer binomials apply. If z=2h+1 is odd,

G_e(t)=(-1)^k sum_{j=0}^{min(h,k)} binom(h,j)
             (-1)^(k-j) binom(2(k-j),k-j)/4^(k-j).                 (D)

To prove (D), the formal series H(X)=sum_{b>=0}(-1)^b binom(2b,b)X^b/4^b
satisfies H(0)=1 and 2(1+X)H'(X)+H(X)=0 by its consecutive coefficient ratio.
Multiplying by (1+X)^h gives the unique constant-one formal solution of
(1+X)F'(X)=(h-1/2)F(X). Its coefficient of X^k is binom(h-1/2,k), as follows
by comparing coefficients recursively over Q. Taking that coefficient gives
(D). Every denominator there is a power of two. Thus all Boolean values
and all Fourier averages are in Z[1/2]. The homomorphism
rho(A/2^b)=(A mod m_B)*2^(-b) in R_B is well-defined by common power-of-two
denominators and preserves addition/multiplication. We reduce values and
identities through rho, never individual undefined inverses of 4j modulo m_B.

When Q(x)=0, its weight is 0 or3 mod4. At every nonzero such point,
|x|+pi(x) is a positive multiple of 4 at most 4k, for BOTH even branches.
Therefore G_e is one at zero and zero on the rest of the cone. To prove
Fourier support, put X_j=(-1)^{x_j}, Y=(-1)^{pi(x)}. Then
|x|+pi(x)=(e+1-sum_j X_j-Y)/2. The rational product is degree <=k in these
characters. Reduce X_j^2=Y^2=1. A monomial without Y has a support of weight
<=k; a monomial with Y is the complement of a support of weight <=k-1.
These labels are exactly W_e. Character orthogonality follows by pairing
opposite signs in a nonzero character, while the zero character sums to
2^e. Hence G_e(x)=sum_{u in W_e}c^Q_u(-1)^{<u,x>} over Q. Since every value
and coefficient is dyadic, applying rho gives the same inversion over R_B,
and zero coefficients can be omitted exactly.

For every x with Q(x)=0,the physical polar identity gives
sum_(u in A_e)c_u(-1)^(B(Mu,x))=g_e(x)=1[x=0].                 (E)
At zero,sum c_u=1,so v_e>=1.

## 3. Original tables and reconstruction for any cone-delta kernel

More generally let (A,c) be ANY nonzero coefficient list satisfying(E),with physical offsets M u. Use the direct radial coefficients above. No characteristic3 finite kernel, lifted packet, private mode selector or historical fallback is used in this construction. For t in {0,1},define
F_t(x)=sum_{v in F_2^e} z_v (-1)^{Q(x+v)+tQ(v)} in R_B.
The two servers generally have different tables. The client chooses a fresh
uniform e-bit r and sends q_0=r, q_1=r+I. Server t logically returns
F_t(q_t+M u) for all u in A. The algebra labels each field by its original u;protocol.md specifies the sorted physical reply order and exact client association back to u. Given those logical
fields a_t(u), the client computes

R=(1/2) sum_{u in A} c_u [(-1)^{Q(q_1+M u)} a_0(u)
                   +(-1)^{Q(q_0+M u)+Q(I)} a_1(u)] in R_B.    (H)

This equals z_I. Expand both tables. For any physical offset w=M u,
the two contributions of z_v share sign
(-1)^{Q(r+w+I)+Q(r+w+v)}, and their ratio is (-1)^{Q(v+I)}.
This follows by expansion using the bilinear polar form. A second expansion is

Q(r+w+I)+Q(r+w+v)=Q(w+v+I)+Q(w)+Q(r+v)+Q(r+I)+Q(v+I).

Thus the contribution is (1/2)z_v(-1)^{Q(r+v)+Q(r+I)+Q(v+I)} times
[1+(-1)^{Q(v+I)}] times sum_u c_u(-1)^{Q(M u+v+I)+Q(M u)}.
If Q(v+I)=1 the bracket is zero. Otherwise the last sum is (E), hence zero
unless v=I. At v=I it is one, the outside sign is one and the bracket is two.
Division by two is valid in R_B, so (H)=z_I for every input and mask. The result is the desired ring record. For the packed inputs it equals the original integer in [0,2^B), so the client can extract any of its B bits.

Each server query is uniform independently of I. protocol.md proves the complete aggregate view guarantee.

## 4. Uniform coefficients and exact ring transforms

All rational G_e(t) can be generated by the displayed product using exact integer numerators/denominators and Euclidean cancellation. Their bit lengths are O(e log(e+2)):before cancellation this already bounds every product. The proof above shows the reduced denominator is a power of two. Define the integer Krawtchouk sum
K_t(s)=sum_j (-1)^j binom(s,j)binom(e-s,t-j),
where invalid binomial indices contribute0. Fourier coefficients depend only on |u|=s and obey
c_s^Q=2^(-e) sum_(t=0)^e G_e(t)K_t(s).
This formula follows by grouping all Boolean x of weight t in their inner products with a fixed weight-s label. Pascal recursion and ordinary rational arithmetic compute all e+1 coefficients in polynomial(e) bit operations,with polynomial(e) intermediate lengths. Reduce each dyadic rational by rho. Ring residues,including inverses of powers of two,are computed by ordinary modular arithmetic in polynomial(e+B) bit work. No inverse of j or3 in R_B is taken. The cost of regenerating all public dimensions/coefficients is polynomial(log n) in the final protocol,charged each time it is used. There is no hidden instance advice or exponential public table.

For an arbitrary record vector z define b_t(v)=(-1)^((1+t)Q(v)) z_v in R_B. The polar identity gives
F_t(x)=(-1)^Q(x) W(b_t)(M*x),
where W(b)(y)=sum_v (-1)^<v,y> b(v).
The standard butterfly replacing(a,b) by(a+b,a-b) per coordinate computes W by induction over processed coordinates. It uses O(N e) ring additions/subtractions,plus O(N) phase negations and the explicit M permutation. Each server stores its own F_t table only. Temporary inputs and intermediate transforms are erased after final serialization. Protocol.md gives the charged bit and address cost of these operations over the growing ring; no ring operation is declared a unit-cost arbitrary-precision primitive.

## 5. Support entropy and the exact rational envelope

Put gamma=log2(4/3^(3/4)). Since k<=e/4,
sum_(j<=k)binom(e,j)<=3^(e/4)sum_j binom(e,j)3^(-j)
=(4/3^(3/4))^e.
The complement tail is no larger,so v_e<=2*2^(gamma e). Gamma>3/4 follows from27<32.

Use the exact reduced rational
a=7520430552529828574906441356056916836440843379523818538573180567/
9269854968101831272075969142328821118659846194446517878133936074.

Define finite rational sums
A_log=2 sum_(j=0)^511 (1/2)^(2j+1)/(2j+1),
B_log=2 sum_(j=0)^511 (1/3)^(2j+1)/(2j+1)
 +2(1/3)^1025/(1025(1-1/9)).
Integrating the geometric series proves
ln((1+z)/(1-z))=2 sum_(j>=0) z^(2j+1)/(2j+1),
with omitted tail at most2z^1025/(1025(1-z²)).
Thus A_log<ln3 and ln2<B_log. The completed positive integer certificate below proves
3A_log-4(2-a)B_log>10^-128>0,
hence gamma<a<9/10. For each fixed c,(log n)^c=O(n^(a-gamma)):apply an integer term of degree greater than c in the exponential series to y=ln n. This absorbs the fixed bit-work logarithms without identifying n^(gamma+o(1)) with n^gamma.

### Completed denominator-cleared arithmetic certificate

The following directed INTEGER calculation supplies that positive sign explicitly. Put p=the displayed numerator of a,q=its denominator,M=10^160,
and C(n,d)=(n+d-1)//d for positive integers (ceiling division). Define

AA=sum_{j=0}^{511} M//(2^(2j)*(2j+1)),
BB=sum_{j=0}^{511} C(2M,3^(2j+1)*(2j+1)) + C(M,4100*3^1023).

Every floor is a lower bound and every ceiling is an upper bound, so
AA/M<=A_log and B_log<=BB/M. The last term is the exact displayed remainder:
2(1/3)^1025/(1025(1-1/9))=1/(4100*3^1023). The completed integer sums are:

AA=10986122886681096913952452369225257046474905578227494517346943336374942932186089668736157548137320887879700290659578657423680042259305198210528018707672774105904
BB=6931471805599453094172321214581765680755001343602552541206800094933936219696947156058633269964186875420014810205706857336855202357581305570326707516350759619736

Direct integer multiplication/subtraction gives

Q_int=3*AA*q-4*(2q-p)*BB
     =6665294556989535908714486713362233160938709948363082428686569107521610106961396752194447483372224,
Z_int=10^128*Q_int-M*q
     =573830906017935278150688979912935104907272532891843064087317550012161010696139675219444748337222400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000.

Both displayed integers are positive. Since 2-a>0, this proves
3A_log-4(2-a)B_log >= Q_int/(M*q) > 1/10^128,
with every comparison now reduced to the explicitly positive Z_int. There
is no reliance on the explanatory decimal margin or unexecuted sign test.
For independently reproducing the exact sums and completed products, this
standalone finite-integer verification uses no libraries, files or network:

```python
p = 7520430552529828574906441356056916836440843379523818538573180567
q = 9269854968101831272075969142328821118659846194446517878133936074
M = 10**160
ceildiv = lambda n,d: (n+d-1)//d
AA = sum(M//(2**(2*j)*(2*j+1)) for j in range(512))
BB = sum(ceildiv(2*M,3**(2*j+1)*(2*j+1)) for j in range(512))
BB += ceildiv(M,4100*3**1023)
assert AA == 10986122886681096913952452369225257046474905578227494517346943336374942932186089668736157548137320887879700290659578657423680042259305198210528018707672774105904
assert BB == 6931471805599453094172321214581765680755001343602552541206800094933936219696947156058633269964186875420014810205706857336855202357581305570326707516350759619736
Q_int = 3*AA*q - 4*(2*q-p)*BB
Z_int = 10**128*Q_int-M*q
assert Q_int == 6665294556989535908714486713362233160938709948363082428686569107521610106961396752194447483372224
assert Z_int == 573830906017935278150688979912935104907272532891843064087317550012161010696139675219444748337222400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
assert Z_int > 0
```

The code checks the displayed finite certificate; protocol algorithms use
none of these constants as DB-dependent advice. All six declared ASTs use a where a polynomial probe/online exponent is needed.

