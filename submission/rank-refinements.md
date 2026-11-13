# Complete rank refinements for FINAL U65

Read jointly with protocol.md,codec-foundations.md,proof.md and resource-accounting.md. Public parameters and all common conventions are in protocol.md;all following kinds are integral parts of that complete construction.

## Kind5: bounded shorter-list enumerative ranks

This PUBLIC additional kind has B>=2b and the SAME fixed b-bit code f-1 after flag1 as kind1. Flag0 is the ordinary direct layout. Put c=min(f,r-f). Compute the raw-list directory bound R_raw=bW(c,J). When0<c<=d^2,also compute a_c=ceil(log2 binom(r,c));otherwise do not offer a set-rank mode. Its rank formula and greedy inverse are the same colex algorithms proved in kind4,but now c is bounded by d^2 instead of4. Choose the colex fallback precisely when a_c<R_raw;ties use the raw list. Among the SAME eligible bitmap directories fB>=r+L_h b,choose the least(D_h,h) strictly cheaper than this selected fallback,or use the fallback if none qualifies. Public n and the charged f determine the entire format,with no additional mode bit.

The colex fallback stores flag1,f-1 in b bits,the rank of the c sorted exception positions (sparse mode) or ordinary positions (dense mode) in exactly a_c bits,then ordinary B-bit payloads and zero padding. All original ordering conventions remain. Since binom(r,c)<=r^c<=2^(bc),a_c<=bc. It therefore uses no more stored bits than the raw shorter-list fallback whose complete B>=2b proof is already supplied. Bitmap eligibility/size and RAW branches are unchanged. Exact state is again rB+1 for EVERY private vector.

Answer reads the flag/count ONCE and recomputes this deterministic mode. Raw and bitmap modes use their complete existing decoders. In colex mode,read EVERY one of the a_c rank bits at1+b,unrank the list during THIS query,and put payload base P=1+b+a_c. For each sorted request i,compute k=#decoded positions strictly below i and the equality flag. In sparse mode,a match emits2^B and a nonmatch reads the B-bit payload at P+(i-k)B. In dense mode,a match reads P+kB and a nonmatch emits2^B. Stream original values in increasing query-index order. The existing predecessor-rank proof gives exact decoding;all persistent rank/count/payload bits read are charged. The loaded positions are derived current-query metadata,not precomputed advice,not database record values and not a persistent exception cache. Erase them after the request.

### Arithmetic and workspace for bounded unranking

The colex bijection proof in kind4 is an induction on c and does not require c<=4;apply it for c<=d^2. There are at most d^2 greedy stages,each with O(E) binary-search iterations. Compute binom(m,k),k<=d^2,by the product of k factors divided by k!. Every integer has O(d^2 E)=O(E^3) bits,and k and every loop count are polynomial(E). Grade-school multiplication/division and all counter/address operations therefore give a FIXED polynomial(E) bit-work bound for full ranking/unranking;no arbitrary-precision unit operation or lookup oracle is assumed. Intermediate integers,decoded positions and their moves occupy polynomial(E) bits,with O(E^3) bits for the rank and position registers. This is transient memory,not persistent state;every allocation,copy,arithmetic use and erasure is charged in U (or P during setup).

To make the register interpretation explicit,implement the bounded decoder and predecessor tests as a uniform Boolean computation on the rank bits loaded DURING this query. Retain at most d^2 positions as O(E)-bit wires/registers. For each query index,compare it against ALL c positions with charged bit comparisons,forming the predecessor count and match flag;this conservative implementation costs O(J*d^2*E) plus polynomial(E) decoding work. It makes no additional private table lookup. Every reuse/copy of a decoded bit is an online bit operation,not a free memory oracle. Persistent reads remain exactly the probed header/rank bits and ordinary payloads. The payload is streamed one value at a time. This bounded metadata computation cannot act as an uncounted precomputed database,under the stated circuit/RAM bit-work model. Query-only index sorting and all other private-record reads remain charged as before.

### Exact public kind5 envelope

Let A_5(f) be min(bW(c,J),a_c) when0<c<=d^2,and bW(c,J) otherwise. Let d_5(f) be the minimum of A_5(f) and eligible D_h. Define H_5(0)=1+BJ and
H_5(f)=1+b+B min(J,r-f)+d_5(f), f>=1,
K_short(B,r,J)=max_(0<=f<=r)H_5(f).
These are directory/payload UPPER envelopes,not attained-private-maximum claims. To compute the maximum uniformly,put m=min(floor(r/2),d^2). Add singleton breakpoints f,f+1 for f=1..m and f=r-m..r-1. There are O(E^2) such integers. Also include1,r+1 and every public bitmap threshold ceil((r+L_h b)/B). On each singleton evaluate H_5 directly,including binomials of degree at most d^2. Every remaining interval has c>d^2 (or c=0),so its fallback is the raw W bound and its eligible directory cap is constant. The earlier unimodality argument applies with z=min(floor(r/2),r-J);evaluate z clamped to that interval. This computes K_short in polynomial(E) PUBLIC work without scanning r counts. The boundary singleton construction includes the transitions out of the d^2 cutoff on both sparse and dense sides. K_short>=1+BJ,so the common communication estimate still holds. Complete U is at most(T+1)poly(E),including bounded unrank/comparisons and every transient metadata operation.

In the remaining generic algorithms Enc means the publicly selected kind's encoder,and its fixed length remains rB+1. Kind is a function of n alone,so decoding knows the count format without an extra state/query bit. Streaming kinds retain decoded integers/counters only,never an entire long unary header online.

Persist only Enc(V_t). Server0 then appends the RAW suffix bits;server1 appends nothing. The RAW start is the FIXED public bit position rB+1,independent of the private f and padding length. When r=0,use no encoding flag at all:server0 stores the entire RAW input and server1 stores nothing. Thus for r>0 the EXACT state lengths are
S0=rB+1+d_raw=n+1,
S1=rB+1=n-d_raw+1,
while for r=0 they are(n,0). Therefore Smax<=n+1 and Ssum<=2n+2 for EVERY n>=2. No logical transform,exception cache,client hint or other database-dependent state persists. All temporary copies are erased.

## Kind6: two-level ordinary-rank directories

This additional PUBLIC kind requires B>=2b. Its flag and fixed b-bit f-1 count are identical to kind5. It retains kind5's raw/colex fallback,including the d^2 cutoff and all its charged arithmetic. Define the following additional directory options entirely from public r,J. For every h in H(r),let L=ceil(r/h),a=ceil(log2 h),and consider each distinct g in{min(h,a),min(h,a^2)} with1<=g<h. If a=0 there is no new option. A coarse block has h entries except possibly the last. Split EACH coarse block into consecutive subblocks of g entries,except possibly its last. Put V=ceil(h/g),ell=r-(L-1)h,and
Z=(L-1)(V-1)+ceil(ell/g)-1.
There are exactly Z subblock starts strictly inside their coarse blocks. The option's extra persistent fields are:the L-1 ordinary ranks before coarse blocks other than0,in b bits each;the Z ordinary ranks RELATIVE to each coarse block's beginning before its noninitial subblocks,in a bits each;and the complete r-bit exceptional-membership bitmap. Prefix fields are stored in increasing coarse-block order and then increasing subblock order. A local rank is at most h-1<2^a,including when h is a power of two;no endpoint h is stored. Every global prefix is at most r-1<2^b. Define
M_(h,g)=r+L b+aZ,
D_(h,g)=min(r,gJ)+b min(J,L-1)+a min(J,Z).
M includes the fixed count header b but not the flag or payload. Offer this directory precisely when fB>=M_(h,g).

Also offer every previous one-level directory,with its same price D_h and storage threshold r+L_h b. Compare all eligible one/two-level options whose metadata price is STRICTLY below the kind5 fallback price A_5(f). Choose the lexicographic minimum of (metadata price,storage threshold,type,h,g,a,Z),with one-level type before two-level type. For a one-level option use g=a=Z=0 in this comparison. If no option is strictly cheaper,use the identical kind5 raw/colex fallback. Thus the charged fixed header and public parameters determine every mode and offset without extra mode bits. The tie rule is part of this new kind only;all kinds0..5 keep their previous definitions and prices.

For a selected two-level option,serialize flag1,f-1,global-prefix fields,local-prefix fields,membership bits,ordinary B-bit payloads in original order,and zero padding. The prepadding size is
1+b+(L-1)b+aZ+r+(r-f)B=1+M_(h,g)+(r-f)B<=rB+1.
Every vector therefore has EXACTLY rB+1 stored bits. The raw/colex and one-level branches already have this property. Flag0 is still0 followed by all r B-bit values. No precomputed table,payload cache,unstored count or extra advice is introduced.

Here is the complete new Answer branch,with every field access charged. Read the flag and positive count once. Put
A_global=1+b,
A_local=1+b+(L-1)b,
A_bitmap=A_local+aZ,
A_payload=A_bitmap+r.
Group the sorted requested logical indices by coarse block j,then subblock k=floor((i-jh)/g). Read the b-bit global ordinary prefix R_j at A_global+(j-1)b once per queried j>0;R_0=0. Let V=ceil(h/g). For each queried k>0 in block j,read its a-bit LOCAL ordinary prefix at A_local+[j(V-1)+k-1]a;for k=0 that prefix is0. All blocks before the last have exactly V subblocks,so this offset also holds in the short last block. Add the two ranks and scan bitmap bits from jh+kg through the largest requested index in that subblock,in increasing order. Each0 advances the ordinary rank. At a requested index with bit1,emit2^B. At a requested index with bit0,read its complete B-bit payload at A_payload+rank*B BEFORE advancing the rank,and emit it. Stream values in the original increasing query-index order. Reuse a coarse prefix only within THIS query;no metadata is available before its charged persistent reads.

The two loaded prefixes count exactly the ordinary positions before the scanned subblock. Induction over its scanned bits therefore gives the true global ordinary rank at every request. The payload offset is precisely its ordinary-entry number. This proves exact decoding. Distinct subblocks are disjoint,so at most min(r,gJ) membership bits are read. At most min(J,L-1) global prefixes and min(J,Z) local prefixes are read,each at its stated BIT width. At most min(J,r-f) ordinary payloads are requested. Consequently the full persistent probes are bounded by
H_6(f)=1+b+B min(J,r-f)+d_6(f) for f>=1,
H_6(0)=1+BJ,
where d_6(f)=min(A_5(f),the prices of all eligible one/two-level directories) is the chosen metadata PRICE,including the full D_(h,g) even if a particular query reads fewer bits. Let K_two(B,r,J)=max_(0<=f<=r) H_6(f). This is a uniform upper envelope,not an assumed attained joint maximum.

Compute K_two by the exact kind5 procedure,adding each threshold ceil(M_(h,g)/B) to its breakpoint set. All new eligibility predicates change only at those thresholds. All counts with min(f,r-f)<=d^2 are already singleton intervals;on every other interval the fallback is bW(min(f,r-f),J),the eligible metadata cap is constant,and the old clamped-z unimodality proof applies without alteration. Evaluate each singleton directly and the other intervals at z=min(floor(r/2),r-J) clamped to that interval. This is the exact maximum of H_6. H(r) has O(E^2) members and at most two new options per member;all counts,thresholds,intervals,binomials and comparisons require polynomial(E) public bit work. No private vector is examined to select a public width or kind. The price never exceeds K_short at the same width,since all its fallbacks/directories remain available,and every kind has K>=1+BJ from f=0.

During Preprocess,scan the logical vector in order,maintain the total ordinary count and the ordinary count since the most recent coarse start,and emit each corresponding prefix at its boundary. All counters and boundary arithmetic have O(E) bits. There are O(r) boundaries and exactly the stated stored bits;the eligibility proof bounds their complete serialization by O(rB). Explicit sequential cursors,copies,zero pads and erasures are charged as in resource-accounting.md. Since E<2B,these operations cost O(rB) private bit work,plus the existing conservative O(nE) input/RAW allowance. No sort or private lookup is needed. Only the selected directory is built.

During Answer,the new directory is chosen only when D_(h,g)<A_5(f)<=bW(min(f,r-f),J)<=b^2 J. Thus ALL membership/prefix reads and prefix reuse,counter updates,query grouping,address work and erasure are bounded by O(J polynomial(E)),including the O(E)-bit arithmetic for every charged field. Retain only the current coarse/subblock ranks and cursors plus the existing query-only associations;the bitmap is streamed and never preloaded. Payload movement remains O(BJ). This preserves the complete uniform U,L bounds. Correctness and full-view privacy then follow from the same exact logical table decoding and deterministic-view composition as before.


## Kind7: boundary-width rank fields

This additional PUBLIC kind has B>=2b and the same fixed count header and raw/colex fallback A_5(f) as kind5. It offers counterparts of all kind6 one/two-level directories,using the same public h,g and block partition,but gives each prefix only the width required at its own PUBLIC boundary. No private value or compression ratio determines a field width. Define ell(x)=ceil(log2(x+1)) for x>=0,so ell(0)=0 and ell(x)=1+floor(log2 x) for x>=1. A rank counting ordinary entries before a boundary of x positions is in[0,x],including x;ell(x),rather than ceil(log2 x),therefore includes the all-ordinary endpoint.

For positive step u and integer k>=0,define
F_u(k)=sum_(v=1)^k ell(vu), with F_u(0)=0,
H_(u,k)(t)=max(0,min(k,floor((2^t-1)/u))-max(1,ceil(2^(t-1)/u))+1) for t>=1.
H counts exactly the fields of width t;its sum is k and F_u(k)=sum_t t H_(u,k)(t). Only O(E) widths are nonzero for the boundaries used here. For any such histogram H,let Top(H,J) be the sum of its largest min(J,sum_t H(t)) field widths,with multiplicities. Compute it by descending t,including at most the remaining J fields from each bin. Thus F and Top require polynomial(E) exact integer work,without enumerating their k boundaries. The empty histogram has both values0.

For h in H(r),let L=ceil(r/h). The global prefix before coarse block j>0 now has ell(jh) bits. Its total length is G=F_h(L-1),and its histogram is H_G=H_(h,L-1). For a one-level option there are no local fields. Set
M_var,one=r+b+G,
D_var,one=min(r,hJ)+Top(H_G,J).
For each nontrivial g in the kind6 family,retain V=ceil(h/g),last=r-(L-1)h,and z_last=ceil(last/g)-1. Within EACH coarse block,the local prefix before subblock k>0 now has ell(kg) bits. Put
W=(L-1)F_g(V-1)+F_g(z_last),
H_L=(L-1)H_(g,V-1)+H_(g,z_last),
M_var,two=r+b+G+W,
D_var,two=min(r,gJ)+Top(H_G,J)+Top(H_L,J).
The short last block contributes only its actual z_last fields. Histograms add componentwise with the displayed multiplicities;no additional private counts or lengths are stored. Offer an option exactly when fB>=its M. Compare eligible options strictly cheaper than A_5(f),using the kind6 tuple rule with these new D,M values;use the raw/colex fallback otherwise. In this kind ALL offered prefix directories use the new boundary widths. Previously numbered kinds retain their complete old formats,guards and prices.

For a selected new option,store flag1,f-1 in b bits,the variable-width global fields in increasing j,the variable-width local fields in coarse/subblock order,the complete membership bitmap,the ordinary B-bit payload stream,and zeros. The prepadding length is1+M+(r-f)B<=rB+1. A global prefix is at most jh and a local prefix at most kg;the stated widths fit them exactly,including endpoints. For a one-level option take W=0,g=h,V=1 and no local fields in the decoding formulas below. The f=0 and fallback branches are identical to kind5. Hence EVERY vector has exactly rB+1 persistent bits,including all count/prefix/bitmap/payload/pad bits.

Answer reads flag/count once and recomputes the selected mode. Set A_G=1+b,A_L=A_G+G,A_bitmap=A_L+W,and A_payload=A_bitmap+r. For each queried coarse block j>0,read its ell(jh)-bit ordinary prefix at A_G+F_h(j-1);for j=0 use0. For a queried noninitial local subblock k>0,read its ell(kg)-bit local prefix at
A_L+j F_g(V-1)+F_g(k-1);
for k=0 use0. All preceding coarse blocks are full,so the offset is valid also in the short last block. Every prefix used is probed once per queried block/subblock and retained only during this query. Add these ranks and execute the EXACT kind6 subblock bitmap scan and rank-selected full B-bit payload loads. Its induction proves exact logical values. No additional persistent directory pointer or payload cache is assumed:all offsets and widths are regenerated by charged public arithmetic.

There are at most J queried coarse blocks and at most J queried local subblocks. Their prefix widths sum to no more than Top(H_G,J) and Top(H_L,J),even if not every combination attaining those separate maxima can occur. Scans of disjoint subblocks still use at most min(r,gJ) bits. Thus the COMPLETE persistent probes are bounded by1+b+B min(J,r-f)+d_7(f) for f>=1,and1+BJ for f=0,where d_7(f)=min(A_5(f),the D prices of eligible new options). Define K_var as the maximum of this upper envelope over0<=f<=r. Evaluate it exactly by the kind5/6 breakpoint procedure,using ceil(M/B) for every new option and the same bounded-colex singleton cuts. On every nonsingleton interval the available cap is constant;the original clamped-z proof still gives the exact envelope maximum. Every public option,threshold,field-width histogram and comparison has polynomial(E) bit complexity. There is no scan over r or a private vector in the public selector.

Each global width ell(jh)<=b because jh<r<=2^b. Each local width ell(kg)<=ceil(log2 h)=a because kg<h. Thus G<=(L-1)b,W<=aZ and the new M never exceeds the matching fixed-field M. Top(H_G,J)<=b min(J,L-1) and Top(H_L,J)<=a min(J,Z),so each new D is no larger either. Every old option therefore has a new counterpart no more costly and eligible whenever the old one is. At the SAME B,r,J,pointwise d_7(f)<=d_6(f),hence K_var<=K_two. No private-distribution assumption or unattained joint maximum is needed for this comparison.

During Preprocess,emit each prefix at its boundary with the public ell(boundary) width,maintaining explicit O(E)-bit counters and sequential cursors as in kind6. There are O(r) boundaries and no more serialized bits than before;the common E<2B argument charges all counter,bit-width,address,copy,pad and erasure work within the existing O(rB) encoding allowance. During Answer,public field offsets are O(E)-bit integers and F/Top/histogram work costs polynomial(E) per required field. A chosen directory has D<A_5<=b^2 J;all prefix reads,bitmap scans,query grouping,rank updates and arithmetic therefore remain O(J polynomial(E)),with complete payload movement charged as before. No private precomputation is free. The same ring-correctness and complete deterministic-server-view proof applies unchanged after this exact decoding.


## Kind8: folded global-prefix fields

This additional PUBLIC kind requires B>=2b and retains the kind5 raw/colex fallback A_5(f),the kind7 one/two-level block families,and the kind7 local-prefix format. It changes ONLY the global fields within this new kind. Let O=r-f be the total ordinary count,computed from the fully charged f header. At a coarse boundary x=jh with0<x<r,store the ordinary PREFIX count before x if2x<=r,and the ordinary SUFFIX count at indices x,...,r-1 if2x>r. This orientation is PUBLIC;there is no private orientation flag. The stored count is at most distance(x)=min(x,r-x),including that endpoint. Give it exactly ell(distance(x)) bits,with ell as defined in kind7. After reading a suffix-oriented field,recover the needed global prefix as O minus its stored suffix. Neither O nor any payload is obtained without charged data access:O comes only from the already probed count header.

Here is an explicit polynomial(E) calculation for all packed global offsets and probe prices,including the decreasing widths after the midpoint. For a positive h and0<=k<=L-1,define
C(l,u;k)=max(0,min(k,u)-max(1,l)+1),
m0=floor(r/(2h)),
H_fold,(r,h,k)(t)=
 C(ceil(2^(t-1)/h),min(m0,floor((2^t-1)/h));k)
 +C(max(m0+1,ceil((r-2^t+1)/h)),floor((r-2^(t-1))/h);k).
The first term counts boundaries j<=m0 where ell(jh)=t. The second counts j>m0 where ell(r-jh)=t. Their index ranges are disjoint,including the even-r midpoint. Both are clamped to1..k. Thus this histogram counts EXACTLY the first k global fields,including truncated last-block layouts. Put G_fold(k)=sum_t t H_fold,(r,h,k)(t),with G_fold(0)=0. There are O(E) width bins;ceil/floor operations and signed intermediate integers are exact charged public arithmetic on O(E)-bit quantities. No iteration over k or the r logical positions is needed in any public algorithm.

Replace G in every kind7 directory by G_fold(L-1),and replace its global width histogram H_G by H_fold,(r,h,L-1). Local total W,local histogram H_L and all subblock definitions are unchanged. Consequently a one-level option has
M_fold=r+b+G_fold(L-1),
D_fold=min(r,hJ)+Top(H_fold,(r,h,L-1),J),
and a two-level option has
M_fold=r+b+G_fold(L-1)+W,
D_fold=min(r,gJ)+Top(H_fold,(r,h,L-1),J)+Top(H_L,J).
Offer an option iff fB>=M_fold and select an eligible directory strictly cheaper than A_5(f) by the same complete lexicographic rule,or use the unchanged raw/colex fallback. All previously numbered public kinds retain their exact previous definitions. For this kind every offered global field uses the public folded orientation and boundary width.

Serialize flag1,f-1,all folded global fields in increasing j,all original variable-width local fields,bitmap,ordinary B-bit payloads and padding. The prepadding size remains1+M_fold+(r-f)B<=rB+1,including every charged metadata bit. Each field fits its count range and the decoded global rank is exact,so all vectors again have EXACT state rB+1. Flag0 and the fallback branches retain their complete prior rules.

For Answer,put A_G=1+b,A_L=A_G+G_fold(L-1),A_bitmap=A_L+W,A_payload=A_bitmap+r. For a queried coarse block j>0,read its ell(min(jh,r-jh))-bit stored field at A_G+G_fold(j-1). If2jh<=r use that value as the global prefix;otherwise subtract it from O=r-f. For j=0 use0 without a field read. Execute the SAME variable-width local-prefix reads at A_L+j F_g(V-1)+F_g(k-1),the same subblock bitmap scan and the same rank-selected full payload reads as in kind7. Exact prefix recovery and its original induction prove every emitted ring record. This includes the all-exceptional vector O=0 and the short last coarse block. There is no endpoint field at x=r and no uncharged data-dependent offset.

The global-prefix probe sum is bounded by the displayed Top histogram exactly as in kind7;every queried field is read once and every consumed bit is charged. Let d_8(f)=min(A_5(f),all eligible folded-directory prices). Define H_8(0)=1+BJ and H_8(f)=1+b+B min(J,r-f)+d_8(f) for f>=1,and K_fold=max_f H_8(f). Evaluate this EXACT upper envelope with the same bounded-colex singleton cuts,eligibility cuts ceil(M_fold/B),and clamped-z evaluations on every other interval. The histogram and all eligibility/mode decisions are public functions of r,J,h,g and the charged private count where indicated;their complete computation is polynomial(E). This never assumes independent maxima are jointly attained by one request set.

For every boundary,ell(min(x,r-x))<=ell(x). Thus each folded option has no larger serialized global length or top-J global probe price than its matching kind7 option. The local parts are identical. Consequently M_fold<=M_var and D_fold<=D_var,so every old eligible option has an eligible no-more-costly counterpart. Pointwise d_8(f)<=d_7(f) and K_fold<=K_var at fixed B,r,J. The complete old width/kind portfolio remains in the public selector,so selected total probes cannot increase. Finite communication may increase if a different width wins the probe objective.

Preprocess already counted O before serialization. At a suffix-oriented boundary,subtract the current ordinary prefix from O,using charged O(E)-bit counters,then serialize the shorter field. All O(r) boundary updates,copies and erasures and every pad bit remain covered by O(rB),since E<2B and the complete directory is no larger than before. Answer additionally computes O and performs at most one O(E)-bit subtraction per queried global field;offset histograms also cost polynomial(E) per field. Selection still requires D_fold<A_5<=b^2 J. Hence the full added local work is O(J polynomial(E)),including every state probe,comparison,counter,address and erasure;all original payload and client work stays charged. Setup,target-independent state and uniform received queries are unchanged,so the exact-correctness and complete-view privacy proof applies to these recovered original table values.


## Kind9: clipped ranks of the rarer class

This additional PUBLIC kind requires B>=2b. It retains the fixed b-bit f-1 header,the kind5 raw/colex fallback A_5(f),and all kind8 one/two-level block choices. After the fully charged positive count header,put c=min(f,r-f),k=ell(c). The RARE class is exceptional positions when2f<=r,and ordinary positions when2f>r. It has exactly c entries;the branch is determined by the charged f,with no extra class bit. This new kind stores ranks of that class,not an ordinary rank forced into an insufficient small field. The bitmap still records exceptional membership exactly as before.

At coarse boundary x=jh,store the RARE prefix count if2x<=r,and the RARE suffix count otherwise. Its value is at most min(x,r-x,c),including that endpoint,and its exact width is
ell(min(x,r-x,c))=min(ell(min(x,r-x)),k).
At local boundary y=vg inside a coarse block,store the RARE count within that block strictly before y,in exactly ell(min(y,c))=min(ell(y),k) bits. Both identities follow from monotonicity of integer bit length. Widths and offsets depend only on public parameters and the already probed f;the private count VALUE of an individual prefix never determines its field length. A zero-width field is the known integer0 and makes zero state accesses.

Here are complete length/offset/price definitions. For a public width histogram H,define
Len_k(H)=sum_t min(t,k)H(t),
Top_k(H,J)=the sum of the largest min(J,sum_t H(t)) clipped widths min(t,k),with multiplicities.
Compute Top_k by the same descending ORIGINAL-width bins,charging min(t,k) per selected field;clipping is monotone,so this is exact. Empty histograms and k=0 give length/price0. Using the complete kind7/8 histograms,put
G_k(j)=Len_k(H_fold,(r,h,j)),
F_(u,k)(z)=Len_k(H_(u,z)),
W_k=(L-1)F_(g,k)(V-1)+F_(g,k)(z_last).
For one level take W_k=0,g=h,V=1. The global array has G_k(L-1) bits;the local array has W_k. The histograms H_G=H_fold,(r,h,L-1) and H_L=(L-1)H_(g,V-1)+H_(g,z_last) depend only on the public partition. For each possible k in0..b,a one-level option has
M_k=r+b+G_k(L-1), D_k=min(r,hJ)+Top_k(H_G,J),
and a two-level option has
M_k=r+b+G_k(L-1)+W_k,
D_k=min(r,gJ)+Top_k(H_G,J)+Top_k(H_L,J).
For an actual positive f,use k=ell(min(f,r-f)),offer an option iff fB>=M_k,and compare eligible D_k strictly below A_5(f) by the complete previous tuple rule. Otherwise use the unchanged raw/colex fallback. Previously numbered kinds retain every old format,guard and price.

For the selected new directory,serialize flag1,f-1,the clipped rare global fields in coarse-block order,the clipped rare local fields in coarse/subblock order,the full exceptional bitmap,the ordinary B-bit payload stream,and zeros. Every rank fits the displayed range. The prepadding length is1+M_k+(r-f)B<=rB+1. Thus EVERY vector again has exactly rB+1 persistent bits,including all metadata and padding. Flag0 is unchanged. If c=0,the raw fallback costs0 metadata and no positive-price directory is strictly cheaper;the zero-width convention nevertheless specifies all offered options consistently.

Here is the complete new Answer branch. Set A_G=1+b,A_L=A_G+G_k(L-1),A_bitmap=A_L+W_k,and A_payload=A_bitmap+r. At a queried coarse block j>0,read min(ell(min(jh,r-jh)),k) bits at A_G+G_k(j-1). If2jh<=r this is the rare prefix R_j. Otherwise set R_j=c minus the loaded rare suffix. At j=0,use R_0=0. For a queried local subblock v>0,read min(ell(vg),k) bits at
A_L+j F_(g,k)(V-1)+F_(g,k)(v-1);
for v=0 use0. The previous-full-block/short-last-block argument gives this exact offset in all cases. At its scan start s=jh+vg,the rare count before s is R_j plus the loaded local rare prefix. Convert it to the required ORDINARY rank as follows:if2f>r,the rare class is ordinary,so use that sum directly;otherwise use s minus that sum. Then execute the exact original exceptional-bitmap scan,increment the ordinary rank on each ordinary bit,and read each requested ordinary payload in its full B bits at A_payload+rank*B. Exceptional requests emit2^B. All prefix reads are charged once per queried block/subblock;all histogram offsets,copies,comparisons,subtractions and cursor work are charged. No payload cache or extra private statistic is available for free.

The stored rare prefix/suffix counts are exact,so the converted rank counts precisely the ordinary positions before s. The existing bitmap-scan induction therefore gives every original logical ring value in its canonical reply position. The clipped global/local prefix probes sum to at most Top_k(H_G,J) and Top_k(H_L,J),and disjoint bitmap subblock scans cost at most min(r,gJ). Adding every count/flag/payload bit gives the complete upper envelope
H_9(0)=1+BJ,
H_9(f)=1+b+B min(J,r-f)+d_9(f) for f>=1,
d_9(f)=min(A_5(f),all eligible D_(k(f)) prices),
K_clip(B,r,J)=max_(0<=f<=r)H_9(f).
This is a uniform upper envelope,not a claim that its separate parts are jointly attained.

The dependence on k(f) does NOT justify a global monotonicity or binary-search assumption for fB-M_(k(f)). A clipped length can jump at a power of two. Instead use this explicit exact public breakpoint algorithm. Include1,r+1;all colex singleton cuts from kind5;all in-range2^t and r-2^t+1 for0<=t<=d;and ceil(M_option,k/B) for EVERY offered public option and EVERY k in0..b. Sort and deduplicate,discarding cuts outside[1,r+1]. The power cuts make k(f)=ell(min(f,r-f)) constant on each remaining integer interval. Within that interval every M_k,D_k is constant and eligibility changes only at its included threshold. Outside the colex singleton intervals the fallback is bW(min(f,r-f),J),so the original clamped-z proof applies exactly:evaluate z=min(floor(r/2),r-J) clamped to that interval. Evaluate singleton intervals directly and include H_9(0). This computes the exact maximum of the displayed envelope. There are O(E^2) block choices,O(E) clip values,and O(E^3) cuts;all histograms,offsets,prices and comparisons have polynomial(E) charged bit complexity. No public algorithm scans all r private counts or positions.

Since each clipped width is at most its corresponding kind8 field width,Len_k and Top_k never exceed the old global/local lengths and prices. At EACH fixed private f,every kind8 option has a kind9 counterpart with no larger M or D and is eligible whenever the old option was. The raw/colex fallback is identical. Hence pointwise d_9(f)<=d_8(f) and K_clip<=K_fold at fixed B,r,J,despite the new private clip boundaries. The old complete public width/kind portfolio also remains,so selected total T cannot increase. No universal finite communication monotonicity is claimed.

Preprocess counts f first,derives c,k and the rare-class branch,then makes the same sequential serialization scan with global/local rare counters. Each boundary value and its suffix complement are computed with explicit O(E)-bit arithmetic. It writes no more metadata bits than before;all O(r) counter/field-width/address updates,bit writes,copies,pads and erasures are within O(rB),using E<2B. Only the selected private encoding is built. Answer derives the same c,k from its probed header. All zero-width handling,class conversion and offset computations cost polynomial(E) per queried prefix. A directory is still selected only when D_k<A_5<=b^2 J. Thus its complete metadata reads,bitmap scans,rank/class arithmetic,query grouping,counters,addresses and erasures remain O(J polynomial(E)),plus all original charged payload and client work. The extra O(E^3) public selector work is polynomial(E) and charged in all five algorithms. Setup/state,query distributions,canonical table values and original reconstruction coefficients are unchanged,so the full exact-correctness and complete-view privacy proof applies jointly with every resource bound.


## Kind10: charged block totals shorten local reads

This additional PUBLIC kind requires B>=2b and retains ALL kind9 fixed one/two-level directory options,with their identical prices,formats and raw/colex fallback A_5(f). It also offers the following adaptive counterpart of each two-level option. Its persistent array has the SAME globally clipped slot lengths G_k(L-1),W_k and storage credit M_k as that kind9 option. It obtains a coarse block's rare count ONLY from charged endpoint fields during this query,then reads fewer bits inside those fixed local slots. No extra persistent count or directory pointer is introduced.

Let R_j be the rare prefix before coarse block j,with R_0=0 and R_L=c at the actual endpoint r. Each interior R_j is recovered from its complete kind9 folded/clipped global field. For the coarse block I_j=[jh,min((j+1)h,r)),let C_j=R_(j+1)-R_j and h_j=|I_j|. Thus C_j is its exact rare-entry count,including in the short last block,and sum_j C_j=c. These quantities are not free precomputed advice:Answer first probes the needed global fields,uses only their charged decoded counts and c from the charged header,and performs charged O(E)-bit subtraction.

The local field before subblock v>0 still occupies its full fixed kind9 slot of width w_slot=min(ell(vg),k),at the SAME exact address A_L+j F_(g,k)(V-1)+F_(g,k)(v-1). In this new adaptive format,store its rare prefix in w_read=min(ell(vg),ell(C_j)) bits,most significant first INCLUDING leading zeros,then write w_slot-w_read TRAILING zero pad bits within the slot. The value is at most min(vg,C_j),so it fits its actual width,and C_j<=c implies w_read<=w_slot. An empty field is0 with no accesses. The complete local array still occupies W_k bits;its zero pads and every end pad are retained and charged. Global fields,bitmap and payload layouts remain unchanged. Thus eligibility fB>=M_k still proves exactly rB+1 persistent bits for every vector;no storage credit is claimed for the unread slot padding.

For Answer,retain only the most recently read global endpoint index/value. Process queried coarse blocks in increasing order. Obtain R_j and R_(j+1),using the header-known endpoints0,c when appropriate. If the next queried block is adjacent,reuse the endpoint just read;otherwise load its two interior endpoints as needed. An interior field is needed only by its two adjacent blocks,so this single current-query endpoint register prevents every possible repeated global load. At most min(2J,L-1) DISTINCT interior global fields are read,each in its full kind9 clipped width. Every load,copy,comparison,address and erasure is charged;there is no endpoint cache before this request or between requests.

After computing C_j,read only the first w_read bits of each queried noninitial local slot. Its fixed start address is already known from public parameters and the charged f;no scan of previous private slot lengths is needed. Convert the loaded global/local rare prefixes to the ordinary rank by the exact kind9 rule,and execute its subblock bitmap scan and full B-bit ordinary payload reads. If C_j=0 or C_j=h_j,the entire block's membership is already known from the charged counts:there are respectively no rare entries or all entries are rare. For a request i in that block,the rare prefix before i is R_j or R_j+(i-jh). Convert it to the ordinary rank as before,and either emit the known exceptional residue2^B or read the actual ordinary B-bit payload. No ordinary payload is inferred for free. This optional exact shortcut needs no local-prefix or bitmap reads;the conservative prices below still charge the general scan bound.

The two loaded endpoints give the exact block total,so every shortened local field fits and is decoded at its specified width. Recovered rare/ordinary scan ranks are exact,and the old induction gives every original logical ring record. The constant membership shortcut follows from counting a class of size0 or h_j,not from a typical-input assumption. All values remain in the SAME canonical reply order.

Here is a public bound on the complete local-field probes. Put U_k=min(floor(r/2),2^k-1),which bounds the actual c in its clip interval,including U_0=0. For each bit layer t=0,...,a-1,let
N_t=sum_(w>=t+1) H_L(w),
m_t=max(0,V-max(1,ceil(2^t/g))).
N_t counts all actual local boundaries with vg>=2^t. At most m_t of these occur in ANY coarse block;the last block has no more. A queried local field contributes that bit layer only if its boundary vg>=2^t AND C_j>=2^t. Since sum C_j=c<=U_k,at most floor(U_k/2^t) blocks satisfy the latter condition. There are at most J queried local fields. Therefore the number of probed bits in layer t is at most
min(J,N_t,m_t floor(U_k/2^t)).
Summing these layer bounds proves
A_local(k)=min(Top_k(H_L,J),sum_(t=0)^(a-1) min(J,N_t,m_t floor(U_k/2^t)))
as a uniform upper bound;the first term is the old independently valid slot-width bound. This does not assume an attained joint maximum or a random spread of rare positions. Every allocation of C_j,including concentrated and homogeneous blocks,is covered. All quantities use explicit O(E)-bit integer arithmetic and O(E) width layers.

The adaptive metadata price is
D_adapt(k)=min(r,gJ)+Top_k(H_G,2J)+A_local(k).
It includes ALL additional endpoint loads and every possible local-prefix/bitmap bit;ordinary payloads are added separately as before. The adaptive option has the same M_k as its fixed counterpart. Compare all eligible fixed and adaptive options strictly cheaper than A_5(f),using(D,M,type,h,g,a,Z) with fixed one-level before fixed two-level before adaptive. Ties therefore retain the fixed counterpart. This complete rule is determined by f and the public parameters,so no mode bit is stored. In the fixed branches execute the complete unchanged kind9 encoder/decoder;only a selected adaptive branch uses the padded local-slot interpretation above.

Define d_10(f) as the minimum of A_5(f) and all these eligible fixed/adaptive metadata prices;H_10(0)=1+BJ and H_10(f)=1+b+B min(J,r-f)+d_10(f) for f>=1. Let K_adapt=max_f H_10(f). M_k and the CONSERVATIVE adaptive price depend only on k,not on the actual per-block C_j. Hence the exact kind9 power/eligibility/colex-singleton breakpoint procedure computes this upper-envelope maximum unchanged. The adaptive options add no new private-count breakpoints;their storage credits are the same as fixed options. Their O(E) layer calculations are polynomial(E),charged in all five algorithms. Since every kind9 fixed option remains available,pointwise d_10<=d_9 and K_adapt<=K_clip. The old complete public width/kind portfolio is also retained,so selected T cannot increase. No universal finite communication monotonicity is asserted.

During Preprocess,count f and serialize the global rare fields as before. For each coarse block,scan its temporary logical records once to count C_j,then scan it again to serialize the shortened local values and every trailing slot pad. Keep/copy an explicit block-start cursor and reset it for the second scan;advance sequential record/write cursors,without a fresh address product per local field. These are a constant number of complete O(rB) bit scans,plus O(r) O(E)-bit counters,cursor copies,bit-length tests and subtraction. E<2B bounds that work by O(rB),including all pads,copies and erasures. No block-total array persists or is available to Answer without its counted reads. Erase the logical vector and all temporary counts before setup returns.

During Answer,endpoint recovery,adjacent reuse and block-total subtraction use charged O(E)-bit current-query registers. Every actual local width and its fixed-slot address costs polynomial(E) bit work. A selected directory still has its COMPLETE D<A_5<=b^2 J,so all endpoint/local reads,bitmap scans,grouping,rank/class arithmetic,counters,addresses,memory movement and erasure remain O(J polynomial(E)),plus every full payload and client operation. Homogeneous-block outputs still cost their full emitted B+1 bits. Exact original table values,independent uniform received queries,target-independent state and unchanged reconstruction then give the same perfect correctness and COMPLETE-view privacy jointly with all six resource bounds.


## Kind11: charged local set ranks alongside the bitmap

This additional PUBLIC kind requires B>=2b. It retains EVERY kind10 option,format,price and raw/colex fallback A_5(f). It also offers a DUAL counterpart of each kind10 adaptive two-level option with coarse length h<=b^2. The new counterpart keeps that option's global fields,all fixed padded local slots and exceptional bitmap,and adds one fixed set-rank slot of h_j bits for each coarse block I_j of actual length h_j. The extra slots total exactly r bits. Thus M_dual,k=M_adapt,k+r. Eligibility is fB>=M_dual,k. Options with larger h are retained only in their previous formats. All counts,clipping and class choices have precisely the kind10 meaning.

### One complete fixed representation

Count the block's rare entries as C_j during Preprocess. Put t_j=min(C_j,h_j-C_j),with local-dense=(2C_j>h_j). The local set is the rare positions if not local-dense,and the complementary positions otherwise. Serialize its colex rank,using the complete rank/bijection/unranking proof in protocol.md,into exactly
lambda_j=ceil(log2 binom(h_j,t_j))=bit_length(binom(h_j,t_j)-1)
most-significant-first bits at the start of the block's h_j-bit slot. Fill the rest of this slot with trailing zeros. This includes lambda_j=0 for homogeneous blocks. The binomial symmetry binom(h_j,t_j)=binom(h_j,C_j) makes the width known from the charged block total. Always lambda_j<=h_j,because binom(h_j,t_j)<=2^h_j. No variable-width slot offset or free count is used.

In full,write flag1,the same b-bit f-1 header,the same clipped folded global array,the same kind10 padded local array,the same r exceptional-membership bits,the new r local-set-slot bits,the same ordinary B-bit payload stream,and end zeros. The prepadding length is
1+M_dual,k+(r-f)B<=rB+1.
All private vectors therefore have exactly rB+1 persistent bits. For flag0 the previous representation is unchanged. The slot starts at A_set+jh,where A_set=A_bitmap+r;the payload now starts at A_set+r. The short last slot has its actual h_j length and still starts at jh. Every ordinary payload continues to occupy and be read in its full B bits.

### Complete Answer branch and charged local choice

Generate the same sorted requested logical indices and process their coarse blocks increasingly. Read/reuse the same charged global endpoint fields as kind10 to obtain R_j,R_(j+1),C_j. Its single current-query endpoint register still bounds distinct global reads by min(2J,L-1). The homogeneous shortcut is exactly kind10's fully charged shortcut and still reads every requested ordinary B-bit value.

For a nonhomogeneous queried block,compute from its requested indices and the decoded C_j the EXACT metadata read count of its retained adaptive local/bitmap branch. For each nonempty requested local subblock v,charge min(ell(vg),ell(C_j)) for its local field when v>0,and charge the number of bitmap positions from its subblock start through its final requested index inclusive. Sum these quantities to obtain m_j. Computing this sum reads no private local field or bitmap:the query indices,the partition and charged C_j already determine all lengths and stops. Every grouping,counter,comparison and address operation is charged.

If lambda_j<m_j,read ALL lambda_j set-rank bits once and unrank the complete t_j-element local set by the explicit greedy binomial algorithm. These positions exist only in transient registers for this block of this query. For requested local position x=i-jh,let z be the number of decoded positions strictly below x,and let match indicate membership in the decoded set. In the locally sparse case,the rare prefix within the block is z and rare membership is match. In the locally dense case,they are x-z and not-match. Add R_j to the within-block rare prefix. If the globally rare class is ordinary (2f>r),this sum is the ordinary rank;otherwise the ordinary rank is i minus this sum. Exceptional membership is the complement of rare membership in the former case,and rare membership in the latter. Emit the known exceptional residue or read the actual full B-bit ordinary payload at the new payload base and this exact rank. Erase the decoded local set after this block. The colex bijection proves every membership and rank,so this emits precisely the original table values.

If lambda_j>=m_j,execute the COMPLETE kind10 adaptive local-prefix and bitmap branch at its original metadata addresses,with the shifted payload base. It performs exactly m_j metadata probes and uses the same rare-to-ordinary rank conversion. No set-rank bit is read. This branch retains its full correctness proof. The local decision is deterministic from charged counts and public/query information;it changes no stored format and uses no uncharged source information. In either branch the block metadata probes are at most min(lambda_j,m_j),and canonical reply order remains unchanged.

### A public upper bound valid for every rare distribution

For 0<=x<=floor(h/2),define w_h(x)=ceil(log2 binom(h,x)). Construct its least concave polygonal majorant phi_h on this integer range:take the upper hull of the points(x,w_h(x)),preserving the two endpoints. Successive slopes are nonnegative and nonincreasing. An explicit algorithm appends points in increasing x and removes the middle of the last triple whenever its preceding slope is smaller than its succeeding slope;cross multiplication uses integers. Removed points lie below the replacement chord. Repeating yields the stated concave majorant. All coordinates and values are at most h,so the hull has polynomial(E) rational description and construction when h<=b^2. In particular phi_h(0)=0.

For Q=min(J,L),u>=0 put
A_h(u)=ceil(Q*phi_h(min(u/Q,floor(h/2)))).
This is computed by locating the containing hull segment and one exact rational interpolation;no exponentiation by Q or object of Q bits is constructed. Empty/zero arguments use their limiting value0. Here Q>=1 in every nonempty coded helper. To prove the bound,pad the visited coarse-block list with fictitious zero-count blocks to Q blocks. For an actual count C_j,set x_j=min(C_j,floor(h/2)). Binomial monotonicity in the upper argument and symmetry around its midpoint imply
lambda_j=ceil(log2 binom(h_j,C_j))<=w_h(x_j)<=phi_h(x_j).
The first inequality also holds when C_j>floor(h/2),because the h-binomial maximum bounds every h_j-binomial. Moreover sum x_j<=sum C_j over queried blocks<=c. Concavity,monotonicity and Jensen's inequality now give
sum_queried lambda_j<=A_h(c).
This is a worst-case bound for EVERY distribution of rare entries;no balanced or random placement is assumed.

For this option let G_k=Top_k(H_G,2J) and D_adapt,k be its kind10 total metadata upper price,so D_adapt,k-G_k is the existing upper price for local fields plus bitmap scans. Since the block decoder costs at most both sums separately,its complete metadata price is
D_dual,k(f)=G_k+min(D_adapt,k-G_k,A_h(c)), c=min(f,r-f).
All global endpoints,local set bits,adaptive local fields and bitmap bits are counted. Its stored credit is the already defined M_adapt,k+r. It is offered only if eligible and strictly cheaper than A_5(f),alongside ALL retained kind10 options. Select the least tuple(D,stored-credit,type,h,g,a,Z),with old one-level before old fixed two-level before adaptive before dual after the first two entries. This is a fully deterministic private-count choice with no extra format bit. The header and public parameters determine it.

Put d_11(f)=min(A_5(f),all eligible retained/adaptive/dual prices),and define
H_11(0)=1+BJ,
H_11(f)=1+b+B min(J,r-f)+d_11(f) for f>=1,
K_dual(B,r,J)=max_(0<=f<=r)H_11(f).
The two servers may have completely different counts and modes;this same public maximum bounds each separately. Every component is a proved upper bound,not a claim of simultaneous attainment.

### Exact finite maximum without enumerating private counts

Use ALL kind10 public cuts:1,r+1,the bounded-colex singleton cuts,the two sets of rare-count power cuts,and ceil(M_option,k/B) for every retained or new option and every k. The new credits M_adapt,k+r are included. Clip k and all eligibility sets are constant on each resulting integer interval. Although D_dual,k(f) is not constant there,the SAME clamped-z maximization is valid for the following explicit reason.

For integer x>=0,binom(h,x)<=h^x implies w_h(x)<=x ceil(log2 h). Thus the upper hull's first slope is at most ceil(log2 h);every later slope is nonnegative and no larger. Consequently A_h(u) is nondecreasing on integer u with successive increments at most ceil(log2 h)<=b. This remains true after the midpoint truncation and outer ceiling:an integer slope bound b gives ceil(v+b)-ceil(v)=b. Hence,within a fixed clip,D_dual,k is a nondecreasing b-Lipschitz function of c,as is its minimum with the fixed adaptive price. Retained prices are constant and the ordinary list bound bW(c,J) has increments0 or b. Outside bounded-colex singleton intervals,the minimum of these functions is nondecreasing and b-Lipschitz in c. A minimum preserves both properties:for x<=y,each function lies between its value at x and that value+b(y-x),and take the minima. Singleton intervals are evaluated directly.

On the sparse-count half c=f,the payload stays BJ until f reaches r-J;thereafter it loses B per count while metadata gains at most b. Since B>=2b>b for every nontrivial coded case,the total is increasing up to z=min(floor(r/2),r-J) and decreasing afterwards. On the dense half,both c and the payload bound decrease with f. Thus each non-singleton interval attains its displayed envelope maximum at z clamped to that interval. Include H_11(0) and take the maximum. This is the EXACT maximum of the defined envelope in polynomial(E) charged public bit work. It assumes no global monotonicity across clip or eligibility jumps,and it never scans all r counts.

All retained prices/eligibilities are identical to kind10,so d_11(f)<=d_10(f) and K_dual<=K_adapt at every fixed B,r,J. The complete old width/kind portfolio also remains. Selected T therefore cannot increase;finite C can change if a different width wins. No primary exponent decrease is claimed.

### Complete charged arithmetic and unchanged six bounds

Generate the binomial coefficients for all upper arguments<=b^2 by Pascal addition into an explicit transient PUBLIC table. It contains polynomial(E) bits and costs polynomial(E) bit work,charged in Preprocess and regenerated/charged in Answer or any public price computation needing it. Table addresses,reads,writes and erasure are charged;it is neither a persistent data-dependent hint nor a free lookup oracle. All field lengths and all hull computations use integers/rational arithmetic of polynomial(E) size. All five algorithms regenerate the complete public selector,now including kind11.

During Preprocess,the local colex rank is a sum of at most h_j binomial values of at most h_j bits each,read from this charged public table. Each selected local position costs O(h+E) charged lookup/addition/counter/address work;there are at most r selected positions across all blocks. The added private work is therefore O(r(h+E)). Since h<=b^2<=E^2 and E<2B for every retained coded width,this is O(rBE)=O(nE). Sequential count scans,the extra r slot bits,all zero pads,copies and erasures are charged as well. The transient public-table generation is polynomial(E)=O(nE). Thus total P remains O(n log2 n),including the original transforms and every representation operation.

Online,a nonhomogeneous local short-set size t satisfies binom(h_j,t)>=2^t (multiply its t factors with h_j>=2t),so t<=lambda_j. Greedy unranking with the explicit binomial table,binary searches and all transient positions therefore costs O(lambda_j polynomial(E)). It is used only when lambda_j<m_j;the other branch has its original charged work. Homogeneous blocks have t=lambda_j=0 and retain the exact previous shortcut. Because a directory is selected only when its complete metadata price is below A_5<=b^2J,all these reads,unranking,grouping,rank conversions,addresses,copies and erasures cost O(J polynomial(E)),plus the original full payload/output work. No previous-query cache or preprocessing payload cache is used. Client parsing,original ring coefficients/phases and reconstruction are unchanged.

The exact n+1/server and2n+2/combined persistent-state bounds remain. The retained kind1 benchmark bounds selected T by the same n^gamma polynomial(E);K_dual>=1+BJ preserves the communication proof,and all online overhead is polynomial(E) per charged read/output. The same strict gamma<a margin absorbs these factors in T,C,U,L. Thus all six jointly declared envelopes,perfect correctness,complete-view privacy and stateless one-round algorithms continue to hold for every input length.
