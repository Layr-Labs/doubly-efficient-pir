# Kind20: coarse anchors and independent optimal scan segments

This file is integral to FINAL U68 and all six claims. Retain every complete kind0..19 algorithm,guard,format,price,selector and fallback. The exact primary rational a is unchanged. Every actual logical probe,including every repeat,is charged.

## Guard and representation

Offer kind20 under EXACTLY the kind19 guard and public (h,g) family in shared-local-scans.md: the ACTUAL layout has ONE helper,r=N=2^e,even e>=4,r<=E^4,B>=2b,H=min(r,2b^2),H-b<=h<=H,2<=g<=8,g<h. For each f>0 put c=min(f,r-f),k=ell(c). Use exactly its fixed kind17/18/19 representation,metadata size M=r+b+G+W,eligibility fB>=M,folded global widths,local widths,short tails,bitmap and full ordinary payloads.  Flag0,RAW and all older fallbacks remain unchanged.

Write O(x) for the number of ordinary records strictly before x. The known endpoints are O(0)=0 and O(r)=r-f;the latter comes from the already charged full count. Consider one coarse block [s,t),s=jh,t=min(r,(j+1)h),containing sorted requested positions y_0<...<y_(z-1). A segment is a consecutive nonempty group y_i,...,y_l. Allowed anchors are x=s+vg<t for all integers v>=0,and also x=r when t=r. The complete local-field width is c_x=min(ell(vg),k) for x=s+vg;v=0 has width0. The endpoint x=r has width0 and requires no local field. All other anchors have real complete stored local fields.

## Literal finite dynamic program and its exact charge

The global field at s,if j>0,is charged ONCE for this entire block,with width g_j=min(ell(min(s,r-s)),k);g_0=0. Its value will be explicitly loaded once by the new decoder. After this load,each segment independently chooses an allowed anchor x and reads the full local field of width c_x when needed. Its bitmap scan is the half-open interval
 [min(y_i,x),max(y_l+1,x)).
Its exact metadata price is
 c_x+max(y_l+1,x)-min(y_i,x).
Local fields and overlapping bitmap positions used by different segments are charged with multiplicity and really read again. This deliberately needs no retained local-field cache or shared bitmap cache.

Compute d_0=0,and for l=0,...,z-1 compute
 d_(l+1)=min_(0<=i<=l,allowed x)(d_i+c_x+max(y_l+1,x)-min(y_i,x)).
Break ties by the least tuple(cost,i,x),using the ordinary increasing integer order. Store the winning predecessor and anchor,then backtrack from z to0 and reverse the segment list. Induction proves optimality:every partition ends in some i..l and allowed x,with prefix cost at least d_i;every candidate is realizable. Use this literal recurrence. Its public block price is g_j+d_z. Sum over all nonempty coarse blocks to obtain v(q,h,g,k).

For the SAME representation and received original physical mask q,also regenerate the complete kind19 public geometry and its exact union price m(q,h,g,k). Planning uses public indices,k only and issues no data-memory read. If m<=v,execute the complete kind19 shared-component decoder for THIS (h,g,k) representation,with its full anchor construction,full distinct fields,component scans,payloads and erasure. Otherwise execute the new segment decoder below. The exact metadata cost is therefore min(m,v). In particular this is not the sum or minimum of separately maximized query prices.

Enumerate ALL original masks 0<=q<r,form and sort the original physical query X(q)={q xor M_e u:u in W_e},and define
 D_seg(h,g,k)=max_(0<=q<r) min(m(q,h,g,k),v(q,h,g,k)).
This is a uniform exhaustive algorithm,including every mask,clip and short tail. It satisfies D_seg<=D_shared for every row because min(m,v)<=m pointwise. Regenerate the DP,geometry and maximum as public computation;charge all index arithmetic,temporary storage,copies and erasure.

## Complete segment Answer and correctness

After the charged flag/count read and public choice of the smaller complete plan,process nonempty coarse blocks in increasing order. In a segment-planned block,load its COMPLETE global field exactly ONCE,charging every bit. For j>0,convert its folded rare suffix to the rare prefix R_j by subtracting from c exactly when 2s>r;otherwise the loaded value already is R_j. R_0=0. Retain R_j for this block and charge all temporary accesses. All later uses of this loaded integer are charged transient arithmetic.

Process the backtracked segments in query order. If its anchor x=r,use O(r)=r-f. Otherwise for v>0 load the COMPLETE local field at (j,v),charging ALL its bits even if another segment previously read it. Its value is the rare count in [s,x). For v=0 the local value is0 and no field is read. Add the local value to R_j to get the rare prefix before x. Convert to O(x):it equals that rare prefix when rare means ordinary (2f>r),and otherwise x minus that prefix. All field offsets and complete widths are the retained fixed representation formulas.

Let [a,b) be the segment's chosen bitmap interval. Initialize counter z=0. Read its bitmap bits at a,a+1,...,b-1,issuing and charging ONE logical one-bit read at each position for THIS segment. Repeat an overlapping read if another segment scanned that position. Immediately before position x record z_x=z;when x=b record z_x after the scan. At each requested position in this segment record its exceptional bit and its current ordinary counter offset,then increment z iff the loaded bit says ordinary. The anchor lies in [a,b],and every assigned query lies in [a,b). Thus z_x is always recorded and equals O(x)-O(a). Recover O(a)=O(x)-z_x. Each recorded ordinary query offset then gives its exact ordinary rank. For an exceptional query emit canonical value 2^B. For an ordinary query load its FULL B-bit payload at the retained payload base plus B times that rank,charging every bit,and emit its canonical value. Emit only assigned queries,once,in sorted order,even when intervals overlap. Erase segment temporaries,then block temporaries,after use;charge all such work.

All anchor values are exact by the complete directory invariant. Induction through the scan gives the exact prefix differences and hence exact ranks. Therefore every emitted value equals its original logical record for EVERY private bitmap,all query masks,and every full or short tail. The original ring,phase,coefficient and client reconstruction algorithms are unchanged,so perfect correctness follows. The exact metadata cost v charges one global field per block,each needed segment local field,and all segment bitmap reads with multiplicity. Full payloads and flag/count bits are separate.

## Private selection,authoritative maximum and public selector

Let d_19(f) be the complete retained private metadata envelope. Among eligible new rows choose the least tuple(D_seg,M,h,g,ell(h-1),Z),with retained Z. Use a new row only when its D_seg is STRICTLY below d_19(f);otherwise retain the full kind19 private choice and old tie rules. Encode the complete fixed representation of the chosen row. In the fallback case run the corresponding complete old decoder unchanged.

Put d_20(f)=min(d_19(f),all eligible D_seg(h,g,ell(min(f,r-f)))),H_20(0)=1+BJ,and H_20(f)=1+b+B min(J,r-f)+d_20(f) for1<=f<=r. Compute K_seg(B,r,J)=max_(0<=f<=r) H_20(f) by evaluating EVERY count f,including0,r,all eligibility changes and all clips. The guard r<=E^4 makes this full scan polynomial(E). Separate payload/metadata maxima give a valid envelope. Add public kind20 after kind19 in the same lexicographic(T,C,Ssum,kind,B) selector,with T=2K_seg+d_raw,C=2(B+1)J+d_raw+2e and unchanged exact state lengths. Retain ALL older kinds,widths and global RAW. Every algorithm regenerates this SAME full public choice. Query/Reconstruct retain every original physical label,wire order,phase and dummy mask. Since K_seg>=1+BJ,the retained strict pruning and communication arguments still apply. Pointwise d_20<=d_19 implies K_seg<=K_shared,so the selected finite T cannot increase;no claim of monotonic finite communication or work is needed.

## All six joint bounds and complete-view privacy

Persistent lengths are still exactly the retained rB+1 per helper and unchanged server0 RAW suffix. Thus Smax<=n+1,Ssum<=2n+2,with every count,directory field,bitmap,payload and pad charged. All temporary DP cells,predecessors,anchor values,bitmap counters,query records and replies are transient and erased,with every bit access charged. No setup hint or additional server/message is introduced.

A conservative O(E^40) charged public work bound suffices for this literal new algorithm across all widths:under the guard,r,J<=E^4,B<=4E^2;there are O(E) choices of h and seven of g,O(E) clips,r original masks,at most r coarse blocks,at most J^2 pairs(i,l),and at most r anchors per block. Including count maximization,bit arithmetic,addresses,sorting,allocation,copies and erasure gives degree below40. Compute each per-clip D_seg once,charging its storage accesses. Online re-evaluation and the literal decoder likewise take polynomial(E) added bit work under the guard. Every fixed E^d is O(nE) for n>2^(E-1),so this public addition fits P=O(n log2 n). The retained strict certificate gamma<a absorbs every fixed logarithmic factor in online server work U and total online work L. T and C are bounded by retaining the old global choice. Consequently T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the SAME exact rational a. 

Setup and every persistent choice are target independent. Each physical server receives exactly the same uniform original mask distribution as before. Its COMPLETE deterministic view includes DP planning and tie rules,all field and bitmap addresses and repeated reads,loaded values,anchor/counter arithmetic,temporary accesses,full payloads,replies and erasure. That view is a function only of its received mask,public n and fixed setup,so its distribution is exactly target independent. The client remains stateless;the protocol is one-round with two physical servers.
