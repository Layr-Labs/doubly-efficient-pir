# Kind20: finer coarse partitions and conditional storage

This file is integral to FINAL U74 and all six claims. Retain ALL complete kinds0..19,including every format,guard,price,algorithm and fallback. The new kind20 retains the complete coarse composition code below,stores conditional-width folded local residuals and uses one global scan program;earlier acceptance is not a proof premise. Every actual logical probe,including every repeat,is charged. The primary exact rational a is unchanged.

## Guard and exact count-vector code

Use these actual-layout guards and coarse family:the ACTUAL layout has ONE helper,r=N=2^e,even e>=4,r<=E^4,B>=2b,H=min(r,2b^2),2<=g<=8,g<h<=H,and h belongs to[H-b,H] or[floor(H/2)-b,floor(H/2)] or{g+1},using integers only. For f>0 put c=min(f,r-f),k=ell(c),L=ceil(r/h). Rare means ordinary iff2f>r. Block j has length t_j=min(h,r-jh). Write R(x) for the rare count strictly before x. The complete coarse count vector v has0<=v_j<=t_j and sum v_j=c,including the actual last short or full block.

Define C(j,s) as the number of feasible vectors for blocks j,...,L-1 of total s. For all s<0 use0;C(L,0)=1 and C(L,s)=0 for s>0. Compute,for j=L-1,...,0 and0<=s<=c,
 C(j,s)=sum_(x=0)^min(t_j,s) C(j+1,s-x).
This recurrence is exhaustive:partition vectors by their first count x. Let V=C(0,c)>0. Every0<=c<=r has a feasible vector by filling consecutive blocks. Each vector has at least one distinct underlying rare bitmap,so V<=2^r and all these integers have at most r+1 bits. Put G_comp(h,c)=ell(V-1),with ell(0)=0. This is exactly ceil(log2 V),including V=1.

Store the lexicographic rank of v,in exactly G_comp bits,as follows. Start remaining=c,rank=0. At block j,add sum_(x=0)^(v_j-1) C(j+1,remaining-x) to rank,then replace remaining by remaining-v_j. The empty sum is0. Every skipped possible first coordinate contributes exactly its number of completions,so induction gives the exact lexicographic rank in0,...,V-1. 

To decode rank,at block j test x=0,...,min(t_j,remaining) in increasing order. If rank<C(j+1,remaining-x),choose this x as v_j and subtract x from remaining. Otherwise subtract that many completions from rank and continue. The current rank lies in the disjoint union of those completion intervals,so a choice always exists;induction ends with remaining=rank=0 and the original unique vector.  For V=1 the rank is the known integer0 and issues no bit read. 

For a polynomial implementation of the stated recurrence,compute each row by a sliding sum:initialize window0 and at s add C(j+1,s),subtract C(j+1,s-t_j-1) when s>t_j,then set C(j,s)=window. This is exactly the displayed recurrence,with O(L(c+1)) integer additions/subtractions. Keep all rows transiently for rank/unrank. All integer arithmetic,comparisons,addresses,temporary accesses,copies and erasure are charged;no unit-cost large integer or encoding lemma is assumed.

## Complete fixed representation and setup

Retain the bitmap and full ordinary payloads. For each actual block j write C_j=v_j for its rare total. At each real local boundary0<vg<t_j,put d=min(vg,t_j-vg),lo=max(0,C_j-(t_j-d)),hi=min(C_j,d). The rare count v_local in the shorter interval lies in[lo,hi]:inside it has at most d positions and C_j rare bits;outside it has at most t_j-d positions. If2vg>t_j use the suffix[jh+vg,jh+t_j);otherwise use the prefix[jh,jh+vg),including midpoint ties. Store EXACTLY v_local-lo in w_(j,v)=ell(hi-lo)=ell(min(C_j,t_j-C_j,d)) bits. This is sufficient since0<=v_local-lo<=hi-lo;zero width means residual0 and count lo. No tail/end field is invented. These widths depend only on the coarse vector already encoded by the complete composition rank.

For block j and possible count x,define W_j(x)=sum_(v:0<vg<t_j)ell(min(x,t_j-x,min(vg,t_j-vg))). The actual local size is W_actual=sum_j W_j(C_j). Define the exact maximum W_cap(h,g,c) over feasible coarse vectors of total c by elementary max-plus DP:
 A(L,0)=0;A(L,s)=-infinity for s!=0;
 A(j,s)=max_(0<=x<=min(t_j,s))(W_j(x)+A(j+1,s-x)).
Use-infinity for impossible states. Set W_cap=A(0,c). Partitioning vectors by first count proves this recurrence and its attained maximum. Every c has a feasible vector as proved above. Compute all cells literally for0<=s<=c,including actual tails;all work is charged. Let M_fold=r+b+G_comp+W_cap. Eligibility is fB>=M_fold,depending only on f and geometry,not the private count distribution.

Serialize flag1,b bits for f-1,the FULL G_comp-bit composition rank,ALL conditional residual fields in increasing(j,v),r exceptional bits,all FULL B-bit ordinary payloads in original order,and zeros to rB+1. Unpadded length is1+r+b+G_comp+W_actual+(r-f)B<=1+M_fold+(r-f)B<=rB+1. Flag0 is unchanged. The charged count determines the chosen geometry and the composition code length. Only after decoding that FULL code,regenerate all conditional widths and literal prefix-sum offsets;no extra pointer or mode bit exists. With gb=1+b,lb=gb+G_comp,slot(j,v) starts at lb plus ALL preceding actual widths. Bitmap starts at lb+W_actual,payload at lb+W_actual+r;ordinary rank u uses payload base+Bu.

Preprocess counts f,regenerates the stated private choice,and scans the temporary table to obtain all C_j and local prefix/suffix counts. Rank C,serialize every residual,bitmap,payload and pad,and erase all temporaries. Eligibility bounds serialized bits by O(rB);sequential serialization/counters/addresses cost O(rB) as retained. Both count DPs,widths and rank/unrank have additional polynomial(E) guarded BIT work,charged in P. No unencoded table or extra hint persists.

## Full charged directory load and exact prefixes

After the charged flag/count read,compute C,V and G_comp from the known r,h,c. Load the COMPLETE composition rank ONCE,charging all G_comp logical bits. Unrank the vector by the full algorithm above. Form transient prefixes R_0=0 and R_(j+1)=R_j+v_j;then R_j=R(min(jh,r)),and total rare count is c. Write C_j=R_(j+1)-R_j=v_j for the decoded rare total of block j,including the actual last tail. Convert a prefix at x to the ordinary count O(x):it equals R(x) when rare means ordinary,and otherwise x-R(x). Also O(0)=0 and O(r)=r-f. Every DP cell,prefix,comparison,address,copy and erasure is charged bit work. No old global/difference-field request is issued or exempted as a cache hit.

## One global anchored-segment dynamic program

For EVERY original physical mask0<=q<r,form and sort the ENTIRE query X(q)={q xor M_e u:u in W_e},as y_0<...<y_(J-1). Use ONE dynamic program on this whole list;do not restart it at coarse boundaries. Every coarse prefix O(jh) is available from the already charged composition code,including the actual final prefix O(r).

The allowed anchor set A consists of every coarse boundary jh<r,EVERY stored local boundary jh+vg<min(r,(j+1)h),and r. A coarse anchor or r has price0. For each auxiliary clip t=0,...,e,a local anchor x=jh+vg has PLANNING price a_x(t)=min(ell(min(vg,t_j-vg)),t). These are planning prices,not assumed actual read lengths. An anchor may lie in a different block from its queries.

A segment contains consecutive queries y_i,...,y_l and chooses ANY x in A. Its bitmap interval is[min(y_i,x),max(y_l+1,x)). Set d_0=0 and compute
 d_(l+1)=min_(0<=i<=l,x in A)(d_i+a_x(t)+max(y_l+1,x)-min(y_i,x)).
Break ties by least(cost,i,x). Store winning predecessors/anchors,backtrack J to0,and reverse. This literal algorithm enumerates every consecutive partition and real anchor. Induction proves its minimum planning cost:every last segment has the stated form,and every candidate is realizable. Repeated segment reads retain their multiplicity.

For this EXACT backtracked plan at mask q and clip t,let b_t(q)=d_J. For each block j,count m_j selected LOCAL anchors in that block whose raw folded width ell(min(vg,t_j-vg)) is STRICTLY greater than t,counting repeated selections. Put m_t(q)=max_j m_j. Enumerate ALL original masks to form B_t(m)=max b_t(q) among masks yielding m_t(q)=m;omit empty classes. This is a statistic of one whole tie-selected plan,not independently maximized pieces. Define
 F_partial(h,g,c)=min_(0<=t<=e) max_(nonempty m)(B_t(m)+m floor(c/2^t)).
Choose the LEAST minimizing clip t_star. Define D_fold(h,g,c)=G_comp(h,c)+F_partial(h,g,c). Regenerate these exact statistics by the literal DP and backtracking,with all temporary work charged. They depend only on geometry;evaluate the displayed floor and composition width for EVERY exact c. Answer uses the actual mask's plan at t_star.

## Complete global-segment Answer and correctness

After full composition decoding and prefix generation,process the backtracked segments in query order. If x=r use O(r)=r-f. Otherwise write x=jh+vg using its stored anchor slot;for a coarse boundary v=0. For v>0,regenerate its lo,hi and complete width from C_j as above. Read its ENTIRE conditional residual field,charging all actual bits including every repeat,and set v_local=lo+residual. Its stored bound proves the unique exact count;zero-width residual is0 and requires no read. If2vg>t_j,v_local is a rare suffix;subtract v_local from decoded C_j to get the rare prefix in[jh,x). Otherwise v_local already is that prefix,including the midpoint tie. For v=0 the local prefix is0 and no field is read. Add this exact prefix to decoded R_j to obtain R(x),and convert to O(x) by the rare-class convention. This uses the anchor's block j,even when its assigned queries lie in other blocks. No old global decoder or replayed read interface is invoked.

Let[a,b) be the chosen segment interval. Initialize counter z=0. Read its bitmap bits at a,a+1,...,b-1,issuing and charging ONE logical one-bit read at every position for THIS segment,including positions scanned by earlier segments. Immediately before x record z_x=z;when x=b record it after the scan. At each ASSIGNED query record its exceptional bit and current ordinary offset,then increment z iff the loaded bitmap bit says ordinary. Queries belonging to other segments may lie in this interval;do not emit or retain them as a substitute for their own charged scans.

Recover O(a)=O(x)-z_x. Each assigned ordinary query's recorded offset then gives its exact ordinary rank. An exceptional query emits canonical2^B. An ordinary query reads its FULL B-bit payload at the stated base+B*rank,charging every bit,and emits its value. Emit only the assigned consecutive query group,once,in sorted order. Charge all arithmetic,addresses,transient accesses,counters,records,buffers,copies and erasure;erase all temporaries after use.

The composition rank bijection gives the exact coarse count vector and R_j. The proved conditional decoding therefore supplies exact O(x) for EVERY allowed anchor. Each segment has x in[a,b] and every assigned query in[a,b). Induction through its scan gives z_x=O(x)-O(a),hence exact ordinary ranks and records for EVERY private bitmap,mask and short tail. Backtracking partitions the entire query list,so every requested record is emitted exactly once in the original wire order. The unchanged ring/phase/coefficient reconstruction remains perfectly correct. Metadata reads have the bound proved next,including every actual repetition. Flag/count bits and complete payloads are separate.

## Every conditional read and the all-mask bound

For a selected local slot,its actual take is at most both its full width and ell(C_j). If its raw folded width is at most t,its planning price already covers take. Otherwise its excess is at most max(ell(C_j)-t,0)<=floor(C_j/2^t). To prove the latter,if ell(C_j)=t+s for s>=1,then C_j>=2^(t+s-1)>=(s)2^t,since2^(s-1)>=s;the zero-excess case is immediate. Consequently actual scan/local bits of this mask's plan are at most
 b_t(q)+sum_j m_j floor(C_j/2^t)
 <=b_t(q)+m_t(q) floor(c/2^t),
because sum_j C_j=c. The same block total may support repeated field selections;the multiplicity m_j explicitly charges every one. Maximizing the matched(b,m) statistics and choosing t_star proves the full metadata upper bound D_fold for EVERY private count vector and fine bitmap. No probabilistic or simultaneous-attainment premise is used.

At t=k=ell(c),floor(c/2^t)=0,including c=0. The planning prices are precisely the preceding full-field widths min(ell(d),ell(c)). Thus this candidate clip reproduces the full-field global optimum's all-mask bound;F_partial never exceeds it. Every conditional width is at most min(ell(d),ell(c)),so maximizing W_actual over feasible vectors gives W_cap no larger than the full-field folded total at known c. Thus eligibility can only broaden. At the same geometry,the t=k profile bound is the preceding full-field guarantee. This proves both comparisons directly,without prior acceptance as a premise.

## Private choice,all-count maximum and public selector

Let d_19(f) be the complete retained metadata envelope. Among eligible new rows choose the least tuple(D_fold,M_fold,h,g,ell(h-1),Z). Use it only when D_fold is STRICTLY below d_19(f);otherwise execute the full kind19 private choice with all old tie rules. Put d_20(f)=min(d_19(f),all eligible D_fold(h,g,min(f,r-f))),H_20(0)=1+BJ,and H_20(f)=1+b+B min(J,r-f)+d_20(f) for1<=f<=r. Compute K_foldlocal=max_(0<=f<=r)H_20(f) by evaluating EVERY f,including0,r,all eligibility boundaries and all changes of the EXACT composition width within a clip. Separate payload/metadata maxima give a valid envelope without simultaneous-attainment assumptions.

Offer public kind20 after kind19 in the same lexicographic(T,C,Ssum,kind,B) selector,using T=2K_foldlocal+d_raw,C=2(B+1)J+d_raw+2e and unchanged exact state lengths. Retain ALL kinds0..19,widths and global RAW. All five algorithms regenerate this SAME complete public choice. Query/Reconstruct retain every original label,wire order,phase and dummy mask. K_foldlocal>=1+BJ preserves the retained strict pruning/communication arguments. Retaining kind1 bounds selected T,C as before. The t=ell(c) and W_cap arguments above preserve every same-geometry full-field guarantee and broaden eligibility.

There are at most2(b+1)+1 coarse choices per g. The old band and formulas remain included,so private/public minima preserve all preceding guarantees.

## All six resources and complete-view privacy

The eligibility inequality proves exact state length rB+1,including count,entire composition rank,ALL actual residual fields,bitmap,full payloads and pads. The unchanged server0 RAW suffix gives Smax<=n+1,Ssum<=2n+2. Count DP rows,ranks,decoded counts,prefixes,scan DP cells,anchors,counters,records and replies are transient,fully charged and erased. No extra persistent copy or DB hint exists.

Under the guard,r,J<=E^4,B<=4E^2. Across all widths there are O(E)h choices,seven g choices,O(E)auxiliary clips,r masks,and a literal global scan DP with at most J^2predecessor pairs and r+1anchors. The max-plus storage DP,backtracking each plan,counting anchor multiplicities,forming B_t(m),choosing t_star,and conditional residual decoding add only polynomial(E) charged bit work,including all comparisons,offsets and temporary accesses. Composition DP has O(r^2)cells per count,each at most r+1bits,so even direct O(r^2)bit arithmetic per cell is polynomial(E). Including EVERY count,all parameter computations,sorting,addresses,temporary accesses,copies and erasure gives a conservative O(E^40)charged bound for public work and added guarded private setup/online work. Existing serialization/transform work keeps its full charge. Every fixed E^d is O(nE) for n>2^(E-1),so all setup additions fit P=O(n log2 n). The unchanged strict gamma<a certificate absorbs every fixed logarithmic online factor. Jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the SAME exact rational a. 

Setup is deterministic and target independent. Each server receives the same uniform original mask distribution. Its COMPLETE deterministic view includes all planning,composition decoding,prefix sums,logical addresses/repeats and values,temporary bit accesses,full payloads,replies and erasure. This view depends only on its received mask,public n and fixed setup,so its distribution is exactly target independent. The client is stateless,the protocol is one-round,and there are exactly two physical servers.
