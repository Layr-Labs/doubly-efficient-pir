This is a retained reference appendix. The actual FINAL scheme is defined in budget_composition.md.

# FINAL construction: an equivariant four-field codec

The complete prior final scheme in symmetric_groups.md is the reference R,
including shifted_full.md, third_pass.md and proof.md. This appendix changes
only an R branch that selected a symmetric complete-pair full helper.
The new candidate uses the SAME padded dimension e,N and actual input interval,
but a different, explicitly specified kernel and original quadratic Q.
It is selected ONLY if its guaranteed T is strictly smaller and its C no larger.
Otherwise all five reference algorithms and its exact representation are retained.
New exact state22N can increase by a factor44/13 against13N/2; the increase
is fully charged. All six asymptotic envelopes remain unchanged. No smaller
growth exponent, optimality, exact worst-value or pointwise actual-cost claim
is asserted.

## Four-free-coordinate lift of the kernel (two free label bits)

For even e>=4 put m=e-2. Take the COMPLETE original dyadic F3 coefficient
array c_s of proof.md for dimension m, including its zero filtering.
For an e-bit label u define ctilde_u=c_|u>>2|. The two low label bits are
free. If the original active set is A_m, the new active set consists of
u=(v<<2) xor h, v in A_m,h0..3, with the same coefficient on all four.
Let P be the anchors v<<2, enumerated in original A_m order.
Put p=|A_m|, so there are4p active labels, grouped in p quartets.

Use the ORIGINAL Q_e(x)=|x|(|x|+1)/2 mod2, its B and invertible M.
Always use physical offset Mu. The Fourier polynomial of the lifted
coefficients is zero unless the first two INPUT bits are zero, because
sum_h (-1)^<h,x>=0 otherwise. If those bits are zero it is4g_m(x>>2).
In F3 the integer4 is1, and Q_e(00,y)=Q_m(y). Hence this is delta0 on
the Q_e cone. Since B(Mu,x)=<u,x>, the exact physical cone identity holds.
No assertion that M preserves the cone is used.

The logical table is F_t(x)=sum_v z_v(-1)^(Q_e(x+v)+tQ_e(v)).
It is built by the same signed F3 Walsh transform as proof.md.
The complete retrieval formula is(H) with J=M and ctilde, using ORIGINAL Q_e
in EVERY sign. Its standard expansion cancels Q_e(v+I)=1 and isolates v=I
on the cone. Thus it recovers every actual binary record for every mask.
This branch does NOT mix Qprime signs from the retained shifted helper
with this lifted original-Q kernel.

## A fixed81-word symmetric code

A word w in0..80 is the four-trit tuple (a0,a1,a2,a3) with
w=27a0+9a1+3a2+a3. All word addition/subtraction below is COMPONENTWISE F3,
never ordinary integer modulo81. Define P_h(w) by permuting tuple positions
j to j xor h, for h0..3. These form a four-element group.

Here are ALL constants of the code. S has49 elements, L has34 elements.
Both sets are invariant under EACH P_h.
S=[0, 1, 3, 5, 7, 9, 11, 13, 14, 15, 16, 19, 20, 21, 25, 26, 27, 29, 31, 32, 33, 34, 37, 39, 40, 41, 43, 45, 46, 48, 49, 51, 53, 55, 57, 59, 60, 62, 63, 64, 65, 66, 67, 71, 74, 77, 78, 79, 80]
L=[1, 3, 5, 7, 9, 11, 14, 15, 16, 19, 20, 21, 25, 27, 29, 32, 33, 34, 41, 43, 45, 46, 48, 49, 51, 55, 57, 59, 60, 63, 64, 65, 66, 67]

The following complete binary tree has internal node [rho,left,right] and
integer leaf w. Its zero/one paths define the prefix code D(w).
TREE=[0,[11,[7,[16,[13,[8,4,12],[2,56,2]],[20,[9,17,28],[3,18,10]]],[1,[3,[13,36,76],[9,54,23]],[2,[6,8,69],[4,47,52]]]],[5,[21,[1,[7,6,70],[2,75,30]],[4,[9,58,24],[2,38,35]]],[6,[1,[10,42,73],[9,44,72]],[3,[8,61,50],[2,22,68]]]]],[4,[2,[6,[19,[12,[11,16,14],[9,34,27]],[13,[5,1,9],[7,3,32]]],[1,[14,37,77],[18,26,[3,57,51]]]],[6,[3,[10,79,39],[9,[1,19,65],62]],[5,[11,80,40],[9,0,[1,48,64]]]]],[20,[13,[3,[1,[5,25,29],78],[2,74,[5,45,66]]],[18,[1,13,[2,60,63]],[2,[6,21,7],[6,5,11]]]],[2,[1,[17,71,[3,55,43]],[5,[7,20,49],[3,46,67]]],[14,[10,[5,59,15],31],[8,[1,33,41],53]]]]]]

There are80internal nodes and81distinct leaves0..80. Exactly47leaves have
depth6 and34have depth7, the latter precisely L. Thus lengths sum
47*6+34*7=520 and ell(P_h(w))=ell(w). At each internal prefix rho, on
the words compatible with that prefix, the NEXT code bit is
1[w minus rho in S]. This is a finite, fully specified table identity.
Every word/translation case and every P_h invariance is checked by the
explicit code below; its input constants are all printed above.

For an input word w and mode m, output D(w minus m). At node rho the
needed bit is1[w minus (m plus rho) in S]. These are precisely the
81 stored predicates indexed by m. This is the sole coding primitive:
each output bit uses ONE stored predicate read, with no logical value loads.

The constants can be regenerated and verified without dependencies:

```python
# S,L,TREE are the literal constants printed above.
def digits(w): return [w//27,(w//9)%3,(w//3)%3,w%3]
def word(a): return 27*a[0]+9*a[1]+3*a[2]+a[3]
def add(a,b): return word([(x+y)%3 for x,y in zip(digits(a),digits(b))])
def sub(a,b): return word([(x-y)%3 for x,y in zip(digits(a),digits(b))])
def perm(w,h):
    a=digits(w)
    return word([a[j^h] for j in range(4)])
codes={}
def visit(node,path):
    if isinstance(node,int):
        assert node not in codes
        codes[node]=path
        return
    visit(node[1],path+[0]); visit(node[2],path+[1])
visit(TREE,[])
assert set(codes)==set(range(81))
assert set(map(len,codes.values()))=={6,7}
assert {w for w,c in codes.items() if len(c)==7}==set(L)
assert sum(map(len,codes.values()))==520
for h in range(4):
    assert {perm(w,h) for w in S}==set(S)
    assert {perm(w,h) for w in L}==set(L)
for m in range(81):
    for w in range(81):
        node=TREE; emitted=[]
        while isinstance(node,list):
            rho=node[0]; b=int(sub(w,add(m,rho)) in S)
            emitted.append(b); node=node[1+b]
        assert add(node,m)==w
        assert emitted==codes[sub(w,m)]
print("81leaves,80nodes,sum520,6561payloads,4symmetries PASS")
```

## Physical orbit representatives and exact state

Let Delta_h=M h, treating h as the two-low-bit vector. Define
w(x)=(F_t(x xorDelta_0),...,F_t(x xorDelta_3)), encoded as four trits.
Then w(x xorDelta_h)=P_h(w(x)) EXACTLY.
The group acts freely on physical positions because M is invertible.

For physical x let low=x&3 and h(x)=2*(low&1)+(low>>1).
Put rep(x)=x xor M h(x). Its two low bits are zero, because M acts on
two-bit h by swapping those bits. Thus rep identifies the unique member
of each four-point orbit with low bits00. Pack it by rep(x)>>2 in0..N/4-1.
These formulas use O(e)-bit counters/addresses with charged work.

For every representative x and m0..80 store predicate
T_m(x)=1[w(x) minus m in S].
Only81N/4 bits are stored. By symmetry of S, any nonrepresentative predicate
equals T_(P_h(m))(rep(x)), h=h(x). This is still one physical read.

Compute all81 exact integer histograms
H_j(q)=#{u in P:w(q xor Mu)=j}, by the reference XOR convolution.
At representative q choose the LEAST m minimizing FULL extra cost
K_q(m)=ell(m)+sum_{j in L} H_(m plus j)(q).
Store D(m) in seven bits, padding a short code with0.
At q xorDelta_h DEFINE the mode to be P_h(m), not an independently
lexicographically chosen tied minimizer.
Indeed H_j(q xorDelta_h)=H_(P_h(j))(q). Invariance of L and ell proves
K_(q xorDelta_h)(P_h(m))=K_q(m), so this forced mode is also an exact
full-cost minimizer for each other query position in the orbit.

EXACT state per server is(81+7)N/4=22N bits. At base0 a predicate address is
m*(N/4)+(rep(x)>>2); a stored selector begins81*(N/4)+7*(rep(q)>>2).
There are no stored logical fields, one-hot planes, residual modes,
raw suffixes, histogram buffers, coefficient tables or reference state.
Every pad bit is counted.

## Five algorithms and universal resource proof

Public planning first regenerates R. Only its SELECTED symmetric full-helper
branch is eligible, with dimension e>=4. Compute p=|A_(e-2)| uniformly and
put J=6p+floor((520+34p)/81), Tnew=2J,Cnew=2e+2J.
Choose the new branch only if Tnew<T_R and Cnew<=C_R.
There are no private/data-dependent selection tests. Fallback stays R exactly.

Preprocess pads actual n to N, builds the ORIGINAL-Q logical tables, the
81histograms and representative full-cost modes, and writes just the final
22N states. Charge all signs, explicit addresses, predicates, selector
padding/writes/copies and erasure of all input/logical/histogram/scratch
buffers. No reference DB-dependent state is retained alongside it.

Query is the unchanged one-helper algorithm: I=i-1, uniform e-bit r,
q0=r and q1=r xorI. Only the same two e-bit queries are transmitted.

Answer reads the stored6/7-bit selector code at rep(q), decodes m0,
and emits D(P_h(m0)), h=h(q). Invariance of L ensures stored and emitted
header lengths are IDENTICAL. Buffering at most7bits and transforming
the header is charged O(1) bit work. No assertion that the emitted bits
equal the original stored bits is needed; their TOTAL physical read and
output counts are equal.

For every anchor u, put x=q xorMu. Traverse the fixed code tree. At node rho
compute a=m plus rho and b=P_(h(x))(a), read the stored predicate at
b*(N/4)+(rep(x)>>2), emit it, and follow that branch. Stop at the leaf,
then process the next anchor. This emits D(w(x) minus m). Each payload
bit is one counted physical probe, including repeats. No online field
loads, histograms or uncharged metadata are used.

Reconstruct parses the two D headers with separate cursors. For each anchor
parse a code j_t, recover word w_t=j_t plus m_t componentwise, split into
four trits, and apply all four original(H) terms with their OWN labels
u xorh, physical M offsets, coefficients and ORIGINAL-Q phases. All
active values are recovered exactly. The cone identity above proves
perfect correctness, including padding and every randomness branch.
Known p and the tree's prefix property prove complete reply framing.
All actual targets are below n; dummy/raw handling exists only in fallback.

For any fixed q, quartet payloads cost6p+sum_{j in L}H_(m plus j)(q).
Across81modes, headers sum520 and each word is long34times. Hence
sum_m K_q(m)=520+34p and the least integer cost is at most its floored
average. This proves J per server and Tnew total. Actual reply bits equal
actual physical probes including the header count. Queries add2e, proving
Cnew. The public guard strictly lowers the guaranteed T budget and never
increases C at selected n; actual per-DB replies may still regress.

All modes, ties, predicates and representative states are generated from
DB,n before queries. Each server's received share remains uniformly
distributed independently of I. Every internal computation, address,
header transformation and reply is a deterministic function of local state
and that share. The complete-view one-server privacy proof follows, with
no hint, extra round, extra physical server or persistent client state.

State increases22N/(13N/2)=44/13 against an eligible R state. This explicit
constant increase is charged for both individual and combined storage.
Since N<4n, S=O(n) directly. All81fixed integer convolutions, original-Q
Walsh setup and22N output writes/pads/copies/erasures take O(Ne^2) charged
bit work, with O(e)-bit intermediates and explicit addresses as proved
in the reference. The public coefficient/count/planner work is fixed
polynomial(e), dominated by O(N) during setup. Thus P remains
O(n(log2n)^2). Nothing DB-dependent is computed online to save storage.

J>=6p, so4p<=T_R/3 on an upgraded branch. Label generation, every M/Q
evaluation, group operation, address, code traversal and weighted client
term therefore remains O(n^gamma polylog n), absorbed into n^a by the SAME
completed strict rational certificate in proof.md Section12.
All six joint envelopes and exact indices are unchanged:
T=n^a,S=n,C=n^a,P=n(log2n)^2,U=n^a,L=n^a; a,1,a,1,a,a.
No admission cap or bit charge is weakened.

At n65535/65536,e16, the original e14 kernel has p560. Then
J=3360+floor((520+19040)/81)=3360+241=3601, T7202,C7234.
The symmetric-pair reference has7224/7256 and425984bits each.
The new exact state is22*65536=1441792bits each, a44/13increase.
The earlier third-pass-only comparator had7304/7416 and2228224bits each.
These are upper-budget/storage comparisons, not exact worst-value or
pointwise execution assertions, and not a smaller polynomial index.

## Scope of symmetry

Only S, L and codeword LENGTHS are invariant under P_h. The literal tree is not invariant: sibling leaves4 and12 map under P_1 to4 and28, which are not siblings. The algorithms decode the stored representative header completely, transform its MODE, and emit the independently generated code for that transformed mode. Equality of lengths suffices to charge the same6/7 reads and emitted bits. Predicate transport uses S invariance, and full-cost minimization uses L and length invariance. No tree automorphism or codeword equality is assumed.
