# FINAL seven-bit orbit code for the fixed whole-cube option

The reference terminal is U18 in greedy_words.md, with its complete retained chain. Add a headerless original-Q whole-cube option encoding each four-trit orbit by SEVEN stored bits. Its complete finite code is defined below, and all kernel/algorithm premises are supplied by the included reference chain. The final protocol uses the unchanged leaf-budgeted knapsack, independent masks and stream composition, with this terminal U20. All six envelopes remain jointly T,C,U,L O(n^a), S O(nlog²n),P O(nlog⁴n). No smaller polynomial index, globally optimal PIR storage or pointwise actual-cost claim is made.

## A deterministic equivariant seven-bit code

Let G={0,1,2,3} with XOR. On a four-trit word w=(a0,a1,a2,a3), P_h permutes positions j to j xor h. Words are numbered27a0+9a1+3a2+a3. On SEVEN bit positions j0..6 define the involution sigma_h by:
- position0 is fixed;
- on positions1,2, sigma_h(j)=1+((j-1) xor(h>>1));
- on positions3..6, sigma_h(j)=3+((j-3) xor h).
For a seven-bit integer b, define B_h(b)'s bit j to be b's bit sigma_h(j). Both actions obey their respective XOR group laws.

For an object x its stabilizer is the set of h fixing it. The domain and codomain orbit counts by EXACT stabilizer are:

| stabilizer | four-trit orbits | seven-bit orbits |
|---|---:|---:|
|G|3|8|
|{0,1}|3|12|
|{0,2}|3|4|
|{0,3}|3|4|
|{0}|15|20|

These counts follow directly from fixed points. Each nonzero P_h fixes9 trit words and all G fixes3, leaving6 points of exact stabilizer{0,h} and60 free points. On bit positions the whole group has3 orbits, so8 bit strings are fixed by G. Nonzero h=1 has5 position cycles and fixes32 bit strings; h=2,3 each have4 cycles and fix16. Subtracting the8 globally fixed strings leaves24,8,8 exact-stabilizer points, and80 free points. Dividing by orbit sizes yields the table.

For each four-trit orbit representative w in increasing numerical order, choose the least UNUSED seven-bit orbit representative b with EXACTLY the same stabilizer. Representatives are numerical orbit minima. Set E(P_h w)=B_h(b) for all h and mark that bit orbit used. The table guarantees a choice in every stabilizer class. Equal stabilizers make this assignment well-defined and injective within an orbit; distinct chosen bit orbits make it globally injective. It also proves
E(P_h w)=B_h(E(w)).
There are81 valid codewords among128 seven-bit strings. Define the inverse on the image and set it to0 off the image. Only valid words occur in honest responses. This is a finite deterministic public code, not private advice, an external model or a numerical existence claim.

The complete code generation/certificate uses only small fixed loops:

```python
from itertools import product
D=list(product(range(3),repeat=4)); W={a:i for i,a in enumerate(D)}
P=[[W[tuple(a[j^h] for j in range(4))] for a in D] for h in range(4)]
Q=[[0,1+(h>>1),1+(1^(h>>1))]+[3+(j^h) for j in range(4)] for h in range(4)]
def B(b,h): return sum(((b>>Q[h][j])&1)<<j for j in range(7))
def HW(w): return tuple(h for h in range(4) if P[h][w]==w)
def HB(b): return tuple(h for h in range(4) if B(b,h)==b)
wr=[w for w in range(81) if min(P[h][w] for h in range(4))==w]
br=[b for b in range(128) if min(B(b,h) for h in range(4))==b]
E=[None]*81;used=set()
for w in wr:
    b=next(b for b in br if b not in used and HB(b)==HW(w))
    used.add(b)
    for h in range(4):
        x=P[h][w];y=B(b,h)
        assert E[x] is None or E[x]==y
        E[x]=y
assert len(set(E))==81
assert all(E[P[h][w]]==B(E[w],h) for w in range(81) for h in range(4))
INV=[0]*128
for w,b in enumerate(E): INV[b]=w
assert all(INV[E[w]]==w for w in range(81))
```

Regenerate this public codebook within an algorithm invocation, charge its fixed work/storage and erase it; no persistent cache is assumed. Compiling the equivalent fixed constants does not introduce input-dependent advice.

## Whole kernel, exact state and public guard

For terminal length n>=2, compute the complete unchanged U18 public plan FIRST. Let e be the least positive even integer with N=2^e>=n. For e>=4, take original coefficients c_s in dimension e-2, and let p be their active-label count. Computing p costs polynomial(e) bit work. The candidate has
T_F=14p, C_F=14p+2e, S_F=7N/4 per server.
Choose it only if T_F<T_U18 and C_F<=C_U18; otherwise retain U18 exactly. One-bit terminals are unchanged. This defines the complete option; fallback is U18 itself. The final knapsack uses U20 as terminal candidate with the same hierarchy/leaf cap/public memoization/tie rules.

Use ORIGINAL Q_e, physical M and lifted coefficients ctilde_u=c_|u>>2|, with anchors u=v<<2 for v active in dimension e-2, exactly as in quad_equivariant.md and whole_quartet.md. The logical tables F_t and every phase/coefficient in(H) are unchanged. The lifted Fourier kernel vanishes unless the low input bits are00, where it is4g_(e-2)=g_(e-2) in F3 and Q_e restricts to Q_(e-2). Thus it equals delta0 on the cone and B(Mu,x)=<u,x> supplies complete correctness. No cone-preserving property of M is assumed.

Let Delta_h=M*h on two-low-bit h0..3, and w_t(x)=(F_t(x xorDelta_0),...,F_t(x xorDelta_3)). Then w(x xorDelta_h)=P_h w(x). For x set h(x)=2*(x&1)+((x>>1)&1) and rep=x xor M*h(x), which has low bits00. Pack by rep>>2. At every representative x store SEVEN planes: plane j contains bit j of E(w_t(x)). Exact state is7N/4 bits/server, with no selector, mode header, flags, logical fields or reference state. Its address is j*(N/4)+(rep>>2). All offsets/ranks are public regenerated integers, with charged O(e)-bit address work.

## Five physical algorithms and streams

Preprocess regenerates U18 and the guard. On fallback execute U18.Preprocess. On selection pad to N, build the original logical F_t tables, compute each representative word, and write its seven code bits. Charge public codebook generation, input copies, exact transforms, addresses, output writes and erasure of every logical/workspace value. No query histograms or data-dependent selectors are computed or retained on this branch.

Query maps external i in[n] to I=i-1, samples uniform e-bit r and sends q0=r,q1=r xor I. Answer regenerates the public decision/codebook. For each anchor u set x=q_t xor M*u, compute rep(x),h(x), then for j0..6 READ and emit exactly the bit at
sigma_(h(x))(j)*(N/4)+(rep(x)>>2).
Equivariance says this is bit j of E(w_t(x)). There are exactly7 physical reads/output bits per anchor, so exactly7p per server and14p total on every DB/mask. No logical word is loaded online, no mode/header is read, and no complete state slice is copied.

Decode splits each selected whole reply into p consecutive SEVEN-bit blocks in least-bit-first order, applies INV to recover each four-trit word, and applies(H) to all four original labels with their own lifted coefficient and original Q/M phases. It reads all seven bits of every block; no prefix delimiter is free. Correctness follows from injectivity/equivariance and the unchanged cone identity for every actual DB/target/mask, including padded zeros. The server's complete state/query/answer/work view is a deterministic function of its setup state, public plan and uniform query, independent of I. No computational assumption or private hint is used.

The final full leaf-budgeted composition is exactly budget_composition.md/ap_words.md/greedy_words.md's construction with U20 terminals. Independent fresh masks are used for each terminal/helper. A new whole terminal consumes exactly7p reply bits on each server and has no header; all other public prefix grammars and raw suffixes remain unchanged. External/local target conversions, dummy-terminal decoding, bounded state views and public cursor arithmetic are charged. There are two physical servers, one aggregate round and stateless clients. The included joint complete-view privacy argument applies unchanged.

The root unsplit U20 option is always available. Its strict T/C guard against included U18 supplies the baseline bound directly. The seven-bit payload is a guaranteed-budget construction: some included variable-prefix codes can have shorter actual replies on particular DBs/masks, so no pointwise comparison is asserted.

## Simultaneous bounds and finite scope

N<4n, so7N/4<7n on a selected whole terminal. Its private setup is O(Ne²) exact bit work, including O(e)-bit Walsh arithmetic, all public codebook/coordinate actions, copies, writes and erasures. The complete U18 public planning is separately n^(gamma+o(1)), with its sqrt(N) greedy/status work already charged; computing p adds polynomial(e), and p=O(N^gamma). Thus the new terminal keeps n^(gamma+o(1)) online/server/client work, alongside its fallback's S O(nlog²n),P O(nlog⁴n). No polynomial bound on p's magnitude is assumed.

The unchanged charged knapsack has O(log n) actual base lengths and n^o(1) budget work/selected terminals. Section12's exact positive a-gamma margin gives U,L O(n^a), and C=n^(gamma+o(1))=O(n^a). Guaranteed T is at most the included root U20 option, which is at most U18 and is O(n^gamma). Actual selected terminal lengths partition n, so summed state is O(nlog²n) and private setup O(nlog⁴n); all public search/count work is absorbed in P as already proved. These are simultaneous worst-case bounds for the SAME final scheme, every DB/target/randomness branch, with all counters, metadata generation, masks, addresses, code bits, streams, copies and erasures charged.

Finite code generation verifies81 distinct codewords and324 equivariances. Public n255/256 budgets are112/128 with448 retained bits/server; at257 they are113/129 with states449/448; at17727 they are2174/2250 with681728bits/server. This code always transmits seven bits per word; actual replies can therefore exceed those of a variable-prefix code on particular DBs/masks. Physical tests and fresh critique are reported separately. Large inherited greedy-word globals are not built, and no unrestricted optimum, attained worst maximum or new polynomial index is inferred.
