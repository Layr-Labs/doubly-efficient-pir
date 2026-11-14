# Kind20: joint plan/count prefixes and bounded count headers

Integral to FINAL U83 and all six claims. Retain every kind0..19 and its fallback. This file defines base conditional metadata and its actual count-header extension as one public kind20. Every logical read,including every repetition,is charged. All integer arithmetic,addresses,temporary accesses,comparisons,copies and erasure below are charged BIT work. No cache-hit exemption is used. 

## Guard and base composition code

The ACTUAL layout has ONE helper,r=N=2^e,even e>=4,r<=E^4,B>=2b,b=e,H=min(r,2b^2),H'=min(r,4b^2). Offer every1<=g<=8,g<h<=H' satisfying(g=1 or h in[H-b,H] or[floor(H/2)-b,floor(H/2)] or{g+1}),using integers only. Offer zeta=0,and also zeta=1 if g=1. This includes every preceding choice and O(E^2)choices per width. Define ell(0)=0 and ell(z)=floor(log2 z)+1 for z>0. In the base machinery use the standard b-bit f-1 header for positive f; the final section replaces it by an actual prefix code.

For f>0,c=min(f,r-f),k=ell(c),L=ceil((r+zeta)/h),s_j=min(r,max(0,jh-zeta))for0<=j<=L,and t_j=s_(j+1)-s_j. These positive lengths partition[0,r);zeta=1 shortens only first full block by1 and adjusts last tail. Rare means ordinary iff2f>r. Let R(x)count rare positions strictly before x,and C_j=R(s_(j+1))-R(s_j). Thus0<=C_j<=t_j,sum C_j=c. To count all such vectors put C(L,0)=1,C(L,s)=0 for s>0,and C(j,s)=0 for s<0. Compute all0<=s<=c,descending j:
 C(j,s)=sum_(x=0)^min(t_j,s) C(j+1,s-x).
Partitioning by first count proves the recurrence. Every c<=r is feasible by filling consecutive blocks. Every feasible count vector has a distinct underlying bitmap,so V=C(0,c)lies in[1,2^r] and all counts have at most r+1 bits. Set G=ell(V-1)=ceil(log2 V).

Lexicographic rank starts remaining=c,rank=0. At block j add sum_(x=0)^(C_j-1)C(j+1,remaining-x),then subtract C_j from remaining. For unranking start with the stored rank and remaining=c;test x=0,...,min(t_j,remaining),subtract its completion count while rank is at least that count,and choose first interval containing rank. Subtract its x from remaining and continue. The completion intervals are disjoint and exhaust the current feasible ranks,so this is a bijection and ends with remaining=rank=0. If V=1,G=0 and the known rank0 issues no read. Compute each DP row with a sliding window:at s add C(j+1,s),and subtract C(j+1,s-t_j-1)when s>t_j. This exactly evaluates the recurrence in O(L(c+1))integer additions/subtractions;keep all rows transiently for rank/unrank.

## Base conditional representation and capacity

For each actual internal boundary0<vg<t_j put d=min(vg,t_j-vg),lo=max(0,C_j-(t_j-d)),hi=min(C_j,d). Store the rare count in the shorter interval:prefix[s_j,s_j+vg)when2vg<=t_j,including ties;otherwise suffix[s_j+vg,s_j+t_j). Its value z lies in[lo,hi],because that interval has d positions and the outside has t_j-d. The span hi-lo=min(C_j,t_j-C_j,d). Store EXACTLY z-lo in w_(j,v)=ell(hi-lo)bits. Width0 means residual0 and known value lo. There are no invented end/tail fields.

For any possible block count x define
 W_j(x)=sum_(v:0<vg<t_j)ell(min(x,t_j-x,min(vg,t_j-vg))).
Compute the attained maximum over ALL count vectors of total c by the literal max-plus DP:A(L,0)=0,A(L,s>0)=-infinity,and
 A(j,s)=max_(0<=x<=min(t_j,s))(W_j(x)+A(j+1,s-x)).
Impossible states are-infinity. Partitioning by x proves both the upper bound and attainment. Evaluate all cells0<=s<=c,including actual short tails. Put W_cap=A(0,c),M=r+b+G+W_cap. Base eligibility is fB>=M,depending only on count and geometry,not its private distribution.

Serialize flag1,b bits for f-1,the ENTIRE G-bit composition rank,ALL conditional residuals in increasing(j,v),the r exceptional-membership bits,ALL FULL B-bit ordinary values in original order,and zeros to rB+1. Its unpadded length is
 1+r+b+G+sum_j W_j(C_j)+(r-f)B<=1+M+(r-f)B<=rB+1.
Flag0 is unchanged. Scan each temporary block to obtain C_j and every local rare prefix/suffix count,then rank and write in this order;all temporary copies are erased. No unencoded pointer,mode bit or table persists.

For base decoding,read the ENTIRE composition code once,unrank all C_j,and form transient R_0=0,R_(j+1)=R_j+C_j. Regenerate every conditional width and its prefix-sum offset only from these decoded counts. With gb=1+b,lb=gb+G,the slot(j,v)begins at lb plus ALL preceding actual widths. Bitmap begins at lb+sum W_j(C_j),and payload follows r bits later. Ordinary ordinal u occupies its full B-bit field at payload+B u. All DP and offset generation is charged;old global-directory requests are not issued. Convert R(x)to ordinary prefix O(x)=R(x)if rare means ordinary,and O(x)=x-R(x)otherwise. O(0)=0,O(r)=r-f are known.

## Full-query global plan and matched bound

For EVERY original physical mask0<=q<r form and sort the ENTIRE X(q)={q xor M_e u:u in W_e},obtaining y_0<...<y_(J-1). Use one global DP,without restarting at coarse boundaries. Anchors are all coarse boundaries s_j<r,all real local boundaries s_j+vg,and r. Coarse anchors and r have planning price0. For each clip t=0,...,e,a local anchor has planning price a_x(t)=min(ell(min(vg,t_j-vg)),t).

A segment of consecutive queries y_i,...,y_l with ANY anchor x scans exactly[min(y_i,x),max(y_l+1,x)). Define d_0=0 and
 d_(l+1)=min_(0<=i<=l,x in anchors)(d_i+a_x(t)+max(y_l+1,x)-min(y_i,x)).
Break ties by least(cost,i,x),save predecessors/anchors,backtrack J to0 and reverse. Induction on last segment proves the minimum and exact tie-selected plan. All partitions and real anchors are enumerated literally;planning generates no data-memory requests.

For this SAME backtracked plan at(q,t),let b_t(q)=d_J. Let m_j count its selected local anchors in block j whose raw width ell(min(vg,t_j-vg))is STRICTLY greater than t,including repetitions,and m_t(q)=max_j m_j. Form B_t(m)=max b_t(q)over masks with m_t(q)=m,omitting empty classes. Compute
 F(h,g,c)=min_(0<=t<=e)max_(nonempty m)(B_t(m)+m floor(c/2^t)),
choose the LEAST minimizing t_star,and put D(h,g,c)=G+F. Generate every mask,clip,DP,backtrack and multiplicity with charged bit work. The arrays are public geometric computations,not stored advice;evaluate exact c,including all floor/width changes.

The full actual local take is at most both its raw width and ell(C_j). If raw width<=t its planning price covers the take. Otherwise the excess is at most max(ell(C_j)-t,0)<=floor(C_j/2^t). Indeed if ell(C_j)=t+s,s>=1,then C_j>=2^(t+s-1)>=s2^t since2^(s-1)>=s;the zero-excess case is immediate. Actual scan/local bits are consequently at most
 b_t(q)+sum_j m_j floor(C_j/2^t)<=b_t(q)+m_t(q)floor(c/2^t).
The last inequality uses sum C_j=c. Multiplicity explicitly charges repeated fields. Maximizing MATCHED(b,m)statistics proves D for every bitmap and every feasible count vector;it does not assume separate maxima are attained together. At t=ell(c),the floor term is0 and the clipped prices upper-bound every conditional field width,so this includes the full-field guarantee at each offered geometry.

## Base Answer and correctness

After full composition decoding,use the mask's plan at t_star. A coarse anchor s_j supplies O(s_j)from R_j. For a local anchor x=s_j+vg,read its ENTIRE conditional residual at the regenerated slot,add lo,and recover its rare prefix within block j:use that value for the shorter prefix,or C_j minus that value for a suffix. Add R_j and convert to O(x). This is the anchor's own block even if its assigned queries lie elsewhere. At x=r use O(r)=r-f with no local field read.

For each backtracked segment[a,b),scan its bitmap bits in increasing order,issuing ONE charged logical one-bit read at EVERY position for THIS segment,including repeats from other segments. Maintain ordinary counter z. Record z_x immediately before x,or after the scan when x=b. At each ASSIGNED query record its exceptional bit and current ordinary offset before incrementing z iff the loaded bit is ordinary. Queries assigned elsewhere are not emitted from this scan. Then O(a)=O(x)-z_x. An assigned ordinary query has ordinal O(a)+its offset;read its FULL B-bit payload. An exceptional query emits canonical2^B. Emit assigned groups once,in sorted original wire order;all counters,records,buffers and temporaries are charged and erased.

Composition ranking supplies the true coarse counts. The conditional interval and residual supply the true anchor. Induction through each scan gives z_x=O(x)-O(a)and each query's true ordinary ordinal. The backtracked segments partition all queries,so every requested logical value is returned once for every bitmap,mask and short tail. The unchanged ring/phase/coefficient reconstruction therefore recovers every DB bit. Fields of width0 use known residual0 without a bit read. Every other selected field and each repeated scan/read is charged in full.

## Base private mode and its reusable post-header program

For fixed r,J let d_19(B,f)be the retained kind19 metadata envelope. For each eligible row above use tuple(D,M,h,g,zeta,ell(h-1),Z),where Z=sum_j floor((t_j-1)/g). Choose its least tuple only if D is STRICTLY below d_19(B,f);otherwise execute the full old private choice with its ties. Call the resulting minimum d_plain(B,f);d_base below also offers a query-weighted code. Define
 H_base(0)=1+BJ,
 H_base(f)=1+b+B min(J,r-f)+d_base(B,f), 1<=f<=r.
The maximum over EVERY f is the base per-server guarantee. Every earlier geometry remains included with zeta=0;its prices and header feasibility remain available,so the expanded private minimum cannot worsen any previous guarantee. All eligible count boundaries,all exact composition widths and all clip changes are included,not sampled.

The retained fixed-count metadata programs used in this private chain have following direct property of their supplied formulas. Once count f and a geometry/format are chosen,all positions,count fields,bitmaps,colex ranks,residual widths and their metadata charges depend on r,J,f and those choices;the ordinary payload values do not enter them. Their width argument B enters private budget/choice conditions and the full ordinary payload stride. Each supplied size guard proves its count-inclusive metadata size M_base<=fB;list/colex fallback is at most b+c b<=2fb<=fB. Each post-header scan/search/rank induction recovers an ordinary ordinal independently of its payload width. Thus one may use an integer x>=2b ONLY in all their metadata-choice/eligibility formulas,keep exception2^B and full actual B-bit ordinary payloads,and obtain metadata size<=fx and post-header metadata bound d_base(x,f). Every provided post-header instruction remains charged. No public layout,ring,chunk or query parameter is recomputed at x.

## Additional query-weighted composition format

Retain d_plain and its entire program above. Also offer g=1,h in[max(2,floor(H/2)),H'],zeta in{0,1},using same s_j,t_j,conditional fields,bitmap and payload. For EACH original mask q compute the literal global plan above at clip t=e,with its stated ties. This is a fixed full-field plan. Let A_q be its sum of bitmap interval lengths,including repetitions,and m_(j,w)(q)count its selected local anchors in block j of raw width w=ell(min(vg,t_j-vg)),again including repetitions. For every possible block count x define
 v_(j,q)(x)=sum_w m_(j,w)(q)min(w,ell(min(x,t_j-x))).
The identity ell(min(x,t_j-x,d))=min(ell(d),ell(min(x,t_j-x)))shows that for a count vector C the plan's ACTUAL conditional-field plus bitmap reads equal
 R_q(C)=A_q+sum_j v_(j,q)(C_j).
Every selected field/bitmap read remains charged;these are lengths,not cached requests.

For each q compute exact positive integers
 Z_q=product_j(sum_(x=0)^t_j 2^v_(j,q)(x)), K_q=ell(Z_q-1).
Put K_max=max_q K_q and D_w=e+max_q(A_q+K_q). Each block's sum is strictly greater than2^(max_x v_(j,q)(x)):the two distinct endpoint counts0,t_j have value0. Thus K_q>sum_j max_x v_(j,q)(x). For EVERY Cartesian count vector C,without a sum constraint,assign length
 l_q(C)=K_q-sum_j v_(j,q)(C_j)>=1.
Its Kraft sum is exactly Z_q/2^K_q<=1. Using all Cartesian vectors is conservative;the actually serialized vector still sums to the known c.

Here is an explicit polynomial encoder/decoder for this exponentially large code. Fix q and define suffix counts N(L,0)=1,N(L,s!=0)=0,N(j,s<0)=0 and
 N(j,s)=sum_(x=0)^t_j N(j+1,s-v_(j,q)(x)).
Compute all costs0<=s<=sum_j max_x v_(j,q)(x). Partitioning by x proves that N(j,s)counts precisely the suffix vectors of cost s. Sort nonempty cost classes by decreasing s,so lengths K_q-s increase. Within a class order vectors lexicographically. Assign its N(0,s)consecutive canonical code integers:first class starts at0;after a class with first integer a,count n and length l,next class of length l' starts at(a+n)2^(l'-l). Lexicographic rank is obtained by adding N(j+1,remainingcost-v_(j,q)(x))for every skipped smaller x at each coordinate,then subtracting the chosen coordinate cost. Unranking tests these same completion intervals in increasing x. The intervals partition all valid ranks,so induction proves exact inverse decoding.

Canonical validity follows directly from Kraft:each preceding dyadic interval has length an integer multiple of the current dyadic grid,and the total occupied length plus new interval is at most1. Thus every integer fits its length and all word intervals are disjoint,so no word prefixes another. Serialize most-significant first. Decode by reading ONE actual bit at a time,updating its prefix integer. At each class length test whether that integer lies in the class's stored canonical integer interval;on a hit unrank its offset within the interval using N. Valid codewords terminate after exactly l_q(C)charged bits and recover C. There is no explicit vector table,trie with exponentially many leaves,code-length field or uncharged search.

Preprocess computes C and chooses the LEAST q_star maximizing R_q(C)over ALL original masks. This is a DB-dependent,target-independent choice. Serialize flag1,b-bit f-1,e bits for q_star,the real l_(q_star)(C)-bit codeword,all conditional residuals in same order as before,the r-bit bitmap,full actual B-bit ordinary payloads,and zeros. Define
 M_w=r+b+e+K_max+W_cap(h,1,c).
Offer this row only if fB>=M_w. Since l<=K_max,this bounds count-inclusive metadata for EVERY vector of total c and proves state length rB+1. Choose the least(D_w,M_w,h,zeta,K_max)eligible weighted row only if D_w<d_plain(B,f);otherwise execute d_plain with its ties. The resulting price is d_base(B,f).

Answer reads the real e-bit q_star and decodes the real vector code. Its endpoint supplies actual conditional-field base;regenerate every width,offset and coarse prefix from C as above. The received mask p executes its OWN full-field plan at clip e,using same anchor and ordinal induction and full payload reads. By the encoder's maximization,R_p(C)<=R_(q_star)(C),so all post-count metadata probes are at most
 e+l_(q_star)(C)+R_p(C)<=e+K_(q_star)+A_(q_star)<=D_w.
No old composition-rank parser is run in this format. Every repeated field,scan and payload read is issued and charged. The count-header replacement below shifts this entire post-header program by its real header-length change,including q_star and every code bit. Its budget x is used only in the guard f x>=M_w;the code and ordinal program are independent of actual payload width.

All mask plans,histograms,powers,products,cost DPs,canonical intervals,ranks,addresses,comparisons,temporary accesses,copies and erasure are charged. Here total local cost<=eJ,each count N<=product_j(t_j+1)<=2^r,and K_q<=r+eJ. The displayed DPs and all mask/geometry/count/width scans are polynomial(E)under same guards,within the conservative E^42 allowance. No new persistent advice is kept. Correctness,all six joint bounds and complete-view privacy follow from same charged-work and target-independent setup arguments.

## Prefix-coded stored plans,including one inferred count

Retain every preceding format. On the SAME weighted family offer types tau=0,1;type1 requires at least two coarse blocks. Type0 encodes the full vector above. For type1,put z_(j,q)=sum_(x=0)^t_j 2^v_(j,q)(x) and m_(j,q)=max_x v_(j,q)(x). Omit the block d_q maximizing the EXACT rational z_(j,q)/2^m_(j,q);ties use the lexicographically smallest(t_j,m_(j,1)(q),...,m_(j,e+1)(q)),then the earliest actual block. Unused histogram entries are zero. Let I_q contain all blocks for type0 and all except d_q for type1. Put m_q=0 for type0 and m_(d_q,q)for type1,and
 Z'_q=product_(j in I_q)z_(j,q), K'_q=ell(Z'_q-1),
 p_q=A_q+K'_q+m_q, D_tau=ell((sum_(q=0)^(r-1)2^p_q)-1),
 Q_q=D_tau-p_q, L_tau=D_tau-min_q(A_q+m_q).
Every I_q is nonempty. The endpoint argument above proves K'_q>sum_(j in I_q)max_x v_(j,q)(x). There are r>=16 positive price terms,so Q_q>=1;their Kraft sum is at most1. Build their actual canonical code in(length,q)order and transient binary trie. 

Choose the SAME least q_star maximizing the ORIGINAL full R_q(C). Serialize its real Q_(q_star)-bit prefix,followed by the weighted Cartesian code for(C_j:j in I_(q_star))in actual block order. That code uses preceding suffix-cost DP and canonical batches with the omitted coordinate deleted and K'_q in place of K_q. Its length is
 G=K'_(q_star)-sum_(j in I_(q_star))v_(j,q_star)(C_j)>=1.
For type1,decode those actual remaining counts and infer C_(d_q)=c-sum_(j in I_q)C_j. Check0<=C_(d_q)<=t_(d_q). The original total c=min(f,r-f)is already known from f. The Cartesian code deliberately includes unused words yielding invalid inferred counts;valid serialized states always pass.  Read the real q word and real reduced-vector word bit by bit until their actual endpoints;the fixed-e mask and old full-vector parsers are not run. All later conditional fields,bitmap and payload start at those actual endpoints. 

The paired prefix/vector length is
 Q_(q_star)+G=D_tau-R_(q_star)(C)+v_(d_q,q_star)(C_(d_q))-m_(q_star)
for type1,and D_tau-R_(q_star)(C)for type0. Hence it is at most L_tau. For a received mask p,original full-field plan still has R_p(C)<=R_(q_star)(C),so post-count metadata probes are at most D_tau in both types. Put M_tau=r+b+L_tau+W_cap(h,1,c). This bounds count-inclusive metadata and proves state length rB+1 whenever fB>=M_tau. Offer the least(D_tau,M_tau,h,zeta)eligible row of type0 only for strict improvement over preceding base price;then offer type1 by same strict rule,otherwise retain the previous format and ties. Use that final minimum as d_base throughout the unchanged count-header selector. Only the metadata guard uses its virtual budget x;the payload and ring keep actual B. The public omission and target-independent stored q_star preserve privacy. All products,ratio comparisons,cost DPs,canonical words,addresses,temporary accesses,copies and erasure are regenerated and charged within the conservative E^42 allowance;deleting a coordinate does not increase any DP dimension.

## One joint prefix for the plan and reduced vector

Retain both preceding types and their parsers. Also offer a JOINT option on same type1 geometries,using the SAME public omitted block d_q,remaining order I_q,m_q,Z'_q,and original full-R maximizer q_star. Put
 Z_J=sum_(q=0)^(r-1)2^(A_q+m_q)Z'_q, D_J=ell(Z_J-1),
 L_J=D_J-min_q(A_q+m_q), M_J=r+b+L_J+W_cap(h,1,c).
This uses exact unrounded products;Z'_q<=2^K'_q proves D_J<=D_1. The paired labels are(q,C_I),with NO sum restriction on C_I. Give each label cost
 s(q,C_I)=A_q+m_q+sum_(j in I_q)v_(j,q)(C_j)
and word length D_J-s. Its Kraft mass is Z_J/2^D_J<=1. Every length is positive:each remaining Cartesian codebook contains at least two vectors,so Z_J exceeds each individual2^s.

Here is a uniform actual code. Regenerate each q's remaining-coordinate suffix DP N_q(j,u)by preceding recurrence. The number of paired labels of cost s is
 n(s)=sum_q N_q(0,s-A_q-m_q),
with negative costs giving0. Process nonempty classes in decreasing s,increasing length D_J-s,and assign consecutive canonical integers by same batch construction proved above. Within a class order first by increasing q,then lexicographically by remaining counts. To rank,add N_p(0,s-A_p-m_p)for every p<q,then preceding remaining-vector lexicographic DP rank. To unrank,subtract these q-sized intervals in order to identify q,then run that q's suffix unrank at cost s-A_q-m_q. These intervals give inverse ranking without enumerating leaves.

Serialize ONE real joint word after flag/count,in place of BOTH stored q and vector words;all conditional fields,bitmap and full B-bit payloads follow its actual endpoint. Answer reads one actual bit at a time,tests the canonical cost-class interval at its length,and on a hit unpacks q and remaining counts as just specified. It infers the omitted count from c and checks its range. Neither old prefix parser runs. For honest C the joint word has length
 D_J-R_(q_star)(C)+v_(d_q,q_star)(C_(d_q))-m_(q_star).
Thus its length is at most L_J,and its length plus R_p(C)is at most D_J for EVERY received p. The exact state/ordinal/physical-read/privacy arguments above apply with M_J and the ONE actual endpoint. Offer the least(D_J,M_J,h,zeta)eligible joint row only for strict improvement over the previous d_base;the guard is f x>=M_J with unchanged actual B-bit payload/ring. All old rows/ties remain fallback.

All n(s),q intervals and suffix counts have polynomial(E)size:remaining cost<=eJ,each count<=2^r,and there are only r original q. All DP,canonical/rank,address,temporary-access,comparison,copy and erasure work is regenerated and charged within E^42;no leaf table or advice persists. The preceding six-resource/privacy proofs apply.

## Actual public count-header extension

For each actual width B offer delta in{0,1,2}with x=B-delta>=2b. Put L_code=b+delta. For EVERY positive f compute public integer price
 p_f=B min(J,r-f)+d_base(x,f).
Find the LEAST integer K_code in[max_f p_f+1,max_f p_f+b]such that,with ell_f=min(L_code,K_code-p_f),
 sum_(f=1)^r 2^(L_code-ell_f)<=2^L_code.                    (K)
All lengths are positive. The upper endpoint is feasible since all lengths there are at least b and r=2^b. Feasibility is monotone,so integer binary search suffices. Powers in(K)have exponents at most L_code,not p_f. All integers and the entire price/length table are regenerated with charged bit work.

Sort f by(ell_f,f). The first code integer is0 at its length. Each next integer is(previous integer+1)shifted left by the increase in length. Serialize most-significant first. Validity is the canonical dyadic-interval argument just proved. A transient binary trie built from these words decodes valid f by reading ONE actual bit at a time until its leaf,using exactly ell_f<=L_code reads. No unused-string robustness is assumed. Conversely any prefix code with lengths<=L_code and lengths+p_f<=K must have lengths<=min(L_code,K-p_f);its disjoint dyadic intervals have total length at most1,so its Kraft inequality forces(K). Hence this is exact minimax price for the stated public prices and length cap.

For positive f the ACTUAL state is flag1,this codeword,then the chosen base format's post-header metadata and FULL actual B-bit ordinary payloads,then zeros to rB+1. Choose that base private format using x. Its unpadded length excluding flag is at most
 M_base+(ell_f-b)+(r-f)B<=f(B-delta)+delta+(r-f)B
 =rB-(f-1)delta<=rB.
So every valid input fits,including the fallback and f=1. Flag0 remains flag0 followed by the direct actual B-bit records. No extra mode bit,pointer or public-code table persists.

Actual Answer reads flag once. If1 it decodes the real canonical codeword to f,then initializes the post-header program just specified with that f,actual B,and header end1+ell_f. Every post-header address from the base formula uses its physical base shifted by ell_f-b;ordinary stride is actual B. In particular new conditional format uses gb=1+ell_f,lb=gb+G and its full widths/bitmap/payload as above. No old b-bit count parser is executed. Each subsequent full or repeated field/bitmap/payload read is issued at its actual address and charged. This is a different serialized representation and count decoder,not an exemption for replayed logical reads. The same post-header ordinal induction proves correctness.

For this delta,positive-count reads are at most1+ell_f+p_f<=1+K_code. Set
 K_delta=max(1+BJ,1+K_code),
 K_foldlocal(B,r,J)=min_(allowed delta)K_delta,
using the LEAST minimizing delta. Delta0 reproduces the entire base scheme:there are r=2^b positive counts with lengths<=b,so(K)forces all lengths exactly b;canonical f-order gives f-1. Thus every preceding guarantee is retained. Offer public kind20 after kind19 with T=2K_foldlocal+d_raw,C=2(B+1)J+d_raw+2e and unchanged exact state lengths in the retained lexicographic(T,C,Ssum,kind,B)selector. All five algorithms regenerate same public B,delta,codebook and parameters. Original masks,labels,phases,wire order and dummy queries are unchanged. K_foldlocal>=1+BJ preserves the strict payload pruning arguments. The codebook and all parameter generation are transient,charged and erased.

## All six resources and complete-view privacy

Each state is rB+1;the unchanged RAW suffix gives Smax<=n+1,Ssum<=2n+2. There are O(E^2)geometries/width,three delta choices,O(E)clips,and r masks/counts. The literal global DP uses at most J^2predecessor pairs and r+1anchors;capacity/rank/unrank and the weighted-cost DPs have polynomial(E)cells and bit lengths as proved. Charging EVERY bit operation,address,temporary access,comparison,copy and erasure gives conservative O(E^42)guarded work under r,J<=E^4,B<=4E^2. Add the retained serialization/transform charges. Fixed E-powers are O(nE),and same strict gamma<a certificate absorbs online logarithmic factors. Jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n). No extra persistent advice exists.

Setup is deterministic and target independent. Count codewords depend on the fixed DB count;the codebook and all choices are public computations. Each server still receives same uniform original mask distribution. Its deterministic view,including every code/DP generation,decoded value,temporary access,full/repeated logical read,reply and erasure,depends only on that received mask,public n and target-independent setup. Its distribution is therefore exactly target independent. The client is stateless,the protocol is one-round,and there are exactly two physical servers.
