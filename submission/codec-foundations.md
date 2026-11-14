# Exact-state codec foundations for FINAL U72

This file is an integral part of the complete algorithms and proofs in protocol.md,proof.md and resource-accounting.md. Public n,B,r,b,d,J and every field convention are defined in protocol.md.

## Kind1: complete fixed-count exception encoding

For ANY length-r vector V over [0,2^B],r>0,let f be the number of exceptional entries equal to2^B and list their increasing zero-based positions j0<...<j_(f-1). Every other entry is representable in exactly B bits. The stored array Enc(V) has EXACTLY rB+1 bits:

* If f=0,store a flag0 followed by all r ordinary B-bit values.
* If1<=f<=floor(r/2),store flag1,then f-1 in exactly b bits,then the f increasing exceptional positions in exactly b bits each,then all r-f ordinary B-bit values in their original relative order. Append zeros to reach rB+1.
* If f>r/2,store flag1,then f-1 in exactly b bits,then the g=r-f increasing ORDINARY positions in exactly b bits each,then those g ordinary B-bit values in the SAME order. Append zeros to reach rB+1. If g=0,both lists are empty. This is the dense-exception mode.

The ORIGINAL f determines the mode;there is no uncounted mode bit. In the sparse-exception branch,the prepadding length is1+b+fb+(r-f)B. Since f>=1 and B>=2b,(f+1)b<=2fb<=fB,so it fits. In the dense-exception branch,the prepadding length is1+b+g(b+B). Here f>=g+1,so fB>=2fb>=2(g+1)b>=(g+1)b. Consequently b+gb<=fB,and the prepadding length is at most1+fB+gB=rB+1. The argument includes g=0 and r=1. Stored f-1 and positions fit in b bits;decoding the count adds1. Every padding bit is retained and charged. This proves existence for EVERY private vector,without typical-data assumptions.

### Optional block-prefix bitmap within the SAME fixed state

The public request count is J=sum_chunks p_e,where p_e=sum_(j=0)^floor(e/4)binom(e+1,j),as specified by the selector below. W(c,J) is the explicit median-tree envelope defined below. For r>0,retain d=ceil(log2(r+1)) and define the public block-length set
H(r)={min(h,r):1<=h<=d^2} union {min(2^k,r):0<=k<=d}.
Remove duplicates and enumerate increasingly. In particular r belongs to H. There are O(d^2)=O(E^2) choices,generated using polynomial(E) bit work. For each h put L_h=ceil(r/h) and
D_h=min(r,hJ)+b min(J,L_h-1).
After counting ORIGINAL f,the eligible block lengths satisfy f>=1 and fB>=r+L_h b. Retain only eligible choices with D_h<bW(min(f,r-f),J). If none remain,use the original shorter-list encoding. Otherwise choose the lexicographically least pair(D_h,h) and use that block length. All quantities are computable from f and public n,so the original charged count header identifies h and the layout,without another mode bit. When f=0,the zero-flag direct layout always applies.

For a chosen h,store:flag1;f-1 in b bits;for j=1..L_h-1,the count k_j of ORDINARY entries strictly before original index jh,each in b bits;then r membership bits epsilon_i=[V_i=2^B] in original-index order;then all r-f ordinary B-bit payloads in increasing original-index order;then zero padding. The first block's prefix count k_0=0 is known and has no stored field. Every stored count fits in b bits. The prepadding length is
1+b+(L_h-1)b+r+(r-f)B=1+L_h b+r+(r-f)B<=rB+1
by eligibility. All metadata and pads are charged. The h=r choice has L_h=1,no prefix fields,and exactly the full-bitmap layout. No additional mode bit,directory copy,rank cache or private state persists.

Here is the COMPLETE batched read algorithm used in the final scheme. For a physical query vector,generate EVERY requested logical table index g=s+(q_t xor M*u),one for each original label u in each helper. Retain its association with(chunk,u) and sort these indices increasingly. They are DISTINCT:within a chunk,M is invertible and labels are distinct;different chunks occupy disjoint ranges. Write the sorted list as i_0<...<i_(J-1),where J=sum_chunks p_e satisfies1<=J<=r for a coded choice. This query-index list is generated from n and received queries ONLY,before any private data is read.

Read the private flag ONCE for this whole Answer. If0,read the B-bit ordinary payload at1+i_j B for each sorted index and stream that value as B+1 bits. If1,read the b-bit code for f-1 ONCE and add1 to obtain f. Determine the selected block length h from f and public n using the exact mode rule above. If a block length is selected,partition the sorted requested indices into maximal consecutive groups having the same block j=floor(i/h). Handle these groups in order. For block j,load k_j from its b-bit field at1+b+(j-1)b when j>0;for j=0,use computed zero with no private prefix read. The bitmap starts at A_bmp=1+b+(L_h-1)b and the payload at A_pay=A_bmp+r. Scan the bitmap at original indices jh,jh+1,...,through the LAST requested index in this block,in order. Maintain ordinary rank k,initially k_j,and the cursor into this query group. At a requested index,stream2^B when its membership bit is1;otherwise read the B-bit payload at A_pay+kB and stream its canonical B+1-bit value. After processing each scanned index,increment k exactly when its membership bit is0. Stop this block after its final query,and proceed to the next queried block. Every scanned bitmap bit,prefix field,payload bit,counter,output and address operation is charged. No other block's bits are read. The prefix invariant gives the exact global ordinary rank at every scanned index,so this restores the requested values in increasing index order. There are at most min(J,L_h-1) prefix reads and at most min(r,hJ) bitmap reads,hence directory probes at most D_h. Return after the groups. If no block length is selected,use the following shorter-list decoder. Put dense=(2f>r),c=r-f if dense and c=f otherwise. The stored sorted position list has c entries and starts at1+b;the ordinary payload starts at address A computed from the charged count=1+b+cb. Search this list as the implicit balanced tree. Define Search(lo,hi,a,z) for list interval[lo,hi) and query sublist i_a,...,i_(z-1),initially(0,c,0,J):

* If a=z,return immediately without reading a private position.
* If lo=hi,then for each j=a..z-1 in increasing order: in dense mode,stream the known exceptional value2^B;in sparse mode,read the B-bit ordinary payload at A+(i_j-lo)B and stream its canonical B+1-bit value.
* Otherwise let mid=floor((lo+hi)/2),read the b-bit private position v at1+b+mid*b,and find p=lower_bound(i_a..i_(z-1),v) by ordinary binary comparisons in the query-index list. Recurse Search(lo,mid,a,p). If p<z and i_p=v,then in dense mode read the B-bit payload at A+mid*B and stream its canonical B+1-bit value;in sparse mode stream2^B. Advance p by1 after a match. Recurse Search(mid+1,hi,p,z).

The query sublists maintain the predecessor-order relation with the stored position list. In sparse mode,the original insertion-rank proof applies:an unmatched query in an empty interval has precisely lo exceptions before it,hence ordinary rank i_j-lo. A match is exceptional. In dense mode,the list enumerates precisely all ordinary entries:matches have payload rank mid,and unmatched queries are exceptional. These observations give correctness by induction on the recursion. In-order traversal emits EXACTLY the requested J values in INCREASING logical-index order,independently of private branches and mode. Payloads are emitted one at a time;there is no database-valued result array or unencoded table. A normal value's leading zero is computed and its B payload bits are streamed;an exception emits1 followed by B computed zeros.

All private flag/count/position/payload reads are charged. The loaded header and current search path occupy O(E^2) transient register bits;they are loaded during THIS query from charged probes and discarded afterward. Sharing a tree node is part of the single search algorithm,not a claim that a sequence of separate logical table lookups becomes free through a persistent cache. All register copies,branch computations and stack work are charged U. The O(JE)-bit query-index list is independent of DB;sorting,partitioning and all its memory work are also charged U. No state is retained between requests.

The actual stored-position tree has length c=min(f,r-f)<=r/2<2^b,so its height is at most b. At depth d,it has at most2^d nodes and at most J visited nodes,because each distinct query takes at most one path at that depth. Thus define the PUBLIC integer
V(b,J)=sum_(d=0)^(b-1) min(2^d,J).
At most V private positions are read,and each costs b probes. At most J ordinary payloads are read,each B bits. Including the one header read,the per-server probe count is at most
B*J+1+b+b*V(b,J).
The no-exception branch uses only1+BJ probes. Repeated reads,if any,are counted;the specified balanced traversal visits each selected position once.

## Exact-level joint exception/payload envelope

For f>=1 put h=ceil(log2(f+1))=floor(log2 f)+1. The specified median tree on f sorted positions has EXACTLY
N_d(f)=min(2^d,max(0,f-(2^d-1)))
nodes at depth d. To verify this,split the tree into left/right subtrees of sizes floor(f/2) and floor((f-1)/2). Induction gives full levels before the last and the displayed residual at the last;their sizes differ by at most one. Equivalently,levels0..h-2 are full and level h-1 has f-2^(h-1)+1 nodes. This includes h=1,whose earlier-level sum is empty.

Every visited depth-d node has a nonempty query sublist,and these sublists are disjoint. Thus at most min(N_d(f),J) such nodes are visited. Define W(0,J)=0 and,for f>=1,
W(f,J)=V(h-1,J)+min(f-2^(h-1)+1,J).
This bounds total private position reads in a search on a list of length f,and is at most min(f,V(h,J)). For the new codec,use list length c=min(f,r-f) when f>=1. The query indices are DISTINCT,so at most min(J,r-f) ordinary payloads are read. The no-exception branch costs H_0=1+BJ;for f>=1 the per-server cost is at most
H_f=1+b+B min(J,r-f)+b W(min(f,r-f),J).
All flag,count,position and payload probes are included. No simultaneous attainability of the component bounds is asserted.

The shorter-list guaranteed per-server price is the mathematical maximum
K_list(B,r,J)=max(H_0,max_(1<=f<=r) H_f).
Here is its exact evaluation using at most THREE explicit terms. Always include H_0. Put g_d=floor((r-1)/2) and include
D=1+b+B min(J,g_d)+b W(g_d,J).
If r>=2,put f_s=max(1,min(floor(r/2),r-J)) and also include
A_s=1+b+B min(J,r-f_s)+b W(f_s,J).
Then K_list is the maximum of these included terms. The case r=1 has no sparse positive-count branch,and the two included terms suffice.

For proof,W(f,J) is nondecreasing with integer increments0 or1. Within a fixed height this follows from its displayed formula;at f=2^h-1 to f+1=2^h it increases by exactly1. On the sparse range1<=f<=floor(r/2),the payload stays BJ until f reaches r-J;after that,each increment loses B payload probes and gains at most b position probes. Since every coded choice has b>=4 and B>=2b>b,the maximum is at the clamped integer f_s,including r-J=0. On the dense range,put g=r-f,so0<=g<=g_d. Both min(J,g) and W(g,J) are nondecreasing in g;the maximum is at g_d. This proves the three-term formula WITHOUT scanning r private or dummy counts.


First consider the RESTRICTED option that permits only h=r or the shorter-list fallback. This is exactly the full-bitmap algorithm:eligibility is fB>=r+b,and it is used when r<bW(min(f,r-f),J). Its per-count bound H_f remains valid,and K_list bounds it. We derive another bound for that restricted option without scanning f. Put
q=ceil((r+b)/B), a=min(q-1,floor(r/2)),
M=max(b W(a,J),min(r,b W(floor(r/2),J))),
G=1+b+BJ+M,
and define the restricted public price K_base(B,r,J)=min(K_list(B,r,J),G).
Here q>=1,so a>=0. If f<q,the bitmap cannot fit;min(f,r-f)<=min(q-1,floor(r/2))=a bounds its list-directory cost by bW(a,J). If f>=q,the bitmap fits,and its deterministic selection test gives directory cost at most min(r,bW(min(f,r-f),J))<=min(r,bW(floor(r/2),J)). Therefore M bounds the directory cost for EVERY positive count. Their payload bound is at most BJ and header at most1+b. The no-exception branch costs1+BJ<=G. This proves G and hence the minimum K_base are valid worst-case bounds. They need not be attained and K_base need not equal the maximum of the new per-count envelopes. Both K_list and G are at least1+BJ,so K_base>=1+BJ. Also K_base<=K_list holds for every width,r,J. Only O(b) integer work beyond the preceding formula is required.


For the FINAL block-prefix algorithm,the selected directory bound is the minimum eligible D_h strictly below the list bound,or the list bound if no such h exists. Because h=r is included,this is no larger than the restricted full-bitmap algorithm's per-count directory bound. Header and payload bounds coincide,so K_base remains safe. For each PUBLIC h in H(r),put
q_h=ceil((r+L_h b)/B), a_h=min(q_h-1,floor(r/2)),
G_h=1+b+BJ+max(bW(a_h,J),D_h).
If f<q_h,the actual selected directory bound is at most the list bound,and min(f,r-f)<=a_h bounds it by bW(a_h,J). If f>=q_h,the h option is eligible;the selected directory bound is at most D_h (including the case where the list bound is smaller). Thus G_h bounds every positive-count case and also H_0. These statements include q_h>r,where the first case covers all positive counts. Define the FINAL guaranteed public price
K_rank(B,r,J)=min(K_base(B,r,J),min_(h in H(r)) G_h).
Every term is a safe upper bound,so their minimum is safe. Every term is at least1+BJ,so that lower bound survives. K_rank<=K_base at every width. No attained-worst-case or optimality claim is made. Evaluating all O(b^2) options requires polynomial(E) bit work,without scanning any private count or database.

Computing W needs at most b<=E powers/minima/additions on O(E)-bit counters,so the price and selector cost polynomial(E) bit work. For each fixed f,the shorter-list H_f is no larger than the original exception-list envelope:the payload term is identical,and min(f,r-f)<=f implies W(min(f,r-f),J)<=W(f,J). Therefore K_rank is at most the original exact-level price at EVERY fixed width. Independently for each physical server,
1+BJ<=K_rank(B,r,J)<=BJ+1+b+bV(b,J).
The two servers may have different private counts and modes;their prices are bounded separately by this same public K_rank.

