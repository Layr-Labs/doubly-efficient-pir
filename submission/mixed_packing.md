# Retained reference: packing radial replies by their first two mixed pairs

The complete seven-file scheme in quad_equivariant.md is reference R,
with all its included algebra, layouts, codes, certificate and fallback proofs.
This appendix defines the mixed-packing reference.
The actual FINAL scheme is defined in extended_pairing.md. It replaces selected ORIGINAL
RADIAL fallback helpers by the packing below. The shifted-full branch, whether
or not its later four-value override was selected, is retained exactly.
Every original n-only layout/guard is regenerated BEFORE new storage is assigned.
No new width feeds back into any reference selection test.

The FINAL joint envelopes are
T=n^a, S=n(log2 n)^2, C=n^a, P=n(log2 n)^4, U=n^a, L=n^a.
Here a is the unchanged exact rational in bounds.json/proof.md.
Storage and setup logarithmic factors INCREASE and are fully charged.
The new packing lowers guaranteed probe/wire UPPER budgets when its strict
public guard succeeds. It does not lower the primary polynomial index, prove
attained worst costs, optimize all encodings, or improve every actual reply.

## 1. An exact partition into quartets, pairs and remaining labels

Consider a retained original helper of even dimension e>=2, N=2^e, with the
ORIGINAL radial coefficient c_s and active set A={u:c_|u|!=0}. Its Q,J,F_t,
actual padded interval and reconstruction(H) are all unchanged.
Put m=e/2 and partition coordinate bits into m pairs (2j,2j+1), j0..m-1.
Call a coordinate pair MIXED if its two bits are01 or10. Write
Delta_j=3*2^(2j), the direction toggling both bits of that pair.
These directions have even parity; therefore J Delta_j=Delta_j in BOTH
original J branches. They are independent for distinct j.

For each active label u:
- If it has at least two mixed pairs, let j<k be its FIRST TWO such indices.
  Its quartet is u xor{0,Delta_j,Delta_k,Delta_j xorDelta_k}.
  The quartet anchor is the member whose lower coordinate bits2j and2k
  are both zero. Let A_(j,k) be these anchors, in inherited active-label order.
- If it has exactly one mixed pair j, pair it along Delta_j, anchored at the
  endpoint with lower bit2jzero. Let B_j be these anchors, in inherited order.
- If it has no mixed pairs, put it in U, in inherited order.

Toggling a mixed pair exchanges01 and10 and preserves ALL coordinate-pair
mixed statuses and the total weight. Thus the first mixed indices, activeness
and coefficient are invariant within each assigned orbit. Every quartet has
four distinct members and a unique anchor; every pair has two and one anchor.
The three cases are disjoint and cover EXACTLY A, including zero filtering.
No original field value or weighted(H)term is dropped or duplicated.
Groups with zero anchors are omitted by the public count test below.

Let Q=sum_(j<k)|A_(j,k)|, P=sum_j|B_j|, b=|U| and v=|A|.
Then v=4Q+2P+b. There are at most binom(m,2) quartet groups and m pair groups.
The sets and labels depend only on e, not DB, targets or masks.

## 2. Uniform exact counts with polynomial(e) work

Let alpha_s=1[c_s!=0], with the complete original coefficient generator.
The reference v is unchanged. The residual count is
b=sum_(t=0..m) binom(m,t) alpha_(2t).
For EACH j the pair-anchor count is the same number
p_one=sum_(t=0..m-1) binom(m-1,t) alpha_(1+2t).
Thus P=m*p_one.

For j<k, all coordinate pairs before the SECOND selected index k, except
the first selected pair j, are nonmixed. There are k-1 such pairs, each
contributing weight0 or2. The two selected anchors contribute one bit each.
Pairs after k are unrestricted, supplying2(m-k-1) binary coordinates.
Consequently the exact quartet-anchor count is INDEPENDENT of j:

q_k=sum_(t=0..k-1) sum_(r=0..2(m-k-1))
     binom(k-1,t) binom(2(m-k-1),r) alpha_(2+2t+r).

This proves Q=sum_(k=1..m-1) k*q_k and the identity v=4Q+2P+b.
The number G4 of nonempty quartet groups is
sum_(k=1..m-1) k*1[q_k>0].
The number G2 of nonempty pair groups is m if p_one>0, otherwise0.
The same formulas with empty sums apply when m1.

Integer binomials/counts have O(e) bits. Pascal generation and the displayed
loops have fixed polynomial(e) bit work. All tie/order conventions are fixed:
groups(j,k) lexicographic, then j increasing, anchors in inherited A order,
then U. All code modes below choose the least integer among tied minimizers.

Online one may enumerate the reference sparse active A and classify its
mixed indices in O(e) bit work per label, retaining only anchors and U.
Alternatively scan A once per nonempty group. Even this latter simple method
takes O((v+1)poly(e)) bit work because G4=O(e^2). Temporary public group
lists use O((v+1)poly(e)) bits; no persistent lookup table or advice is required.
This public computation is regenerated and charged in U/L; it is not hidden
in an uncounted cache.

## 3. Exact fixed codes, words and mode projections

Use the COMPLETE literal81-word prefix tree, S49,L34 and F3-fourth-power
componentwise group from quad_equivariant.md. Its word digits are(a0,a1,a2,a3)
with integer encoding27a0+9a1+3a2+a3. D81 lengths are6 or7, long set L34,
length sum520. At its internal node rho the next code bit is
1[word minus rho in S49] on compatible prefixes. All literal constants and
their finite identity proof are included in that retained file.

Use also the COMPLETE D9 prefix code, S5,L2={1,3}, F3-squared component
group and eight-node chart in symmetric_groups.md. D9 lengths are3/4,
length sum29, and S5 consists of pairs with either trit0.
Its long set is L2. Both codes are prefix-free; all arithmetic here is
COMPONENTWISE F3, never ordinary cyclic integer arithmetic.

For the unchanged logical F_t values define:
quartet word W_(j,k)(x) =
 (F_t(x),F_t(x xorDelta_j),F_t(x xorDelta_k),
  F_t(x xorDelta_j xorDelta_k));
pair word V_j(x)=(F_t(x),F_t(x xorDelta_j)).

A single GLOBAL mode a=(a0,a1,a2,a3) in F3^4 controls EVERY group of
THIS helper. Quartets emit D81(W minus a). Pairs emit D9(V minus pi(a)),
where pi(a)=(a0,a1). Residual symbols emit the same reference ternary code
with common symbol a0:0 for a0,10 for a0+1,11 for a0+2. One D81(a) header
specifies all modes, with no per-group or residual header.

## 4. Quarter/half predicate planes and full selectors

For quartet(j,k), choose physical representatives whose lower bits2j and2k
are zero. For any physical x let h0=x_(2j),h1=x_(2k),
rep_(j,k)(x)=x xor h0 Delta_j xor h1 Delta_k.
Its packed index deletes bits2k then2j from that representative, yielding
0..N/4-1. The directions are disjoint, so every orbit has one such rep.
Changing x by these directions permutes word positions by coordinate-index
XOR h=h0+2h1. This is precisely the four-element permutation group proved
to preserve S49 and L34 in quad_equivariant.md.

Store for each quartet group and EVERY mode a its predicate
T_(j,k,a)(x)=1[W_(j,k)(x) minus a in S49]
ONLY on those N/4 representatives. At other x, the predicate equals the
representative predicate indexed by the SAME coordinate-XOR permutation of a.
Hence every next payload bit is still ONE counted physical read.

For each pair group choose reps with lower bit2jzero, toggle Delta_j when
needed, and delete that bit to pack into0..N/2-1. Store its nine S5 predicates
only on those N/2 reps. A nonrepresentative access swaps the two trits of its
mode before addressing the half-plane, exactly as in symmetric_groups.md.

Different groups use their OWN deleted coordinate bits and directions.
One cannot use the low-two-bit formula for every quartet group, or one
common representative function for all pair directions.

Compute exact integer histograms at every query q:
H_(j,k,w)(q)=#{u in A_(j,k):W_(j,k)(q xorJu)=w};
K_(j,w)(q)=#{u in B_j:V_j(q xorJu)=w};
h_c(q)=#{u in U:F_t(q xorJu)=c}.

Use the reference integer XOR convolution on the respective physical anchor
sets and word/symbol indicators. There are81G4+9G2+3 convolutions.
Choose the LEAST mode a0..80 minimizing the FULL extra cost

E_q(a)=ell81(a)
 +sum_(j,k) sum_(w in L34) H_(j,k,a plus w)(q)
 +sum_j sum_(w in L2) K_(j,pi(a) plus w)(q)
 -h_(first trit of a)(q).

Store D81(a) in seven bits at EVERY q, padding a short code with0.
These selectors are FULL7N tables. No equivariance between selectors at
different query points is assumed: other groups and U need not transform
under one group's physical direction.

## 5. Exact final representation and all five algorithms

At helper base B store, in order:
3N one-hot flags I_c(x)=1[F_t(x)=c], packed x-major then c0,1,2;
81N/4 predicate bits for EACH nonempty quartet group in group order,
mode-major then packed representative order;
9N/2 predicate bits for EACH nonempty pair group in group order;
7N full selector bits, q-major with counted short pads.

EXACT length on EACH server is
s_mix(e)=(10+81G4/4+9G2/2)N.
All DB-dependent predicates, selectors, flags and pads count.
No logical F table, histogram or reference copy persists.

At base B the flags are B+3x+c.
A quartet group's mode-a plane is at its group base plus a*(N/4)+pack(rep).
A pair group's mode-r plane is at its group base plus r*(N/2)+pack(rep).
The selector starts B+3N+81G4N/4+9G2N/2+7q.
These group bases are cumulative actual encoded lengths.
Global bases likewise sum actual NEW helper widths before the unchanged
server0 raw suffix; they are not input starts or old padded record widths.

Public planning regenerates R's complete original public plan/guards.
If R chose the shifted-full override (including its later lifted-quartet
override), retain R entirely. Otherwise for EACH original radial helper
compute J_mix below and its reference guaranteed total helper probe budget
T_R,e. Select this representation ONLY when2J_mix<T_R,e; otherwise retain
that exact reference helper codec/state. Queries and their lengths are
unchanged, so this strict test also lowers guaranteed wire by the same gap.
No DB, target, mask, timing or favorable histogram enters this decision.

Preprocess first MAY build R's states as TEMPORARY data to reuse its
unchanged encodings on rejected components. For accepted components build
the unchanged original-Q logical tables, exact group histograms, all final
predicates, flags and selectors. Copy retained component representations
into their final new bases. Then ERASE the temporary reference states,
input/transform copies, logical tables, histograms, mode-cost arrays and
all scratch, charging every read/write/copy/pad/erasure. Only the stated
final arrays persist. This explicitly charges the extra temporary reference
work; it is not an additional uncounted permanent state.

Query is EXACTLY R's full target-or-dummy independent uniform shares.
The helper count, padded intervals and query dimensions do not change.

Answer on an accepted helper reads/emits its D81 selector in6/7 probes.
For each quartet anchor u put x=q xorJu and walk the D81 tree. At node rho,
take mode a plus rho, permute it by h0+2h1 from x's group-specific lower
bits, read the one corresponding quarter-plane bit at its packed rep,
emit it, and follow that branch. For each pair anchor similarly use the
D9 tree with mode pi(a) plus rho, swapped iff its lower representative
bit was one, and read the corresponding half-plane. Finally emit all U
symbols using a0 and the one-hot flags, one/two reads per symbol.
There are no other headers or field loads. Repeated reads count each time.
All emitted bits cost exactly one physical read, including the header.

Reconstruct maintains two reply cursors, parses both D81 headers, then the
known Q quartet codes, P pair codes and b ternary codes in group/anchor order.
Add the appropriate componentwise mode to each decoded codeword and split
back into four/two original F_t trits. Apply EVERY original(H)term with its
own label, coefficient, ORIGINAL Q phase and physical J offset.
These are exactly the original active values, merely reordered. Thus(H)
proves perfect correctness for every DB/index/mask, including padding.
No Qprime or lifted-kernel phase is mixed into this original-radial branch.

All rejected components are parsed with their retained exact reference
codecs. Parse dummy components as well. After the last field the server0
raw reply cursor and actual preceding raw interval lengths give unchanged
raw extraction. Prefix codes and exact public counts provide full framing.
A client may first scan to identify component boundaries and then decode
each component; two linear passes still have charged O(reply length) work.

Setup, public grouping and mode selection depend only on DB,n. Every local
address, stored value, prefix branch, intermediate computation and reply is
a deterministic function of setup and that server's received uniform shares.
The complete one-server view therefore remains exactly target independent,
with no computational assumption, hint, extra physical server/round or
persistent client state.

## 6. Guaranteed budgets and the leading constant

At fixed q, payload base cost is6Q+3P+2b. Across the81 modes:
header lengths sum520;
each quartet word is long34times;
each pair projection occurs9times, so a pair is long18times;
each residual symbol is common27times.
The least integer FULL cost is at most its floored average. Consequently

J_mix=floor((520+520Q+261P+135b)/81)
     =floor((520+130v+P+5b)/81)

bounds EACH server, and T_mix=2J_mix bounds both.
Actual reply bits equal actual probes including headers. Its helper wire
upper budget is2e+2J_mix. The strict public guard therefore lowers the
FINAL guaranteed T/C upper budgets wherever selected and never raises them
against R. This does not assert that these bounds are attained, or that a
particular DB's actual reply decreases.

For an unfiltered e-bit cube, the number of labels with no mixed pairs is
2^m and with exactly one mixed pair is m*2^m. Filtering only removes labels.
Thus b+2P<=(m+1)2^m, and

T_mix <= (260/81)v +(10/81)(m+1)2^m +1040/81.

This is a leading constant260/81 in its guaranteed bound, with lower-order
O(sqrt(N)logN) residual cost. For comparison the complete-pair nine-mode
average has leading coefficient29/9=261/81 on the same field count.
No smaller polynomial growth index or entropy-optimality assertion follows.

If a relative lower-order statement is wanted for these original kernels,
their TOP Fourier coefficient at label weight k=floor(e/4) is exactly
1/8^k over Q: in the product in proof.md Section2 only the top-degree term
with k DISTINCT X coordinates can produce that support, and its k! orders
cancel the denominator k!. A Y term cannot collide since e-(k-1)>k.
Reduction in F3 stays nonzero, so v>=binom(e,k). The elementary binomial
mode bound gives binom(e,k)>=c*2^(gamma e)/(e+1), gamma=H2(1/4)>1/2.
Therefore sqrt(N)logN=o(v). This supports the stated leading coefficient
for the displayed guaranteed budget; it is not a lower bound on actual
worst-case protocol cost.

## 7. All six final resource bounds, with the honest increases

G4<=binom(m,2) and G2<=m give exact s_mix(e)=O(Ne^2).
R's total padded helper records/raw length are O(n), with e=O(logn);
hence BOTH maximum and combined FINAL storage are O(n(log2n)^2).
The temporary R states and streamed public lists during setup/online work
are also bounded by O(n polylogn) bits and are not retained after their phase.
The exact final state sizes above include all auxiliary metadata.

There are O(e^2) fixed-alphabet histogram convolutions per accepted helper.
Each costs O(Ne^2) charged bit operations using the exact integer Walsh
argument, with O(e)-bit intermediates; no unit-cost unbounded integer is used.
All original table setup, group indicators, selectors, word construction,
predicate/flag writes, pads, copies and erasure are within O(Ne^4).
The optional reference setup/copies/erasure cost only its old O(nlog^2n)
and are included, not free. Public coefficient/count/planner polynomial(e)
work is dominated during setup by O(Ne^4). Thus TOTAL
P=O(n(log2n)^4), not the retained reference log^2 bound.

Online public grouping, component parsing, header/code operations, one-bit
reads, explicit address generation, counters, M/J/Q evaluations and every
weighted reconstruction term take O((v+1)poly(e)) per helper. The sparse
active sets and layout are unchanged, so their total plus raw output and
queries still has the reference O(n^gamma polylogn) bound. The completed
Section12 strict rational gamma<a certificate absorbs every FIXED logarithmic
power into n^a. Thus U,L=O(n^a), and the guard also preserves T,C=O(n^a).

All SIX bounds concern this SAME final scheme and every execution branch:
T=n^a; S=n(log2n)^2; C=n^a; P=n(log2n)^4; U=n^a; L=n^a.
Exact growth indices are a,1,a,1,a,a. Storage meets the protected(1,2)
ceiling, preprocessing index1 is below3, and C/U/L indexa is below9/10.
The larger logarithmic storage/setup factors are real algorithmic costs,
not omitted work or a claim that the earlier stronger S/P bounds still hold.

At n16384, e14, v560, counts are b14,P49,Q112,G4=21,G2=7.
J_mix=floor((520+58240+12789+1890)/81)=906.
Guaranteed T1826/C1854 from R become1812/1840.
Exact EACH-server state grows335872 to(1867/4)*16384=7647232bits.
At n16385 the one raw bit gives1813/1841 and7647233/7647232bits.
At n65535 R's already selected lifted full helper is excluded and unchanged.
These are explicit proved-budget/setup/storage tradeoffs; no primary-score
improvement, exact worst-cost or pointwise actual-cost comparison is claimed.
