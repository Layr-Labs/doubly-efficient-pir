# FINAL U28: cyclic upper-label packets with public mode-count search

The complete reference is terminal U18 in greedy_words.md, with its full INCLUDED proof chain. The final protocol uses the full leaf-budgeted knapsack of budget_composition.md/greedy_words.md with the U28 terminals defined here. One-bit terminals are unchanged. All six AST envelopes remain jointly T/C/U/L O(n^a), S O(nlog²n), P O(nlog⁴n), with the exact strict a-gamma margin of proof.md Section12. Removed binary/fixed-mode gadgets are not proof premises.

## The unchanged original-Q whole kernel

For terminal length n>=2 compute U18's complete public plan FIRST. Let e be the least positive even integer with N=2^e>=n. Whole options below are eligible only for e>=4. In upper dimension d=e-2 use the original radial coefficients c_w and let p be the number of active v in F2^d. Computing these coefficients/counts costs polynomial(e) bit work, while p=O(N^gamma) need not have polynomial magnitude.

Use ORIGINAL Q_e and physical M, not a shifted quadratic or a cone-preservation hypothesis. Lift ctilde_u=c_(wt(u>>2)); its active labels are four low-bit copies u=(v<<2) xor h,h0..3. As proved in quad_equivariant.md/whole_quartet.md, summing low-label characters vanishes off low-input-bits00; on that subspace it is4g_d=g_d in F3 and Q_e restricts to Q_d. This proves the required cone identity. The original signed F3 tables F_t and formula(H), using B(Mu,x)=<u,x>, recover the target bit when all original4p values are supplied with their own coefficients and phases. Our packet codes change only storage/retrieval of those values.

## Fixed public rotation templates

Consider a block length r in{2,3,4,5,6,7,8,9,10}. Rotation means a cyclic LEFT shift of the r-bit integer. Nonconstant r-bit words (excluding all0/all1) split into rotation orbits O,of periods s=|O| between2 and r. Generate the finite templates deterministically:
enumerate distinct orbits as increasing lists and sort those lists lexicographically. For each first unprocessed O choose q=max O and s=|O|. Its template has patterns P={q}. If the complemented orbit O^c differs, also add q^c and mark both orbits processed; otherwise mark just O. Put delta_i=q xor rot^i(q),i0..s-1. Sort resulting templates by their delta tuples.

Every nonconstant orbit has exactly one representative in one pattern set. Complement partners have equal periods and
q^c xor rot^i(q^c)=q xor rot^i(q),
so both patterns share the SAME delta tuple and word field. Self-complemented orbits are not duplicated. The s deltas are distinct. This is a finite uniform construction on at most1024 words,regenerated with charged constant work/storage and erased; no input-dependent advice or persistent cache is free. No rotation orbit is assumed to be an XOR subgroup.

Partition upper coordinates into m=floor(d/r) consecutive full r-bit blocks and a tail of tau=d-rm bits. Assign an active v to its FIRST nonconstant full block j,and its rotation template. Canonical anchors have that block exactly a pattern q in the template. Rotating the chosen block preserves its position as the first nonconstant block and preserves weight/coefficient. If no full block is nonconstant,v is residual. This partitions all active upper labels into full period-s orbits and residual singletons.

For a template alpha with period s_alpha and patterns P_alpha,the number of canonical anchors in block j is
Q_(j,alpha)=sum_(q in P_alpha) sum_(a=0)^j binom(j,a)
 sum_(b=0)^(d-r(j+1)) binom(d-r(j+1),b)
 1[c_(ra+wt(q)+b)!=0].
The residual count is
R_r=sum_(a=0)^m binom(m,a) sum_(b=0)^tau binom(tau,b)1[c_(ra+b)!=0].
These count constant prefix blocks,one exact canonical pattern and free suffix/tail bits. Consequently p=R_r+sum_(j,alpha) s_alpha Q_(j,alpha). They also cover m=0. Counts use polynomial(e) bit work. Enumerating active weight classes and classifying their first nonconstant block costs O(p poly(e)),without a full-cube scan online.

## Logical packet words and complete codes

For each Q_(j,alpha)>0 define label offsets
eta_(i,h)=(delta_i<<(rj+2)) xor h,i0..s_alpha-1,h0..3.
At logical x the packet word consists of F_t(x xor M*eta_(i,h)) in increasing i then h,as a base3 integer. Its alphabet is A_s=3^(4s),with at most40 trits and64 binary code bits. Here 3^40=12157665459056928801<2^64=18446744073709551616; all word arithmetic is exact integer/bit-string arithmetic,without signed-word overflow or free n-dependent word operations. Residual words use only h0..3,alphabet A_1=81. Canonical anchor offsets are u=v<<2. The s upper labels generated at that anchor are its block's entire rotation orbit. Thus all4p lifted labels are covered exactly once,including both separately counted complement-pattern anchors; each anchor retains its own original coefficient.

For ANY alphabet A define k_A=floor log2 A,K_A=2^(k_A+1)-A. The complete canonical binary prefix code sends z in k_A bits when z<K_A,and z+K_A in k_A+1 bits otherwise. Short leaves are0..K_A-1; long leaves are2K_A..2^(k_A+1)-1,so the code is prefix-free with Kraft sum1. All payload alphabets are fixed odd integers; write w_s=k_(A_s)+1 for their maximum code width.

For mode count B in2..6561,mode b0..B-1 uses the ORDINARY INTEGER cyclic shift s_A(b)=floor(bA/B). This operation is not componentwise F3 addition. A canonical B-header encodes b; its exact total length over modes is H_B=(k_B+2)B-2^(k_B+1),and maximum h_B=ceil log2 B. Power-of-two headers are all short with width k_B.

The multiset floor(bA/B) meets every cyclic interval of K<A consecutive residues at least floor(BK/A) times: an unwrapped interval [ell,ell+K) has count
ceil((ell+K)B/A)-ceil(ell B/A)>=floor(KB/A).
Extending b by B extends its floor shift by A,which proves wrapping with multiplicities,also for B>A. Hence the code-length sum of EVERY payload word over all modes is at most
U_A(B)=B(k_A+1)-floor(BK_A/A).

## Public terminal choice and exact retained state

For each r and B compute
J_(r,B)=floor((H_B+R_r U_(A_1)(B)+sum_(j,alpha)Q_(j,alpha)U_(A_(s_alpha))(B))/B),
T_(r,B)=2J_(r,B), C_(r,B)=2J_(r,B)+2e,
S_(r,B)=[B(7*1[R_r>0]+sum_(j,alpha:Q_(j,alpha)>0)w_(s_alpha))+h_B]N per server.
Enumerate all59040 pairs (r,B),choose lexicographically by(T,S,r,B). This explicit constant-sized search costs polynomial(e) bit work; its size is independent of n. Select this whole option only if its T<T_U18 and C<=C_U18,or on equal T/C with strictly smaller combined S. Otherwise execute U18 exactly. Only selected private encodings are built. This completely defines U28 and its fallback.

For the chosen r,B store one FULL N-bit plane per field,mode b and depth a0..k_A:
bit a (MSB first) of code((W(x)-s_A(b))mod A),padded0 to width w_s.
Order fields by increasing(j,template),residual last,and planes by b then a. Each nonempty field costs B*w_s*N bits; a residual field costs7BN. At every full query q retain the selected canonical mode header padded to h_B bits. All payload/header pads and all h_B*N selector bits are included in S. There is no orbit quotient,uncharged logical field or hidden reference state.

## Five physical algorithms and streams

Preprocess regenerates U18/counts/public choice. On selection pad DB to N,build original F_t tables and logical packet fields. For EVERY field/mode compute its code-length sums at all queries by exact INTEGER XOR convolution of the length array with the canonical-anchor indicator at physical offsets M*u. Add the full header length and select the least minimizing b at each q. Write all codebit planes and padded headers,then erase logical fields,costs,transforms,copies and workspaces.

Averaging COMPLETE header-plus-all-fields cost over B modes gives at most the displayed numerator/B at EVERY DB and q. Thus the minimizing integer cost is<=J_(r,B),a worst-case pointwise guarantee,not an expectation over masks or databases. Full-query selectors require no code-length symmetry.

Query sends the unchanged uniform e-bit shares q0=r0,q1=r0 xor I,with I=i-1. Answer reads the actual canonical B-header at head+h_B*q and emits it,where head=sum_fields B*w_s*N. For each field's canonical anchor u set x=q xor M*u. At depth a READ and emit the ONE bit at
fieldbase+(b*w_s+a)N+x.
Stop after k_A bits when that prefix<K_A,otherwise after its(k_A+1)st bit. Short pads remain retained/charged. No logical word or full state slice is loaded online. Every emitted bit is one physical read,including headers; per-server reads/reply bits<=J_(r,B),total T/C are bounded as above. Public addresses/ranks use charged O(e)-bit arithmetic.

Decode reads the B-header,then each exact public Q_(j,alpha) codeword count and the residual R_r count. Add s_A(b) cyclically,expand base3 digits,and recover each original F value at label u xor eta_(i,h). Apply(H) with its original coefficient and original Q/M phase. Rotation preserves upper weight within each orbit; coefficients of different anchors remain separately attached even in a merged complement field. The unchanged cone identity proves perfect correctness for every DB,target and mask,including padding.

The final full leaf-budgeted knapsack uses U28 terminals with the retained hierarchy,root-global leaf cap,public memoization,tie rules and independent fresh masks. Query substrings have public lengths; reply cursors consume the B-header and all public packet counts,or complete fallback/dummy/raw grammars. External/local target conversions,bounded state views,copies and erasures are charged. Two physical servers answer one aggregate round; clients are stateless. For fixed DB,all setup/branch choices are target independent,and the complete local query vector is independently uniform. Headers,paths,values,addresses and work traces are deterministic from that fixed state and query,so complete one-server views have exactly equal distributions for all targets. No private hints or computational assumptions are used.

## Simultaneous bounds and finite scope

There are only fixed templates on blocks of at most10 bits,so O(e) nonempty fields. Each field contains at most40 trits,code width<=64,and B<=6561 is an absolute constant. With N<4n,new private state is O(nlog n),within the retained O(nlog²n) envelope,including both servers and all pads/selectors. Word generation and codebit writes take O(Ne) bit work per field including addresses. Each exact integer convolution uses O(e)-bit signed intermediates and ordinary products/exact inversion in O(Ne²) bit work. B convolutions per field and O(e)fields give O(Ne³),including field transforms,copies and erasures. Counts/template generation and the finite public search are charged. The complete U18 planner is separately n^(gamma+o(1)),so P remains O(nlog⁴n).

Online/client processing is O(p poly(e)),plus charged U18 planning,with p=O(N^gamma). The root unsplit U28 option has T<=U18. The retained knapsack has O(log n) actual base lengths and n^o(1) leaf-budget/planning factors. Selected actual terminal lengths partition n,so state/setup sums stay O(nlog²n)/O(nlog⁴n); all query,masks,addresses,code parsing and weighted recovery work is n^(gamma+o(1)). Section12's completed exact positive a-gamma margin yields C,U,L O(n^a),while T O(n^gamma) implies O(n^a). These are simultaneous worst-case bounds of the SAME final scheme for every DB,target and randomness branch. No uncharged persistent public cache is assumed.

Finite public choices include r4/B2 at256 with104/120 and17152bits/server,and r10/B2 at4096 with854/878 and2945024bits/server; r3/B35 at65536 gives7114/7146 and199950336bits/server. Storage may increase on probe gains and is fully charged. These are guaranteed upper budgets,not attained maxima or pointwise actual-reply claims. Auxiliary tests and critique are reported separately; no large inherited state is assumed built.
