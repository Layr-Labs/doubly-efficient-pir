# Reference binary terminal U23; final U24 is defined in the last section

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

Finite public budgets are T/C106/122 at n214,215,223,255,256 with768bits/server, and107/123 at257 with states769/768. At4095/4096 the whole option gives872/896 and12288bits/server. These are upper budgets, not attained maxima or pointwise actual-reply improvements. Versus the seven-bit reference, state at256 increases while T/C decrease. Tests/critique are reported separately; large greedy states are not built. All new premises are internal.

## ACTUAL FINAL U24: nine-mode invariant-length whole option

The preceding U23 and its full composition are retained references. For each terminal compute U23 first, and e,N,p as above. Define J9=floor((29+58p)/9), T9=2J9,C9=2J9+2e,S9=85N/4 per server. Select this option only for e>=4 when T9<T_U23,C9<=C_U23, or on equal T/C with strictly smaller combined S. Otherwise use U23. The ACTUAL FINAL scheme is the full leaf-budgeted knapsack with these U24 terminals; no rejected private state is built. All original kernels,physical M,phases,queries and complete-view privacy arguments above apply.

Modes are V={(a,a,b,b):a,b in F3}, labeled m=3a+b. Use the included symmetric_groups.md literal nine-word code for mode headers (seven length3,two length4,total29), whose lengths are invariant under swapping a,b. Payload words use odd-zero predicates f_r above, but the following NEW complete tree:

```python
TREE_M = (0,(23,(35,(37,(1,(3,80,41),(3,60,(2,19,63))),(5,(2,43,12),(6,76,28))),(3,(10,(2,70,(1,53,33)),(1,8,24)),(2,(9,49,(6,4,55)),(6,68,(1,11,36))))),(7,(12,(4,(2,10,0),(28,52,(1,5,79))),(8,(27,72,(3,15,45)),(28,(1,77,7),50))),(1,(30,(9,20,(3,71,29)),(3,44,56)),(2,(27,67,40),(36,30,(9,21,57)))))),(41,(12,(1,(2,(3,(6,18,48),(18,6,42)),(3,73,61)),(3,(6,47,23),(18,35,17))),(8,(5,(18,1,37),(4,(1,25,59),66)),(2,(3,(1,54,65),78),(18,31,13)))),(7,(1,(20,(2,39,(9,58,22)),(9,3,75)),(3,(9,(18,2,38),74),(9,62,26))),(17,(5,(2,69,46),(18,27,9)),(2,(18,(1,51,32),14),(18,34,(3,64,16)))))))
```

The following finite certificate uses D,IDX,P,f from the earlier internal certificate; it proves all81leaves,47short/34long, permutation-INVARIANT lengths, and the58-bit nine-mode sum for EVERY word. It does not assert the tree is a group automorphism.

```python
LM=[]
for w in range(81):
    t=TREE_M;ell=0
    while not isinstance(t,int): t=t[1+f(w,t[0])];ell+=1
    assert t==w
    LM.append(ell)
assert LM.count(6)==47 and LM.count(7)==34
assert all(LM[P[h][w]]==LM[w] for h in range(4) for w in range(81))
V=[(a,a,b,b) for a in range(3) for b in range(3)]
assert all(sum(LM[IDX[tuple((x-y)%3 for x,y in zip(D[w],v))]]
               for v in V)<=58 for w in range(81))
```

Preprocess retains81 planes f_r(w_t(rep)),r0..80,at quarter representatives as above. For each mode m compute H_m(q)=sum_u LM[w_t(q xor M*u)-V_m] by EXACT integer XOR convolution, nine fixed transforms, with O(e)-bit intermediates and O(Ne²)bit work. At each quarter representative q choose the least m minimizing headerlength(m)+H_m(q). Store its complete3/4-bit header padded to4bits, costing N additional retained bits. Total state is81N/4+N=85N/4, with all padding charged. Erase all logical fields,counts,transforms and temporary state.

The full cost averaged over nine modes is at most(29+58p)/9 by the certificate, hence the selected integer cost is<=J9. If q=rep xor M*h, set m(q) to the stored representative mode with a,b swapped exactly when h>>1=1. V is closed under P_h. INVARIANCE of LM and of header lengths proves H_(P_h m)(q)=H_m(rep), so transformed mode cost is still<=J9. This is why representative selectors are valid here; they would not be justified by predicate symmetry alone.

Answer READS the stored header at81N/4+4*(rep(q)>>2) using its literal prefix tree, and emits the transformed mode's header. Its length is unchanged, so reads equal emitted header bits. For each anchor x=q xor M*u, traverse TREE_M; a node r READS and emits the bit at
P_(h(x))(r+V_(m(q)))*(N/4)+(rep(x)>>2),
where addition is componentwise F3 and all81planes are present. Predicate transport supplies the code of w_t(x)-V_m. No logical word or complete plane is read online. Decode consumes the mode header and p NEW payload codewords, adds V_m to each leaf, then uses the unchanged(H). Each emitted bit costs one physical read; T<=2J9 and all query/header/payload bits give C<=C9.

Composition consumes this branch's included mode-header grammar followed by exactly p TREE_M payloads; U23 fallback uses its own one-bit header/TREE grammar. Query lengths and branch choices are public, dummy leaves are consumed, independent masks and prefix cursors are charged. N<4n gives S9<85n per server, and nine exact convolutions,plane/header writes,copies and erasures give O(Ne²)setup. Online/client cost is O(p poly(e)), plus the charged U23 planning. The unchanged knapsack root option/partition and Section12 strict margin therefore prove jointly the same six AST envelopes for U24, for every DB,target and randomness branch. No large-state experiment is a premise. At4095/4096 the whole option gives870/894 with87040bits per server: storage increases relative to U23 while probes/wire decrease. At256 U23 remains106/122 with768bits per server. These are upper budgets, not attained maxima or pointwise actual-reply claims.
