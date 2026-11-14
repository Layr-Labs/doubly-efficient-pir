# Kind19: shared bitmap components and exact ordinary-prefix differences

This file is integral to FINAL U76 and all six claims. Retain every complete kind0 through18 construction,guard,format,charge,selector and fallback. The exact primary rational a is unchanged. This extension improves finite guaranteed logical bit probes by a new batched scan algorithm. It plans distinct complete fields and connected bitmap intervals,loads each selected logical metadata bit ONCE,and derives query ranks by charged prefix arithmetic. Every actual logical data-memory read is counted,including any repeat. This algorithm has no cache wrapper or replay of old decoder reads.

## Guard,public family and full persistent representation

Offer public kind19 exactly under the kind18 guard:the ACTUAL base4 layout has ONE helper,r=N=2^e,even e>=4,r<=E^4,and B>=2b,where E=ceil(log2 n),b=ceil(log2 r). Put H=min(r,2b^2). Offer every integer H-b<=h<=H and every integer2<=g<=8 with g<h. This is an explicit uniform formula,including actual short coarse and fine tails.

For each f>0,c=min(f,r-f),k=ell(c),use EXACTLY the complete kind17/18 fixed representation for(h,g,k). Its metadata size is M=r+b+G+W and its eligibility condition is fB>=M. State is flag1,the complete b-bit f-1 count,all complete folded global rare-prefix fields,all complete local rare-prefix fields,the r exceptional-membership bits,all FULL B-bit ordinary payloads in original logical order,and zeros to rB+1. All widths,offsets,rare-class conventions and actual short tails are the retained complete formulas. Flag0 is unchanged. Rare means ordinary iff2f>r. No persistent bit is added. The charged count and public parameters determine the private format without another mode bit.

## Public geometry and the exact union price

For EVERY original physical mask0<=q<N,form and sort X(q)={q xor M_e u:u in W_e}. Generate the coarse/fine groups and the PUBLIC interval choices from the complete kind18 formulas C,F,R and its comparison of whole-coarse carry against global field plus fine prices. Use those original UNCACHED arithmetic prices purely as a public geometric planning rule. Coarse ties choose the directory plan;fine ties choose carry,then forward,then backward. The reverse alternative exists ONLY when d=s+g<min((j+1)h,r),strictly,so its complete next-local field really exists. This planning stage performs arithmetic on public indices and k;it issues no data-memory read requests and does not run or replay the old private decoder.

Translate the chosen geometry into THREE SETS:
(1) global coarse boundaries whose directory plan was selected;
(2) distinct local boundaries required by the selected fine alternatives;
(3) inclusive bitmap intervals.
A whole-coarse carry contributes[p_j+1,t_j]. A fine carry contributes[p+1,t]. A forward fine alternative contributes[s,t] and local boundary v if v>0. A reverse alternative contributes[a,s+g-1] and local boundary v+1. A directory-planned nonzero coarse block requires its complete global field;coarse0 has the known rare prefix0. These are set insertions during planning,not deferred logical probes.

Sort the bitmap intervals and merge every overlap or adjacency into disjoint maximal components[l,u]. Their union cardinality is unchanged. Sort the two boundary sets and keep one occurrence of each complete field slot. Global fields,local fields and bitmap positions occupy disjoint physical regions. Define m(q,h,g,k) as the sum of the widths of these distinct complete field slots plus sum_(components)(u-l+1). Define
 D_shared(h,g,k)=max_(0<=q<N)m(q,h,g,k).
This is a literal finite exhaustive algorithm over ALL original masks,not an average,an empirical mask sample,an advice table or a sum of independently maximized pieces. Explicitly generate one mask's field sets and interval union,compute its integer price,and update the maximum. Reset and erase temporary sets between masks.

The kind18 geometric price counts every contributing field and bitmap interval with multiplicity. Taking these sets and unions only removes duplicate contributions,so D_shared<=D_both for the same public h,g,k. Their maximizing masks need not agree. The new Answer below actually issues only the distinct planned logical reads;it does not exempt a logical request because a hardware or software cache happens to contain its value.

## Complete batched Answer: anchors,one scan,and full payloads

For a selected new row,after the charged flag/count read,regenerate exactly these sets and components for the received mask. Write O(x) for the true number of ordinary records strictly before position x,0<=x<=r. The initial known anchor is O(0)=0. An anchor is a temporary integer with an explicitly computed exact value,not an uncharged persistent field.

First read EVERY distinct selected global field ONCE,in increasing physical field order,reading and charging ALL its bits. Retain the rare prefix R_j before jh. For j>0,use the complete retained folded suffix conversion:if2jh>r,subtract the stored rare suffix from c;otherwise use the loaded prefix. R_0=0. This supplies the exact ordinary anchor at jh:O(jh)=R_j if rare means ordinary,and O(jh)=jh-R_j otherwise.

Next read EVERY distinct selected local field(j,v) ONCE,in increasing physical field order,reading and charging ALL its bits at the complete retained offset. Its complete value is the rare count in[jh,jh+gv). The same geometry selected the coarse directory plan,so R_j is already available from its charged global field or the known R_0. Add the local value to R_j to get the exact rare prefix before s=jh+gv. Convert it to O(s) by the same rare-class convention. Store the position/value anchor temporarily. If different complete loaded fields supply the same position,their values agree by the fixed representation;retain one anchor value. A zero-width field has value0 and issues no bit request.

For EACH merged component[l,u],choose the least anchor position d in[l,u+1]. Existence is proved below. Its exact O(d) value has already been derived from complete charged fields,or d=0. Initialize a counter z=0. Scan bitmap positions l,l+1,...,u in increasing order,issuing exactly ONE logical one-bit read at each position. Immediately before processing i,the counter is the ordinary count in[l,i). If i=d,record z_d=z. If i is a requested record,record its exceptional bit and its offset z before incrementing. Increment z by1 iff the loaded bitmap bit says ordinary. If d=u+1,record z_d after the scan. Bitmap bits outside the requested positions need not be retained after their counter update.

Now O(l)=O(d)-z_d. For every requested i in this component,the exact ordinary rank is O(l)+its recorded offset. An exceptional request emits the canonical exceptional value2^B. An ordinary request reads its FULL B-bit payload at A_payload+B*rank,with EVERY bit read and charged,and emits that canonical value. Components and requests within them are in increasing logical order,so this emits the original sorted query reply order. These payload regions are distinct because distinct ordinary records have distinct ordinary ranks. Buffering offsets,membership bits,anchor values and output words is transient;charge every bit written,read,copied and erased. Erase all temporary information after forming the reply.

This is the complete new decoder. It does not call an old read interface for each former fine path. It derives all absolute ranks from the single component scan and exact anchors. Retained private formats,when chosen instead of a new row,execute their COMPLETE old decoders with ALL their logical reads charged as before.

## Why every component has an anchor and every value is correct

Consider the prefix-position graph whose vertices are0,...,r. A planned bitmap position i supplies the edge between i and i+1;the true prefix difference is O(i+1)-O(i)=1-exceptional(i). The merged components are exactly the connected runs of these edges. Every interval contributed by the geometric plan contains at least one requested bitmap position.

Induct over the old PUBLIC path plan,without executing its data reads. Initially the rank before index0 has the anchor O(0)=0. A whole-coarse carry from p_j+1 through t_j joins the already determined post-previous-query prefix O(p_j+1) to all its requested positions and to O(t_j+1). A fine carry does the same from p+1 through t. A forward interval[s,t] has the explicitly loaded O(s) anchor from the complete global/local fields and joins it to all its requested positions and O(t+1). A reverse interval[a,d-1] has the explicitly loaded O(d) anchor and joins it to all its requested positions and their post-query prefixes,including O(t+1). The strict reverse guard ensures that this anchor's local field is real. This establishes inductively that every requested prefix and each carried post-last-query prefix is connected to an exact anchor. Taking the union and merging components cannot destroy a connection. Since every component contains a requested position,every component has an anchor in[l,u+1].

During the actual forward component scan,induction gives z=sum_(l<=i<x)(1-exceptional(i)) at each prefix vertex x. Thus z_d=O(d)-O(l),so the recovered O(l) is exact. Each requested offset gives O(i) exactly. Its own charged bitmap read decides exceptional versus ordinary;the latter's full payload is read at its exact rank. This proves every emitted record equals its stored logical value,for every private bitmap and all short tails. The original ring/phase/coefficient reconstruction therefore gives perfect DB-bit correctness for every target and randomness.

The exact logical metadata cost of this algorithm is m(q,h,g,k):each selected complete field is loaded once and each component bitmap bit is loaded once. Every actual logical read is charged;there is no cache-hit deduction. Flag/count bits are separate and read once. Requested ordinary payloads are complete,distinct,and disjoint from metadata. Consequently the actual cost is
 1+b+B*(actual number of requested ordinary records)+m(q,h,g,k).
The following uniform envelope bounds its two variable terms separately;it does not claim simultaneous attainment of their maxima.

## Private choice,the authoritative maximum,and the selector

Let d_18(f) be the complete retained metadata envelope. Among eligible new rows choose the least tuple(D_shared,M,h,g,ell(h-1),Z),where Z is the complete retained local slot count. Use a new row ONLY when its D_shared is STRICTLY smaller than d_18(f);otherwise retain the full kind18 private choice and its tie conventions. Encode the chosen complete retained representation. In the fallback case execute that old decoder unchanged,with every original logical probe charged.

Put
 d_19(f)=min(d_18(f),all eligible D_shared(h,g,ell(min(f,r-f)))),
 H_19(0)=1+BJ,
 H_19(f)=1+b+B min(J,r-f)+d_19(f) for1<=f<=r,
 K_shared(B,r,J)=max_(0<=f<=r)H_19(f).
The authoritative uniform algorithm evaluates EVERY f=0,...,r when computing K_shared. The guard r<=E^4 makes this scan polynomial(E). It includes every clip,eligibility change,singleton and short tail,and needs no monotonicity across clips or format changes. It is not an unguarded scan over private inputs or databases.

Add public kind19 AFTER kind18 in the same lexicographic(T,C,Ssum,kind,B) selector. Its full prices are T=2K_shared+d_raw and C=2(B+1)J+d_raw+2e,with the unchanged exact fixed state lengths. Retain every older kind,width and global RAW. All five algorithms regenerate this SAME full public choice. Query and Reconstruct retain every original chunk,label,coefficient,phase,wire order and dummy-query rule. Because K_shared>=H_19(0)=1+BJ,the old strict pruning and common communication arguments remain sound. Since d_19<=d_18 pointwise,K_shared<=K_both,so selected finite T cannot increase. A different winning width may change finite C or work;no monotonicity for those is claimed.

## Joint resources and complete-view privacy

Every new fixed representation has the identical old length rB+1 and eligibility credit,plus the unchanged server0 RAW suffix. Thus Smax<=n+1 and Ssum<=2n+2,including all persistent metadata and pads. Temporary field sets,intervals,anchors,counters,requested offsets/membership bits and reply words use polynomial(E) bits under r<=E^4,B<=4E^2. They are computed online from charged fields/public geometry and erased afterward;none is a precomputed DB hint.

A conservative O(E^32) public bound across ALL widths covers literal original-mask generation,sorting,all field-address computations,all clips,the full count maximum,allocation,copies and erasure. Regenerate it wherever needed. The new decoder makes at most polynomial(E) logical requests even by the loose direct bound O(J(r+b+B));all indexing,counters,anchor arithmetic,buffer accesses and erasure have polynomial(E) bit cost. Retained private fallbacks keep their old full work bound. Every fixed E^d is O(nE) for n>2^(E-1),so added public work fits P=O(n log2 n),with its finite constant charged. The unchanged strict certificate gamma<a absorbs every fixed logarithmic factor in U and L. Jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the SAME exact rational a. No improved finite online-work constant is asserted.

Setup is deterministic and target independent. Each server's received mask remains uniform for every target,including retained RAW dummy masks. Its complete deterministic view includes planning,all logical addresses and loaded values,anchor arithmetic,counters,temporary memory,full payloads,replies,and erasure. This view is a function only of that received mask,public n,and fixed setup. Its entire distribution is therefore exactly target independent. The client remains stateless;the protocol remains one-round and uses exactly two physical servers,with no additional message or persistent hint.
