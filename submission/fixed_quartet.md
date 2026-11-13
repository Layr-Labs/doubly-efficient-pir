# FINAL public fixed-mode quartet candidate

The complete reference terminal is U18 in greedy_words.md; the final composition uses the same leaf-budgeted memoized knapsack and independent-mask streams. This appendix adds one whole-cube TERMINAL option. It uses the already proved original-Q two-free-label-bit kernel, but fixes public mode0, omits its mode header/selector, and retunes internal predicates while preserving the literal81 prefix CODEWORDS. Only37 quarter planes are stored. All six envelopes remain jointly T,C,U,L O(n^a), S O(nlog²n),P O(nlog⁴n), with the same exact rational a. No smaller polynomial index, globally minimal plane count, attained worst maximum or pointwise actual-cost comparison is asserted.

## Public option and literal finite certificate

For terminal length n>=2 compute the complete unchanged U18 public plan first. Let e be the least positive EVEN integer with N=2^e>=n. If e>=4, take the original coefficient array c_s for dimension e-2, with p active labels there. Consider
T_F=14p, C_F=14p+2e, S_F=37N/4 per server.
Choose this option ONLY if T_F<T_U18 and C_F<=C_U18. There is no historical storage comparison. Otherwise retain U18 exactly. One-bit terminals remain unchanged. All choices depend only on public integer budgets, not DB/target/masks. A strict probe gain can increase state, fully charged.

Use ORIGINAL Q_e, physical M, and lifted coefficients ctilde_u=c_|u>>2| exactly as in quad_equivariant.md/whole_quartet.md, including original signs in(H). Anchors are v<<2 with v active in dimension e-2, and each has four low-label fields. There is one padded whole helper, no raw suffix or retained reference helper on this branch. The lifted Fourier kernel vanishes off low input00 and equals4g_(e-2)=g_(e-2) in F3 there, with Q_e(00,y)=Q_(e-2)(y). Thus it equals delta0 on the cone; B(Mu,x)=<u,x> gives the unchanged complete correctness expansion. No cone preservation by M is assumed.

Let TREE,S,perm,sub and codes be the literal componentwise-F3 quartet constants/functions in quad_equivariant.md. This is NOT the canonical CYCLIC-integer81 code of later eight-field helpers. Replace ONLY TREE's80 internal predicate labels in PREORDER (root,left subtree,right subtree) by:

RHO=[0,11,7,16,13,9,2,20,9,3,1,3,13,9,2,6,4,5,21,1,7,2,4,9,2,6,1,36,9,3,13,2,4,2,6,19,27,11,9,13,5,7,1,14,18,3,6,3,18,9,1,5,11,9,1,20,13,3,1,5,2,5,18,1,2,2,6,6,2,1,36,3,5,7,3,14,18,5,13,1]

The tree shape and leaf labels do not change. Call the result TREE_F. Its translated predicate at each node, ON THAT NODE'S compatible words, selects exactly the original left/right child partition. Consequently it emits exactly the original code D(w) for every word w, with lengths6/7 and unchanged leaves. This is an explicit finite identity, verified by the complete code below, not an optimization assumption. We do not assert literal tree invariance.

Store just the following37 translated predicate planes:
PLANES=[0,1,2,3,4,5,6,7,9,11,13,14,15,16,18,19,20,21,27,29,31,32,33,34,36,37,39,45,46,48,54,55,57,60,63,64,66].

This set is exactly the closure of the new node labels under all four coordinate-XOR permutations P_h. It is closed under each P_h. All constants are supplied internally. The table was found by finite orbit-cover search, but no numerical solver verdict or global optimality claim is a proof premise. Its entire required certificate is:

```python
# TREE, S, sub, perm and codes are defined by the literal construction
# in quad_equivariant.md. RHO and PLANES are the literal lists above.
it=iter(RHO)
def retune(node):
    if isinstance(node,int): return node
    r=next(it)
    return [r,retune(node[1]),retune(node[2])]
TREE_F=retune(TREE)
assert list(it)==[] and len(RHO)==80
for w in range(81):
    node=TREE_F; path=[]
    while not isinstance(node,int):
        b=int(sub(w,node[0]) in S)
        path.append(b); node=node[1+b]
    assert node==w and path==codes[w]
assert sorted({perm(r,h) for r in RHO for h in range(4)})==PLANES
assert len(PLANES)==37
for h in range(4):
    assert {perm(r,h) for r in PLANES}==set(PLANES)
    for w in range(81):
        for r in PLANES:
            assert int(sub(perm(w,h),r) in S)==int(sub(w,perm(r,h)) in S)
```

Thus every data word has exactly its unchanged literal code, and every transported predicate has a stored plane. S invariance gives transport; no length/tree automorphism is required. Public mode0 is a fixed algorithm constant for every DB and query, not a private hint. There is NO stored or transmitted mode header.

## Exact representation and five algorithms

Pad to N and build the same original-Q logical tables F_t. Let Delta_h=M*h for two-low-bit h0..3, and w_t(x)=(F_t(x xorDelta_0),...,F_t(x xorDelta_3)) in the original four-trit order. It obeys w(x xorDelta_h)=P_h(w(x)). At physical x compute h(x)=2*(x&1)+((x>>1)&1), rep=x xor M*h(x), whose low two bits are00. Pack rep by rep>>2. For each r in PLANES and each representative x store1[w_t(x) minus r in S], with componentwise subtraction.

Exact state is37N/4 bits/server. With j the public sorted-list index of r, the address is j*(N/4)+(rep>>2). There is no selector, flag, size header, logical field, mode or reference state retained. Every bit is counted. The finite list/rank lookup is public algorithm code; its bit operations and all O(e)-bit addresses are charged.

Preprocess first computes U18's public plan and the new guard. On fallback run U18.Preprocess. On the selected branch build only the padded whole logical F_t tables, all representative words and these37 planes, charging input copies, transforms, plane writes and erasure of every workspace. No query histogram or data-dependent selector is needed. If reference private states are optionally constructed, their setup/copy/erasure must also be charged; the specified algorithm avoids them on this branch.

Query converts external i in[n] to I=i-1, samples uniform e-bit r and sends q0=r,q1=r xor I. Answer regenerates the public decision; for every anchor u=v<<2 set x=q_t xor M*u and traverse TREE_F. At node rho read the plane r=P_(h(x))(rho) at rep(x). The finite certificate and S invariance show this is exactly1[w_t(x) minus rho in S], hence emits D(w_t(x)). There are p words, each at most7 bits, so per-server reads/reply bits<=7p. There is no mode-header read or output. Predicate rank/representative calculation is charged for each read; no complete state slice is loaded.

Decode parses EXACTLY p literal81 codewords from each reply with the unchanged tree shape/leaf labels, takes mode0 without reading any header, and applies(H) with every lifted label, own coefficient and ORIGINAL Q/M signs. All masks, phases, fields and prefix parsing are charged. The lifted cone identity proves recovery for every actual DB, target and mask, including zero padding. The individual complete server view is deterministic from its fixed state, public plan and uniform q_t, hence independent of I. Privacy is perfect with two servers, one round, stateless clients and no computational assumptions/private hints.

The final full quarter-hierarchy knapsack is unchanged except its terminal candidate is now U19=min-by-guard(U18,F). One-bit rules, leaf cap, charged length memoization and exact stream composition remain. Query lengths are public. A fixed-mode terminal's response grammar has p words and NO header; the forward cursor therefore consumes exactly those p codewords before the next terminal. Other grammars are untouched. Independent fresh masks are used across all terminals/helpers; dummy decodes/raw suffix consumption remain charged. U19 has nonincreasing terminal T/C, so every predecessor tree remains a candidate with nonincreasing T/C. A different root tree can still increase communication/state on a strict root probe gain, within the joint proof.

## Joint bounds and finite scope

The least even padding satisfies N<4n. Thus37N/4=O(n) even when it exceeds the old exact state. Fixed whole setup is O(Ne²), including exact O(e)-bit Walsh arithmetic, plane/address operations, copies and erasures; no selector histogram is silently omitted from a claimed execution. The public U18 planning is separately n^(gamma+o(1)), with the sqrt(N) status and greedy counters already charged. Computing the new count p costs polynomial(e) bit operations, and p=O(N^gamma), so chosen answer/decoding costs O((p+1)poly(e)). U19 therefore retains the stronger n^(gamma+o(1)) planning/online bound. Its setup remains O(nlog⁴n), state O(nlog²n), jointly with fallback.

The unchanged charged knapsack has O(log n) actual lengths and n^o(1) budget work/selected terminals. Section12's exact positive a-gamma margin absorbs all public planning, independent masks, addresses, prefix/dummy decoding and streams into U,L=O(n^a); C=n^(gamma+o(1))=O(n^a). T is no greater than the complete predecessor O(n^gamma). Actual selected terminal lengths partition n, proving summed S=O(nlog²n),P=O(nlog⁴n), with no discarded private encodings built. All six envelopes concern this SAME final scheme and every DB/target/randomness branch. No hidden word cost, persistent advice or free frame is assumed.

At n255/256 the fixed branch has T112,C128,S2368bits/server, versus predecessor114/130/5632. In a composed257 it gives113/129 and states2369/2368 versus115/131 and5633/5632. At17727 it gives2174/2250 and683648bits/server versus2176/2252 and686912. At smaller lengths where a new whole candidate first becomes useful, storage may increase; the guard does not promise state monotonicity. Small physical tests and independent review are reported separately after execution. Large inherited greedy-word globals remain unbuilt; this branch adds no claim of their execution. These are guaranteed budgets, not attained worst-case or pointwise actual-read claims.
