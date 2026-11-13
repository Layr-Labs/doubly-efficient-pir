# FINAL U35: a fixed bit-plane budget with linear persistent state

This file and proof.md completely specify one uniform,stateless-client,one-round,two-server scheme. All six bounds are joint: T/C/U/L O(n^a),S O(n),and P O(nlog²n),with the exact rational a and strict margin in proof.md Section5. No historical fallback,external acceptance or omitted appendix is a premise.

## Original kernel and a generic packet interface

For actual terminal length n>=2 let RAW and WHOLE be the terminal choices defined below. Let e be the least positive even integer with N=2^e>=n. Whole options are eligible only for e>=4. In upper dimension d=e-2 use the ORIGINAL radial coefficients c_w; p counts active upper labels v. Computing c and p costs polynomial(e) bit work,not polynomial magnitude of p.

Use ORIGINAL Q_e,physical M and lifted coefficients ctilde_u=c_(wt(u>>2)). Active labels are(v<<2) xor h,h0..3. Summing the four low-label characters gives zero off low-input-bits00 and4 on that subspace. Thus the Fourier lift equals zero off it and4g_d=g_d on it,where Q restricts to Q_d. This proves the lifted cone identity directly from proof.md. Together with B(Mu,x)=<u,x>,the original signed F3 tables F_t and(H) recover the target when all4p original values and their own coefficients/phases are supplied. M is not assumed to preserve the cone.

A public packet field f has upper-label offsets D_f=(delta_i),i0..s_f-1,and canonical anchors V_f. It must satisfy the exact disjoint cover
{v xor delta_i: f,v in V_f,i0..s_f-1}={active upper labels},
with each label occurring once. Anchors need not themselves be active. At logical x define W_(t,f)(x) as the base3 integer of the ordered4s_f values
F_t(x xor M*((delta_i<<2) xor h)),in increasing i then h0..3.
At anchor v,querying x=q xor M*(v<<2) supplies the original label((v xor delta_i)<<2) xor h. Recovering every packet therefore restores all(H) terms,with coefficient c_(wt(v xor delta_i)) separately attached. Packet members need not share a coefficient. The following public families prove the required cover.

## Fixed cyclic and equal-weight templates

For r in2..10 partition d upper coordinates into m=floor(d/r) full r-bit blocks and tau=d-rm tail bits. Two fixed families partition nonconstant r-bit patterns:
C uses cyclic LEFT-rotation orbits; W uses all patterns of a given weight(the full coordinate-permutation orbits). Enumerate the distinct classes as increasing lists and sort lexicographically.

For the first unprocessed class O choose q=max O. In family C list z_i=rot^i(q) for its s distinct rotations. In W list q first and other class members in numeric order. Put delta_i=q xor z_i. Its pattern set starts with P={q}. If complemented class O^c differs,add q^c and mark both classes processed;otherwise mark only O. Complement partners share the same ordered differences because q^c xor z_i^c=q xor z_i. Self-complement classes are not duplicated. Sort templates by their delta tuples and pattern lists. All classes preserve weight; W's maximum size is binom(10,5)=252. These are explicit finite constructions on at most1024 words,not advice. 

Assign an active upper v to its FIRST nonconstant full block j and that block's template alpha. Canonical anchors have the block exactly a pattern in P_alpha. Each template field has offsets delta_i<<(rj). Replacing the canonical pattern by its listed class members preserves weight and the first nonconstant position. Complement anchors stay distinct even when sharing a field.

Its exact anchor count is
Q_(j,alpha)=sum_(q in P_alpha) sum_(a=0)^j binom(j,a)
 sum_(b=0)^(d-r(j+1)) binom(d-r(j+1),b)1[c_(ra+wt(q)+b)!=0].
If no full block is nonconstant,use one residual singleton field D=(0),whose anchors have count
R_r=sum_(a=0)^m binom(m,a)sum_(b=0)^tau binom(tau,b)1[c_(ra+b)!=0].
These count constant prefixes,one canonical pattern and a free suffix/tail. Thus p=R_r+sum s_alpha Q_(j,alpha),including m=0. Omit zero-count fields. Sparse active-weight enumeration and classifying first nonconstant blocks cost O(p poly(e));the counts cost polynomial(e) bit work. The residual is simply another size1 field.

## Constant-block and adaptive fibers

Put t_*=min(d,floor(log2 e)+7). For each r2..10 family F uses t=min(r,t_*). Family A has FOUR schedules t=min(d,floor(log2 e)+j),j7..10;the j7 schedule is retained. For each selected t write o=d-t. At outside weight w0..o define the ordered low-block pattern set
P_w={b in[0,2^t): c_(w+wt(b))!=0}.
Skip empty sets and merge IDENTICAL pattern lists across outside weights. For each resulting P let I_P be its outside-weight list. Its field offsets are D=P,anchors are v=y<<t for all o-bit y with wt(y) in I_P,and
Q_P=sum_(w in I_P)binom(o,w), s_P=|P|.
Generate these anchors by ordinary combinations at EVERY listed weight;the original radial-tail-only enumerator is not used on this arbitrary outside-weight list.

Each active label is uniquely(y<<t) xor b with b in P_(wt(y)),so sum_P s_P Q_P=p. The anchor's own coefficient can be zero;only the listed packet members are recovered. Identical P may share a field even when their outside weights give different coefficient values: decode applies each original coefficient individually. This proves the packet cover without a weight-preserving permutation hypothesis.

There are at most o+1=O(e) fields. Since2^t<=2048e,every packet has O(e) members. Both constant F and adaptive A are generated from public n and c,not DB/target. Computing all P_w,binomial counts and merges costs polynomial(e) bit work. The number of nonempty fibers(anchors) is at most p,so enumerating their weight classes costs O(p poly(e));it never scans empty outside classes or the full cube.

## Direct original-radial and two explicit kernels

Alongside all31 lifted shapes above,consider FOUR direct-radial shapes with t=min(e,floor(log2 e)+j),j7..10. Here use the included ORIGINAL radial coefficients in PHYSICAL dimension e,not e-2,and no low-label lift. Write c_u=c_(wt(u)),p=count(e). The original cone-delta theorem in proof.md already gives sum_u c_u(-1)^<u,x>=1[x=0] whenever Q_e(x)=0. Physical M,the original F_t and(H) therefore apply directly.

Define P_w and merged outside contexts exactly as in the fiber section,but replace d by e. Offsets are b in P,anchors y<<t;there is NO <<2 or h copy. Thus sum |P|Q_P=p and a size-s packet contains s F3 values,alphabet3^s. At query q,its word at x=q xor M*(y<<t) yields F_t(q xor M*((y<<t) xor b)) for every b in P. Decode applies c_(wt((y<<t) xor b)) individually. This is a direct cover of ALL original nonzero terms.

At e8 and e12 add one explicit kernel option. Write u=h|(z<<2),h0..3,and s=wt(z),m=e-2. Unlisted c_(h,s) are zero;listed triples(h,s,c) in F3 are:
e8:(0,0,1),(1,1,2),(1,2,2),(1,5,2),(1,6,1),(2,6,1),(3,0,1).
e12:(0,1,2),(0,2,1),(0,7,1),(0,8,1),(0,9,2),(1,0,2),(1,9,2),(1,10,2),(2,0,2),(2,9,2),(2,10,2),(3,0,2),(3,1,2),(3,10,2).

Here is an exact finite proof of both kernels,independent of a solver. Put
K_s(t;m)=sum_j(-1)^j binom(t,j)binom(m-t,s-j),with out-of-range binomials zero.
At x=a|(y<<2),t=wt(y),the Fourier sum is
G_a(t)=sum_(h,s)c_(h,s)(-1)^<a,h>K_s(t;m) mod3.
Direct binomial expansion gives these rows,in order a0,1,2,3 and columns t0..m:
e8:1110011;0200120;0100210;0001100.
e12:12100000012;12001000210;12001000210;10021001200.
Each row is zero whenever (t+wt(a))(t+wt(a)+1)/2 is even,except G_0(0)=1. Hence the ORIGINAL-Q cone identity holds at every input. Summing binom(m,s) over listed nonzero pairs gives respectively31 and266 support labels. This is not a minimum-support assertion.

For either explicit option use ONE packet with offsets all nonzero u in numeric order and anchor0. Its alphabet is3^p and decode applies the listed coefficient of each label. This uniform finite branch uses the SAME original F_t,M and(H);it does not assume a tensor/lift identity for these new kernels. No search or solver runs in the specified protocol. The finite arrays and row identities above are its complete public data.

## Complement-normalized fibers

Add normalized lifted F schedules r2..10 with their existing t,plus normalized lifted/direct adaptive schedules t=min(D,floor(log2 e)+j),j7..11,where D=e-2 for lift and D=e for direct:19 new shapes. For each outside weight w compute P_w as above. Put mask=2^t-1,Pc=sorted{b xor mask:b in P_w}. If Pc is lexicographically smaller,use canonical P=Pc and flip1;otherwise P=P_w,flip0. Merge IDENTICAL canonical P lists,retaining contexts(w,flip) in increasing w. Self-complement lists use flip0.

For each outside y of such a context use anchor v=(y<<t) xor(flip*mask),and offsets the ordered canonical P. Then {v xor b:b in P}={(y<<t) xor b:b in P_w};the same disjoint cover holds. For lift append the same four low-label copies;for direct do not. Anchor enumeration uses each context then ordinary combinations. Q sums binom(D-t,w) over ALL contexts;state counts each merged field ONCE. Each member still receives its own coefficient. Complementing can reorder digits;the new canonical word is actually encoded,not assumed equal to the old word. The complete-code budget depends only on cardinalities,so the same T formula applies. The new schedules satisfy2^t<=2048e.

## Complete codes and public choice

For a lifted field with s members,alphabet A=3^(4s);for a direct field A=3^s. In either case define k=floor log2 A,K=2^(k+1)-A,w=k+1. Value z<K uses its k-bit representation;otherwise use z+K in k+1 bits. The short leaves0..K-1 and long integers2K..2^(k+1)-1 are prefix-free with Kraft1. Fixed C/W packets have at most1008 trits,1598 code bits. Fibers have O(e) trits/code bits. All arithmetic is EXACT integer/bit-string arithmetic; no free n-dependent machine word or signed-word overflow is assumed.

For B1..6561,mode b0..B-1 shifts a word by s_A(b)=floor(bA/B) using ORDINARY INTEGER cyclic arithmetic. The B-header uses the same canonical code;let k_B=floor log2 B,H_B=(k_B+2)B-2^(k_B+1),h_B=ceil log2 B. H_B is the total header length and h_B its maximum. For B=1 the sole header is EMPTY,b=0,H_B=h_B=0;no selector bit exists or is read.

For any K<A,the multiset floor(bA/B) meets each cyclic interval of K consecutive residues at least floor(BK/A) times. On an unwrapped interval[ell,ell+K),the count is
ceil((ell+K)B/A)-ceil(ell B/A)>=floor(KB/A).
Periodicity b->b+B shifts its floor value by A and proves wrapping with multiplicities,also for B>A. Thus EVERY word's code-length sum over all modes is at most
U_A(B)=B(k+1)-floor(BK/A).

For each family/parameter and B compute
J=floor((H_B+sum_f Q_f U_(A_f)(B))/B),
T=2J,C=2J+2e,S=[B sum_f w_f+h_B]N per server.
The sums include every nonempty field separately,not only distinct cardinalities. Counts may be aggregated by cardinality for T only. Fix the PUBLIC constant K=4096. A field/mode candidate is ELIGIBLE precisely when
B sum_f w_f+h_B<=K.                                      (CAP)
Apply this filter to EVERY candidate BEFORE any minimum is taken.

Enumerate shapes in this order:C r2..10;W r2..10;F r2..10;lifted A j7..10;direct radial j7..10;the explicit option when e8/e12;normalized lifted F r2..10;normalized lifted A j7..11;normalized direct A j7..11. For each shape enumerate B1..6561. Clipped duplicates remain in place. There are at most55 shapes,360855 tuples. Among eligible tuples choose lexicographically(T,S,shape ordinal,B). This defines WHOLE. Then choose RAW or WHOLE by(T,C,combined S),RAW first on a complete tie. All choices are public,independent of DB/target. Only the selected private encoding is built.

The search is ALWAYS nonempty. In lifted F with r2,the low block has t2. Its pattern P_w depends only on the three zero/nonzero support bits c_w,c_(w+1),c_(w+2),so there are at most7 distinct nonempty fields. Each has at most4 upper patterns,thus at most16 physical trits and code width w_f<=2*16=32. At B1 there is no header,so its plane factor is at most224<K. Further,its complete price is
J<=sum Q_f*8s_f=8p,T<=16p,
where p is the upper radial support and sum s_f Q_f=p. Thus the resource filter preserves an O(N^gamma) root candidate for every e>=4. No historical fallback or unknown threshold is used.

## Physical algorithms, exact state and streams

For every direct field with ordered offsets delta_i,define W_(t,f)(x) as the base3 word of F_t(x xor M*delta_i) in that order. This also covers the one-field explicit kernels. Lifted words have the previously defined four copies. Define physical anchor a_f(v)=v<<2 for a lifted field and a_f(v)=v for a direct field. Preprocess regenerates the public plan/choice. On selection pad DB to N,build the ORIGINAL F_t tables,and each field W_(t,f)(x) at ALL N x. For each field,mode b and depth a0..w_f-1 retain a full N-bit plane: bit a,MSB first,of code((W(x)-s_A(b))mod A),padded0 to width w_f. Fixed fields are ordered by increasing block j then template order,with residual last;fiber fields use lexicographic canonical lists. Anchors follow increasing context weight then lexicographic combinations of set-bit positions;fixed-field anchors filter proof.md radial label order. Explicit offsets are numeric. State order is then b,then a. Each field costs B*w_f*N bits. At every q retain its minimum-COMPLETE-cost header,padded to h_B bits. All payload/header pads are charged. B1 stores no header and b0 is known. Exact state is S,no logical field,cost array,reference state or uncharged cache persists.

For every mode/field compute code-length sums at ALL queries using EXACT INTEGER XOR convolution with the canonical-anchor indicator at physical offsets M*a_f(v). Add actual header length and choose least minimizing b. B1 needs no selector computation. Write codebit planes/headers and erase all fields,costs,transforms,copies/workspaces. Averaging COMPLETE header-plus-ALL-fields costs gives <=(H_B+sum Q_f U_A)/B at EACH DB and q;the minimum integer is<=J. 

For a WHOLE leaf with zero-based local target I,Query sends q0=r0,q1=r0 xor I with uniform e-bit r0. Answer reads/emits the actual B-header at head+h_B*q,head=sum_fields B*w_f*N;for B1 it reads/emits NOTHING and uses b0. For each anchor v of each field put x=q xor M*a_f(v). At depth a READ and emit ONE bit at
fieldbase+(b*w_f+a)N+x.
After k_f bits stop if that prefix<K_f,otherwise read its(k_f+1)st bit. Unread short pads remain charged in storage. Every emitted header/payload bit is one physical probe;no logical word or whole state slice is read online. Total probes<=2J and both queries plus replies<=2J+2e. Public addressing uses charged O(e)-bit operations.

Decode reads the header(or none for B1),then exactly Q_f canonical codewords per field. Add s_A(b) cyclically,expand base3 digits,and recover the F values in the public offset order. For lifted label((v xor delta_i)<<2) xor h apply its ORIGINAL c_(wt(v xor delta_i));for direct label v xor delta_i apply its direct radial or explicit coefficient. In both cases apply the ORIGINAL Q/M phase in(H). Exact packet covers restore every original kernel term once,hence the unchanged cone identity proves perfect correctness for every DB,target and randomness branch,including padded zeros.

## RAW,public hierarchy and five complete algorithms

RAW on an actual terminal of length ell stores its ell database bits on server0 and nothing on server1. Both queries are empty. Server0 reads/emits every stored bit in order;server1 reads/emits nothing. The client extracts the requested local bit. Its exact budgets are T=C=ell,S=(ell,0). Copying,reply consumption and indexing are charged. For ell1 use RAW. For ell>=2 choose lexicographically between RAW and WHOLE by(T,C,S0+S1),RAW first on an exact tie;WHOLE is eligible only at e>=4. The packet search above never constructs private states of rejected choices.

For a root length n,let k=ceil(log4 n),N0=4^k and the ROOT-GLOBAL leaf cap L=min(n,4^floor(sqrt(k))). A node of actual length ell>=2 has q=4^(ceil(log4 ell)-1) and up to four nonempty children of actual lengths
ell_j=min(max(ell-jq,0),q),j0..3.
They occupy consecutive actual intervals in order;skip empty children. An ell1 node is terminal. The public tree may stop at any node using its best RAW/WHOLE terminal,or split it and recurse,with at most L total leaves.

For each distinct actual ell,memoize a table F_ell(b),1<=b<=min(L,ell),giving the best plan with AT MOST b leaves. Include the unsplit terminal. Enumerate all positive child-budget allocations whose sum is<=b,combine their previously computed plans,add T,C and each server's state length,and take lexicographic minimum(T,C,S0+S1,split),with split0 for unsplit. Remaining ties use first enumeration:children left to right,budgets ascending. The root uses F_n(L). Induction proves completeness for this hierarchy and the GLOBAL cap. Budgets are guaranteed worst-case upper prices,not database-dependent reply measurements. All choices and leaf streams are public functions of n.

Preprocess(n,DB) regenerates that plan. For each leaf encode its actual interval by its selected RAW or WHOLE algorithm,padding ONLY a WHOLE transform to its public N. Concatenate leaf encodings in interval order,separately at each physical server. Public exact leaf state lengths determine bounded bit views. Erase all database copies,logical fields,mode costs,transforms and scratch;only the specified raw bits/codebit planes/padded headers persist. No client state or private hint persists.

Query(n,i) converts i in[1,n] to h=i-1 and regenerates the public plan. Each WHOLE leaf gets an INDEPENDENT uniform e-bit mask r. Its local I is h-start for the target leaf and0 for every other leaf. Send r to server0 and r xor I to server1. RAW leaves send no bits. Concatenate all leaf queries. There is one simultaneous upload round to the two physical servers.

Answer(n,state,wire,t) regenerates the plan and processes all leaves in order. For RAW it uses the stated fixed stream. For WHOLE it applies the physical algorithm above through its BOUNDED persistent-state view and that leaf's e query bits. Global address offsets are charged. Concatenate all replies;there is no uncharged delimiter,logical field load or whole-state-slice read.

Reconstruct(n,i,wires,replies) regenerates the plan and parses all leaf replies. RAW lengths are their known actual lengths at server0 and zero at server1. WHOLE lengths are determined by the complete B-header and the public number/order of complete field codewords. Empty B1 headers consume nothing. Decode the target leaf by its stated RAW extraction or original(H) reconstruction;other streams can be consumed by the same prefix grammar. All received bits,positions,masks and digit operations are charged. All algorithms terminate uniformly by finite integer loops.

## Perfect guarantees and complete views

The quadtree intervals partition the actual DB. RAW extraction is exact. Every selected WHOLE kernel satisfies the ORIGINAL-Q cone identity by proof.md,the four-character lift or the printed finite certificate. Its exact packet cover recovers every original coefficient/phase term once,so(H) gives the target bit for every DB,target and randomness branch,including padding. The target leaf therefore returns DB[i] exactly.

For each fixed DB,setup,tree,leaf types,stored bits and grammar are target independent. At either server the aggregate WHOLE query vector is a product of independent uniform masks/translations,identically distributed for every target,including dummy I0 leaves. RAW queries are empty and their replies fixed by DB. Every stored selector,branch,address,value,length and work trace is deterministic from that server's fixed state and query. Thus the COMPLETE one-server views have identical distributions for every i. The client is stateless and both servers answer one aggregate round;no computational assumption is used.

## Joint bit accounting and improved preprocessing

Set E=ceil(log2(max(4,n))). A WHOLE terminal padded length N satisfies N<4ell. Every shape has O(e) fields and O(e)-bit words:fixed C/W templates are finite;fiber lists have2^t<=2048e;explicit kernels occur only at the two fixed dimensions. Public coefficients,Pascal counts,merges and exact shape/mode search take polynomial(e) scalar bit work. All counters and global addresses have O(E) bits.

There are O(log n) distinct actual node lengths:at each height there is at most one partial prefix and the full powers of4. Each table has at most L entries and naive budget convolution/plan handling costs at most L^c E^c for a FIXED constant c,including charged integer comparisons and any plan copying. Since L=2^O(sqrt(E)),this public planning and all regenerated metadata are n^o(1):for each fixed epsilon>0 they are eventually <=n^epsilon. This is time actually charged in every algorithm,not advice or a persistent cache.

A WHOLE state has[B sum_fields w_f+h_B]N<=KN bits per server,including every pad and selector. RAW has ell bits total. Actual leaf lengths sum to n and their padded N sum to <4n. Hence each server has at most4Kn persistent bits and combined state at most8Kn,with K4096. This proves S=O(n),counting all encodings and every stored bit. No other DB-dependent state persists.

For this deterministic fixed-length layout,the combined state map is injective in DB:if two different DBs produced the same state pair,fix a differing target and any query coins;the deterministic replies and reconstruction would be identical,contradicting perfect correctness. Thus combined state is also at least n and maximum server state at least n/2. The storage ORDER is linear;this says nothing about optimal constants or probe lower bounds.

Here is the exact fast selector computation used in setup. For a field/mode let a(x) be its actual code length at each x and b(x) the0/1 indicator of physical offsets M*a_f(v). Its all-query cost is the INTEGER XOR convolution sum_x b(x)a(q xor x). Walsh orthogonality gives
cost=W(W(a)*W(b))/N,
where products are pointwise and W is the unnormalized signed Walsh transform. Changing variables proves the convolution identity;W²=N Id proves exact division. All intermediates are integers of O(E) bits:the inputs are O(E) or1,and even inverse products are bounded by N³ times a fixed polynomial(E). There are O(Ne) butterfly operations,plus N schoolbook products and exact divisions by2^e. Charged bit arithmetic and global addresses give O(NE²) per field/mode. Add actual complete header cost at every query and choose least minimizing mode;B1 needs no selector.

Let m_f be the number of physical trits in field f. Then w_f>=m_f>=1. From(CAP),
B*number_fields<=B sum w_f<=K, and sum m_f<=sum w_f<=K/B.
Each of the O(K) field/mode convolutions therefore costs O(NE²),with all scalar work charged. The total word-folding and conversion work across N positions is bounded by
O(N B sum_f(m_f²+m_f E))=O(N(K²+K E)).
This follows from ordinary constant-base arithmetic on words of O(m_f) bits;K is fixed,but EVERY bit operation is still counted. Writing all selected code planes/headers costs O(KNE),including global addresses. Original F_t butterflies,signs,padding,input reads,permutations and every temporary copy/erasure fit O(NE²). Private cost arrays have O(E)-bit entries and there are only O(K) field/mode invocations. RAW copying/erasure costs O(ell E).

Consequently complete private preprocessing sums to O(nE²),since sum padded N<4n. Public candidate pricing,coefficients and hierarchy regeneration are still n^o(1),eventually O(n),and never construct rejected DB-dependent encodings. TOTAL preprocessing is O(n(log2 n)^2),for BOTH server states,including all bit/address operations and erasures.

Let m_f be a packet's number of physical F3 values:4s for a lift and s for a direct kernel. The number of required values is M=sum Q_f m_f. The original support bounds give M=O(N^gamma),including finite exceptions. Each code's maximum width is <=m_f log2(3)+1,and nonempty packets have m_f>=1,so J<=13+(log2(3)+1)M and WHOLE T=2J=O(N^gamma). The unsplit root is available,so selected root T<=T_root=O(n^gamma). Finite root dimensions without WHOLE are absorbed by constants.

Conversely k_f=floor(log2(3^m_f))>=m_f and U_A(B)>=Bk_f. Hence J>=sum Q_f k_f>=M. For ALL selected WHOLE leaves,their total number of decoded original F3 terms is at most half their summed T budgets. Total RAW lengths are at most their summed T budgets. Both are therefore O(n^gamma),using the root bound. This directly charges raw scanning and every sparse recovered term,without treating a long logical packet as one operation.

Total communication is EXACTLY bounded by C=T+2sum_WHOLE e <=T+2EL=O(n^gamma). Every physical online read is one emitted bit;stored short pads remain unread. Public address generation,prefix integers,mode/header parsing,ordinary big-integer digit work,original phases,sparse anchor enumeration,received-bit processing and target/raw indexing take at most O((T+1)E^c+L E^c) bit work for a fixed c. Public regeneration adds n^o(1),not an N-entry transform or DB scan. Thus total ONLINE SERVER work U and CLIENT Query+Reconstruct work L_client are O(n^gamma polylog n)+n^o(1). Choose the latter exponent below gamma/2;proof.md's explicit strict a-gamma margin absorbs all remaining fixed logarithms.

All six envelopes hold JOINTLY for these same algorithms:
T O(n^a),S O(n),C O(n^a),P O(n(log2 n)^2),U O(n^a),L_client O(n^a).
Their declared exact growth indices are a,1,a,1,a,a. In particular S meets the log-squared cap,P meets the cubic-polynomial cap,and a<0.9 meets all C/U/L caps. This is an upper-envelope theorem,not an attained-maximum,optimality or constant-probe claim. Finite tests and advisory critique are separate from configured-provider acceptance.
