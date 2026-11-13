# Reference binary terminal U23; final U26 is defined in the last section

The complete reference terminal is U18 in greedy_words.md and its included chain. Replace the seven-bit whole option by the following self-contained U23 terminal. The reference composition uses the full leaf-budgeted knapsack with U23 terminals. All masks, streams, state bits and public work are charged. The exact exponent a and its positive margin over gamma remain proof.md Section12's certificate. This changes finite budgets, not the polynomial index.

## A complete finite prefix code

Number four-trit words by w=27a0+9a1+3a2+a3. All word subtraction below is COMPONENTWISE in F3. P_h permutes coordinate j to j xor h for h in G={0,1,2,3}. Let S consist of the words having an ODD number of zero coordinates, and let f_r(w)=1[w-r belongs to S]. S is invariant under every coordinate permutation. Thus f_r(P_h w)=f_(P_h r)(w). This statement concerns predicates, not automorphisms of the decoding tree.

Define a finite binary tree below: a bare integer is its leaf word; a tuple(r,left,right) tests f_r, taking left on0 and right on1. The complete tree is:

```python
TREE = (6,(36,(54,(4,(1,(9,(2,69,61),25),(18,40,(2,65,30))),(3,(9,(2,54,64),18),(9,62,(1,41,26)))),(1,(18,(2,51,46),(9,77,5)),(18,(2,47,12),(9,76,4)))),(18,(9,(54,(1,(2,6,1),2),(3,27,(1,34,35))),(1,(3,73,(2,78,68)),(3,74,67))),(1,(4,(2,42,16),(3,(2,9,37),50)),(2,(4,(3,38,49),17),(9,21,57))))),(27,(9,(2,(1,(18,3,39),(54,14,(4,32,79))),(4,(1,80,72),(18,31,13))),(1,(36,(2,48,22),(3,71,56)),(2,(36,23,(3,70,55)),(3,60,63)))),(4,(54,(3,(9,(1,53,59),44),(18,36,(2,28,45))),(2,(9,19,10),(1,8,0))),(18,(1,(3,(2,75,58),11),(2,43,15)),(2,(36,(1,66,7),52),(1,(9,20,29),(9,24,33)))))))
```

Every path is a literal codeword. The following complete finite certificate proves all81 leaves are correctly distinguished, code lengths are6 or7 with47 short and34 long, and EVERY word satisfies ell(w)+ell(P_1 w)<=13. It also verifies that the set R of all predicate labels used in TREE, closed under all four P_h, has10 elements. The certificate is self-contained.

```python
from itertools import product
D=list(product(range(3),repeat=4));IDX={a:i for i,a in enumerate(D)}
P=[[IDX[tuple(a[j^h] for j in range(4))] for a in D] for h in range(4)]
def f(w,r): return sum((a-b)%3==0 for a,b in zip(D[w],D[r]))%2
def labels(t):
    return [] if isinstance(t,int) else [t[0]]+labels(t[1])+labels(t[2])
R=sorted({P[h][r] for r in labels(TREE) for h in range(4)})
assert R==[1, 2, 3, 4, 6, 9, 18, 27, 36, 54]
L=[];codes=[];leaves=[]
for w in range(81):
    t=TREE;code=[]
    while not isinstance(t,int):
        b=f(w,t[0]);code.append(b);t=t[1+b]
    assert t==w
    L.append(len(code));codes.append(tuple(code));leaves.append(t)
assert sorted(leaves)==list(range(81))
assert L.count(6)==47 and L.count(7)==34
assert all(L[w]+L[P[1][w]]<=13 for w in range(81))
assert all(not (len(x)<=len(y) and x==y[:len(x)])
           for j,x in enumerate(codes) for k,y in enumerate(codes) if j!=k)
assert all(f(P[h][w],r)==f(w,P[h][r])
           for h in range(4) for w in range(81) for r in R)
```

Public fixed tables/tree are regenerated with charged constant work/storage and erased; no persistent cache or input-dependent advice is used.

## Whole kernel and the public terminal choice

For a terminal of actual length n>=2, compute the full U18 public plan first. Let e be the least positive even integer with N=2^e>=n. If e>=4 use original c_s in dimension e-2 and count p of active labels there. Computing p costs polynomial(e) bit work, not polynomially bounded magnitude. Define
J=1+6p+floor(p/2), T_B=2J, C_B=2J+2e, S_B=12N/4 PER SERVER.
Select this whole option when T_B<T_U18 and C_B<=C_U18, OR when T_B=T_U18,C_B=C_U18 and 2S_B<S0_U18+S1_U18. Otherwise retain U18. Length1 is unchanged. There is no private or query-dependent choice of public terminal. U23 is the resulting complete terminal; only its selected encodings are constructed.

Use exactly the ORIGINAL Q_e, physical M and lifted coefficients ctilde_u=c_|u>>2| from quad_equivariant.md/whole_quartet.md. Anchors u=v<<2 enumerate the p active v in dimension e-2. The original logical tables F_t and every phase in(H) are unchanged. The lifted Fourier kernel vanishes off the low-input-bits00 subspace, on which it is4g_(e-2)=g_(e-2) in F3; Q_e restricts to Q_(e-2). The cone identity and B(Mu,x)=<u,x> prove the original four-label recovery formula with these coefficients. M is not assumed to preserve the cone.

Let Delta_h=M*h for the two-low-bit vector h0..3 and
w_t(x)=(F_t(x),F_t(x xorDelta_1),F_t(x xorDelta_2),F_t(x xorDelta_3)).
Then w_t(x xorDelta_h)=P_h w_t(x). For any x put h(x)=2*(x&1)+((x>>1)&1) and rep(x)=x xorDelta_(h(x)). It has low bits00 and is packed by rep>>2. Store10 predicate planes f_r(w_t(rep)) for r in increasing R; these occupy10N/4 bits.

For every query q define H_t(q)=sum over active anchors u of ell(w_t(q xor M*u)). Since P_1 pairs words,
H_t(q)+H_t(q xorDelta_1)<=13p.
Let c(q)=q if bit1(q)=0 and q xorDelta_1 otherwise. Physical Delta_1=M1 has bit1=1 (indeed M1=N-2 for even e), so c has bit1 zero and is constant on each Delta_1 pair. Pack c by deleting bit1: index=2*(c>>2)+(c&1), ranging0..N/2-1. At each such representative c store one selector b_t(c)=1[H_t(c xorDelta_1)<H_t(c)], tie0. There are exactly N/2 selector bits. Hence total state is (10+2)N/4, with no retained logical tables, histograms, other modes, flags or reference encodings.

Given q the emitted mode is m=b_t(c(q)) xor bit1(q). Then q xorDelta_m is the minimizing representative chosen for that pair. Consequently
H_t(q xorDelta_m)<=floor(13p/2)=6p+floor(p/2).
The response header m itself costs ONE physical selector read and ONE transmitted bit. It is included in J. It may depend on DB and q; this creates no target dependence in the distribution of a server's uniform query and complete deterministic view.

## Five algorithms with physical addresses

Preprocess regenerates the public plan, selects the guard, and executes U18 on fallback. On the new branch pad DB to N and compute the original F_t tables by the included exact signed F3 Walsh construction. At representatives write each predicate-plane bit, at address rank_R(r)*(N/4)+(rep>>2). Compute all H_t by exact integer XOR convolution of the logical length array ell(w_t(x)) with the anchor indicator 1[x=M*u for an active anchor]. Walsh inversion is exact, with intermediate O(e)-bit signed integers and O(Ne²) bit work. Compute/write the N/2 selector bits, then erase lengths, transforms, logical fields, copies and workspace. Directly evaluating every H by p probes would NOT establish this setup bound; the exact convolution is part of the specified algorithm.

Query maps external target i in[n] to I=i-1 and sends q0=r,q1=r xor I with fresh uniform e-bit r. Answer regenerates the public plan/tree. On selection READ the one selector at address10N/4+index(c(q_t)), XOR bit1(q_t), and emit mode m. For each anchor u let x=q_t xor M*u, h=h(x), rep=rep(x). Traverse TREE. At an internal node labeled r READ and emit the ONE bit at
rank_R(P_(h xor m) r)*(N/4)+(rep>>2).
Predicate equivariance says it is f_r(P_m w_t(x)), so the traversal reaches precisely the leaf P_m w_t(x). No logical four-trit word is loaded online, and no complete state or plane slice is copied. Every emitted bit is exactly one physical read. The actual per-server cost is 1+H_t(q_t xorDelta_m)<=J, hence total worst-case probes and reply bits <=2J. Both queries together cost2e bits; C_B includes all headers and replies. All indices/offsets use charged O(e)-bit arithmetic.

Decode reads the one mode header, then exactly p prefix codewords using TREE. For each leaf w apply P_m to obtain the original four-trit word, since P_m is its own inverse. Apply(H) using all four original labels u xor h, their original ctilde and original Q/M phases, without interpreting the new predicate as a kernel coefficient. This gives the requested padded DB bit for every DB,target and mask by the unchanged cone identity. Prefix parsing consumes every actual bit, with no uncharged delimiter or assumed length-invariant tree.

The final full leaf-budgeted composition uses exactly budget_composition.md/greedy_words.md's hierarchy, leaf cap, public memoization, tie rules, independent masks and state views, with terminal U23. New whole replies are parsed by consuming one mode bit and p TREE codewords; fallback grammars/raw suffixes are unchanged. Query substrings have public lengths. Selected terminal replies are concatenated without extra private headers, and actual prefix cursors determine every boundary; clients process dummy terminals as in the included composition proof. All public cursor, target conversion, copies, erasures and bounded-view address work are charged. There remain exactly two physical servers, one aggregate round and stateless clients.

For privacy fix DB and a physical server. Its complete retained state is deterministic from DB/public plan; its entire joint query vector consists of independent uniform masks, independent of target. Its header, predicate reads, variable path lengths, addresses and full work trace are deterministic functions of that fixed state and these queries. Thus its complete view has exactly the same distribution for every target. No model, computational assumption, private hint or cross-round state is used.

## Joint asymptotic bounds and finite scope

N<4n. New terminal state12N/4<12n bits per server, and both encodings plus all setup workspace take O(Ne²) bit work as specified, including exact transforms/convolution, code generation, copies and erasure. U18 planning is separately n^(gamma+o(1)) with its greedy/status costs already charged. p=O(N^gamma); generating anchors, public predicates, masks, addresses, tree paths and decoding takes O(p poly(e)), with polynomial(e) count work. Thus this whole option and its U18 fallback obey simultaneously T O(n^gamma), S O(nlog²n), C/U/L n^(gamma+o(1)), P O(nlog⁴n).

The included final charged knapsack uses O(log n) distinct actual base lengths, n^o(1) leaf budget/planning and independent terminal masks. The root unsplit U23 option is always available and its guard gives T<=T_U18. The selected actual terminal lengths partition n, bounding summed state/setup by O(nlog²n)/O(nlog⁴n). Other selected streams/masks/parsing cost n^(gamma+o(1)); the exact positive a-gamma margin in Section12 yields C,U,L O(n^a). All six envelopes therefore hold jointly for this SINGLE final scheme for all sufficiently large n, uniformly over every DB,target and randomness branch. No private field from a rejected public plan is built.


## ACTUAL FINAL U26: public mode-count search on lifted eight-value words

The preceding U23 is the complete reference. Compute its public terminal first. Use the same e,N,original-Q kernel,physical M and lifted coefficients in dimension d=e-2=2m. Pair these d upper label coordinates consecutively. Assign an active v to its FIRST mixed pair j (bits01/10), canonical orientation first bit0; its mate flips both bits. If no pair is mixed, retain a residual quartet. The assignment is disjoint: flipping the first mixed pair preserves its position, weight and coefficient. Original four-label recovery terms are retained individually.

For pair j let delta_j=3<<(2j+2) in physical e-bit LABEL coordinates. Its word is the ordered eight values at x xor M*h and x xor M*(delta_j xor h),h0..3; the residual word has just the first four. Words are base3 integers in that order. Canonical anchors are u=v<<2, with the selected pair01 in coordinate order (first bit0). Let Q_j count these anchors,R count residuals,Q=sum Q_j,G=count(Q_j>0). Exact public formulas are
Q_j=sum_{t=0}^j binom(j,t) sum_{s=0}^{2(m-j-1)} binom(2(m-j-1),s)1[c_(2t+1+s)!=0],
R=sum_{t=0}^m binom(m,t)1[c_(2t)!=0], and 2Q+R=p.
Counts cost polynomial(e) bit work; sparse active-weight enumeration and first-mixed classification cost O(p poly(e)).

Use the canonical cyclic prefix codes of block_packing.md for A=6561 (eight trits) and81 (four trits). Write k_A=floor log2 A,K_A=2^(k_A+1)-A. A value z<K_A has its k_A-bit code z; otherwise its(k_A+1)-bit code is z+K_A. For a PUBLIC mode count B in2..6561, mode b0..B-1 uses ordinary INTEGER cyclic shift s_A(b)=floor(bA/B). The mode header uses the same canonical construction at alphabet B. Let k_B=floor log2 B,K_B=2^(k_B+1)-B,h_B=ceil log2 B. Short headers have k_B bits,long headers k_B+1; when B is a power of2 all are short. Header lengths sum H_B=(k_B+2)B-2^(k_B+1), with maximum h_B.

For any positive integers A,B and K<A, the multiset floor(bA/B),b0..B-1, meets every cyclic interval of K consecutive residues at least floor(BK/A) times. Indeed for an unwrapped interval [ell,ell+K), its count is ceil((ell+K)B/A)-ceil(ell B/A)>=floor(KB/A). The floor map has period shift A when b increases by B, so this same count holds for a wrapped interval, with multiplicities. Thus every word has at least floor(BK_A/A) short codes over all B modes. Its length sum is at most U_A(B)=B(k_A+1)-floor(BK_A/A). This holds also when B>A and shifts repeat. Header leaves0..K_B-1 and long integers2K_B..2^(k_B+1)-1 are prefix-free,with Kraft sum1.

For each B enumerate the exact public budgets
J_B=floor((U_6561(B)Q+U_81(B)R+H_B)/B), T_B=2J_B,C_B=2J_B+2e,
S_B=[B(13G+7*1[R>0])+h_B]N per server.
Choose B lexicographically by(T_B,S_B,B), using this explicit finite loop, not an optimization oracle. It costs polynomial(e) bit work:6560 candidates is an absolute constant independent of n. For e>=4 select the chosen whole option only if T_B<T_U23,C_B<=C_U23, or on equal T/C with strictly smaller combined S. Otherwise execute U23. Only selected private encodings are built. The ACTUAL FINAL scheme is the full leaf-budgeted knapsack with these U26 terminals; removed fixed-mode options are not proof premises. B=5 is always available and gives U_6561=64,U_81=33,H_B=12.

Preprocess generates each nonempty eight-value word field W_j(x) at ALL N x, and the residual W_4(x) if R>0. For every field,mode b0..B-1 and depth a0..k retain a FULL N-bit plane B_(b,a)(x): bit a of the canonical code of (W(x)-s_A(b))mod A, in most-significant-first order, padded with0 to fixed width k+1. Plane order is increasing b then a. Thus each eight-value field costs13BN bits and residual field7BN. For each b/field compute complete code lengths over canonical anchors at ALL queries using exact integer XOR convolution with 1[x=M*u]. Add headerlength(b), select least minimizing b per q, and retain its padded h_B-bit header. Exact state is S_B, including every payload pad and all h_B*N selector bits. Only these bit planes persist; erase fields,costs,transforms,copies and workspaces.

At every q, averaging COMPLETE costs over all B modes gives <=(U_6561(B)Q+U_81(B)R+H_B)/B by the interval bound, so the minimizing integer cost<=J_B. Full-query selectors need no length-invariance assumption. Query remains q0=r,q1=r xor I, with fresh uniform e-bit r. Answer READS the actual canonical B-header at head+h_B*q and emits it, where head=sum_fields B(k_A+1)N. For each field and canonical anchor u put x=q xor M*u. At depth a READ and emit the ONE bit at
fieldbase+(b*(k+1)+a)*N+x.
These are consecutive bits of the selected canonical code by construction. Stop after k bits if that prefix<K, otherwise read its(k+1)st bit. The unconsumed short-word pad remains charged in storage. Every emitted bit is one physical read, including headers; no logical word or full state slice is loaded online. Each server therefore reads/emits<=J_B, with total T<=T_B,C<=C_B.

Decode reads the canonical B header, then Q_j A6561 words in increasing j/canonical-anchor order and R A81 words. Add s_A(b) cyclically and expand base3 digits to recover every original F value. Apply(H) with each original label u xor h or u xor delta_j xor h, its original coefficient and original Q/M phase. Disjoint first-mixed assignment covers all4p active lifted labels once, proving correctness for every DB,target and mask. Prefix cursors consume exactly these counts and all fallback/dummy/raw streams. Independent terminal masks, public query lengths/branch choices and bounded state views give the same complete-view privacy and one aggregate round as U23; headers,paths and work are deterministic from fixed DB state and a uniform query vector.

G<=m=O(e), N<4n. Thus selected whole state is O(nlog n), within S O(nlog²n). Each fixed-size word field and its B(k+1) bit planes take O(Ne)bit work including addresses/writes; O(e)fields take O(Ne²). B exact convolutions per field with O(e)-bit signed intermediates,ordinary multiplication/exact inversion cost O(Ne²) each, hence O(Ne³) total since B<=6561 is an absolute constant. Masks,code regeneration,counting,copies and erasures are charged. Together with the retained public planner this stays within P O(nlog⁴n). Online/client work is O(p poly(e)), plus U23 planning; p=O(N^gamma). The unchanged root option,leaf cap and actual-length partition, with Section12's strict margin, prove jointly T O(n^a),S O(nlog²n),C/U/L O(n^a),P O(nlog⁴n) for this single U26. No private hint or uncharged cache is used.

