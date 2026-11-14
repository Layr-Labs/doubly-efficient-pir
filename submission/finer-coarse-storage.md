# Kind20: shifted coarse blocks and bounded count headers

Integral to FINAL U79 and all six claims. Retain every complete kind0..19 and its fallback. This file defines base conditional metadata and its actual count-header extension as one public kind20. Every logical read,including every repetition,is charged. All integer arithmetic,addresses,temporary accesses,comparisons,copies and erasure below are charged BIT work. No cache-hit exemption is used. The exact primary rational a is unchanged.

## Guard and base composition code

The ACTUAL layout has ONE helper,r=N=2^e,even e>=4,r<=E^4,B>=2b,b=e,H=min(r,2b^2),H'=min(r,4b^2). Offer every1<=g<=8,g<h<=H' satisfying(g=1 or h in[H-b,H] or[floor(H/2)-b,floor(H/2)] or{g+1}),using integers only. Offer zeta=0,and also zeta=1 if g=1. This includes every preceding choice and O(E^2)choices per width. Define ell(0)=0 and ell(z)=floor(log2 z)+1 for z>0. In the base machinery use the standard b-bit f-1 header for positive f; the final section replaces it by an actual prefix code.

For f>0,c=min(f,r-f),k=ell(c),L=ceil((r+zeta)/h),s_j=min(r,max(0,jh-zeta))for0<=j<=L,and t_j=s_(j+1)-s_j. These positive lengths partition[0,r);zeta=1 shortens only the first full block by1 and adjusts the last tail. Rare means ordinary iff2f>r. Let R(x)count rare positions strictly before x,and C_j=R(s_(j+1))-R(s_j). Thus0<=C_j<=t_j,sum C_j=c. To count all such vectors put C(L,0)=1,C(L,s)=0 for s>0,and C(j,s)=0 for s<0. Compute all0<=s<=c,descending j:
 C(j,s)=sum_(x=0)^min(t_j,s) C(j+1,s-x).
Partitioning by the first count proves the recurrence. Every c<=r is feasible by filling consecutive blocks. Every feasible count vector has a distinct underlying bitmap,so V=C(0,c)lies in[1,2^r] and all counts have at most r+1 bits. Set G=ell(V-1)=ceil(log2 V).

Lexicographic rank starts remaining=c,rank=0. At block j add sum_(x=0)^(C_j-1)C(j+1,remaining-x),then subtract C_j from remaining. For unranking start with the stored rank and remaining=c;test x=0,...,min(t_j,remaining),subtract its completion count while rank is at least that count,and choose the first interval containing rank. Subtract its x from remaining and continue. The completion intervals are disjoint and exhaust the current feasible ranks,so this is a bijection and ends with remaining=rank=0. If V=1,G=0 and the known rank0 issues no read. Compute each DP row with a sliding window:at s add C(j+1,s),and subtract C(j+1,s-t_j-1)when s>t_j. This exactly evaluates the recurrence in O(L(c+1))integer additions/subtractions;keep all rows transiently for rank/unrank.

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
Break ties by least(cost,i,x),save predecessors/anchors,backtrack J to0 and reverse. Induction on the last segment proves the minimum and exact tie-selected plan. All partitions and real anchors are enumerated literally;planning generates no data-memory requests.

For this SAME backtracked plan at(q,t),let b_t(q)=d_J. Let m_j count its selected local anchors in block j whose raw width ell(min(vg,t_j-vg))is STRICTLY greater than t,including repetitions,and m_t(q)=max_j m_j. Form B_t(m)=max b_t(q)over masks with m_t(q)=m,omitting empty classes. Compute
 F(h,g,c)=min_(0<=t<=e)max_(nonempty m)(B_t(m)+m floor(c/2^t)),
choose the LEAST minimizing t_star,and put D(h,g,c)=G+F. Generate every mask,clip,DP,backtrack and multiplicity with charged bit work. The arrays are public geometric computations,not stored advice;evaluate exact c,including all floor/width changes.

The full actual local take is at most both its raw width and ell(C_j). If raw width<=t its planning price covers the take. Otherwise the excess is at most max(ell(C_j)-t,0)<=floor(C_j/2^t). Indeed if ell(C_j)=t+s,s>=1,then C_j>=2^(t+s-1)>=s2^t since2^(s-1)>=s;the zero-excess case is immediate. Actual scan/local bits are consequently at most
 b_t(q)+sum_j m_j floor(C_j/2^t)<=b_t(q)+m_t(q)floor(c/2^t).
The last inequality uses sum C_j=c. Multiplicity explicitly charges repeated fields. Maximizing MATCHED(b,m)statistics proves D for every bitmap and every feasible count vector;it does not assume separate maxima are attained together. At t=ell(c),the floor term is0 and the clipped prices upper-bound every conditional field width,so this includes the complete full-field guarantee at each offered geometry.

## Base Answer and correctness

After full composition decoding,use the mask's plan at t_star. A coarse anchor s_j supplies O(s_j)from R_j. For a local anchor x=s_j+vg,read its ENTIRE conditional residual at the regenerated slot,add lo,and recover its rare prefix within block j:use that value for the shorter prefix,or C_j minus that value for a suffix. Add R_j and convert to O(x). This is the anchor's own block even if its assigned queries lie elsewhere. At x=r use O(r)=r-f with no local field read.

For each backtracked segment[a,b),scan its bitmap bits in increasing order,issuing ONE charged logical one-bit read at EVERY position for THIS segment,including repeats from other segments. Maintain ordinary counter z. Record z_x immediately before x,or after the scan when x=b. At each ASSIGNED query record its exceptional bit and current ordinary offset before incrementing z iff the loaded bit is ordinary. Queries assigned elsewhere are not emitted from this scan. Then O(a)=O(x)-z_x. An assigned ordinary query has ordinal O(a)+its offset;read its FULL B-bit payload. An exceptional query emits canonical2^B. Emit assigned groups once,in sorted original wire order;all counters,records,buffers and temporaries are charged and erased.

Composition ranking supplies the true coarse counts. The conditional interval and residual supply the true anchor. Induction through each scan gives z_x=O(x)-O(a)and each query's true ordinary ordinal. The backtracked segments partition all queries,so every requested logical value is returned once for every bitmap,mask and short tail. The unchanged ring/phase/coefficient reconstruction therefore recovers every DB bit. Fields of width0 use known residual0 without a bit read. Every other selected field and each repeated scan/read is charged in full.

## Base private mode and its reusable post-header program

For fixed r,J let d_19(B,f)be the COMPLETE retained kind19 metadata envelope. For each eligible row above use tuple(D,M,h,g,zeta,ell(h-1),Z),where Z=sum_j floor((t_j-1)/g). Choose its least tuple only if D is STRICTLY below d_19(B,f);otherwise execute the full old private choice with its ties. Call the resulting minimum d_base(B,f). Define
 H_base(0)=1+BJ,
 H_base(f)=1+b+B min(J,r-f)+d_base(B,f), 1<=f<=r.
The maximum over EVERY f is the base per-server guarantee. Every earlier geometry remains included with zeta=0;its prices and header feasibility remain available,so the expanded private minimum cannot worsen any previous guarantee. All eligible count boundaries,all exact composition widths and all clip changes are included,not sampled.

The retained fixed-count metadata programs used in this private chain have the following direct property of their supplied formulas. Once count f and a geometry/format are chosen,all positions,count fields,bitmaps,colex ranks,residual widths and their metadata charges depend on r,J,f and those choices;the ordinary payload values do not enter them. Their width argument B enters private budget/choice conditions and the full ordinary payload stride. Each supplied size guard proves its count-inclusive metadata size M_base<=fB;list/colex fallback is at most b+c b<=2fb<=fB. Each post-header scan/search/rank induction recovers an ordinary ordinal independently of its payload width. Thus one may use an integer x>=2b ONLY in all their metadata-choice/eligibility formulas,keep exception2^B and full actual B-bit ordinary payloads,and obtain metadata size<=fx and post-header metadata bound d_base(x,f). Every provided post-header instruction remains charged. No public layout,ring,chunk or query parameter is recomputed at x.

## Actual public count-header extension

For each actual width B offer delta in{0,1,2}with x=B-delta>=2b. Put L_code=b+delta. For EVERY positive f compute the public integer price
 p_f=B min(J,r-f)+d_base(x,f).
Find the LEAST integer K_code in[max_f p_f+1,max_f p_f+b]such that,with ell_f=min(L_code,K_code-p_f),
 sum_(f=1)^r 2^(L_code-ell_f)<=2^L_code.                    (K)
All lengths are positive. The upper endpoint is feasible since all lengths there are at least b and r=2^b. Feasibility is monotone,so integer binary search suffices. Powers in(K)have exponents at most L_code,not p_f. All integers and the entire price/length table are regenerated with charged bit work.

Sort f by(ell_f,f). The first code integer is0 at its length. Each next integer is(previous integer+1)shifted left by the increase in length. Serialize most-significant first. To prove validity,previous dyadic interval lengths are integer multiples of the current2^(-ell_f),and their cumulative sum plus the next interval is at most1 by(K). Thus the assigned integer fits its length;the intervals are disjoint and no word prefixes another. A transient binary trie built from these words decodes valid f by reading ONE actual bit at a time until its leaf,using exactly ell_f<=L_code reads. No unused-string robustness is assumed. Conversely any prefix code with lengths<=L_code and lengths+p_f<=K must have lengths<=min(L_code,K-p_f);its disjoint dyadic intervals have total length at most1,so its Kraft inequality forces(K). Hence this is the exact minimax price for the stated public prices and length cap.

For positive f the ACTUAL state is flag1,this codeword,then the complete chosen base format's post-header metadata and FULL actual B-bit ordinary payloads,then zeros to rB+1. Choose that base private format using x. Its unpadded length excluding flag is at most
 M_base+(ell_f-b)+(r-f)B<=f(B-delta)+delta+(r-f)B
 =rB-(f-1)delta<=rB.
So every valid input fits,including the fallback and f=1. Flag0 remains flag0 followed by the direct actual B-bit records. No extra mode bit,pointer or public-code table persists.

Actual Answer reads flag once. If1 it decodes the real canonical codeword to f,then initializes the complete post-header program just specified with that f,actual B,and header end1+ell_f. Every post-header address from the base formula uses its physical base shifted by ell_f-b;ordinary stride is actual B. In particular the new conditional format uses gb=1+ell_f,lb=gb+G and its full widths/bitmap/payload as above. No old b-bit count parser is executed. Each subsequent full or repeated field/bitmap/payload read is issued at its actual address and charged. This is a different serialized representation and count decoder,not an exemption for replayed logical reads. The same post-header ordinal induction proves correctness.

For this delta,positive-count reads are at most1+ell_f+p_f<=1+K_code. Set
 K_delta=max(1+BJ,1+K_code),
 K_foldlocal(B,r,J)=min_(allowed delta)K_delta,
using the LEAST minimizing delta. Delta0 reproduces the entire base scheme:there are r=2^b positive counts with lengths<=b,so(K)forces all lengths exactly b;canonical f-order gives f-1. Thus every preceding guarantee is retained. Offer public kind20 after kind19 with T=2K_foldlocal+d_raw,C=2(B+1)J+d_raw+2e and unchanged exact state lengths in the retained lexicographic(T,C,Ssum,kind,B)selector. All five algorithms regenerate the same public B,delta,codebook and parameters. Original masks,labels,phases,wire order and dummy queries are unchanged. K_foldlocal>=1+BJ preserves the strict payload pruning arguments. The codebook and all parameter generation are transient,fully charged and erased.

## All six resources and complete-view privacy

Both base and actual-header inequalities prove exact array length rB+1. With the unchanged server0 RAW suffix,Smax<=n+1,Ssum<=2n+2. No second persistent copy,count table,trie,plan or DB hint exists. For each width there are O(E^2)geometries including both zeta values,three delta choices,O(E)clips,r masks and r counts. The literal global DP has at most J^2predecessor pairs and r+1anchors;capacity/rank/unrank DPs have polynomial(r)cells and r+1-bit integers. Prefix-code tables have r words of length<=b+2;sorting,trie construction and integer(K)tests are polynomial(E)under r,J<=E^4,B<=4E^2. Counting EVERY parameter computation,comparison,address,temporary bit access,copy and erasure gives a conservative O(E^42)guarded bit-work bound. The unchanged serialization/transform charges apply. Every fixed E-power is O(nE)for n>2^(E-1),and the same strict gamma<a certificate absorbs all fixed online logarithmic factors. Jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the same exact rational a.

Setup is deterministic and target independent. Count codewords depend on the fixed DB count;the codebook and all choices are public computations. Each server still receives the same uniform original mask distribution. Its COMPLETE deterministic view,including every code/DP generation,decoded value,temporary access,full/repeated logical read,reply and erasure,depends only on that received mask,public n and target-independent setup. Its distribution is therefore exactly target independent. The client is stateless,the protocol is one-round,and there are exactly two physical servers.
