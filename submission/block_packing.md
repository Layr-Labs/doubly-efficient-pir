This is a retained reference appendix; window_packing.md defines the actual final scheme.

# FINAL variable-word block packing

The complete reference R is extended_pairing.md together with its retained proofs. This appendix overrides only ORIGINAL radial helpers; selected shifted-full or lifted-quartet whole-helper branches remain unchanged. All original public layout guards are evaluated against their original reference budgets first. Our new public decision then compares against the actual selected R helper. No data-dependent selection is allowed. All six bounds remain those of R: T,C,U,L=O(n^a), S=O(n(log2 n)^2), P=O(n(log2 n)^4), with the identical exact rational a in bounds.json. The finite T/C improvements below do not improve that polynomial index.

## Canonical cyclic threshold code

For odd M>=3 put k=floor(log2 M), K=2^(k+1)-M. The canonical binary prefix code for j in[0,M) is the k-bit binary integer j when j<K, and the (k+1)-bit integer j+K otherwise. There are K short words; the sum of all lengths is A_M=(k+1)M-K. Define L=2^(k-1) if K>=2^(k-1), and L=2^k-K otherwise. Store predicates T_r(w)=1[((w-r) mod M)>=L], for r=0..M-1. Here modes and words use ORDINARY CYCLIC INTEGER addition modulo M. This differs from the componentwise F3 modes of retained codecs.

To emit the code of (w-m) mod M, maintain its binary prefix p and depth d, initially zero. At an internal node put R=(2p+1)2^(k-d), c=R/2 if R<=2K and c=R-K otherwise, and rho=(c-L) mod M. Read T_((m+rho) mod M)(w) and append that bit to p. Stop at depth k with p<K, or at depth k+1. In the latter case subtract K from p to decode the residual word. Add m modulo M to recover w.

Here is a proof of the next-bit identity. The leaves compatible with any node form an interval of integer labels, split at c into its two child intervals. At a NON-ROOT internal node, each child contains at most 2^(k-1) leaves: its binary-code subtree has depth at most k-1 and contains at most that many terminal codewords. The root is handled separately below. Both L and M-L are at least 2^(k-1). Thus the cyclic threshold starting at c-L has its zero arc covering the compatible left interval and its one arc covering the right interval. The other threshold boundary lies outside this node's compatible labels. At the root c=L by definition. Translation by m gives precisely the stored predicate above. This proves every next bit uses one physical read. The header is itself this canonical code for m, padded in storage to k+1 bits; parsing reads only its actual length.

Uniform verification code (no external constants) is:

```python
def parameters(M):
 k=M.bit_length()-1;K=(1<<(k+1))-M
 L=(1<<(k-1)) if K>=(1<<(k-1)) else (1<<k)-K
 return k,K,L

def code(M,j):
 k,K,L=parameters(M);d=k if j<K else k+1
 v=j if j<K else j+K
 return [(v>>i)&1 for i in range(d-1,-1,-1)]

def emit(M,w,m):
 k,K,L=parameters(M);p=d=0;out=[]
 while d<k or (d==k and p>=K):
  R=(2*p+1)<<(k-d)
  c=R//2 if R<=2*K else R-K
  rho=(c-L)%M;bit=int((w-m-rho)%M>=L)
  out.append(bit);p=2*p+bit;d+=1
 j=p if d==k else p-K
 assert (j+m)%M==w
 return out

for M in range(3,258,2):
 k,K,L=parameters(M)
 assert sum(len(code(M,j)) for j in range(M))==(k+1)*M-K
 for w in range(M):
  for m in range(M):assert emit(M,w,m)==code(M,(w-m)%M)
```

The same compiler is used at alphabets 3,9,81 and 3^B. In particular A_3=5,A_9=29,A_81=520,A_6561=83662. Its trees are not the earlier componentwise literal trees.

## Public partition into variable-size words

For even e=2m, N=2^e, retain the ORIGINAL coefficients c_s, active labels A, quadratic Q, physical J and every reconstruction sign. For each h=1..m satisfying M=3^(2^h)<=6561e consider B=2^h. Such h exist for all applicable original radial helpers e>=2 (the larger constants only affect finite sizes). Split the m coordinate pairs (2j,2j+1) into q=floor(m/h) consecutive full blocks of h pairs and a possible incomplete tail. A pair is mixed when its bits are01 or10.

If a label has a full block whose h pairs are all mixed, assign it to the FIRST such block. Flip any subset of those h pairs by directions delta_j=3*2^(2j). These form a B-element orbit. The anchor has lower bit zero in each selected pair; enumerate offsets by h-bit integers. All flips preserve weight, membership in A and assignment to the first successful block. Put all anchors assigned to the same block in one large-word group. At most q such groups are nonempty.

Labels with no successful full block are partitioned as follows. With at least two mixed pairs choose the FIRST TWO j<l; flip those two pairs, with lower-bit-zero anchor, obtaining quartets. With exactly one mixed pair use its two-element orbit. With none, retain a single residual symbol. The absence of a successful block is invariant under these flips. These classes are disjoint and exhaust A. Every original coefficient and label is retained exactly once. Let Q_B,Q_4,P,b be the counts of large words, quartets, pairs and residual symbols, and G_B,G_4,G_2 their nonempty group counts. Then v=B Q_B+4Q_4+2P+b.

All counts and all decisions are regenerated without enumerating N labels during online public planning. Here is an exact polynomial-in-e recipe, using alpha_s=1[c_s!=0] and the linear functional D(f)=sum_s alpha_s [z^s]f. Put D_h(z)=(1+z)^(2h)-(2z)^h. The number of anchors assigned to full block t is
D(z^h D_h(z)^t (1+z)^(2(m-h(t+1)))).
The total residual-label count is D(D_h(z)^q(1+z)^(2(m-hq))).
For a residual quartet j<l, impose a specified mixed orientation at j,l (pair factor z), no mixed orientation at other pairs before l (factor1+z²), and unconstrained pairs after l (factor(1+z)²). In each full block subtract the product of the all-mixed factors: these are z at a specified orientation, zero at a forbidden-mixed pair, and2z at an unconstrained pair. Multiply the resulting full-block polynomials and the tail factors, then apply D. This counts precisely the anchors with first two mixed positions j,l and no successful full block. Sum over j,l for Q_4 and count positive values for G_4. For h>=2, exactly-one-mixed anchors per direction number sum_t C(m-1,t)alpha_(1+2t); multiply by m for P, and G_2 is m if this count is positive, zero otherwise. For h=1 there are no residual mixed pairs or quartets. Finally b=sum_t C(m,t)alpha_(2t). All polynomials have degree<=e and integer coefficients of O(e) bits. A straightforward polynomial loop over O(e²) pairs, O(e) blocks and degree-e products is polynomial(e), which is fully charged online.

## Physical encoding and full-cost selector

Each group word at physical x is the base-three integer of the B,4 or2 logical fields F_t(x xor J*offset) in its fixed offset order; no field is changed. For every group of alphabet A (respectively M,81,9), store ALL A threshold planes at ALL N physical positions. There is no orbit compression in this branch. A predicate address is its group base plus r*N+x. Group bases, dimensions and offsets are regenerated from public data; there is no persistent metadata. If b>0 also store three flag planes for residual symbols, using the original zero-first modal symbol code. Store one full selector of k+1 bits at every query position q. No per-group selectors are stored.

A common mode m0 in Z_M controls the large-word cyclic code, and the smaller group modes are m0 modulo81 and modulo9. Residual symbols use m0 modulo3. These projections are uniform under averaging whenever their group exists: if B=2 then M=9, but Q_4=0. For all larger B,81 divides M. The header uses the canonical M-word code. Choose the LEAST mode minimizing its COMPLETE actual header-plus-all-payload cost. Residual symbols have cost2-1[value=mode mod3]. The uniform-mode mean, including the header, is
A_M(Q_B+1)/M +520Q_4/81 +29P/9 +5b/3.
Consequently the integer total per-server read/reply budget is
J=floor((A_M(Q_B+1)+520(M/81)Q_4+29(M/9)P+5(M/3)b)/M),
where the quartet term is zero for B=2. Each emitted bit reads exactly one stored predicate, flag or selector bit. Exact retained state per server is
(k+1+3*1[b>0]+M G_B+81G_4+9G_2)N.
Every selector pad is counted. For each eligible helper choose the candidate minimizing (2J,state,B), and select it only if its T=2J is strictly below R's helper T, or T ties and its state is strictly smaller. Query lengths are unchanged, so C is nonincreasing. If no candidate passes, retain that R helper byte for byte.

Preprocess builds both logical tables by R's F3 transform. For each group and each word j, XOR-convolve the anchor indicator with the physical indicator of word j, obtaining histograms H_j(q). Combine histograms of ALL groups sharing an alphabet before further mode work. For canonical alphabet A its total payload cost at mode r is k_A times its number of words plus sum_{j>=K_A} H_((r+j) mod A)(q). Compute this cyclic window in O(A) additions per position: the update from r to r+1 adds H_r and subtracts H_((r+K_A) mod A). Add all projected small-alphabet costs, residual flag costs and header lengths to each M-mode score; select the least minimum. Combining histograms first avoids an extra factor M times the number of small groups. Build retained predicates and selectors, copy fallback helpers that were temporarily built, and erase all temporary encodings, logical fields, histograms and private workspaces. These operations are fully charged.

Query first regenerates the whole public plan and all coefficients, then samples independent uniform masks per retained helper and sends masks r and r xor I. Raw intervals and their masked extraction remain exactly R. Answer reads/parses the full selector, iterates the deterministic group/anchor order, and emits cyclic-coded words using only the corresponding predicate reads. Decode parses the common mode and every word, applies the SAME original weighted reconstruction (H) to EACH recovered field with its own active label and coefficient, then handles residual/raw components using R. No assumption that endpoint coefficients agree is needed (they do agree in these weight-preserving orbits). Header and payload modes are transient O(poly(e))-bit values. All group generation, offsets, addresses, parsing, signs, arithmetic and output work are charged. Correctness holds field by field for every mask, DB and target. Each individual server's complete view is its deterministic setup state and deterministic response/work trace driven by uniform masks independent of I, together with public lengths/layout. Thus privacy is perfect and unconditional. There remain precisely two physical servers, one round, and stateless clients.

## Joint asymptotic accounting

The cutoff M<=6561e gives M G_B=O(e²); also G_4=O(e²),G_2=O(e). Thus retained state is O(Ne²). The number of histogram convolutions is O(M G_B+81G_4+9G_2+3)=O(e²). Each length-N integer Walsh convolution has O(e)-bit operands and costs O(Ne²) bit operations, so setup is O(Ne⁴); generating group words, threshold planes, selector windows, copies and erasures fits this bound. Public coefficient/count/plan generation is polynomial(e); its total over all helpers is absorbed by R's O(n^gamma polylog n) component count. Histogram aggregation and a cyclic window per alphabet take O(Ne³) bit work, as does scoring all M modes after projecting aggregated small-alphabet costs. Working integer storage may be O(Ne² poly(e)); it is setup work, is not retained, and is charged for construction/erasure. The finite prototype uses bounded integer arrays only in its expressly tested small dimensions; the formal algorithms use O(e)-bit integer arithmetic.

Online per-field/group/address/parsing work is polynomial(e). The strict T comparison against R implies total probes and communicated replies O(n^gamma), and all server/client bit work is O(n^gamma polylog n)=O(n^a), using the completed directed-integer gamma<a certificate in proof.md Section12. Tie-T storage improvements have the same T upper bound. Public block padding/component sums satisfy R's O(n) total padded length, so total S=O(nlog²n), P=O(nlog⁴n). Query lengths and raw handling are unchanged. These are simultaneous bounds for this one selected scheme, including fallback and temporary reference setup; no expected-time dictionary or unit-cost large integer is assumed.

For additional interpretation, the leading probe coefficient on an original radial helper approaches 2log2(3) relative to its active-label count v. This is only an asymptotic leading-constant upper estimate ON THOSE HELPERS. To prove it, choose the largest admissible B=2^h. Then B=Theta(log e),h=Theta(log log e). For a Bernoulli tilted coordinate distribution with z=1/3, a pair is mixed with probability theta=3/8; disjoint full blocks are independent. The total active labels with no all-mixed full block obey
r <= 2*2^(gamma e)*(1-theta^h)^floor(m/h).
Indeed active supports lie in weight<=floor(e/4) or its complementary tail, by proof.md; the usual z-weight generating bound for the low tail gives factor z^(-e/4)(1+z)^e=2^(gamma e), and the complementary class has the same mixed-block event. Also the top coefficient c_floor(e/4)=1/8^floor(e/4) is nonzero in F3, so v>=C(e,floor(e/4))>=c*2^(gamma e)/(e+1) for a fixed c>0. Writing beta=log2(8/3), theta^h=B^(-beta) and floor(m/h)theta^h/log e tends to infinity. Hence r/v tends to zero. Large-word mean length per field is A_M/(MB)<=log2(3)+1/B. Remaining fields cost at most2 each and the header O(B)=O(log e)=o(v). Therefore the candidate's T/v<=2log2(3)+o(1); the final minimum has no larger T. This does not claim a matching lower bound, a global all-n leading constant, or a smaller growth index.

## Finite evidence and its limits

Exact polynomial counts and full small partitions were checked for even e4..34 with B2,4,8, with explicit full active-label partitions through e18. Canonical code checks covered96560 cases across odd alphabets3..257 and random larger alphabets81,6561,43046721. Forced helper tests used (e,B)=(8,4),(10,2),(12,8), zero and deterministic random DBs, padded actual length N-1, four target choices and three mask choices, giving72 exact successful retrievals. These exercise both large and residual words, and physical read counters stay within the declared budgets. Forced tests do not imply the public guard selects those branches.

Public plans retain R at n4096 (T888,C968,S102400/server), n16384 (1810,1838,655360), n17409 (2033,2081,680961/680960), n65535 (7202,7234,1441792). At n2^22, B8 is selected: T142984,C143028,S101724454912 bits/server, versus R T143054,C143098,S4920967168. This is a70-bit guaranteed T/C improvement with a substantial explicitly charged state increase. We did not build that large encoding on this VM. The benchmark is proof-only; small forced encodings and exact public planning were run within memory. No large-N physical full-state validation is claimed. Formal constants can be large and these finite examples do not establish a new polynomial score.
