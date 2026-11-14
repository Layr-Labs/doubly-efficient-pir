# Kind17: complete bounded coarse widths and several fine widths

This file is integral to the complete FINAL U73 construction and all six claims. Retain every complete kind0 through16 algorithm,guard,price and fallback. The exact primary rational a is unchanged. The new kind enlarges a polynomial-size public directory family;it claims a finite guaranteed probe improvement,not a smaller exponent or faster finite online computation.

## Guard and complete public family

Offer PUBLIC kind17 ONLY under the same guard as kinds15/16:the ACTUAL base4 layout has exactly ONE coded helper,N=r=2^e with even e>=4,r<=E^4,and B>=2b,where E=ceil(log2 n),b=ceil(log2 r). For each integer g in{2,3,4,5,6,7,8},offer EVERY integer coarse width h with g<h<=min(r,2b^2). This includes nonpowers,nondividing h/g,and coarse widths outside the earlier H(r). There are O(E^2) pairs(h,g). If the guard fails,keep the complete retained portfolio.

## Complete fixed representation and offsets

For f>0,c=min(f,r-f),k=ell(c),let rare mean ordinary iff2f>r. Put L=ceil(r/h),h_j=min(h,r-jh),V_j=ceil(h_j/g). Define
 G=sum_(1<=j<L)min(ell(min(jh,r-jh)),k),
 W_j=sum_(1<=v<V_j)min(ell(gv),k), W=sum_j W_j, M=r+b+G+W,
 Z=sum_j(V_j-1).
Offer a row iff fB>=M. Serialize flag1,the b-bit f-1 count,all complete global fields,all complete local fields,the r exceptional-membership bits,all FULL B-bit ordinary payloads in original order,and zeros to length rB+1. The prepadding length is1+M+(r-f)B<=rB+1. Flag0 remains the same direct B-bit representation.

The global field at jh,j>0,has width min(ell(min(jh,r-jh)),k) and stores the rare prefix before jh if2jh<=r,otherwise the rare suffix from jh onward. Its address is
 A_G+sum_(1<=z<j)min(ell(min(zh,r-zh)),k), A_G=1+b.
The local field at jh+gv,1<=v<V_j,stores the rare count in[jh,jh+gv),in min(ell(gv),k) bits. Its address is
 A_L+sum_(z<j)W_z+sum_(1<=w<v)min(ell(gw),k), A_L=A_G+G.
Set A_bitmap=A_L+W,A_payload=A_bitmap+r. Every field is representable because its count is bounded by both its interval length and c. The LAST coarse block uses h_last and V_last,not full-block padding. These are complete fixed fields,not adaptive slots or uncharged endpoint counts. They are the same clipped rare-prefix/suffix format as kinds13..16 with its g now explicitly variable. The actual encoder computes every count from the input table and writes every serialized bit with charged work.

Public sums and offsets may use the retained folded/local histograms. Alternatively,inside this guard a direct loop over every global/local boundary has polynomial(E) size since r<=E^4;charge every boundary computation and O(E)-bit arithmetic. This supplies a complete uniform fallback for every newly offered h and g without an unexecuted offset optimization.

## Exact mask price and full decoder

For every q in[0,N),generate and sort the ORIGINAL requests X(q)={q xor M_e u:u in W_e},with the original phases/associations unchanged. Group requests by(j,v) where j=floor(i/h),v=floor((i-jh)/g). Let s=jh+gv and t be the final request in this group. Let p be the last request in the previous queried group,including across coarse blocks,or-1 initially. Put
 A=t-s+1, w=min(ell(gv),k) if v>0,else0,
 R=A+w, C=t-p.
For queried coarse j let p_j be the last request before that block or-1,and t_j its last request. Let d_j=min(ell(min(jh,r-jh)),k) if j>0,else0. Define
 F_j=min(t_j-p_j, d_j+sum_(queried fine groups in j)min(R,C)),
 D_all(h,g,k)=max_(0<=q<N)sum_(queried coarse j)F_j.
This is a complete finite integer maximum over actual original masks. It sums the costs of complete paths BEFORE maximizing. No average mask or empirical table enters the uniform construction.

Execute EXACTLY the kind16 carry/restart decoder in carried-rank-directories.md with each fine start jh+4v replaced by jh+gv,and each fine field width min(ell(4v),k) replaced by min(ell(gv),k),using the full addresses above. In particular,maintain the ordinary rank AFTER the preceding requested index,initially0 before index0. The whole-coarse path scans every bitmap bit from p_j+1 to t_j and reads no directory. The other path reads the complete global field once (none at j0),recovers the exact coarse rare prefix,then chooses independently within each fine group between carrying from p+1 and restarting from its complete local rare prefix at s. A block-path tie chooses the directory path;within it,a tie chooses carry. A restart converts rare prefix into ordinary rank by using it directly when rare means ordinary,and s minus it otherwise.

Both paths FIRST emit a requested value at the CURRENT rank,reading its FULL B-bit payload if ordinary or emitting2^B if exceptional,and only THEN increment rank on an ordinary membership bit. Every scanned unrequested bitmap bit also advances rank when ordinary. A carry's initial rank is already exact after p;a restart's initial rank is exact by its stored prefix. Induction therefore proves every emitted ring value exact,including both rare classes,zero clipped fields,all skipped blocks and all short tails. The path metadata charges are precisely the two entries in F_j;all addresses,read values,branches,temporary counters and outputs are actual charged operations. The decoder reads no field partly and introduces no persistent cache.

Uniformly compute D_all by exhausting q,sorting its J labels,and evaluating the stated grouping and every clip for every offered(h,g). Retain one request list,current group data and polynomially many maxima. Since there are at most E^4 masks,E^4 labels per list,O(E^2) pairs and O(E) clips,all sorting,grouping,allocations,arithmetic,copies and erasures have conservative polynomial(E) work. Charge O(E^18) at one payload width and O(E^20) across the complete O(E^2)-width public selector,including direct boundary sums if used. Every algorithm that needs these public tables regenerates and erases them with this charge. The same guard proof in exact-mask-directories.md even implies E<=33,e<=20;the stated algorithm still charges the entire enumeration and assumes no advice table.

## Private selection and exact public envelope

Retain the complete d_16(f). Among eligible new rows choose the least tuple(D_all,M,h,g,ell(h-1),Z),and execute it ONLY when its D is STRICTLY smaller than d_16(f);otherwise execute the retained kind16 choice and tie convention. Count f and public parameters determine the full format without another mode bit. Define
 d_17(f)=min(d_16(f),all eligible new D_all),
 H_17(0)=1+BJ,
 H_17(f)=1+b+B min(J,r-f)+d_17(f),1<=f<=r,
 K_all(B,r,J)=max_(0<=f<=r)H_17(f).
These are uniform upper envelopes,not a claim of simultaneous attainment of separate payload/metadata maxima.

To compute K_all,retain every old cut,including all old exceptional singletons,guard/clip boundaries and eligibility cuts. Add ceil(M_(h,g,k)/B) for every new row and clip. There are polynomially many. Within every nonsingleton interval the new clip,eligibility and D values are constant,so taking minima preserves the retained nondecreasing,b-Lipschitz metadata property in c=min(f,r-f). The same exact clamped-z argument applies because B>=2b>b:for sparse f the payload is constant up to r-J and then falls by B per count;for dense f both c and payload are nonincreasing. Evaluate z=min(floor(r/2),r-J) clamped to each interval,every isolated singleton,and f=0. This is the exact maximum of the stated envelope and uses polynomial(E) extra work. It does not scan exponentially many private counts in the uniform algorithm.

## Joint algorithms,resources and complete-view privacy

Add kind17 AFTER kind16 in the same lexicographic(T,C,Ssum,kind,B) selector,only under the stated public guard. Its charges are T=2K_all+d_raw,C=2(B+1)J+d_raw+2e,and the unchanged exact state lengths. Keep all earlier types,widths and global RAW. The public pruning remains sound since K_all>=H_17(0)=1+BJ. Every one of Setup,Preprocess,Query,Answer and Reconstruct regenerates the SAME public selection. Preprocess writes the stated complete private format;Answer executes the preceding decoder when selected. Query and Reconstruct use every original u,chunk,phase,coefficient and ring operation. Their unchanged ring identity proves perfect bit correctness.

Persistent bounds remain Smax<=n+1,Ssum<=2n+2. For every fixed d,E^d=O(nE) because n>2^(E-1). Thus the entire O(E^20) public work and direct boundary computations,including transient allocation/copy/erasure,are included in P=O(n log2 n). The new private decoder is used only if D_all<d_16<=A_5<=b^2J;actual scanned bits and complete fields satisfy this charge. All query generation,sorting,rank/address arithmetic,full payload/reply processing,ring operations,public regeneration and erasure cost O((T+1)polynomial(E)). Retained kind1 still yields T<=n^gamma polynomial(E),and K_all>=1+BJ bounds C by2T+O(E^2). The unchanged strict integer gap gamma<a absorbs every fixed logarithmic factor. Hence jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the SAME exact primary rational a. The polynomial's potentially large finite constant is charged;no finite work monotonicity is claimed.

The portfolio retains every old complete candidate,so selected finite T cannot increase. A new winning width could change finite C or other resources;no universal monotonicity for them is asserted. Setup is deterministic and target independent. Each server's entire received e-bit mask is uniform for every target,including RAW dummy masks. Its complete deterministic view,including chosen g/h,public profiling,private format choices,carry/restart paths,addresses,read values,transient rank counters and reply,is a function only of that mask,public n and its fixed setup. Its distribution is therefore exactly target independent. The client remains stateless,the protocol one-round and two-physical-server,with all temporary state erased and charged.
