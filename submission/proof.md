# Joint selectors for two-pass paired ternary PIR fields

Sections1-14 specify the retained reference; Section15 is FINAL.
Its guarded paired codes lower guaranteed UPPER budgets with charged
DB-dependent codewords/selectors and increased storage. No attained maximum,
pointwise monotonicity, new entropy constant or lower index is claimed.
The immediate predecessor supplies Sections1-14, including the completed
arithmetic certificate. The scheme retains Henzinger–Ragavan's quadratic
principle (arXiv2611.11859v1 Section6), the attributed dyadic F3/even helpers
and padded layouts. All proofs are included; source acceptance is no premise.

Put

a=7520430552529828574906441356056916836440843379523818538573180567/
9269854968101831272075969142328821118659846194446517878133936074.

## 1. Binary vectors, fields, and the extended helper

External requests use i in [n]={1,...,n}. The client Query and Reconstruct algorithms set
h=i-1, the zero-based input position. All component starts, intervals, record
labels and raw offsets below are zero-based. Target membership and extraction
use h; the helper target I is zero-based. Computing h costs O(log n) bit work.

All vector operations and exponents of -1 use F_2. Stored logical fields and
signed scalar operations use F_3. Fix any even e>=2, N=2^e, k=floor(e/4).
A helper input is ell actual bits, 1<=ell<=N, padded publicly with zeros to
records z_v in F_3 indexed by the e-bit binary vector v. Its target I is a
zero-based index less than ell. Let pi(x)=|x| mod2 and
Q(x)=|x|(|x|+1)/2 mod2 = sum_{1<=j<=h<=e} x_j x_h.
The polar form is B(x,y)=Q(x+y)+Q(x)+Q(y)=<x,y>+pi(x)pi(y).
Define Mx=x+pi(x)1. It is symmetric, M^2=Id for even e, and
B(x,y)=<Mx,y>. Also B(x,1)=pi(x) and

Q(Mx)=Q(x)+pi(x)(Q(1)+1),
Q(1)=0 for e=0 mod4 and 1 for e=2 mod4.

These follow by expanding Q(x+1) when pi(x)=1. In particular M need not
preserve the cone when e=0 mod4. Set J_e=M in that branch and J_e=Id when
e=2 mod4. This is an invertible symmetric linear map commuting with M.

Let W_e be the labels u with |u|<=k or |u|>=e-k+1. Its public order is the
low-weight labels by increasing weight and lexicographic support, then the
complements of labels of weight <=k-1 in that same order. The second part is
empty when k=0. Each label's actual physical offset is J_e u; coefficients
remain attached to the LABEL weight, not the possibly different offset weight.

For Boolean x define the auxiliary rational function

G_e(x)=product_{j=1}^k (1-(|x|+pi(x))/(4j)).

For the empty product use one. Define rational Fourier coefficients
c^Q_u=2^(-e) sum_x G_e(x)(-1)^{<u,x>}. The next section proves they and all
G_e values are in Z[1/2], so they can be reduced to F_3. Write g_e and c_u
for the reductions. Let A_e={u in W_e:c_u!=0} and v_e=|A_e|. These depend
only on public e. Enumerate A_e by skipping every zero-coefficient weight
group before generating its labels. The order is inherited from W_e.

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
rho(A/2^b)=(A mod3)*2^(-b) in F_3 is well-defined by common power-of-two
denominators and preserves addition/multiplication. We reduce values and
identities through rho, never individual undefined inverses of 4j modulo 3.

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
and coefficient is dyadic, applying rho gives the same inversion over F_3,
and zero coefficients can be omitted exactly.

For every x with Q(x)=0, symmetry and commutation give

sum_{u in A_e} c_u(-1)^{B(J_e u,x)} = g_e(J_e Mx)=1[x=0].          (E)

For e=0 mod4, J_e M=Id, so this is g_e(x) directly. For e=2 mod4, J_e=Id
and M preserves the cone and zero by the displayed quadratic identity.
This explicitly avoids assuming false cone preservation in the other branch.
At x=0 it also proves sum_u c_u=1, so v_e>=1.

## 3. Logical field tables and the helper retrieval formula

For t in {0,1}, define
F_t(x)=sum_{v in F_2^e} z_v (-1)^{Q(x+v)+tQ(v)} in F_3.
The two servers generally have different tables. The client chooses a fresh
uniform e-bit r and sends q_0=r, q_1=r+I. Server t logically returns
F_t(q_t+J_e u) for all u in A_e, in public label order. Given those logical
fields a_t(u), the client computes

R=(1/2) sum_{u in A_e} c_u [(-1)^{Q(q_1+J_e u)} a_0(u)
                   +(-1)^{Q(q_0+J_e u)+Q(I)} a_1(u)] in F_3.    (H)

This equals z_I. Expand both tables. For any physical offset w=J_e u,
the two contributions of z_v share sign
(-1)^{Q(r+w+I)+Q(r+w+v)}, and their ratio is (-1)^{Q(v+I)}.
This follows by expansion using the bilinear polar form. A second expansion is

Q(r+w+I)+Q(r+w+v)=Q(w+v+I)+Q(w)+Q(r+v)+Q(r+I).

Thus the contribution is (1/2)z_v(-1)^{Q(r+v)+Q(r+I)} times
[1+(-1)^{Q(v+I)}] times sum_u c_u(-1)^{Q(J_e u+v+I)+Q(J_e u)}.
If Q(v+I)=1 the bracket is zero. Otherwise the last sum is (E), hence zero
unless v=I. At v=I it is one, the outside sign is one and the bracket is two.
Division by two is valid in F_3, so (H)=z_I for every input and mask. On a
binary helper input the result is the desired bit, including padded helpers
whose requested indices are always actual positions.

Each individual helper query is uniform independently of I. The complete
multi-component view proof appears below; no computational assumption is used.

## 4. Uniform coefficient generation and transform setup

For weight s define
K_t(s)=sum_j (-1)^j binom(s,j)binom(e-s,t-j), invalid binomials being zero.
Counting weight-t vectors by their overlap with a fixed weight-s label gives

c_s=2^(-e) sum_{t=0}^e rho(G_e(t)) K_t(s) in F_3.                 (C)

Compute rho(G_e(t)) by the integer case or (D), using integer Pascal counts
through row 2e and only powers-of-four inverses modulo 3. Those integers have
O(e) bits. The O(e^3) convolution summands, schoolbook integer operations,
explicit scratch indexing and parameter loops take at most O(e^12) bit work
and polynomial(e) space. All output coefficients depend only on e and weight.
No online exponential Fourier scan, factorial inverse in F_3, advice table
or uncharged persistent cache is used. In the integer case h>=1 gives
ordinary binom(h-1,k); h=0 is handled explicitly. All counters and addresses
are generated uniformly by finite algorithms.

Setup is also uniform and near-linear. Since
Q(x+v)=Q(x)+Q(v)+<Mx,v>, form h_t(v)=z_v(-1)^{(t+1)Q(v)}, compute its
unnormalized Walsh transform H_t(y)=sum_v h_t(v)(-1)^{<y,v>}, and output
F_t(x)=(-1)^{Q(x)} H_t(Mx). A butterfly pass replaces a pair by (a+b,a-b)
in F_3. Induction on processed coordinates proves this signed Walsh sum;
there is no approximation or large-field unit-cost assumption. There are
O(Ne) butterflies, each using a constant number of two-bit field reads/writes
and O(e) work for explicit addresses and counters, hence O(Ne^2) bit work.
Computing signs and Mx, initializing padding, both output copies, permutation,
input reads and every erasure cost O(Ne^2) as well. Final fields are serialized
as specified below. Temporary input/transform/Pascal arrays are discarded.
F_3 operations have constant Boolean-circuit size; larger integer operations
use ordinary bit addition, comparison, schoolbook multiplication/division,
with their bit lengths and address costs charged. No arbitrary precision
operation or whole word read is one free bit step.

## 5. Public reference planner and its exact worst prices

This fully restates the predecessor's planner so no prior result is needed.
A plan is an ordered list of field components, each with public actual interval
[start,start+ell), dimension e and N=2^e, followed by r raw tail bits held only
by server 0. Full plans have one padded component with ell=n and r=0.
Partition plans cover exactly n-r bits with unpadded components ell=N.
For any such plan put M=sum N_j, V=sum v_(e_j), E=sum e_j. Its fixed-width
persistent states have lengths s0=2M+r and s1=2M. The prefix-field protocol
below has exact WORST-CASE prices t*=4V+r, c*=2E+4V+r. These are attained by
a legal database with one unit bit in every component; its table values are
+1 or -1 everywhere, so each logical field uses two probes/reply bits.
Raw-only mode is permitted, with empty sums.

First compare these two candidates:
- Full16: d minimal in {2,6,10,...} with 2^d>=n, one component.
- Part16: write floor(n/4)=sum b_j 16^j, 0<=b_j<=15. Use b_j components of
  size 4*16^j and dimension 4j+2, ascending j then copy number, plus r=n mod4.
Choose Part16 if both t* and c* are no greater than Full16; ties choose Part16.
Its state lengths automatically do not exceed Full16, since 2(n-r)+r<=2n<=2N.
Otherwise choose Full16.

Starting with that choice, evaluate in FIXED order:
- FullEven: e minimal even >=2 with 2^e>=n, one padded component.
- Part4: write floor(n/4)=sum a_j 4^j, 0<=a_j<=3. Use a_j components of
  size 4*4^j and dimension 2j+2, ascending j then copy number, plus r=n mod4.
For each, replace the CURRENT plan only if max(s0,s1), s0+s1, t*, c* are
ALL nonincreasing and at least one is strict. Otherwise retain it. There
are only two such comparisons. Denote the resulting reference plan P_ref.
All parameters depend only on n; no DB, index, masks, profiles or external
oracle enter. Price counts v_e are computed by summing integer binom(e,s)
over active weight groups from (C), never by enumerating the whole cube.
O(log n) dimensions and O(log n)-bit counts admit a conservative
O((log n)^15) total planner bound including scratch addressing. The finite
program regenerates these quantities; public n is an algorithm input.

Every plan has O(log n) components and all dimensions O(log n). In Full16,
N<16n and d<=ceil(log2 n)+4. FullEven has N<4n. Partition component lengths
total n-r. The chosen reference costs never exceed Full16's costs by the
explicit comparisons, for maximum/combined storage and both worst prices.

## 6. NEW conversion to direct raw components

For every field component j of P_ref, let ell_j be its ACTUAL input length,
not its padded N_j. If ell_j<=4v_(e_j), convert it to a raw component. Otherwise
retain it as a field component. This public rule is applied after reference
selection and changes no selected component's actual input interval. Existing
raw tail bits are also raw. All decisions depend only on n and computed counts,
not on DB, target, coins or the values to be read.

The final state layout concatenates only the retained field tables in their
reference order, then all raw intervals on server 0 in their reference input
order. Server 1 has just the field tables. For retained fields let
M_F=sum N_j, V_F=sum v_(e_j), E_F=sum e_j. Let R be the total actual raw bits,
including converted intervals and the original tail. Exact persistent lengths
are S0=2M_F+R, S1=2M_F. Padding exists only inside a retained full field helper;
raw converted intervals store just their actual bits, never padded zeros.
Public n determines every interval, base, length and parser boundary. No state
header, byte padding, component labels or old representation persists.

The new exact worst prices are T*=4V_F+R and C*=2E_F+4V_F+R. Relative to P_ref,
each converted component changes these by

Delta T*=ell_j-4v_e<=0,
Delta C*=ell_j-2e-4v_e<0,
Delta S0=ell_j-2N_j<0, Delta S1=-2N_j<0.

Thus maximum and combined storage and both WORST prices never increase, with
strict wire/storage improvement whenever any field component is converted.
One unit bit in each remaining field component attains the new worst prices;
raw bits are always read and sent. Actual prefix costs on other DBs need not
be monotone. For example n=30 has prefix reference worst T*=32,C*=44 and
state sizes128,128; its all-zero execution uses T=16,C=28. Conversion returns
all30 actual bits, with T*=T=30,C*=C=30 and state sizes30,0. This lowers the
worst prices while increasing that zero execution's probes and two wire bits.
No contradictory pointwise claim is being made.

A second exact example is n=14: three dimension-2 components and two raw tail
bits convert to all14 raw bits. Reference worst prices14,26 and states26,24
become14,14 and states14,0. The zero reference execution's probe count is8,
so actual probes can rise here too. The guarantee is the explicit worst-price
comparison stipulated by this challenge, not adaptation to favorable data.

## 7. Generic five algorithms for the retained plan

Preprocess(n,DB): Regenerate P_ref and perform the public conversion. For each
retained field, copy its ell actual bits into its N-vector and explicitly
write any padding zeros. Compute F_0,F_1 as in Section 4. At consecutive
physical bits for field value v store (1[v!=0],1[v==2]), namely 00 for zero,
10 for one,11 for two, where these are physical ordered pairs. The second
bit for zero is explicitly written zero. Concatenate retained field tables
on both servers; append every raw input interval in public order to server0
only. Erase input copies, arrays, unused intermediates and control scratch
with charged work. Retain exactly the two described bit strings.

Query(n,i): Set h=i-1 and regenerate the same final plan. For each remaining
field component set I_j=h-start_j if h is in its actual interval, otherwise dummy0.
For every retained field on EVERY request draw a fresh independent uniform
e_j-bit mask r_j. Send concatenations of r_j to server0 and r_j+I_j to server1.
If target is raw, all field targets are dummy0. Raw components get no query
and no selection indicator. If all input is raw, both queries are empty.
Retain only request-local coins/target information; nothing between requests.

Answer_t(n,D_t,q_t): Regenerate plan/coefficients from n. For each retained
field and each active label u, form address base_j+2(q_t,j+J_(e_j)u), including
the bit offset explicitly. Read the first nonzero flag once. If zero, read
no second bit and append codeword0. Otherwise read the second bit once and
append10 for logical1 or11 for logical2. Retain the flag transiently rather
than replaying it. Process EVERY retained field including dummy requests.
Server0 then reads and appends ALL R raw bits, regardless of target; server1
appends none. There is one reply per server, no other persistent reads/writes,
no length-prepass or further interaction.

Reconstruct(n,i,st,a0,a1): Set h=i-1 and regenerate plan. Use a SEPARATE forward cursor on
each reply. The code {0,10,11} is prefix-free: consume one bit if zero,
otherwise the next bit gives logical1 or2. The number/order of active fields
in every component is public, so parse all components, including those not
containing h. For a field whose zero-based interval contains h use formula(H), with its retained masks and
physical offsets J_e u. After all fields, server0's next R bits are precisely
the concatenated raw intervals; server1 has none. If h is in raw interval j, let B_j be the sum of actual lengths of all
preceding raw intervals. At server 0's post-field cursor p0, extract bit
p0+B_j+(h-start_j). This cumulative prefix is regenerated from the public
raw interval list; it is essential when raw intervals are nonadjacent in the
original input. No DB-dependent raw index metadata is read or stored. Consume all other reply bits and discard client
state. Known logical counts plus prefix codes and fixed R are self-framing;
no free header, separator or data-dependent target flag is assumed. Output
the resulting bit without any later message or read.

## 8. Perfect correctness and complete-view one-server privacy

Final input intervals partition every original bit exactly once. Converted
raw intervals always return all their actual bits, so raw extraction is
correct. Remaining helpers satisfy(H) for every DB and every mask. Stored
flag pairs and emitted prefix codes both decode exactly to those F_3 values.
Thus target-helper reconstruction is correct too, including padded full
helpers and every dummy branch. All-raw n=2,3 and the larger direct cases
are handled by the same algorithm; sending additional DB bits to the client
is allowed because this contract requires index privacy, not database privacy
against the client. Correctness is perfect on every randomness branch.

Fix n,DB and server t. Public selection, conversion, layout and encoded setup
are fixed functions of n,DB independent of index. On remaining components,
the received query vector is JOINTLY uniform on the product binary space:
independent masks translated by any deterministic target/dummy vector remain
independent uniform. Every local computation, adaptive address/value trace,
raw read, reply prefix and answer length is a deterministic function of this
fixed state and uniform product query. Therefore their complete joint view
has exactly the same distribution for any two targets. Raw-only queries and
replies are fixed and also private. No trusted setup, correlated secret,
private hint, computational assumption, server communication, extra round or
inter-request client state is introduced. Two colluding servers are excluded.

## 9. Exact entropy certificate and resource bounds

Let gamma=log2(4/3^(3/4)). Since k<=e/4,
sum_{j<=k}binom(e,j)<=3^(e/4)sum_j binom(e,j)3^(-j)
=(4/3^(3/4))^e. The complement tail is no larger, so v_e<=2*2^(gamma e).
For Full16's d<=ceil(log2 n)+4 its worst T0*=4v_d is O(n^gamma), and
C0*=2d+4v_d is O(n^gamma). The reference comparisons and raw conversion
therefore give T*,C*=O(n^gamma). This is used only as a proof estimate; the
structured rational envelope is n^a.

For a certified strict gap define rational sums
A_log=2 sum_{j=0}^{511}(1/2)^(2j+1)/(2j+1),
B_log=2 sum_{j=0}^{511}(1/3)^(2j+1)/(2j+1)
           +2(1/3)^1025/(1025(1-1/9)).
Integrating the geometric series gives ln((1+z)/(1-z))=2sum_{j>=0}
z^(2j+1)/(2j+1), with remaining tail after511 bounded by
2z^1025/(1025(1-z^2)). Hence A_log<ln3, ln2<B_log, and the explicit exact
rational inequality

3A_log-4(2-a)B_log > 10^(-128) > 0                             (L)

implies gamma<a. Inequality(L) is verified by multiplying the displayed finite
sums by their positive common denominator; no decimal logarithm is a premise.
For every fixed c, (log n)^c=O(n^(a-gamma)): set y=ln n and use the exponential
series term of integer degree b>c to dominate y^c. Thus all fixed logarithmic
factors below are rigorously absorbed by this fixed positive gap. No n^{o(1)}
factor is silently equated to n^gamma, and the AST contains only rational a.

Storage is exactly S0=2M_F+R,S1=2M_F and is bounded componentwise by the
reference states, whose maximum is O(n) and combined size O(n). All persistent
DB-dependent bits are counted; no metadata or length channel is used as advice.
Actual total persistent probes are 4V_F+R-Z, where Z counts zero fields across
both servers, and actual communication is 2E_F+4V_F+R-Z. Therefore T,C=O(n^a)
with the exact worst prices and attainment already proved.

For setup, retained field padded lengths sum to at most16n, dimensions are
O(log n), and global physical addresses have O(log n) bits. Summing the
explicit butterflies, sign/permutation handling, copies, padding and erasures
gives O(n(log n)^2). Raw copying/erasure also fits. Public planning and all
coefficient generation contribute a fixed polynomial(log n), which is
O(n(log n)^2) eventually. Thus P=O(n(log2 n)^2), worst case, for both states.

Online field work, query masks, map/address generation, prefix parsing,
raw handling and all transient scratch operations cost at most
O((V_F+R+number_components+1)(log n)^15). Each component is nonempty and
v_e>=1. Crucially R<=r_ref+sum_converted 4v_e<=T_ref*=O(n^gamma), and
V_F<=T_ref*/4. There are O(log n) components. This bounds total server and
client work, including all reply consumption and public regeneration, by
O(n^gamma polylog n)=O(n^a). Raw direct replies do not hide linear online
work in an uncharged branch. Temporary server/client memory is
O(C*+polylog(n)) bits and discarded; it is not persistent preprocessed data.
All guarantees are worst case over databases, targets and every coin branch.

The FINAL six Big-O envelopes in order are T=n^a,S=n,C=n^a,
P=n(log2 n)^2,U=n^a,L=n^a. Their exact growth indices are a,1,a,1,a,a,
since loglog n/log n tends to zero. They hold jointly for this one selected
scheme. S fits nlog²n, P fits n³polylog n, and a<0.9 fits C,U,L caps.
No constant-probe milestone or tight lower bound is claimed. Format checks,
finite tests and advisory critique are not configured-provider acceptance.

## 10. Retained bounded-storage padded-block search

This extension uses the padded-block candidate idea described in submission
26c070f4-0315-43f7-a700-bcab5b7f0486, setup.md Section 17, published source
commit 80db2899cc1cc95fc8dd46cbdcef7a5365a91622. That source checks a fixed
number of levels with a different guard and physical codec. Here all O(log n)
even dimensions are considered as COMPRESSED price profiles, raw conversion
is retained, and an explicit fixed-factor storage allowance is proved.
All needed definitions and proofs are supplied here; no source acceptance
is a premise, and no new PIR algebra or exponent is claimed.

### Compressed candidates and exact prices

Generate the complete Section 6 retained reference P0, including direct raw
conversion. Let its exact worst prices be T0,C0 and state lengths S00,S01.
Keep FIXED storage ceilings 2*max(S00,S01) and 2*(S00+S01) for the ENTIRE
search. These ceilings are never multiplied again after an accepted candidate.
Start with current plan P0 and its prices.

Let D be the smallest even integer >=2 with 2^D>=n. In fixed DESCENDING order
e=D,D-2,...,2, put q=2^e, b=ceil(n/q), and r=n-(b-1)q. Thus 1<=r<=q.
Nominal input intervals are b-1 full q-bit blocks and one NONEMPTY last
interval of r actual bits; a field version of that last interval explicitly
pads with q-r zero records. Its dimension is e, and v=v_e is its public
active-label count. Convert every nominal block to raw if its actual length
is <=4v, exactly the rule already proved above. Its compressed profile is:

- If q<=4v, ALL blocks are raw: K=0,M=0,R=n,E=0,V=0.
- If q>4v and r<=4v, the first b-1 blocks are fields and the last is raw:
  K=b-1,M=(b-1)q,R=r,E=(b-1)e,V=(b-1)v.
- If q>4v and r>4v, all b blocks are fields, with last padding explicit:
  K=b,M=bq,R=0,E=be,V=bv.

K is field component count, M is total padded field records, R is literal
raw bits, E is uploaded mask length PER server, and V is active fields PER
server. Exact states and WORST prices are

s0=2M+R, s1=2M, t*=4V+R, c*=2E+4V+R.

Compute this profile with O(log n)-bit arithmetic and coefficient generation.
DO NOT expand b components or construct any DB table while considering a
candidate. In the all-raw case merge the adjacent raw blocks into the single
interval [0,n), so no linear-sized nominal descriptor list is needed.

Replace the CURRENT chosen plan iff t* and c* are both nonincreasing and
at least one is strict, AND max(s0,s1) is <= the FIXED maximum ceiling above
and s0+s1 is <= the FIXED combined ceiling. Otherwise retain the current
choice. Continue through all e and return the final selected profile or P0.
No target, DB value, query mask or stored bit is inspected. This finite
O(log n)-candidate search is one uniform n-only program, not advice or an
external optimizer. It uses worst prices, not observed zero-heavy costs.

Profile selection is polynomial(log n). Only AFTER selection are the selected
components streamed/expanded, with that cost charged to setup and online work.
For a padded selection, at most one retained field is partially padded. Raw
is either the final r bits or the whole n-bit input. All nominal intervals
are nonempty; there are no empty last helper or dummy DB block conventions.

### Final algorithms and perfect guarantees

The five final algorithms are the fully specified Section 7 algorithms with
plan regeneration replaced by this final planner. Their exact instantiation
for a padded profile is as follows. Preprocess stores K consecutive field
tables of q records at bases 2jq, j=0,...,K-1. Each full field interval has
actual q bits; if the last nominal interval remains a field, its actual length
is r and its q-r zeros are WRITTEN and charged. If the last interval is raw,
its original start is (b-1)q and its r bits are appended to server0 only.
If all input is raw, server0 stores exactly DB and server1 is empty. There
are no headers, unused candidate states or original DB copies retained.

Query sets h=i-1. For every selected field at original start jq, choose local
I=h-jq when h lies in its actual interval, otherwise dummy0. Generate fresh
independent e-bit masks for EVERY field component and send their usual paired
shares. Raw-target requests still query every field. There is no query for
raw blocks. Counts, dimensions and intervals depend only on n; both servers
regenerate the same profile.

Answer applies the same active label coefficients, offset J_e, physical
nonzero flags and prefix replies to every selected field in order. Explicit
physical bit addresses include 2jq plus the two-bit record offset. Server0
always appends ALL R raw bits and server1 appends none. Reconstruct uses
separate prefix cursors and formula(H), then fixed raw extraction, including
the Section 7 cumulative raw prefix for a retained P0 plan. Every reply is
fully consumed. Setup/signs/copies/erasure and all global counters are charged.
There remains exactly one client message and one reply per physical server.

Perfect correctness follows from the same helper identity for every actual
input length <=q, explicit padding, exact input covering and raw extraction.
Local dummy0 is a valid actual helper index because every field has at least
one real bit. Perfect complete-view one-server privacy follows from independent
uniform component masks translated by deterministic target/dummy vectors;
the complete product query is index-independent. Profile selection/layout and
raw outputs are fixed by n,DB. Every adaptive trace, local operation, reply
code and length is a deterministic function of that fixed state and uniform
query. No interaction, private hint, setup secret, computational assumption
or inter-request client state is added.

### Joint costs, storage tradeoff, and uniform expansion

By induction over accepted profiles, final worst T and C are no greater than
T0,C0. Final maximum state and combined state are at most TWICE their fixed
P0 values, not necessarily nonincreasing. This is an explicit constant-factor
storage tradeoff, within the same O(n) per-server and combined envelope.
No challenge admission budget or policy is weakened.

There is also an independent storage-size proof. D is minimal even, so
2^D<4n. Each q<=2^D<4n. Since b=ceil(n/q), nominal bq<n+q and the total
padded field records M<=bq<5n. Actual field bits plus raw bits total n,
with at most q-r padding; therefore 2M+R<=2n+2q<10n and combined state
4M+R<20n. All physical bits, including that padding, are counted. The fixed
factor-two guard is an additional restriction, not the sole size argument.

Exact worst prices are attained by a legal DB with a unit bit in each real
field component; all its logical table values are +/-1 and take two probes
and two reply bits. Raw reads have fixed cost. For other DBs actual counts
are t*-Z and c*-Z, where Z counts queried zero fields. There is NO claim that
actual costs dominate P0 for every DB/index/mask; the comparison is worst-case.

For setup, sum q e^2 over K fields is O(n(log n)^2) because M<5n. Sign,
permutation, final encoding, input slicing, explicit last padding, copying,
raw bits and both-state erasures fit this bound with O(log n)-bit addresses.
Public coefficients can be generated once per dimension/profile within the
setup job and reused transiently, with all work charged; nothing persists
as free advice. Profile generation is fixed polynomial(log n), absorbed by
P=O(n(log n)^2). Discarded profiles never cause DB setup or component expansion.

For online generation, K<=V<=t*/4 because v_e>=1, and R<=t*. The guard gives
t*<=T0=O(n^gamma), with the same strictly certified gamma<a. Streaming the
selected K components, computing starts/bases, mask generation, field label
iteration, offset arithmetic, raw copying, separate-cursor parsing, full
reply consumption and all public profile/coefficients cost at most
O((V+R+K+1)polylog(n))=O(n^a). A nominal candidate with huge b that fails the
guard has only its compressed arithmetic evaluated. It is never expanded
online. Even for an accepted profile, component expansion is NOT declared
free polylogarithmic work: its O(K polylog n) cost is included above.
Intervals can be streamed with O(log n) counters; client masks and buffered
replies fit their charged lengths, with transient public tables discarded
between requests. No transient state serves as uncharged DB preprocessing.

Thus all six SAME envelopes and exact indices apply jointly to this FINAL
padded-search scheme: T=n^a,S=n,C=n^a,P=n(log2 n)^2,U=n^a,L=n^a, with indices
a,1,a,1,a,a. The proof's 512-term rational sums remain the same; inequality(L) uses the refined a.
All fixed admission caps hold. No exponent reduction, tight lower bound,
constant-probe milestone or formal certification is claimed.

## 11. FINAL wire-budgeted recoding of raw runs

This final extension compiles a literal raw run into a helper only when the
helper's ENTIRE worst wire price, including both queries, fits inside the old
literal reply length. Its probe and wire guarantees are pointwise for all
DBs and masks, with an explicit storage allowance. It claims no new retrieval
principle or smaller scalar exponent. All helper algebra remains unchanged.

### Public compiler and fixed storage ceilings

Generate the exact Section 10 selected reference plan P0 and its actual state
lengths S00,S01. Keep FIXED ceilings 2*max(S00,S01) and 2*(S00+S01) for this
ENTIRE compilation. Public input intervals are zero-based; client external
indices remain i in1..n with h=i-1. Every raw interval of P0 denotes actual
input positions, not merely a position in server0's concatenated raw blob.

Coalesce raw intervals ONLY when they are adjacent in the ORIGINAL INPUT:
[start,start+ell) followed by [start+ell,start+ell+ell2). Never merge across
an intervening field interval. This produces ordered maximal raw runs. It
changes no state bits, wire or probe counts by itself. In an all-raw plan use
one run[0,n). Raw descriptors in a retained exact layout are O(log n); a
padded profile has at most one raw tail or the whole input. Generating the
selected reference metadata and coalescing descriptors are charged, including
any selected-component expansion; no DB bits are read during planning.

Process the ORIGINAL run list once in ascending original start order. For a
run [s,s+ell), choose e minimal EVEN >=2 with N=2^e>=ell and regenerate its
active count v_e. A proposed replacement is one helper of actual length ell,
with N-ell explicit zero input padding. It is admissible only if

2e+4v_e <= ell.                                                (W)

This includes both queries and worst prefix replies. Its proposed new state
lengths are s0=currentS0+2N-ell and s1=currentS1+2N. Accept only if their
maximum and sum fit the FIXED ceilings above. If accepted, remove this run
from raw storage/replies and insert the helper on its actual input interval.
Update currentS0,S1. Otherwise leave the raw run unchanged. No new run is
created and the finite original run list is not revisited. The rule depends
only on n, public counts and integer arithmetic, never DB values, target,
query coins or observed trace prices.

All original field helpers remain, with the same dimension, actual input,
padding, coefficients, Q and J_e. Sort final field helpers by ORIGINAL start,
including new ones. Unaccepted raw runs remain in original start order. The
complete original input is still covered exactly once. If final field padded
lengths sum to M and remaining raw lengths sum to R, states are EXACTLY
2M+R bits on server0 and2M on server1. No old raw copy, old table, header,
byte padding or persistent parameter cache remains.

IMPORTANT: a field at original start s does NOT generally have physical base
2s. Its physical base is 2 times the sum of padded N-values of preceding
FIELD helpers in the final field order. New padding and removed raw regions
make this distinction essential. All bases are regenerated from n and the
public final list. Server0's raw blob begins at2M. For a requested raw run j,
the client uses its post-field prefix cursor p0 plus the cumulative preceding
raw lengths B_j plus h-start_j, exactly the Section 7 rule.

### The five final algorithms

Preprocess regenerates the final compiler plan, then builds only its actual
field tables and raw bits. For each new helper copy exactly the run's ell
actual input bits into the N-vector, WRITE all N-ell zeros, perform the same
uniform F3 transforms and store its two-bit nonzero-first fields. Existing
helpers are built on their unchanged actual slices. Concatenate all field
tables at the physical bases above, followed by unaccepted raw runs on
server0 only. Erase input copies, transform buffers, temporary/control arrays
and unused material with charged work. P0's DB states are never built and
retained alongside the final ones; reference evaluation is public metadata.

Query sets h=i-1. Every final field helper receives an independent uniform
e-bit mask on EVERY request, using I=h-s when h is in its actual interval,
otherwise dummy0. This includes every newly recoded helper even when the
target lies elsewhere. All actual helper lengths are positive, so dummy0
is valid. Raw-target requests use dummy0 everywhere. Concatenate the two
usual query shares in final field order. No target labels, raw selectors
or extra rounds are sent; no client state persists between requests.

Answer regenerates the same final plan and coefficients. For each helper,
use its physical base plus2(q_t+J_eu) and its two-bit flag offset, reading
the second bit only after a nonzero flag. Append code0,10,11 for every active
label, including all dummy helpers. Server0 always reads/appends ALL remaining
R raw bits; server1 appends none. No other persistent memory is probed.

Reconstruct sets h=i-1 and uses SEPARATE reply cursors, known logical field
counts and formula(H) for the target field. Parse every helper so later
boundaries are known. If h is raw, extract using p0+B_j+(h-start_j), not just
an offset local to the concatenated blob. Consume all remaining reply bits
and discard state. The prefix code and public counts/raw R are self-framing,
with no free header or separator. There is still one message and reply per
server and no subsequent read or interaction.

### Perfect guarantees and pointwise comparison

Correctness follows from exact input covering, (H) for each helper including
its explicit padding, exact prefix decoding and raw extraction. It holds for
every DB, target and mask branch. Setup/layout/compiler decisions are fixed
by n,DB independently of target. The full vector of ALL final component
queries is jointly uniform under independent mask translations. All adaptive
addresses/values, local operations, codes and reply lengths are deterministic
functions of that uniform query and fixed setup. Thus the complete one-server
view is exactly index-independent. No private hint, setup secret, computational
assumption, server communication or inter-request state is introduced.

For the cost comparison couple every unchanged helper's masks to its P0
masks, identified by actual interval and dimension, and extend with arbitrary
independent masks on new helpers. Unchanged helpers' logical data, local
queries, flag reads and reply lengths are IDENTICAL; only physical bases may
move. Other raw bits also have identical costs. A removed raw run costs ell
persistent probes and ell wire bits in P0 on EVERY request. Its replacement
helper makes at most4v_e probes and sends at most4v_e prefix bits in total,
plus2e query bits. Therefore on EVERY DB/index/old-mask/new-mask execution,

Delta actual T <= 4v_e-ell <= -2e <0,
Delta actual C <= 2e+4v_e-ell <=0.

These inequalities sum over accepted runs. If none is accepted, only merging
descriptors occurs and costs are unchanged. Unlike the earlier conversion
of helpers to raw, this direction is a pointwise actual-cost improvement,
not merely a worst-case comparison. Conditional prefix reads can only improve
these upper bounds. No claim of identical address traces across protocols
is needed; only their counted costs and unchanged logical values are compared.

The exact new WORST prices are obtained from P0 by adding4v_e-ell to T*
and2e+4v_e-ell to C* for every accepted run. They remain attainable: put a
single unit bit in each final field helper's disjoint actual interval. Its
tables are +/-1 everywhere, so all field replies cost two bits; raw costs
are fixed. The same DB also attains the old fields' maxima. Current state
length changes are2N-ell on server0 and2N on server1; storage CAN increase,
but final maximum and combined state stay within TWICE the FIXED P0 values.
The ceilings never double during the loop. Every stored bit is counted.

### All six final bounds

For every accepted run, ell>0 and N<=4ell (indeed condition(W) forces ell>=8,
so the usual minimal-even bound is strict). Runs are disjoint and total actual
length <=n. Added padded records total <=4n, while P0 has O(n) field records.
Thus final persistent storage is O(n) and combined storage O(n), independently
of the fixed factor-two guard. Summing the explicit helper transforms, global
addressing, input padding, final encoding, raw copying and erasures gives
P=O(n(log n)^2). Public coefficient generation and compiler work are transient
and fully charged; no table or DB-dependent advice persists.

Reference selected-component metadata expansion costs are also included.
K_ref<=V_ref<=T0*/4, and total raw bits R_ref<=T0*. Coalescing/describing runs,
checking(W), computing min-even e and all fixed-cap comparisons cost at most
O((K_ref+R_ref+1)polylog n), besides fixed polynomial(log n) coefficient work.
No raw DB bits are inspected to decide. Every new helper satisfies4v_e<=ell,
so final worst probe price <=T0*=O(n^gamma), final field count <=final active
count, and remaining raw length <=T0*. Mask generation, selected component
expansion, all physical addresses, prefix parsing, new raw prefixes and full
reply consumption therefore cost O(n^gamma polylog n)=O(n^a), by the same
strict certified gamma<a. All bounds are worst case, not expected/amortized.

Consequently the SAME original six AST envelopes and exact indices hold
JOINTLY for this FINAL Section 11 scheme:
T=n^a,S=n,C=n^a,P=n(log2 n)^2,U=n^a,L=n^a, indices a,1,a,1,a,a.
All admission caps remain unchanged. No scalar exponent reduction or
constant-probe milestone is claimed by this optimization.

## 12. Strict rational-envelope refinement

For the retained reference, algorithms remain exactly Section11. This arithmetic refinement
changes only the declared rational a and the certified margin in(L), not
any masks, helper, layout, finite price or resource-accounting algorithm.
Both numerator and denominator of the displayed new a have64 digits and
meet the grammar limit. It is strictly less than the predecessor envelope

a_old=405639062229566431954847896019568809215069597115319602329093/
500000000000000000000000000000000000000000000000000000000000.

The completed calculation below proves a<a_old and(L). Its strict gap
preserves every fixed-polylog absorption in Section9 for the same scheme.

### Completed denominator-cleared arithmetic certificate

The following directed INTEGER calculation supplies the positive sign in(L)
explicitly. Put p=the displayed numerator of a,q=its denominator,M=10^160,
and C(n,d)=(n+d-1)//d for positive integers (ceiling division). Define

AA=sum_{j=0}^{511} M//(2^(2j)*(2j+1)),
BB=sum_{j=0}^{511} C(2M,3^(2j+1)*(2j+1)) + C(M,4100*3^1023).

Every floor is a lower bound and every ceiling is an upper bound, so
AA/M<=A_log and B_log<=BB/M. The last term is the EXACT Section9 remainder:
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
The strict old/new comparison likewise has the completed positive numerator

old_p*q-p*old_q=2275312894212655606148140751778481788425120220096815853972400882>0,

where old_p/old_q is the displayed a_old. All denominators are positive.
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
assert 405639062229566431954847896019568809215069597115319602329093*q-p*500000000000000000000000000000000000000000000000000000000000 == 2275312894212655606148140751778481788425120220096815853972400882 > 0
```

The code checks the displayed finite certificate; protocol algorithms use
none of these constants as DB-dependent advice. All six ASTs use refined a.

## 13. FINAL query-dependent modal field encoding

Generate exactly the Section11 public plan with the Section12 rational a.
Its field components, actual input intervals, padding, Q,J, active labels,
coefficients, query masks and raw input runs remain fixed. This section
replaces only physical storage and answer/reconstruction coding. In every
helper with v=v_e>=7 use MODAL encoding below. Otherwise keep the previous
nonzero-first fields. This eligibility rule depends only on public e.
No plan or input partition is chosen using DB values or target indices.

### Exact persistent representation and five algorithms

For each eligible helper and server t, let F_t(x) be its SAME logical F3 table
proved above. Store THREE one-hot bits at every x, in symbol order0,1,2:

I_a(x)=1[F_t(x)=a],  a=0,1,2.

Let K(x)=1[x=J_eu for some active label u]. J_e is invertible and the active
labels are distinct, so K is a Boolean indicator with exactly v ones.
For EVERY possible local query q, preprocessing computes

h_a(q)=sum_x K(x) I_a(q+x),
m(q)=the least a in{0,1,2} maximizing h_a(q).

All sums here are integers. Their three values sum to v, so
h_{m(q)}(q)>=ceil(v/3). Store m(q) as two nonzero-first bits
(1[m(q)!=0],1[m(q)==2]) for EVERY q in F2^e. These2N selector bits are
persistent DB-dependent memory, not public parameters, advice or private
hints. The tie rule is fixed and deterministic. No histogram or count array
persists. An eligible helper's exact state is3N+2N=5N bits PER SERVER.
An ineligible helper keeps exactly2N bits. Server0 additionally keeps the
same concatenated R raw bits; server1 keeps none.

Order final helpers by original input start. Put b_j=5 for eligible helpers,
b_j=2 otherwise, and B_j=sum_{h<j} b_h N_h. This PHYSICAL base uses padded
lengths and codec widths, not original input starts. At an eligible helper,
one-hot bit a at x has address B_j+3x+a, and selector bits for q have
addresses B_j+3N_j+2q and the next bit. At an ineligible helper use the old
B_j+2x and next bit. Server0's raw blob starts at sum_j b_jN_j. There is
no old table copy, retained old state, byte padding, header outside these
counts or uncharged DB-dependent metadata.

Preprocess regenerates only public reference/final metadata, builds each
logical table by the proved transforms, writes its chosen representation
and all eligible selectors by the uniform convolution algorithm below,
and writes the unchanged raw intervals. It does NOT build parent persistent
states as an additional encoding. Temporary logical tables, integer arrays,
input/padding copies and scratch are erased with charged work.

Query is EXACTLY the Section11 algorithm: set h=i-1; send independent uniform
mask shares to EVERY helper, using its actual target or public dummy0.
No DB-dependent selector is sent by the client or known before the replies.
There is no extra round and no retained client state.

Answer regenerates the public plan and offsets. For eligible helper j with
local query q_t, read its first selector bit. If zero, m=0 and emit header0.
If one, read its second selector bit and emit header10 for m=1 or11 for m=2.
This costs one or two physical probes and the SAME number of reply bits.
Then for each active label u, put x=q_t+J_eu and read one-hot bit I_m(x).
If it is one, emit value code0, meaning F_t(x)=m. Otherwise read I_{m+1}(x),
where symbols are modulo3, and emit10 if that bit is one,11 otherwise.
Thus the OTHER two symbols are m+1 and m+2 respectively. Each value costs
one or two probes, exactly its reply length. All actual reads count,
including repeated reads; nothing is cached as a free logical probe.
For ineligible helpers retain the prior0/10/11 values without a modal header.
After all helpers, server0 always reads and appends ALL R raw bits.

Reconstruct uses independent reply cursors. For each eligible helper, first
parse its0/10/11 header to obtain m_t separately for BOTH servers. Then parse
exactly v self-delimiting value words, decoding0 as m_t,10 as m_t+1,11 as
m_t+2 modulo3. For ineligible helpers decode the original zero-first words.
These are EXACTLY the original logical F_t(q_t+J_eu) values. Apply the same
reconstruction identity(H) with the same coefficients and phase factors.
Parse every dummy helper as well. A raw-target output uses its post-field
server0 reply cursor plus cumulative preceding RAW lengths and h-start,
not a physical storage base. The known component/count list and independent
cursors make all concatenations unambiguous; no unspecified framing exists.

Perfect correctness follows directly because every original field value and
raw bit is recovered exactly. Padding records are explicit and targets use
only actual indices. For privacy, query shares have the SAME independent
uniform distribution as before for each fixed n,DB,target. Server setup,
including every modal selector, is independent of the requested target.
Its complete addresses, branching, fields, headers and reply are deterministic
functions of that setup and its received shares. Thus the complete one-server
view distribution is target independent. Modal headers can reveal DB facts
to the client, which this contract permits; their bits and computation are
fully charged. No computational assumption or private client hint is used.

### Uniform exact convolution preprocessing

This subsection makes ALL selectors computable within the SAME P envelope.
For integer arrays a on F2^e define W(a)(s)=sum_x a(x)(-1)^{<s,x>}.
The butterfly proof in Section4 works over integers as well as F3.
Character orthogonality sum_s(-1)^{<s,x+y>}=N*1[x=y] proves
W(W(a))=Na and, by expansion,

h_a(q)= W( W(K) * W(I_a) )(q) / N,

with pointwise multiplication. This is integer XOR convolution, not a
floating-point transform. The numerator is exactly divisible by N, since
expansion gives N times the displayed integer count. Generate K by writing
N zeros and setting its v explicit J_e-offsets, with all address work charged.
For each symbol form the indicator array and perform the two transforms,
pointwise integer products and exact division by N=2^e. Three h-arrays may
be generated transiently and compared at each q to select the least maximum.
Write only the two-bit selected symbol as persistent state, then erase all
histograms, transforms, K and product buffers with charged work.

Initial indicator/filter transforms have magnitude at most N. Products are
at most N^2 and inverse intermediate sums at most N^3; hence all signed
integers use O(e) bits. There are O(Ne) additions/subtractions on O(e)-bit
integers with O(e)-bit explicit counters/addresses. Schoolbook pointwise
multiplication uses O(e^2) bit work per position, and division by N is an
exact binary shift with O(e) bit work. Initialization, one-hot conversion,
tie comparisons, selector writing, copies and all buffer erasures also fit
O(Ne^2). Thus each eligible helper's ENTIRE added setup is O(Ne^2) uniformly,
without unit-cost large arithmetic, external convolution oracle or advice.
Only eligible field records are processed; discarded public profiles and
unselected candidate DB tables are never built. Setup buffers are transient,
charged, and never act as online caches.

### Joint bounds and their precise meaning

Let V=sum_j v_j,E=sum_j e_j,R be the unchanged public counts, and let H be
the eligible helper set. The parent Section11 exact worst prices are
T_old=4V+R and C_old=2E+4V+R. Define the positive integer improvement

D=sum_{j in H}(2ceil(v_j/3)-4).

Each term is strictly positive because v_j>=7. For one eligible helper and
server, if h=h_{m(q)}(q) and the selector header has length ell_m in{1,2},
its EXACT physical probes/reply length is ell_m+2v-h. Therefore both servers
together use at most4+4v-2ceil(v/3). Ineligible fields and raw bits retain
old costs. The final GUARANTEED worst upper budgets are

T_new <= T_old-D,     C_new <= C_old-D.                       (M)

These are proved UPPER budgets, not asserted attained maxima. No legal-DB
simultaneous-attainment premise is needed. Actual total reply bits equal
actual total probes, and query length remains2E, so actual C=2E+actual T.
Where any eligible helper exists, the guaranteed budget is strictly below
the parent's attained worst price. If none exists, the scheme is unchanged.
On individual DBs the comparison need not improve: the all-zero DB has
one-probe fields already, while selectors add headers. NO pointwise actual
monotonicity relative to Section11 is claimed for this extension.

Put M_h=sum_{j in H}N_j and M_l=sum_{j notin H}N_j. Exact state lengths are

S0=5M_h+2M_l+R,   S1=5M_h+2M_l.

They are at most(5/2) times the respective old states and combined size is
at most(5/2) old combined size, hence O(n). The padding, one-hot redundancy,
per-query selectors and remaining raw blob are all included. This is an
explicit constant-factor storage tradeoff, not a claim that storage decreases
or remains at the preceding compiler's numerical factor-two ceiling.
Those preceding ceilings govern only the retained public partition compiler;
this final codec's full5/2 multiplier is separately charged in the SAME
S=n envelope and satisfies the protected quasilinear storage cap.

Total padded field records are unchanged O(n). Summing the new exact
integer-convolution setup O(N_j e_j^2), plus every previous setup charge,
gives P=O(n(log2n)^2). Public reference generation, component expansion,
coefficients and offsets are charged as before. Online no convolution or
histogram is recomputed. Selector reads, modal decoding, one-hot addresses,
headers and complete reply parsing add at most O((K+V+R+1)polylog n) bit work.
Because final public helper count K<=V, old T_old=O(n^gamma), and R<=T_old,
this is O(n^gamma polylog n)=O(n^a) by the Section9/12 strict rational gap.
All actual mode-lookup addresses have O(log n) bits and generating/using them
is included. No unbounded-word lookup, nonuniform parameter, hidden persistent
state, omitted mode header or expected-value assumption is used.

Thus the FINAL Section13 scheme has the SAME six rational AST envelopes
T=n^a,S=n,C=n^a,P=n(log2n)^2,U=n^a,L=n^a and exact indices a,1,a,1,a,a,
with a as refined in Section12. They hold jointly for the same parameter
selection and every DB/index/randomness branch. This extension improves
concrete proved budgets, not the primary polynomial index.

## 14. FINAL guarded cyclic paired-field codec

Keep ALL Section13 partitions/helpers/queries and the completed Section12
certificate. Put delta=3 (first two label bits1). Its parity is even, hence
J_e delta=delta. For active A define ordered sets P={u in A:u_1=0,u+delta
in A}, U={u in A:u+delta notin A}. Disjoint pairs(u,u+delta),u in P and U
cover A exactly. Use inherited order. With alpha_s=1[c_s!=0], invalid=0,

p=|P|=sum_{t=0}^{e-2}binom(e-2,t)(alpha_t alpha_(t+2)+alpha_(t+1)),
b=|U|=v-2p.

Indeed anchor bits00 pair11, while01 pair10, with remaining weight t.
Counts use O(e) binomials; P/U stream in O(v polylog n) via mate weight.

For a modal v>=7 helper define B_old=4+4v-2ceil(v/3),
B_pair=2[3p+floor((2p+29)/9)+1[b>0](2+2b-ceil(b/3))]. Select paired
coding ONLY if p>0 and B_pair<B_old; otherwise keep Section13 exactly.
Never pair an ineligible helper. This decision is public from e alone.

Define C9(j),j=0..8: j<7 uses its three-bit binary expansion (MSB first),
C9(7)=1110,C9(8)=1111. Length ell(j)=3 or4; sum_j ell(j)=29. Selectors allocate four bits, padding short headers with zero.
For server t
put w(x)=3F_t(x)+F_t(x+delta) in0..8. For every query q compute
H_j(q)=sum_{u in P}1[w(q+J_eu)=j], and choose the least m minimizing
ell(m)+H_(m+7)(q)+H_(m+8)(q), subscripts modulo9. Store C9(m(q)) in four
bits per q. For U compute h_a(q)=sum_{u in U}1[F_t(q+J_eu)=a] and least
maximizing ternary mode, stored in two nonzero-first bits per q. This is
U's mode, NOT the old full-A mode. If b=0 write zero bits and omit U headers.

A paired helper's EXACT per-server state concatenates3N one-hot F flags,
2N U-mode bits,9N threshold bits T_r(x)=1[((w(x)-r)mod9)>=4] (r=0..8,
then every x), and4N pair-mode bits. Total18N. Header pads and unused
U regions count. Other helpers retain5N/2N. At physical base B, flag a at x
is B+3x+a, U mode B+3N+2q, threshold T_r(x) is B+5N+rN+x,
pair mode B+14N+4q. Bases sum PRECEDING18N/5N/2N padded widths,
not original starts. Raw bits follow on server0.

Preprocess builds only these final states and unchanged raw runs from the
same logical tables, with every input/zero pad, write, copy and erasure
charged. Query remains the Section13 independently uniform target-or-dummy
shares to EVERY helper, no client modes/hints/extra round.
Answer first reads/emits three pair-mode bits, a fourth iff prefix111,
recovering m. Next read/emit U's0/10/11 mode iff b>0. For each u in P,
x=q_t+J_eu, read/emit a=T_m(x), then c=T_(m+2)(x) if a=1,
else c=T_(m-2)(x). Put k=2a+c; read/emit d=T_(m+2k-3)(x).
If a=c=d=1, read/emit T_(m+4)(x) as a fourth bit. All rotations are modulo9.
These are EXACTLY C9((w(x)-m)mod9), each emitted bit one physical probe:
with j=(w-m)mod9, first a splits0..3/4..8; second thresholds split0,1/2,3
and4,5/6,7,8. For prefixes k=0,1,2,3 the third marks respectively j=1,3,5,
or7,8. On111 the fourth marks j=8 versus7. These follow directly from the
cyclic five-element interval defining T_r, proving every codebit.
For each u in U use its mode and Section13 one-hot codec. Other helpers
and ALL raw reads/replies remain Section13. Every repeated read counts.
Reconstruct uses separate cursors and known counts: parse both pair modes,
optional U modes, then both pair codes for each anchor. From j_t recover
w_t=(j_t+m_t)mod9, giving original values at u,u+delta as floor(w_t/3),
w_t mod3. Accumulate BOTH labels' original(H) terms with their own
coefficients/offsets/phases, then U terms. Consume every dummy helper;
raw targets use the post-field cursor plus preceding raw lengths and local
offset. C9 is prefix-free, so all framing is explicit. This recovers exactly
the complete A values; correctness follows from(H). Setup is target
independent and queries unchanged uniform; the whole local view, including
stored modes, branching, addresses and replies, is a function of setup and
received shares. Thus perfect complete-view privacy remains.

For uniform setup form nine indicators G_j(x)=1[w(x)=j], and filters of
J_eP,J_eU. The PROVED Section13 integer XOR convolution computes all H_j
and three U histograms, with fixed9/3 alphabet size. Select modes, write all
nine threshold planes, headers and padding; erase all buffers. Values remain
O(e)bits (inverse magnitude<=N^3). Fixed-many transforms, schoolbook products,
comparisons, explicit addresses and18N writes/erasures cost O(Ne^2) total
per helper as proved in Section13.

Each pair word is long under exactly TWO rotations, so sum_m(H_(m+7)+
H_(m+8))=2p. Including headers gives average(2p+29)/9; selected integer cost
is at most its floor. Pair header/payload per server therefore costs at most
3p+floor((2p+29)/9); U costs at most2+2b-ceil(b/3), or0 when empty.
Every physical code bit read is one reply bit. This proves B_pair.
If D_pair sums the strictly positive B_old-B_pair over selected helpers,
new guaranteed UPPER budgets satisfy T14<=T13-D_pair,C14<=C13-D_pair.
Neither budget is asserted attained; actual wire=2E+actual probes. 

For padded record totals M_p,M_h,M_l, EXACT states are18M_p+5M_h+2M_l+R
and18M_p+5M_h+2M_l, at most18/5 times Section13 states; combined also O(n). Total records O(n)
and summed setup O(Ne^2) give P=nlog²n. Public count/label generation,
mode/code addresses, pair decoding, two terms per pair and full parsing
cost O((V+R+K+1)polylog n)=O(n^gamma polylog n)=O(n^a). Thus all SAME six
joint envelopes/indices T=n^a,S=n,C=n^a,P=nlog²n,U=n^a,L=n^a and a,1,a,1,a,a
hold under every original DB/index/randomness quantifier and protected cap.


## 15. FINAL two pairing passes with one joint selector

Keep Section14 as reference. Only an ALREADY paired helper may upgrade.
Let P1=P,U1=U,delta1=3. For e>=4 take delta2=12, with J_e delta2=delta2
by even parity. Put P2={u in U1:u_3=0,u+delta2 in U1},
U2={u in U1:u+delta2 notin U1}, in inherited order. These disjoint pairs
and U2 cover A. Write p1,p2,P=p1+p2,b=v-2P. Exactly

p2=sum_{s<16:s&4=0}sum_{t=0}^{e-4}binom(e-4,t)
 alpha_(t+|s|)(1-alpha_(t+|s xor3|))
 alpha_(t+|s xor12|)(1-alpha_(t+|s xor15|)).                    (JP)

Here |.| is bit weight, alpha_r=1[c_r!=0]. Splitting first-four-bit pattern
s from remaining weight t proves(JP): the four tests put u and its second
mate in U1; bit4=0 chooses one anchor. For e<4 set p2=0. Enumeration streams
U1 with public mate-weight tests in O(v polylog n), never a full-cube scan.

C243 codes z0..12 by seven-bit binary z; for z13..242 use seven-bit
prefix13+floor((z-13)/2), then(z-13)mod2. This prefix-free code has13short,
230long words, lengths7/8,sum1931. Allocate8bits/header, pad short ones0.
For each q compute the Section14 nine-word histograms H1,H2 on P1/P2
with w_j(x)=3F_t(x)+F_t(x+delta_j), and h_a on FINAL U2. Select least
z=27m1+3m2+a minimizing

ell243(z)+H1_(m1+7)+H1_(m1+8)+H2_(m2+7)+H2_(m2+8)-h_a.         (JS)

All pair subscripts modulo9; all counts at q. Thus a need NOT maximize h;
the joint objective includes every header/payload cost. Define

J=3P+2b+min(floor((1931+54P-81b)/243),
            floor((644+18P)/81)-ceil(b/3)).                    (JB)

Upgrade ONLY if p2>0 and2J strictly below this helper's Section14 budget.
The guard is public, independent of DB,target,masks. All other codecs stay.

Upgraded per-server state is EXACTLY3N one-hot F flags,9N thresholds for
each of w1,w2,8N joint selectors:29N. No separate mode table persists.
At base B, flag a at x is B+3x+a; threshold(j,r,x) is
B+(3+9(j-1))N+rN+x,j=1,2; selector q starts B+21N+8q. Bases sum
preceding29N/18N/5N/2N padded widths, not input starts; raw bits follow.
All unused/header pads count; no old states/histograms remain.

Preprocess builds only final states, using two sets of nine EXACT integer
XOR convolutions for H1,H2 and three for U2 as proved in Section13. Scan
the fixed243 costs(JS) per q, write minimum/header pad, one-hot flags and
both threshold sets; erase all temporary arrays/input copies. Fixed243/9/3
loops, O(e)-bit intermediates, explicit addresses/products/shifts and29N
writes/erasures cost O(Ne^2), preserving summed P=nlog²n.
Query remains unchanged uniform target-or-dummy shares to every helper.
Answer reads/emits seven selector bits, integer c. If c<13,z=c; else
read/emit eighth bit and z=13+2(c-13)+bit. Decode m1=z//27,m2=(z//3)mod9,
a=zmod3. Emit P1 payloads with m1, P2 with m2/delta2 using EXACT Section14
threshold chart, then U2 with a/one-hot fields. No other pair/U headers.
Other codecs and ALL raw reads remain unchanged; every bit read counts.
Reconstruct uses separate cursors: joint headers, P1 pairs,P2 pairs,U2,
then original raw-prefix rule. Each pair recovers both original values and
both(H)terms with their own labels, coefficients, offsets and phases.
All dummy helpers are consumed. Prefix codes and public counts delimit
everything. Hence correctness follows from exact A coverage and(H).
Uniform queries/setup independence still imply complete-view privacy,
including stored modes, threshold addresses, branches and replies.

Exact pair payload length is3P+L1(m1)+L2(m2), U2 length2b-h_a, plus header.
Across243triples, headers sum1931,long counts54P (2rotations repeated27),
and h sums81b. Least integer(JS) is bounded by the first floor in(JB).
Alternatively fix a most frequent U2 symbol,h_a>=ceil(b/3). Its81headers
sum<=644=81*8-4: every a occurs in at least FOUR short indices0..12.
Their long counts sum18P. Averaging proves the second floor-minus-ceiling
bound. Both bound the SAME global minimum; mathematical floors include
negative arguments. This proves per-server budget J, total2J, without
attainment. Actual wire remains2E+actual probes, including joint headers.
Summed positive public oldbudget-2J gaps improve guaranteed T/C budgets;
individual zero-heavy executions may regress, no pointwise claim is made.

EXACT final states29M_j+18M_p+5M_h+2M_l+R and the same minusR are at most
29/18 times respective Section14 states, hence maximum/combined O(n).
Unchanged O(n) records and O(Ne^2) setup prove P. Public pairing, offsets,
joint decoding and all term accumulation/parsing cost
O((V+R+K+1)polylog n)=O(n^a) by the COMPLETED Section12 gamma<a certificate.
Thus FINAL joint envelopes/indices remain T=n^a,S=n,C=n^a,P=nlog²n,U=n^a,
L=n^a and a,1,a,1,a,a for every original DB/index/randomness branch/cap.
No lower index, exact attainment or actual-cost monotonicity is asserted.
At n16384,v560,p1=91,p2=67,P158,b244: both(JB)residual bounds give-39;
J=474+488-39=923. Budgets1856/1884 become1846/1874; exact state increases
from294912each to29*16384=475136each, fully charged.
