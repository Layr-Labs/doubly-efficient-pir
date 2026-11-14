# Kind18: backward local scans with exact carried ranks

This file is integral to the complete FINAL U71 construction and all six claims. Retain every complete kind0 through17 algorithm,guard,price and fallback. The exact primary rational a is unchanged. The new kind improves finite guaranteed bit probes by adding one complete decoder path to each queried fine group. Every field,bitmap scan,full payload,buffer operation and public computation is charged.

## Guard and identical complete fixed representation

Offer PUBLIC kind18 under EXACTLY the kind17 guard and public family in general-carry-partitions.md:the ACTUAL base4 layout has exactly ONE coded helper,N=r=2^e with even e>=4,r<=E^4,and B>=2b,where E=ceil(log2 n),b=ceil(log2 r). For each g in{2,3,4,5,6,7,8},offer EVERY integer g<h<=min(r,2b^2).

For f>0,c=min(f,r-f),k=ell(c),use EXACTLY the complete kind17 state,field meanings,widths,offsets and short-tail conventions. In particular rare means ordinary iff2f>r,L=ceil(r/h),h_j=min(h,r-jh),V_j=ceil(h_j/g),and
 G=sum_(1<=j<L)min(ell(min(jh,r-jh)),k),
 W_j=sum_(1<=v<V_j)min(ell(gv),k),W=sum_j W_j,M=r+b+G+W.
Eligibility is fB>=M. State is flag1,the b-bit f-1 count,all complete folded global fields,all complete local rare-prefix fields,the r exceptional-membership bits,all FULL B-bit ordinary payloads in original logical order,and end zeros to rB+1. Flag0 is unchanged. A local field at jh+gv,1<=v<V_j,stores the rare count in[jh,jh+gv),in min(ell(gv),k) bits. Its complete address is
 A_L+sum_(z<j)W_z+sum_(1<=w<v)min(ell(gw),k),
where A_G=1+b,A_L=A_G+G,A_bitmap=A_L+W,A_payload=A_bitmap+r. Global field addresses and folded suffix-to-prefix conversion are the complete kind17 formulas. Explicit charged boundary sums remain a uniform fallback inside r<=E^4. No field or extra bit is added by kind18.

## Complete paths and exact public metadata price

For EVERY q in[0,N),generate/sort the ORIGINAL physical requests X(q)={q xor M_e u:u in W_e}. Group them by coarse j and fine v. In a nonempty queried fine group let a be its FIRST requested index,t its LAST,s=jh+gv,and p the last request in the preceding queried group,including across coarse blocks (p=-1 initially). Define
 C=t-p,
 F=t-s+1+min(ell(gv),k) for v>0,and F=t-s+1 for v=0.
These are the retained complete carry and forward-restart prices. Offer a backward restart ONLY if d=s+g<min((j+1)h,r),strictly. This condition means the NEXT local field really exists inside this coarse block. Its price is
 R=d-a+min(ell(g(v+1)),k).
If that strict condition fails,set R=infinity and do not offer the path. In particular the final local subblock of every coarse block,including the actual short last block,never reads a fictitious next-local field or an uncharged next-global endpoint.

For each queried coarse block let p_j be the last request before it or-1,t_j its last request,and g_j=min(ell(min(jh,r-jh)),k) if j>0,else0. Put
 F_j^both=min(t_j-p_j, g_j+sum_(queried fine groups in j)min(C,F,R)),
 D_both(h,g,k)=max_(0<=q<N)sum_(queried coarse j)F_j^both.
The first coarse path is the complete carried bitmap span with no directory. The second pays the complete global field once and picks the cheapest complete fine-group path. Coarse ties choose the directory path;fine ties choose carry,then forward,then backward. Every term is an actual physical read cost. Prices are summed BEFORE taking the maximum over EVERY original mask. No average mask,untransformed label family,independent component maximum,or empirical advice table is used.

The old carry/forward choices remain in every group,so F_j^both<=F_j from kind17 for each actual mask. Therefore D_both<=D_all pointwise in every public geometry and clip. This comparison does not assume the maximizing masks coincide. It also counts repeated reads explicitly:if a local field is used by a backward path and again by the following forward path,it is read and charged TWICE. No unmentioned field or bitmap cache is used.

## Full backward decoder and correctness

Read flag/count once and regenerate the private choice below. As in kind17,maintain ordinary rank immediately AFTER the preceding requested index p;initially rank0 before index0. Generate the complete current coarse/fine groups and path prices from requests and charged f. A whole-coarse carry executes the full old scan. On the directory path load the one complete global field,if j>0,and recover exact rare prefix R_j before jh by the retained folded suffix conversion;R_0=0. Carry and forward fine paths execute EXACTLY kind17,including output-before-increment ranks.

For a backward fine path,the strict guard supplies the complete next-local field at boundary d=s+g. Read it at
 A_L+sum_(z<j)W_z+sum_(1<=w<v+1)min(ell(gw),k)
in min(ell(g(v+1)),k) bits. Add its value to R_j to obtain the exact rare prefix before d. Convert it into ordinary rank before d:use this prefix itself if rare means ordinary,and d minus it otherwise.

Scan bitmap indices d-1,d-2,...,a,including EVERY requested and unrequested position in that interval. Immediately before processing i,the reverse counter is the ordinary count strictly before i+1. Read its exceptional bit. If ordinary,DECREMENT the counter FIRST;the counter now gives the ordinary rank strictly before i. If requested,emit into a charged temporary group buffer the exceptional value2^B or read the FULL B-bit ordinary payload at A_payload+B*counter. On an exception the counter does not decrement. At the first requested index visited,t,retain the ordinary count before t+1:save the counter BEFORE removing t,or equivalently the after-removal counter plus its ordinary-bit indicator. This saved value is the carry rank AFTER t.

The group contains at most g<=8 requests. Store their canonical B+1-bit values in the buffer with their known original group associations;after the reverse scan,output them in INCREASING requested-index order. Charge every buffered bit written,read,copied and erased. Restore the saved ordinary rank after t and continue with the next group exactly as before. Thus replies retain the original sorted query order and no client association,phase or coefficient changes. Buffer space is at most g(B+1)+O(E) transient bits;all its work and erasure are explicit.

The initial reverse rank is exact by the stored rare prefixes. Removing one ordinary membership bit changes the count before i+1 into the count before i;an exception leaves it unchanged. Induction therefore recovers each requested value exactly. Restoring the retained rank after t proves the forward/carry invariant for every later group,even if the reverse path already scanned some later bitmap positions:those positions are read and charged AGAIN if a later carry scans them. This handles both rare classes,zero clipped widths,all coarse/fine boundary positions and every short tail. The new path metadata cost is EXACTLY its complete local field plus d-a bitmap bits. The coarse/global and other fine path costs are the literal prices above. Full ordinary payloads and header bits retain their separate charges.

## Uniform profiling,private selection and public maximum

Explicitly enumerate every q,generate/sort X(q),group it,and compute the stated complete path prices for every offered(h,g) and clip0<=k<=b. Update the corresponding integer maximum. Retain only one mask's list,current group data and polynomially many maxima. The definition itself is a finite exhaustive algorithm and a proof of its upper bound for every received mask.

An optional histogram implementation uses this exact identity. Write A=t-s+1,w=ell(gv) (w=0 at v0),B=d-a,z=ell(g(v+1)) when backward is allowed,and C=t-p. Then
 min(C,A+min(k,w),B+min(k,z))=u+min(k,v-u),
where u=min(C,A,B),v=min(C,A+w,B+z). When backward is absent omit its entries. Here0<=v-u<=b. This follows by distributing the minima into min(C,k+min(A,B),A+w,B+z). It is only a speed optimization;the full literal-clip enumeration already specifies the uniform algorithm.

Under N<=E^4 there are at most E^4 masks,E^4 requests per list,O(E^2) pairs and O(E) clips. Charge every sort,group computation,comparison,division,address,counter operation,allocation,copy and erasure. A conservative O(E^20) per width and O(E^22) across ALL payload widths includes even direct boundary sums. Recompute and erase these public tables in every algorithm that needs them. No advice or persistent client table is assumed. The retained guard certificate even bounds E<=33,e<=20,but the algorithm charges the entire finite enumeration rather than treating it as free.

Let d_17(f) be the COMPLETE retained metadata envelope. Among eligible new rows choose the least tuple(D_both,M,h,g,ell(h-1),Z),with Z=sum_j(V_j-1). Use it ONLY if its D is STRICTLY below d_17(f);otherwise execute the full retained kind17 choice and tie convention. Charged f and public parameters determine the format without another mode bit. Define
 d_18(f)=min(d_17(f),all eligible new D_both),
 H_18(0)=1+BJ,
 H_18(f)=1+b+B min(J,r-f)+d_18(f) for1<=f<=r,
 K_both(B,r,J)=max_(0<=f<=r)H_18(f).
These are uniform envelopes,not a simultaneous-attainment claim about independent maxima.

Retain every old breakpoint and isolated singleton,including clip,guard and eligibility cuts. Include all ceil(M_(h,g,k)/B) cuts (the same fields already occur in kind17). Between cuts the new clips,eligibility sets and prices are constant. Minima with them preserve the retained nondecreasing,b-Lipschitz metadata envelope in c=min(f,r-f). Since B>=2b>b,the complete old slope proof remains:the sparse-side payload is constant until r-J then decreases by B per count,and on the dense side both c and payload are nonincreasing. Evaluate z=min(floor(r/2),r-J) clamped to each interval,every isolated singleton,and f=0. This computes the EXACT maximum of the stated envelope in polynomial(E) further work without an unguarded scan over private counts.

## All algorithms,all resources and complete-view privacy

Add PUBLIC kind18 AFTER kind17 in the same lexicographic(T,C,Ssum,kind,B) selector,only under the stated guard. Its charges are T=2K_both+d_raw,C=2(B+1)J+d_raw+2e,and the unchanged exact fixed state lengths. Keep all earlier kinds,widths and global RAW. Since K_both>=H_18(0)=1+BJ,the retained strict pruning and tie rules remain sound. Setup,Preprocess,Query,Answer and Reconstruct regenerate the SAME complete public choice. Preprocess writes the stated complete fixed format;Answer executes the new private decoder when chosen. Query and Reconstruct retain all original chunks,labels,coefficients and phases. The original exact ring identity then gives perfect bit correctness.

Fixed state eligibility gives Smax<=n+1,Ssum<=2n+2. Every fixed power E^d is O(nE),since n>2^(E-1),so the entire O(E^22) regenerated public work plus retained sequential encoding is included in P=O(n log2 n),with its possibly large finite constant charged. A selected new D is below d_17<=A_5<=b^2J. Each field,scan,rank/address update,full payload/reply operation and buffer operation is therefore bounded by O((T+1)polynomial(E)). The added public computation and its erasure have the same form. Retained kind1 bounds selected T by n^gamma polynomial(E),and K_both>=1+BJ bounds C by2T+O(E^2). The unchanged strict integer gamma<a certificate absorbs every fixed logarithmic factor. Jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the SAME exact primary rational a. No finite online-work monotonicity is claimed.

Every preceding complete candidate remains,so selected finite T cannot increase. Finite C or work may change if another width wins;no universal monotonicity for them is asserted. Setup is deterministic and target independent. Each server's full received mask remains uniform for every target,including RAW dummy masks. Its complete deterministic view,including public profile generation,private format/path choices,backward scans,buffer writes/reads/erasures,addresses,read values,carried ranks and replies,is a function only of that mask,public n and its fixed setup. Its complete distribution is exactly target independent. The client remains stateless,the protocol one-round and two-physical-server,with no extra communication or persistent hint.
