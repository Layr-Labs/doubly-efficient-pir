# Kind16: carry ordinary ranks across cheap bitmap gaps

Integral to FINAL U80. Retain every kind0 through15 algorithm,guard,price and fallback.  This addition improves finite guaranteed bit probes,with every public computation and transient bit operation charged.

## Guard and unchanged fixed state

Offer PUBLIC kind16 under EXACTLY the kind15 availability guard in exact-mask-directories.md: B>=2b,the ACTUAL base4 layout has exactly ONE coded helper with even dimension e>=4,and r=N=2^e<=E^4,where E=ceil(log2 n) and b=ceil(log2 r). Offer the SAME coarse widths h in H(r) with4<h<=min(r,2b^2) and fine width g=4. The coarse width need not divide r or be a multiple of4. All other layouts retain the full preceding portfolio.

For private f>0 put c=min(f,r-f),k=ell(c),and let the rare class be ordinary iff2f>r. Use EXACTLY the fixed kind15 state,including its folded rare global fields,rare local fields,exceptional-membership bitmap,full B-bit ordinary payloads,header and end padding. In particular L=ceil(r/h),h_j=min(h,r-jh),V_j=ceil(h_j/4),
 G=sum_(1<=j<L)min(ell(min(jh,r-jh)),k),
 W=sum_(0<=j<L)sum_(1<=v<V_j)min(ell(4v),k), M=r+b+G+W.
Eligibility remains fB>=M and state length remains rB+1. The global field at jh stores the rare prefix if2jh<=r,and the rare suffix otherwise;the local field at jh+4v stores the rare count in[jh,jh+4v). Every field has the same explicit offset and width as in exact-mask-directories.md. Flag0 retains the direct B-bit representation. The only new feature is which of these already stored fields the decoder reads.

## Public price for each original physical mask

For each q in[0,N),generate the ORIGINAL physical requests X(q)={q xor M_e u:u in W_e} and sort them,exactly as in kind15. Group them into coarse blocks j and then fine subblocks v. Within each queried pair(j,v) let s=jh+4v and t be the last requested index there. Let p be the last requested index in the PREVIOUS queried fine subblock,even if that previous subblock belongs to another coarse block;before the first query set p=-1. Define
 A=t-s+1, w=min(ell(4v),k) for v>0,and w=0 for v=0,
 R=A+w, C=t-p.
Here R is the full cost of restarting from the stored local rare prefix,assuming the coarse rare prefix has already been obtained. C is the cost of carrying the ordinary rank after p and scanning all bitmap bits from p+1 through t. Both include all requested bitmap bits and every intervening scanned bit. Since p<s, C-A=s-p-1>=0.

For a queried coarse block j let p_j be the last requested index BEFORE this block (or-1 initially),t_j its last requested index,and g_j=min(ell(min(jh,r-jh)),k) if j>0,else0. Define
 F_j(q,h,k)=min(t_j-p_j, g_j+sum_(queried fine subblocks v in j)min(R,C)),
 F_carry(q,h,k)=sum_(queried coarse j)F_j(q,h,k),
 D_carry(h,k)=max_(0<=q<N)F_carry(q,h,k).
All quantities are finite integers generated from the original query set. No averaging over q,untransformed labels,independent-field maxima,or empirical advice table is used.

The two entries in F_j describe decoder paths. The first carries the ordinary rank through the ENTIRE bitmap span from p_j+1 to t_j and reads NO global or local field in this coarse block. The second reads the one global field for this block if j>0,and,for each queried fine subblock,chooses independently between the restart and carry paths. Even when the second path reads an unused global field,the charge g_j includes it. Initial ordinary rank before index0 is0. A tie between the two block paths chooses the second;within it,a tie chooses carry. These fixed conventions use public requests and charged f alone.

Since min(R,C)<=R and the first entry is another option,F_carry(q,h,k)<=F_(h,k)(q) from kind15 for every mask. Consequently D_carry(h,k)<=D_exact(h,k). This comparison is pointwise and does not require the maximizing masks to coincide.

## Complete physical decoder

Read flag/count once,regenerate the private format choice below,and use the SAME bases A_G,A_L,A_bitmap,A_payload and short-block offset formulas as kind15. Maintain ordinary rank immediately AFTER the previous requested index p;initially p=-1 and rank0. Generate all groups and both prices for the current coarse block without reading state. If the first block path is cheaper,scan consecutive bitmap bits from p+1 through t_j. If the second is selected,read its full global field once and obtain the exact coarse rare prefix R_j,by complementing the stored suffix as c minus that suffix when2jh>r;R_0=0.

For each queried fine subblock on this second path,if carry is selected,scan from p+1 through t. If restart is selected,read the local field at its explicit kind15 offset for v>0 (use0 for v=0),add it to R_j,and convert the resulting rare prefix at s into ordinary rank:use the prefix itself if rare means ordinary,and s minus it otherwise. Scan from s through t. Both block paths process every bitmap position they scan. At each scanned index FIRST emit any requested value using the CURRENT ordinary rank:emit2^B on an exceptional bit,otherwise read its FULL B-bit payload at A_payload+B*rank. AFTER this output step (or immediately at an unrequested position),increment rank iff the bitmap bit is ordinary. Maintain p as the last requested index when moving to the next group. Stream the same canonical B+1-bit values in the original sorted order.

An induction on scanned positions proves that rank is the number of ordinary values strictly before the current position. For carry,this follows from the maintained rank after p;for restart,it follows from the stored exact rare prefixes and their specified conversion. The induction remains valid across arbitrary skipped coarse/fine blocks,nondividing h,short final blocks,and either rare class. Every requested value is therefore exactly recovered. A whole-coarse carry costs precisely t_j-p_j metadata probes. A restarted coarse path costs precisely g_j+sum min(R,C). These scans are disjoint within each selected path,although querying a field and scanning its described bitmap are both charged. Thus actual metadata probes are EXACTLY F_carry for this decoder,with no cached persistent reads or free metadata. The only carried object is a transient rank counter,with its reads,copies,arithmetic and erasure charged as work.

## Uniform public generation and private choice

Enumerate every q,generate/sort its requests,form its queried coarse/fine groups,and evaluate F_j for every offered h and clip0<=k<=b. Update the maximum for each(h,k). Store only one request list,current group data,and polynomially many maxima. This is an explicit algorithm for D_carry,not a claim that an optimizer finds a better bound. In particular,min(R,C)=A+min(k,ell(4v),s-p-1) for v>0 (use the same formula with width0 for v=0),so a width histogram can evaluate clips if desired. Taking the minimum with the whole-block span is done BEFORE summing the blocks and before maximizing over q.

There are at most E^4 masks,E^4 entries per request list,O(E^2) widths and O(E) clips. Generation,sorting,grouping,divisions,addresses,all counter arithmetic,allocations,copies and erasures on O(E)-bit quantities cost a conservative O(E^16) per payload width and O(E^18) across the full O(E^2)-width selector. No asymptotically exponential enumeration is unguarded. As proved for kind15,the single-helper guard in fact implies E<=33 and e<=20;the polynomial charge above still includes the entire enumeration. Recompute and erase these tables in EVERY algorithm that requires them. They are never a persistent client hint,uncharged server state,or advice supplied by Setup.

Let d_15(f) be the retained metadata envelope. Among eligible NEW rows choose the least tuple(D_carry,M,h,4,ell(h-1),Z),with Z the exact number of local fields,as before. Execute it ONLY when its D is STRICTLY smaller than d_15(f);otherwise execute the retained kind15 choice and its tie rules. For f=0 retain flag0. Thus the charged header f plus public parameters determines the fixed format without another mode bit. Define
 d_16(f)=min(d_15(f),all eligible new D_carry),
 H_16(0)=1+BJ,
 H_16(f)=1+b+B min(J,r-f)+d_16(f) for1<=f<=r,
 K_carry(B,r,J)=max_(0<=f<=r)H_16(f).
The payload upper bound retains the B bits per ordinary requested value and every header bit. It is a uniform envelope;separate payload and metadata maxima need not be simultaneously attained by a transformed database.

Compute K_carry using all retained breakpoints,including the exceptional singleton colex cases,clip changes and eligibility cuts. Include ceil(M_(h,k)/B) for every new row/clip (these M already occur for kind15). Inside each remaining nonsingleton interval the new clips,prices and eligibility sets are constant. Taking the minimum with those constants preserves the retained nondecreasing,b-Lipschitz metadata envelope as a function of c. The same payload slope proof therefore applies:for sparse f the payload is constant up to r-J and then decreases by B per increment;for dense f both c and the payload are nonincreasing. Since B>=2b>b,the maximum occurs at z=min(floor(r/2),r-J) clamped to each interval. Include every isolated singleton and f=0. This computes the exact maximum of the stated envelope in polynomial(E) work after profiling,without a scan over all private f.

## All five algorithms and all six resources

Add PUBLIC kind16 after kind15 in the lexicographic(T,C,Ssum,kind,B) selector,only under the stated guard. Its charges are T=2K_carry+d_raw,C=2(B+1)J+d_raw+2e,with the unchanged exact fixed state lengths. Retain all earlier kinds,widths and global RAW. The same strict pruning remains sound because K_carry>=H_16(0)=1+BJ. Setup,Preprocess,Query,Answer and Reconstruct regenerate the SAME public choice. Preprocess serializes the new private choice in the unchanged fixed format;Answer executes the decoder above when chosen. Query and Reconstruct retain every original label,helper association,phase,coefficient and ring operation. The original exact ring identity proves perfect correctness of the bit output.

The fixed-length eligibility argument gives Smax<=n+1 and Ssum<=2n+2 for every private database. The sequential fixed directory encoder retains its charge. For every fixed degree d,E^d=O(nE) since n>2^(E-1);the O(E^18) regenerated public work is therefore included in P=O(n log2 n),with a possibly large finite constant explicitly permitted by big-O. No finite online-work reduction is claimed. If a new row is selected,D_carry<d_15<=A_5<=b^2J,so every actual field/scan is bounded by the retained online envelope. Generation,sorting,rank/address arithmetic,bitmap processing,all payload/reply bits,client ring arithmetic,public profiling,copies and erasures cost O((T+1)polynomial(E)). The retained kind1 bound gives T<=n^gamma polynomial(E),and K_carry>=1+BJ gives C<=2T+O(E^2). The retained strict integer gamma<a certificate absorbs every fixed logarithmic factor. Hence T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the SAME exact primary rational a.

All prior candidates remain,so selected finite T cannot increase. Other selected finite resources may change when another width wins;no universal finite communication or work monotonicity is asserted. Setup is deterministic and target independent. Each server's received e-bit mask is uniform,including dummy masks for RAW retrieval. Its entire deterministic view,including branch/path choices,carried ranks,field/bitmap/payload addresses,read values,public table generation,temporary operations and replies,is a function only of that uniform mask,public n and its fixed setup. Its distribution is therefore exactly target independent. All transient state is erased with charged work. There is no persistent client hint,server-to-server communication,additional physical server,or extra round.
