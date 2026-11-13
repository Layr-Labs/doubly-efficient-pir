# Retained reference: symmetric predicate planes for every pair group

The complete five-file reference is proof.md,third_pass.md,shifted_full.md,
bounds.json and its six manifest claims. Regenerate THAT reference public plan,
including its ORIGINAL storage comparisons and guards, BEFORE these overrides.
No new storage length is fed back into an old selection test.
This appendix defines the symmetric-groups reference.
The actual FINAL scheme is defined in extended_pairing.md. PartI below changes its SELECTED
shifted-full complete-pair branch. PartII changes all retained paired fallback
helpers. Modal/logical helpers, raw intervals, targets and queries are unchanged.
All new exact state sizes are smaller and all guaranteed T/C budgets are identical
to that reference. No smaller index, optimum, attained worst value or pointwise
actual-cost claim is made. All six original envelopes remain joint.

# PartI: a complete-pair full helper

## A fixed symmetric prefix code and group

Interpret each word j=3a+b as (a,b) in F3 squared. Write j plus k and j minus k
for COMPONENTWISE field addition/subtraction, never ordinary integer modulo9.
Define sigma(3a+b)=3b+a. Let S={0,1,2,3,6}, exactly the words with a0 or b0.
It is invariant under sigma. Use this fixed prefix code D:

j:       0    1     2    3     4    5    6    7    8
D(j):   100 1011   111 1010   011  001  110  010  000.

Its only long words are L={1,3}; sigma(L)=L. Lengths sum29 and satisfy
ell(j)=ell(sigma(j)) for every j. All codes are of length3 or4 and are
prefix-free. The internal node table is:

prefix: empty  0  00  01  1  10  101  11
rho:       0  1   3   3  8   4    1   1.

At an internal prefix with rho, a word j's NEXT code bit equals
1[j minus rho in S], on the words compatible with that prefix.
This is a finite nine-word table identity: for prefix0 only words4,5,7,8
remain; rho1 splits {5,8}/{4,7}, rho3 then splits each pair. Prefix1 leaves
{0,1,2,3,6}; rho8 splits {0,1,3}/{2,6}, rho4 splits {0}/{1,3}, and rho1
finishes the two pairs. The root predicate is1[j in S]. These statements
verify every node and all codewords, without an unproved coding primitive.
For a payload D(w minus m), use predicate1[w minus (m plus rho) in S].
Each such predicate is read from one physical stored bit.

## Query-position involution and exact half tables

Keep the reference logical values F'_t, complete anchors P', coefficients
and Delta=M1. For even e, Delta has integer bit1one and bit0zero.
For each x let eps(x)=its bit1, rep(x)=x if eps0 and x xorDelta if eps1.
Thus rep has bit1zero, and applying the involution twice returns x.
Representatives are packed into0..N/2-1 by
pack(x)=(x&1)+2*(x>>2), for bit1zero. This is a bijection in numeric order.

As before w(x)=3F'_t(x)+F'_t(x xorDelta). Therefore
w(x xorDelta)=sigma(w(x)) exactly for every DB and x.
For each representative x and every m in0..8 store

P_m(x)=1[w(x) minus m in S].

This uses exactly9*(N/2) bits. For nonrepresentative x,
P_m(x)=P_sigma(m)(rep(x)), by sigma-invariance of S and componentwise
subtraction. Hence EVERY requested predicate is still one physical bit read.
No field value, second predicate read or table reconstruction is required.

For each q form the exact nine integer histograms
H_j(q)=#{u in P':w(q xorMu)=j}, using the reference XOR convolution.
Choose the LEAST m minimizing
K_q(m)=ell(m)+H_(m plus1)(q)+H_(m plus3)(q)
ONLY at representative q. Store D(m), padded with0 if short, in four bits
per representative. At other q DEFINE its mode as sigma(mode(rep(q))).
This tie rule is essential; the least ordinary integer minimizer at BOTH
q and its mate need not be equivariant and is NOT the specified algorithm.

The histograms obey H_j(q xorDelta)=H_sigma(j)(q). Consequently
K_(q xorDelta)(sigma(m))=K_q(m), since sigma(L)=L and ell is invariant.
The forced mate mode is therefore an EXACT minimizer of the FULL cost.
All q retain the floored-average budget:
sum_m K_q(m)=29+2p, hence min_m K_q(m)<=floor((29+2p)/9).
All statements hold for integer histograms and every database.

Exact per-server state is nine half-planes followed by four-bit half-selectors:
9N/2+4N/2=13N/2 bits. At base0 the predicate for representative x is
m*(N/2)+pack(x); selector for representative q begins
9*(N/2)+4*pack(q). There are no other persistent DB-dependent bits.
All short header pads count. State is exactly HALF the selected reference
13N layout and stays O(n); fallback state is unchanged.

## All five algorithms, correctness and physical charges

Preprocess uses only the reference selected logical tables and exact nine
integer histograms. Compute modes only at representative q by K, output
only representative predicate bits and four selector bits, then erase every
logical table, histogram, input copy and temporary buffer with charged work.
Do not keep a full reference state alongside the final one. The same
O(Ne^2) charged bit work covers all transforms, integer arithmetic, half-state
writes/copies/pads, modes and erasure. Public code/group arithmetic is finite
constant work, and public n/kernel regeneration is unchanged.

Query is EXACTLY the complete reference algorithm; no extra bit or round
is added. On the selected branch it sends independent uniform shares r,r+I.

Answer first goes to selector(rep(q)), reads its D code in3/4 physical
probes, and decodes the stored representative mode m0. Set m=m0 if eps(q)0
and m=sigma(m0) otherwise. Emit D(m). The stored and emitted headers have
IDENTICAL length, because ell is sigma-invariant. The server may buffer four
bits and transform them; it does not assert that an emitted header bit equals
the corresponding physical stored bit. All reads and bit transformations count.
This contributes exactly one probe per emitted header bit in total.

For each unchanged anchor u, let x=q xorMu, start at the empty code prefix,
and at each internal node compute r=m plus rho. If eps(x)1 replace r by
sigma(r). Read the physical predicate at r*(N/2)+pack(rep(x)), emit it, and
take that branch in the fixed D tree. Stop at its leaf, then process the
next anchor. The finite node identity shows that the emitted payload is
D(w(x) minus m). Each output payload bit costs exactly one bit probe,
including all repeated reads. The mode came from the counted header; no
logical F' loads, online histograms or uncharged cached selectors are used.

Reconstruct parses each server's D header to get m. For each anchor parse
the next D code j, recover w=j plus m COMPONENTWISE, and split it into the
two original F'_t values by quotient/remainder by3. Apply BOTH original(SH)
terms with their own Mu offsets, Q' phases and equal pair coefficients.
All pair values are recovered exactly, so the reference cone proof gives
perfect correctness for every DB/index/mask. Known p and the prefix code
give complete framing and separate cursors; padding handling is unchanged.
For every other helper use PartII below, retaining reference raw extraction.

Setup and its equivariant tie rule depend only on DB,n. Every branch,
representative address, stored bit read, header transform and reply is a
deterministic function of local state and the received uniform query share.
The complete-view one-server privacy proof therefore carries over without
private hints, client state or computational assumptions.

At fixed q, total reply/probe cost is3p+K_q(m). Uniform translation over
F3 squared makes each word long twice, and header lengths sum29. Thus each
server costs at most3p+floor((29+2p)/9), exactly the reference J'. Queries
still cost2e bits and total wire remains at most2e+2J'. No extra header is
introduced. Actual response bits equal actual physical probes in total;
header transformations preserve their count by length symmetry.

Address packing, sigma, pair parsing and the chart are fixed bit operations
per emitted word/bit. All online generation/address/arithmetic charges stay
O(n^gamma polylog n). The same completed strict gamma<a certificate and
reference analysis give all six JOINT envelopes T=n^a,S=n,C=n^a,
P=n(log2 n)^2,U=n^a,L=n^a with unchanged exact indices and protected caps.
No logarithmic factor, persistent metadata or server work is silently dropped.

At n65535 and n65536 the selected helper has N65536,p1120. Guaranteed
T7224/C7256 stay unchanged; exact state drops851968 to425984bits each.
This is a concrete state improvement for the same guaranteed budgets, valid
uniformly at every selected dimension. It is not a smaller growth exponent,
an optimal state representation or a pointwise actual-reply comparison.


# PartII: retained paired fallback helpers

This part is used only where the FIVE-FILE reference did not select the
shifted-full helper. Its ORIGINAL public helper layout and ALL old guards
are regenerated before assigning the new representations. Let an old helper
have dimension e,N, original Q,J and coefficients, one-hot logical values F_t,
ordered pair groups (Delta_j,P_j), j1..g, and final unpaired set U.
The reference gives g1 for a Section14 paired helper, g2 for its Section15
coupled helper, and g3 for the third-pass extension. Directions are3,12,48;
J Delta_j=Delta_j. Every old active label occurs once, either in a pair
(u,u xorDelta_j) or in U. All coefficients and phases remain attached to
their ORIGINAL labels and physical J offsets.

Use the SAME symmetric D code, F3-squared component translations, S,L and
eight-node chart from PartI. For each pair direction let
w_j(x)=3F_t(x)+F_t(x xorDelta_j).
Its involution always swaps the two trits:
w_j(x xorDelta_j)=sigma(w_j(x)).
This is true for ANY anchor set; anchors do not need to form whole orbits.

## Representatives and physical plane compression for each direction

Let k_j be the least set bit of nonzero Delta_j. Put
eps_j(x)=the k_j bit,
rep_j(x)=x if that bit0, otherwise x xorDelta_j, and
pack_j(x)=(x & (2^k_j-1)) + 2^k_j * floor(x/2^(k_j+1))
when that bit0. This deletes that zero bit and bijects representatives with
0..N/2-1. Each plane for mode m stores
P_(j,m)(x)=1[w_j(x) minus m in S]
ONLY at representative x. For every other x it equals
P_(j,sigma(m))(rep_j(x)), exactly as in PartI. Therefore ALL requested
predicates still require ONE physical read. This independently halves EACH
of the9planes per direction, with no extra read or logical field loads.

The directions may differ. Their representative functions and packing are
generated separately from each direction; it is incorrect to use the same
deleted bit for all groups. At a pair's original physical x=q xorJu, select
its own direction j's representative and swap the predicate mode iff that
direction's representative bit was one.

## A single paired helper with a separate residual mode

For the retained Section14 single-pair helper, keep its original separate
modal encoding on U. Store3N one-hot flags and2N residual-mode bits as in
the reference, even if U is empty; those unused bits still COUNT.
Next store9N/2 pair predicates in mode-major order. Finally store4N/2
padded D selectors for representative queries of its ONE pair direction.

Compute exact H_j(q) histograms over its pair anchors. At representative q
choose the LEAST m minimizing ell(m)+H_(m plus1)(q)+H_(m plus3)(q).
At the mate query DEFINE its pair mode to be sigma(m). The proof in PartI
applies without a complete active pairing: it concerns the pair words on
a FIXED anchor set, whose histogram swaps when q changes by Delta. Thus
this is a full-cost pair minimizer at every q. Residual U modes remain
independently chosen from their own three histograms, with the exact
reference tie rule. They are NOT forced to be equivariant.

EXACT length per server is3N+2N+9N/2+4N/2=23N/2, replacing18N.
At field base B, flags are B+3x+a, residual-mode header B+3N+2q,
pair predicate B+5N+m*(N/2)+pack(rep(x)),
and pair selector B+5N+9N/2+4pack(rep(q)).
The Answer reads3/4 stored pair-header bits, transforms the decoded mode
by sigma if needed and emits its D code of the SAME length. Then emit the
unchanged1/2-bit residual-mode header iff U is nonempty, followed by the
pair payloads and U values in the original public order.
Each payload node uses the one half-plane read from the direction's rep;
residual values use the original one-hot flags. No extra header is added.

Reconstruct parses D for the pair mode and the same reference C3 header
for the residual mode when present, then all pair/U payloads.
A pair's decoded word j plus m COMPONENTWISE gives both original F_t
values. Use both ORIGINAL reconstruction terms with their own c,J,Q.
Different pair coefficients cause no difficulty; no equality of the two
coefficients is assumed in this part. U reconstruction is unchanged.
Known pair/U counts give complete framing and separate cursors.

Let p be its pair count and b its residual count. Pair histograms average
two long words per pair and headers sum29, yielding the SAME guaranteed
per-server pair budget3p+floor((29+2p)/9).
The original separate modal part contributes, if b>0,
2+2b-ceil(b/3), including its own worst-case header. Consequently its
reference total guaranteed T/C budgets are unchanged. The new actual D
lengths can differ from old cyclic C9 lengths; no pointwise claim is made.

## Coupled two-group and three-group helpers

For g2 or3 use ONE COMMON mode m in F3 squared for ALL pair groups and
residual symbol a=m//3. The reference used a cyclic9rotation and a residual
symbol rmod3; those choices are explicitly REPLACED here. The nine-way
averaging proof needs only a transitive group and three occurrences of
each residual symbol, which hold for this componentwise group as well.

Store3N one-hot flags, then9N/2 predicates per EACH of g directions,
then4N padded D selectors, one for EVERY q. In this coupled case selectors
are NOT halved. The other pair groups and residual histograms need not
transform correctly under a single group's query involution.
Choose the LEAST m at EVERY q minimizing the exact FULL extra cost

K_q(m)=ell(m)
       +sum_(j=1..g)[H_j(m plus1)(q)+H_j(m plus3)(q)]
       -h_(m//3)(q),

where h_a counts the FINAL U values. There is no equivariant tie override
on the coupled selector; its FULL4N table is stored and counted.
Every quantity is generated by the same exact integer XOR convolutions
on the same physical pair/U sets as the reference, not by reduction mod3.

For P=sum_j|P_j| and b=|U|, payload base cost is3P+2b.
Across all nine m the header lengths sum29, the pair long contributions
sum2P, and h_(m//3) sums3b. The least integer K is therefore at most
floor((29+2P-3b)/9). This proves EXACTLY the old guaranteed per-server
J=3P+2b+floor((29+2P-3b)/9), including negative floors.
Thus every earlier public budget comparison/guard remains supported for
its unchanged SAME plan. Equivalently, with v=2P+b,
J=floor((15v-P+29)/9). No simultaneous attainment is assumed.

EXACT stored length is(3+9g/2+4)N=(7+9g/2)N:
16N for TWO groups, replacing25N;
41N/2 for THREE groups, replacing34N.
At base B, flags remain B+3x+a. Direction j's half-planes start
B+3N+9(j-1)N/2; plane m's entry is there plus m*(N/2)+pack_j(rep_j(x)).
The selector at q starts B+3N+9gN/2+4q.
Every plane, header pad and one-hot flag is counted; no residual-mode table,
old representation, histogram or extra selector survives preprocessing.

Answer reads/emits its stored D header in3/4 probes and sets a=m//3.
For each original pair group in order and each original anchor u, use
x=q xorJu, the group-specific rep_j and predicate mode m plus rho,
swapped by sigma iff eps_j(x)1, at the explicit address above.
Each payload bit is ONE physical read. Emit U values using the same
reference one-hot ternary code with common symbol a. There is no extra U
or per-group header. Reconstruct parses D, then every pair group and U;
componentwise addition recovers the original values before applying ALL
old(H)terms. Correctness follows from exactly the same recovered active
value list, original coefficients and Q phases.

## Whole final layout and all six resources

The retained helper/raw intervals and queries are unchanged. Global field
bases now sum the actual new widths, in ORIGINAL public helper order:

13N/2 for a selected shifted full helper;
41N/2 for a retained three-group coupled helper;
16N for a retained two-group coupled helper;
23N/2 for a retained single-pair helper;
5N for a modal helper;2N for a logical-field helper.

Raw intervals follow the last encoded field on server0 only. Their public
input starts and actual lengths are unchanged. Raw storage/address cursors
sum preceding ACTUAL encoded widths, not input starts or old widths.
Client raw extraction uses its post-field reply cursor and preceding actual
raw lengths exactly as in the reference; parse every dummy component first.
No raw offset is replaced by a padded length.

For each paired helper Preprocess computes only the new representation from
the original logical tables and unchanged public pair/U partition.
All pair histograms and residual histograms use the same constant number of
integer transforms as the reference, with O(e)-bit intermediates. Code/group
arithmetic and representative packing are fixed work per bit. All selector
scans, half-plane/flag/mode/pad writes, copies, output lengths and erasures
are charged. Thus P=O(n(log2 n)^2) remains joint. No full old DB-dependent
state is built and retained alongside the new one.

Every new individual width is smaller than its reference width. Therefore
both exact individual and combined state sums decrease or tie, including
the unchanged raw server0 suffix. S=O(n) remains. At fixed n the public
guaranteed T/C envelopes are IDENTICAL, since every replacement codec
satisfies the very same per-helper bound and queries/raw costs are unchanged.
Individual actual reply lengths may differ, as explicitly disclosed.

Setup and its public/group-specific representatives depend only on DB,n.
Complete queries still consist of independent uniform target-or-dummy shares.
Every local intermediate value, read/address, prefix branch, selector transform
and reply is a deterministic function of setup and received shares. The SAME
complete-view privacy proof applies. No hint, extra round, private cache or
persistent client state is introduced.

One-hot reads, histogram setup, every code/header operation, address/counter,
component coefficient/planner regeneration and client weighted term remain
within the reference O(n^gamma polylog n) online accounting. The completed
strict gamma<a certificate still absorbs the fixed logarithmic factors.
All SIX SAME-SCHEME envelopes and exact indices remain
T=n^a,S=n,C=n^a,P=n(log2n)^2,U=n^a,L=n^a; a,1,a,1,a,a.
There is no cap relaxation, word-probe relabeling, uncharged data oracle,
infinite advice or missing address work.

At n16384 the retained three-group helper has SAME guaranteed T1826/C1854
and new exact state(41/2)*16384=335872bits each, replacing557056.
At n65535/65536 the selected shifted pure helper has SAME T7224/C7256,
and425984bits each replacing851968. At n65537 the retained four-e14
helpers plus one raw bit have SAME T7305/C7417 and exact states
1343489/1343488, replacing2228225/2228224.
These are guaranteed-upper-budget/exact-state comparisons for one scheme,
not exact worst-cost attainment, pointwise actual-cost or smaller-index claims.
