# Kind20: exact coarse compositions and optimal scan segments

This file is integral to FINAL U70 and all six claims. Retain ALL complete kinds0..19,including every format,guard,price,algorithm and fallback. The new kind20 replaces U69's independent-difference kind20;the old format is not a fallback or proof premise. Every actual logical probe,including every repeat,is charged. The primary exact rational a is unchanged.

## Guard and exact count-vector code

Use exactly the kind19 guard/family:the ACTUAL layout has ONE helper,r=N=2^e,even e>=4,r<=E^4,B>=2b,H=min(r,2b^2),H-b<=h<=H,2<=g<=8,g<h. For f>0 put c=min(f,r-f),k=ell(c),L=ceil(r/h). Rare means ordinary iff2f>r. Block j has length t_j=min(h,r-jh). Write R(x) for the rare count strictly before x. The complete coarse count vector v has0<=v_j<=t_j and sum v_j=c,including the actual last short or full block.

Define C(j,s) as the number of feasible vectors for blocks j,...,L-1 of total s. For all s<0 use0;C(L,0)=1 and C(L,s)=0 for s>0. Compute,for j=L-1,...,0 and0<=s<=c,
 C(j,s)=sum_(x=0)^min(t_j,s) C(j+1,s-x).
This recurrence is exhaustive:partition vectors by their first count x. Let V=C(0,c)>0. Every0<=c<=r has a feasible vector by filling consecutive blocks. Each vector has at least one distinct underlying rare bitmap,so V<=2^r and all these integers have at most r+1 bits. Put G_comp(h,c)=ell(V-1),with ell(0)=0. This is exactly ceil(log2 V),including V=1.

Store the lexicographic rank of v,in exactly G_comp bits,as follows. Start remaining=c,rank=0. At block j,add sum_(x=0)^(v_j-1) C(j+1,remaining-x) to rank,then replace remaining by remaining-v_j. The empty sum is0. Every skipped possible first coordinate contributes exactly its number of completions,so induction gives the exact lexicographic rank in0,...,V-1. This is a bijection,not a probabilistic code.

To decode rank,at block j test x=0,...,min(t_j,remaining) in increasing order. If rank<C(j+1,remaining-x),choose this x as v_j and subtract x from remaining. Otherwise subtract that many completions from rank and continue. The current rank lies in the disjoint union of those completion intervals,so a choice always exists;induction ends with remaining=rank=0 and the original unique vector. Zero-completion choices are skipped. For V=1 the rank is the known integer0 and issues no bit read. These explicit algorithms include count=t_j,power-of-two block lengths,c=0,and all short tails.

For a polynomial implementation of the stated recurrence,compute each row by a sliding sum:initialize window0 and at s add C(j+1,s),subtract C(j+1,s-t_j-1) when s>t_j,then set C(j,s)=window. This is exactly the displayed recurrence,with O(L(c+1)) integer additions/subtractions. Keep all rows transiently for rank/unrank. All integer arithmetic,comparisons,addresses,temporary accesses,copies and erasure are charged;no unit-cost large integer or encoding lemma is assumed.

For comparison only,the first L-1counts determine the last from c. Those first blocks are all full h blocks,so each fits min(ell(h),k) independent bits. Feasible count vectors therefore inject into bit strings of length G_ind=(L-1)min(ell(h),k). Consequently V<=2^G_ind and G_comp<=G_ind. This derives the comparison without relying on an old accepted construction.

## Complete fixed representation and setup

Retain the complete local rare-prefix fields,bitmap,and full ordinary payloads from kinds17..19. Precisely,for every block j and integer v>=1 with jh+vg<min(r,(j+1)h),store the rare count in[jh,jh+vg) in width min(ell(vg),k). Let W be the total local width and Z the total number of those slots,including every short tail. Put M_comp=r+b+G_comp(h,c)+W. Eligibility is EXACTLY fB>=M_comp.

The complete encoded state is flag1,the b-bit f-1 count,the entire G_comp-bit coarse composition rank,all complete local fields in increasing(j,v),the r exceptional-membership bits,all FULL B-bit ordinary payloads in original logical order,and zeros to rB+1. Its unpadded length is1+M_comp+(r-f)B<=rB+1. Zero-width fields have value0 and occupy no bit. Flag0 is unchanged. The charged count and public parameters identify the format without another mode bit. No unencoded table,independent-difference directory or folded-global directory persists.

With gb=1+b and lb=gb+G_comp,the local slot(j,v) starts at lb plus all preceding complete local widths. The bitmap starts at lb+W and the payload at lb+W+r;ordinary rank u has full payload at that base+Bu. Regenerate and charge these literal offsets. Preprocess counts f,regenerates the complete private choice below,and scans the temporary logical table to obtain the exact coarse count vector and local counts. Rank the vector by the proved algorithm,serialize every stated field/payload/pad,and erase the table and temporaries. Serialization has O(rB)bits and charged O(rB) ordinary counter/address work as retained in resource-accounting.md. The additional count DP and ranking have polynomial(E) guarded BIT work,also charged in P;they are not an uncharged hint or unit-cost setup operation.

## Full charged directory load and exact prefixes

After the charged flag/count read,compute C,V and G_comp from the known r,h,c. Load the COMPLETE composition rank ONCE,charging all G_comp logical bits. Unrank the vector by the full algorithm above. Form transient prefixes R_0=0 and R_(j+1)=R_j+v_j;then R_j=R(jh),and total rare count is c. Convert a prefix at x to the ordinary count O(x):it equals R(x) when rare means ordinary,and otherwise x-R(x). Also O(0)=0 and O(r)=r-f. Every DP cell,prefix,comparison,address,copy and erasure is charged bit work. No old global/difference-field request is issued or exempted as a cache hit.

## Two complete public scan plans

For EVERY original physical mask0<=q<r,form and sort X(q)={q xor M_e u:u in W_e}. First generate exactly the PUBLIC kind19 geometry in shared-local-scans.md,including its old UNCACHED arithmetic comparisons and tie rules. These are public geometric arithmetic,not reads of an old representation. Keep its selected local-field set and merged bitmap components. Define m_local(q,h,g,k) as the sum of widths of those distinct complete LOCAL slots plus the bitmap union cardinality. Its former global-field set still identifies exact anchor positions,but their prefixes now come from the fully charged composition decoding. No old global width contributes to m_local.

The second plan works in each nonempty coarse block[s,t),s=jh,t=min(r,(j+1)h),whose queries are y_0<...<y_(z-1). Allowed anchors are x=s+vg<t for all integers v>=0,and x=r if t=r. For x=s+vg the complete local price is a_x=min(ell(vg),k),with a_s=0;for x=r it is0. All other anchors are real stored local slots;there is no nonexistent block-end field. The global prefix R_j is already available from the charged directory code.

A segment contains consecutive queries y_i,...,y_l and scans[min(y_i,x),max(y_l+1,x)). Its exact metadata price is a_x+max(y_l+1,x)-min(y_i,x). Set d_0=0 and
 d_(l+1)=min_(0<=i<=l,allowed x)(d_i+a_x+max(y_l+1,x)-min(y_i,x)).
Break ties by the least tuple(cost,i,x). Store the winner,backtrack from z to0,and reverse the segment list. This literal finite algorithm examines ALL consecutive partitions and ALL anchors. Induction proves optimality:every partition ends in such i..l and x with prefix cost at least d_i,and every candidate is realizable. Let v_local be the sum of d_z over nonempty blocks. There is no extra global price. Local fields and overlapping bitmap positions used by distinct segments are charged with multiplicity and actually read again.

Choose the kind19-geometry plan if m_local<=v_local;otherwise choose the segment plan. Both planning formulas use only public indices and k. Define the exact local profile
 F(h,g,k)=max_(0<=q<r)min(m_local(q,h,g,k),v_local(q,h,g,k)).
Literally enumerate ALL original masks for this maximum,including all tails. Reset/erase temporary plans between masks. The complete metadata price for mask q is G_comp(h,c)+min(m_local,v_local),so its exact maximum is
 D_comp(h,g,c)=G_comp(h,c)+F(h,g,ell(c)).
The addition is independent of q,which proves this factorization. Compute each per-clip F once during a public selector computation,with charged temporary storage;compute G_comp for EVERY required c by the proved DP. These are uniform finite algorithms,not advice,sampled masks or minima of separately maximized plans.

## Complete Answer after prefix decoding

For a kind19-geometry plan,derive O(jh) at each selected global anchor from the decoded R_j. Read EVERY selected distinct complete local field ONCE,in increasing physical order;add it to R_j and convert to O(jh+vg). Include O(0)=0. Thus the exact same anchor positions and exact values in the original kind19 prefix-graph proof are present. For each merged component[l,u],choose the least anchor x in[l,u+1]. The graph induction in shared-local-scans.md proves existence. Execute the scan below and emit its requested records in order. No old global decoder is called.

For a segment plan,process blocks and backtracked segments in query order. For x=r use O(r)=r-f. Otherwise load its COMPLETE local slot(j,v) when v>0,charging every bit even if another segment loaded it;v=0 supplies0 without a read. Add it to decoded R_j and convert to exact O(x). The selected interval[a,b) contains all assigned queries and has x in[a,b]. Scan it in full,including repeats when intervals overlap. Emit only assigned queries,once,in original sorted order.

The common scan starts counter z=0. Read bitmap bits at a,a+1,...,b-1,issuing and charging ONE logical one-bit read at every position for THIS scan. Immediately before x record z_x=z;when x=b record it after the scan. At each assigned query record its exceptional bit and its current ordinary counter offset,then increment z iff the loaded bitmap bit says ordinary. Recover O(a)=O(x)-z_x. Each ordinary query's recorded offset gives its exact ordinary rank. An exceptional query emits canonical2^B. An ordinary query reads its FULL B-bit payload at the stated base+B*rank,charging every bit,and emits its value. Charge all arithmetic,addresses,transient accesses,records,buffers,copies and erasure;erase temporaries after use.

The decoded count vector equals the serialized vector by the rank bijection. Its prefixes and the complete local slots therefore give exact O(x). Induction through a scan gives z_x=O(x)-O(a),hence exact ranks and records for EVERY bitmap,mask and tail. Each query is assigned once. The unchanged ring/phase/coefficient reconstruction remains perfectly correct. The exact metadata charge is G_comp plus the chosen local/bitmap price,with every actual repeat counted. Flag/count bits and complete payloads are separate.

## Private choice,all-count maximum and public selector

Let d_19(f) be the complete retained metadata envelope. Among eligible new rows choose the least tuple(D_comp,M_comp,h,g,ell(h-1),Z). Use it only when D_comp is STRICTLY below d_19(f);otherwise execute the full kind19 private choice with all old tie rules. Put d_20(f)=min(d_19(f),all eligible D_comp(h,g,min(f,r-f))),H_20(0)=1+BJ,and H_20(f)=1+b+B min(J,r-f)+d_20(f) for1<=f<=r. Compute K_comp=max_(0<=f<=r)H_20(f) by evaluating EVERY f,including0,r,all eligibility boundaries and all changes of the EXACT composition width within a clip. Separate payload/metadata maxima give a valid envelope without simultaneous-attainment assumptions.

Offer public kind20 after kind19 in the same lexicographic(T,C,Ssum,kind,B) selector,using T=2K_comp+d_raw,C=2(B+1)J+d_raw+2e and unchanged exact state lengths. Retain ALL kinds0..19,widths and global RAW. All five algorithms regenerate this SAME complete public choice. Query/Reconstruct retain every original label,wire order,phase and dummy mask. K_comp>=1+BJ preserves the retained strict pruning/communication arguments. Retaining kind1 bounds selected T,C as before. For comparison with independent coarse-count fields,the proved inequality G_comp<=G_ind makes both metadata space and probes no larger for each same row and count;this comparison is derived here,not assumed from an old acceptance.

## All six resources and complete-view privacy

The eligibility inequality proves exact state length rB+1,including count,entire composition rank,ALL local fields,bitmap,full payloads and pads. The unchanged server0 RAW suffix gives Smax<=n+1,Ssum<=2n+2. Count DP rows,ranks,decoded counts,prefixes,scan DP cells,anchors,counters,records and replies are transient,fully charged and erased. No extra persistent copy or DB hint exists.

Under the guard,r,J<=E^4,B<=4E^2. Across all widths there are O(E)h choices,seven g choices,O(E)clips,r masks,and a literal scan DP with at most r blocks,J^2predecessor pairs and r anchors per block. Composition DP has O(r^2)cells per count,each at most r+1bits,so even direct O(r^2)bit arithmetic per cell is polynomial(E). Including EVERY count,all parameter computations,sorting,addresses,temporary accesses,copies and erasure gives a conservative O(E^40)charged bound for public work and added guarded private setup/online work. Existing serialization/transform work keeps its full charge. Every fixed E^d is O(nE) for n>2^(E-1),so all setup additions fit P=O(n log2 n). The unchanged strict gamma<a certificate absorbs every fixed logarithmic online factor. Jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the SAME exact rational a. No improved finite bit-work constant is asserted.

Setup is deterministic and target independent. Each server receives the same uniform original mask distribution. Its COMPLETE deterministic view includes all planning,composition decoding,prefix sums,logical addresses/repeats and values,temporary bit accesses,full payloads,replies and erasure. This view depends only on its received mask,public n and fixed setup,so its distribution is exactly target independent. The client is stateless,the protocol is one-round,and there are exactly two physical servers.
