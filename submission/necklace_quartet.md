# FINAL U32: complement-normalized coefficient fibers

The complete reference is terminal U18 in greedy_words.md and its INCLUDED sixteen-file proof chain. The full leaf-budgeted knapsack of budget_composition.md/greedy_words.md uses the U32 terminals below. One-bit terminals are unchanged. All six AST envelopes hold jointly for this single uniform,stateless-client,one-round,two-server scheme: T/C/U/L O(n^a), S O(nlog²n), P O(nlog⁴n),using proof.md Section12's exact positive a-gamma margin.

## Original kernel and a generic packet interface

For actual terminal length n>=2 compute the complete U18 public plan first. Let e be the least positive even integer with N=2^e>=n. Whole options are eligible only for e>=4. In upper dimension d=e-2 use the ORIGINAL radial coefficients c_w; p counts active upper labels v. Computing c and p costs polynomial(e) bit work,not polynomial magnitude of p.

Use ORIGINAL Q_e,physical M and lifted coefficients ctilde_u=c_(wt(u>>2)). Active labels are(v<<2) xor h,h0..3. The included quad_equivariant.md/whole_quartet.md proof gives the Fourier lift: it vanishes off low-input-bits00 and equals4g_d=g_d in F3 on that subspace,where Q restricts to Q_d. Together with B(Mu,x)=<u,x>,the original signed F3 tables F_t and(H) recover the target when all4p original values and their own coefficients/phases are supplied. M is not assumed to preserve the cone.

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

Alongside all31 lifted shapes above,consider FOUR direct-radial shapes with t=min(e,floor(log2 e)+j),j7..10. Here use the included ORIGINAL radial coefficients in PHYSICAL dimension e,not e-2,and no low-label lift. Write c_u=c_(wt(u)),p=count(e). The included original cone-delta theorem already gives sum_u c_u(-1)^<u,x>=1[x=0] whenever Q_e(x)=0. Physical M,the original F_t and(H) therefore apply directly.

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
The sums include every nonempty field separately,not just distinct cardinalities. Counts may be aggregated by cardinality for T only. Enumerate C/W/F each at r2..10 plus the four adaptive A schedules:31 public shapes and B1..6561 give203391 candidate tuples. Choose lexicographically by(T,S,family,r,B),with family order C,W,F,A;for A use its computed t as parameter. Identical shapes from clipping t are duplicates with identical algorithms and costs. This explicit search costs polynomial(e) bit work,independent of DB/target. Call this the best lifted option. Then compare it with every direct-radial and eligible explicit option at every B1..6561,by(T,S,kernel,r,B),where kernel order is lift,radial,explicit;the lift uses its already selected r,radial its t,and explicit r0. There are at most36 shapes,236196 tuples. Call this the best raw option. Compare it with all19 normalized shapes at all B1..6561 by(T,S,source,kernel,t,B),source0 for raw and1 for normalized;normalized kernel order is lift,radial. Raw has its already selected parameters. At most55 shapes give360855 tuples. Apply ONE final guard:select the winner only if T<T_U18,C<=C_U18,or equal T/C with strictly smaller combined state;otherwise use U18. Build only selected private state. All direct variants use the same J,T,C,S formula with their own alphabet/counts. This completely defines U32.

## Physical algorithms, exact state and streams

Define physical anchor a_f(v)=v<<2 for a lifted field and a_f(v)=v for a direct field. Preprocess regenerates the public plan/choice. On selection pad DB to N,build the ORIGINAL F_t tables,and each field W_(t,f)(x) at ALL N x. For each field,mode b and depth a0..w_f-1 retain a full N-bit plane: bit a,MSB first,of code((W(x)-s_A(b))mod A),padded0 to width w_f. Fields follow public template lists (fiber lists lexicographically),then b,then a. Each field costs B*w_f*N bits. At every q retain its minimum-COMPLETE-cost header,padded to h_B bits. All payload/header pads are charged. B1 stores no header and b0 is known. Exact state is S,no logical field,cost array,reference state or uncharged cache persists.

For every mode/field compute code-length sums at ALL queries using EXACT INTEGER XOR convolution with the canonical-anchor indicator at physical offsets M*a_f(v). Add actual header length and choose least minimizing b. B1 needs no selector computation. Write codebit planes/headers and erase all fields,costs,transforms,copies/workspaces. Averaging COMPLETE header-plus-ALL-fields costs gives <=(H_B+sum Q_f U_A)/B at EACH DB and q;the minimum integer is<=J. 

Query sends q0=r0,q1=r0 xor I with uniform e-bit r0,I=i-1. Answer reads/emits the actual B-header at head+h_B*q,head=sum_fields B*w_f*N;for B1 it reads/emits NOTHING and uses b0. For each anchor v of each field put x=q xor M*a_f(v). At depth a READ and emit ONE bit at
fieldbase+(b*w_f+a)N+x.
After k_f bits stop if that prefix<K_f,otherwise read its(k_f+1)st bit. Unread short pads remain charged in storage. Every emitted header/payload bit is one physical probe;no logical word or whole state slice is read online. Total probes<=2J and both queries plus replies<=2J+2e. Public addressing uses charged O(e)-bit operations.

Decode reads the header(or none for B1),then exactly Q_f canonical codewords per field. Add s_A(b) cyclically,expand base3 digits,and recover the F values in the public offset order. For lifted label((v xor delta_i)<<2) xor h apply its ORIGINAL c_(wt(v xor delta_i));for direct label v xor delta_i apply its direct radial or explicit coefficient. In both cases apply the ORIGINAL Q/M phase in(H). Exact packet covers restore every original kernel term once,hence the unchanged cone identity proves perfect correctness for every DB,target and randomness branch,including padded zeros.

The final full leaf-budgeted composition uses U32 terminals with the retained hierarchy,root-global leaf cap,memoization,ties,independent masks and bounded per-bit state views. Public query lengths and packet counts plus complete prefix grammars determine every reply cursor,including empty headers,dummy/fallback/raw streams. No private delimiter or target-bearing length is free. Two physical servers answer one aggregate round;clients are stateless. For fixed DB,the setup/public tree is target independent and the aggregate helper/terminal query vector is independently uniform. Headers,paths,addresses,values,lengths and work traces are deterministic from fixed state and that query,so COMPLETE one-server views have identical distributions for every target. No computational assumption or private hint is used.

## Joint scalar bit bounds

Each selected shape has O(e) fields and word width O(e). Fixed template construction is finite;fiber lists have at most2048e entries each and are computed/erased with charged polynomial(e) work. Thus new state is O(Ne²)=O(nlog²n),including both servers and every pad/header. 

Building a field word uses O(e) trits and O(e)-bit exact arithmetic,O(e²) bit work per position. Codebits and explicit addresses also take O(e²) per position. For each of O(e) fields,this costs O(Ne²). A length convolution has O(e)-bit signed intermediates;ordinary butterflies,products and exact inversion cost O(Ne²). Fixed B<=6561 per field gives O(Ne³) new setup,with logical transforms,input copies,writes,erasures and public planning charged. The retained U18 setup is O(nlog⁴n),so the final P envelope remains O(nlog⁴n).

For lifted shapes,sum_f s_f Q_f=p=count(e-2);for direct radial shapes it is p=count(e). The explicit p values are finite constants at e8/e12 only. Word widths are <=4s_f log2 3+1 and headers<=13. Hence complete whole budgets are O(p+e),with p=O(N^gamma) in every branch,despite growing packet widths. Sparse anchor generation,all public counts/search,exact O(e)-bit decoding/masks/addresses and per-label phases cost O(p poly(e)),plus U18 planning n^(gamma+o(1)). Root unsplit U32 is available and has T<=U18. The charged full knapsack has O(log n) actual base lengths and n^o(1) planning/leaf factors. Selected actual lengths partition n,so summed S/P fit O(nlog²n)/O(nlog⁴n);C/U/L remain n^(gamma+o(1)). Section12's exact strict a-gamma margin yields the six declared AST envelopes jointly. No persistent public cache is free.

Finite examples:16384 has1776 probes,1804 communication bits and14548992 state bits/server;65536 has7102/7134/157089792. The17727 composition has2116/2192/14672192. These are guaranteed upper budgets,not attained maxima.
