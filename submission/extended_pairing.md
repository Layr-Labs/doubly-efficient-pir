This is the retained extended-pairing reference; block_packing.md defines the final guarded override.

# FINAL construction: a selected prefix of all coordinate pairs and complement

Reference R is the COMPLETE eight-file mixed_packing.md scheme, including
all retained algebra, public layouts, codes, certificate and fallback proofs.
This appendix defines the actual FINAL scheme. It replaces selected ORIGINAL
RADIAL helpers by an extended nine-mode paired representation.
Its queries, input intervals, radial coefficients, Q,J and(H) are unchanged.
The shifted-full branch, with or without its later lifted-quartet override,
is excluded and retains R exactly. All original reference guards are regenerated
BEFORE this new choice and new storage lengths; no width feeds back into them.

The SAME six envelopes as R hold:
T=n^a,S=n(log2 n)^2,C=n^a,P=n(log2 n)^4,U=n^a,L=n^a.
New prefixes have O(nlogn) state and O(nlog^3n) setup, but retained fallback
may still require R's larger logarithmic factors. No smaller primary index,
optimal matching, exact worst-cost or pointwise actual-cost claim is made.

## 1. Deterministic public matching and prefix selection

For an eligible original helper of even e, N2^e, generate the original
active A={u:c_|u|!=0} in its inherited reference order. Initialize a public
residual set V=A. Consider this FIXED ordered list of nonzero directions:
Delta_j=3*2^(2j), j0..e/2-1, then Delta_star=N-1.
All have EVEN parity, hence JDelta=Delta in BOTH original J branches.
The complement can coincide with an earlier direction at e2; a redundant
empty pass simply has no effect.

For a direction Delta, let k be its least set bit and form
P_Delta={u in V:bit_k(u)=0 and u xorDelta in V}, in inherited A order.
Remove BOTH endpoints of every such pair from V simultaneously.
The involution toggles bit k, so each pair has exactly one anchor; distinct
anchors give disjoint pairs. Omit the group if it is empty. Continue through
the direction list. Every prefix of nonempty groups, together with its
current residual, partitions EXACTLY the original A.

At each nonempty prefix let G be its group count, P the total anchors,
b=|V|,v=|A|=2P+b. Its guaranteed total-probe upper budget and exact final
state length per server, specified/proved below, are

T_pref=2 floor((15v-P+29)/9),
S_pref=(4+3*1[b>0]+9G/2)N.

Choose the prefix minimizing the exact lexicographic triple
(T_pref,S_pref,G). Thus an extra group with a tied probe budget and larger
state is not kept. This is a bounded deterministic finite scan, not an
unbounded optimizer or a minimum-matching assertion. If no group is nonempty
there is no candidate and the reference helper is retained.

Let T_R,S_R be R's guaranteed helper budget and exact state length.
Use the best prefix only if T_pref<T_R, OR if T_pref=T_R and S_pref<S_R.
Otherwise use that exact R helper. Query length is unchanged, so T comparison
also compares wire upper budgets. T never increases; on a T tie state strictly
decreases. A strict T improvement may increase state, and every such bit is
charged. There is no DB, target, mask, timing or histogram in this guard.

All these groups/counts are generated uniformly from e. For rigorous
WORST-CASE public computation, use a balanced search tree or a sorted
active-label array with binary search and temporary deletion flags, not an
expected-time hash-table assumption. Labels/pointers have O(e)bits;
membership/update therefore costs polynomial(e) bit work. There are at most
e/2+1 passes and v anchors/labels to scan per pass, so total public work is
O((v+1)poly(e)) and temporary public memory O((v+1)poly(e)).
This work is regenerated and charged in BOTH U and L, including Query's
public plan. It is not persistent advice or a hidden coefficient table.

The final residual/group lists for the selected prefix can be regenerated
by rerunning that prefix, or subtracting its endpoints from A. No DB-dependent
memory is touched by this public planning.

## 2. The symmetric nine-word code and exact representation

Use the COMPLETE D9 code, S5={0,1,2,3,6}, L2={1,3}, componentwise F3^2
addition/subtraction and eight-node chart in symmetric_groups.md.
Its codewords have length3/4 and total length29. At node rho the next bit
for word w is1[w minus rho in S5] on compatible words.
Transpose sigma swaps its two trits; S5,L2 and code length are invariant.

For each chosen direction and unchanged original logical table F_t, put
W_Delta(x)=(F_t(x),F_t(x xorDelta)).
Then W_Delta(x xorDelta)=sigma(W_Delta(x)) for every DB.
Choose reps with the least set bit k of Delta zero; if that bit of x is one,
replace x by x xorDelta. Delete bit k to pack a representative into0..N/2-1.

Store all nine predicates1[W_Delta(x) minus m in S5] ONLY at representatives.
At a nonrepresentative x use mode sigma(m) and its representative address.
This reads exactly ONE physical stored bit. Each direction has its OWN
Delta, k and packing, including the all-ones complement direction.

For every q compute exact integer pair histograms H_(j,w)(q) over original
physical anchor offsets Ju, and residual h_a(q) over V. Choose the LEAST m0..8
minimizing the FULL extra cost
K_q(m)=ell9(m)+sum_j[H_j(m plus1)(q)+H_j(m plus3)(q)]-h_(m//3)(q).
This is done independently for EVERY q. No false selector equivariance across
different directions/residual sets is assumed.

EXACT state at base B, in order:
if b>0,3N one-hot field flags at B+3x+a; otherwise NO flags;
nine half-planes per chosen group, mode-major then packed-representative order;
FULL4N padded D9 selectors, four bits for EVERY q.

Let F=3N if b>0, otherwise0. Direction j's planes start
B+F+9(j-1)N/2. Its predicate is at that base plus m*(N/2)+pack(rep(x)).
The selector starts B+F+9GN/2+4q.
Thus exact S_pref=F+9GN/2+4N. Every pad and DB-dependent predicate/selector
is counted. If b0 the flag array is genuinely absent, not merely declared free.
No logical field table, old codec, residual-mode table or histogram persists.

## 3. Five algorithms, full correctness and privacy

Preprocess may build R's encodings TEMPORARILY to reuse rejected helpers,
then constructs just the new prefix arrays for accepted helpers. Logical
F_t, original Q/J and input padding are unchanged. Pair/U histograms use
the reference exact integer XOR convolution. Write all flags if needed,
predicates, padded selectors and copied retained fields at final actual bases.
Erase temporary R encodings, input/transform copies, logical tables,
histograms and all scratch, charging every read/write/copy/erase.
Only final states persist. This includes rather than hides temporary R work.

Query is the EXACT R target-or-dummy independent uniform-share algorithm.
No query, header request, round or persistent client state is added.
All component dimensions/intervals are unchanged.

Answer on an accepted helper reads/emits its stored D9 selector in3/4probes,
decodes mode m and uses residual symbol a=m//3.
For each chosen group in order and anchor u, put x=q xorJu and traverse
the D9 tree. At node rho form m plus rho, transpose that mode iff x is
nonrepresentative for THIS direction, read the corresponding half-plane
bit, emit it and follow the branch. Stop at its leaf. This emits exactly
D9(W_Delta(x) minus m). Each payload bit is one physical read.
When b>0 emit all residual values with common symbol a using one-hot flags,
one/two probes each. When b0 there are no such values and no flag reads.
No per-group or residual header is sent. Repeated reads count repeatedly.

Reconstruct parses both D9 headers and then every public pair group and
residual using separate cursors. Add the componentwise mode to each decoded
pair word, split into its two original trits, and apply BOTH original(H)
terms with their own labels, coefficients, Q phases and Ju offsets.
Members of a greedy pair need NOT have equal coefficients.
The original active list is recovered exactly, so the internally proved
cone identity(H) gives perfect correctness for every DB/index/mask/padding.
Known pair counts and prefix codes give complete framing.

Rejected helpers use their exact R decoding, including any previous mixed
quartet, modal or logical encoding. Parse dummy helpers before raw extraction.
Global bases sum actual final helper widths. The server0 raw suffix remains
at that new endpoint; client raw cursors, actual intervals and local extraction
remain those of R. A two-pass boundary scan then per-component decoding is
allowed, with both linear reply passes charged.

Setup and the n-only prefix/codec guard are target independent. Complete
received helper shares are independently uniform after target/dummy translation.
Every state access, predicate choice, header, branch, local intermediate
computation and reply is a deterministic function of local setup and shares.
Thus the COMPLETE one-server view distribution is exactly target independent.
There is no computational assumption, client hint, extra server/round or
persistent client state.

## 4. Full-cost averaging and the prefix budget

For Ppair anchors and b residual symbols, payload base cost is3P+2b.
Across all9 componentwise modes, header lengths sum29, pair long counts
sum2P, and residual common-symbol counts sum3b.
The selected full integer cost is at most floor((29+2P-3b)/9).
Consequently each server has budget
J=3P+2b+floor((29+2P-3b)/9)
 =floor((15v-P+29)/9),
including all headers and with v=2P+b. This proves T_pref=2J exactly as
the public selection uses. Actual reply bits equal actual physical probes.
Queries add the unchanged2e, so the same strict/tied comparison applies to C.

More pairs never increase this GUARANTEED budget, because v is fixed and J
is nonincreasing in P. Integer floors can tie, which is why prefix selection
also minimizes exact state. The bound is an upper budget, not an assertion
that its maximum is attained or that individual actual replies improve.

For completeness, after all coordinate-pair passes the residual has no mixed
coordinate pair. To see this, consider swapping the two coordinates of a
future pair j. Initial radial A is invariant under that swap, and the earlier
disjoint pair-matching operations commute with it. Thus the residual just
before pass j is invariant too. Any surviving01/10 label has its mate in
that residual and is matched out at pass j. Later passes cannot restore it.
There are only2^(e/2) labels with no mixed pairs, so the full-coordinate
residual has at mostsqrt(N) labels; complement may remove still more.
This is a coverage statement, not a proof of maximum matching.
The selected best prefix may stop earlier if its budget already ties.

## 5. All six same-scheme bit-resource bounds

There are at most e/2+1 nonempty groups. Thus new exact state is O(Ne),
and all DB-dependent selectors, flags, pads and half-plane bits are counted.
Retained R helpers may use O(Ne^2); total final maximum AND combined state
therefore remain O(n(log2n)^2). Exact finite S may increase when T strictly
decreases and is reported below.

There are9G+3*1[b>0]=O(e) fixed-alphabet histogram convolutions per new helper,
each O(Ne^2) charged bit work with O(e)-bit integer intermediates. Word
construction, full-cost mode scans, all writes/pads/copies and erasures stay
within O(Ne^3). Sparse public matching/planning O((v+1)poly(e)) is dominated
during setup by O(Ne^3), since v=O(2^(gamma e)), gamma<1, and fixed
polynomial factors are absorbed by that exponential gap.
Temporary R setup/copying/erasure and retained helpers have O(nlog^4n)
cost, so TOTAL P=O(n(log2n)^4), not free old-state construction.

Online public prefix matching, label streaming, deterministic dictionary
operations, every O(e)-bit address/counter, code/predicate read, complete
reply parse, coefficient generation and weighted client term cost
O((v+1)poly(e)) per helper. The unchanged sparse input plan/raw/query costs
still total O(n^gamma polylogn). The completed strict gamma<a certificate
in proof.md Section12 absorbs each fixed logarithmic factor.
Thus U,L=O(n^a). Guarded T/C comparisons preserve their O(n^a) envelopes.
All bounds hold jointly for this SAME final scheme, every DB and every
randomness branch; no data-dependent timing shortcut is assumed.

Exact AST envelopes and indices remain:
T=n^a,S=n(log2n)^2,C=n^a,P=n(log2n)^4,U=n^a,L=n^a;
a,1,a,1,a,a. Protected caps are unchanged and satisfied.
No optimal matching, smaller primary index, entropy theorem or constant-probe
milestone is inferred.

At e14,v560, the coordinate-pass pair counts are91,67,47,31,19,11,7.
They leave14labels; complement matches7more pairs. The best prefix has
G8,P280,b0,J=floor((8400-280+29)/9)=905.
At n16384, R's mixed packing has1812/1840 and7647232bits each.
The FINAL helper has1810/1838 and(4+9*8/2)*16384=655360bits EACH.
The one raw bit at n16385 gives1811/1839 and655361/655360bits.
At n4096 its four e10 helpers use the four-group prefixes with T222 each,
so final T888/C968 and102400bits each, versus R's904/984 and20480each.
These are explicit guaranteed-budget/exact-state tradeoffs.
Individual zero/unit/random replies can differ; no pointwise comparison
or attained-worst-cost claim is made.
