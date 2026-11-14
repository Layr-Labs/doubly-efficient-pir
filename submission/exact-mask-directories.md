# Kind15: guarded exhaustive physical-mask directory prices

This is an integral part of the complete FINAL U69 construction and all six joint claims. Retain every complete kind0 through14,algorithm,guard,price and fallback. The exact primary rational a is unchanged. The new type improves finite guaranteed probes by directly pricing the original physical requests in the guarded case below. No empirical table or earlier acceptance is a proof premise.

## Public availability and complete fixed formats

Offer kind15 ONLY when B>=2b,the ACTUAL base4 layout has exactly ONE coded helper of dimension e>=4,and r=N=2^e<=E^4,where E=ceil(log2 n),b=ceil(log2 r). All other layouts keep the complete retained portfolio. The helper starts at0 and its dimension is even. RAW suffix bits retain their exact separate charge. For each h in the original public H(r) satisfying4<h<=min(r,2b^2),offer the fixed two-level format with fine width g=4. The coarse h need NOT be a power of two or a multiple of4. This family has polynomial(E) size.

For f>0,set c=min(f,r-f),k=ell(c),ell(0)=0. The rare class is ordinary iff2f>r. Put L=ceil(r/h),h_j=min(h,r-jh),V=ceil(h/4),V_j=ceil(h_j/4). Store every noninitial coarse rare-prefix/suffix field and every noninitial local rare-prefix field in EXACTLY the complete fixed representation of weighted-query-profiles.md,valid for arbitrary h and g. Specifically,the global field at boundary jh has width min(ell(min(jh,r-jh)),k) and stores the rare prefix if2jh<=r,the rare suffix otherwise. A local field at jh+4v,1<=v<V_j,stores the rare count in[jh,jh+4v),in min(ell(4v),k) bits. Full coarse blocks have V-1 local fields;the SHORT last block has its actual V_last-1. Every field represents its interval count because that count is bounded by both the interval length and c.

Let G_k(j) sum the first j global widths,G=G_k(L-1),W_j=sum_(1<=v<V_j)min(ell(4v),k),W=sum_j W_j,and M=r+b+G+W. The retained folded/global and local histograms compute these sums and partial offsets in polynomial(E) work. Eligibility remains fB>=M. Serialize flag1,f-1 in b bits,all global fields,all local fields,the r exceptional-membership bits,all ordinary B-bit payloads in original logical order,and end zeros to total rB+1 bits. The prepadding length1+M+(r-f)B<=rB+1 follows exactly from eligibility. Flag0 remains the same direct B-bit representation. Nothing adds an unstored count,adaptive slot or free lookup.

## Exact public metadata profile

For EACH q in[0,N),generate the original physical request set
X(q)={q xor M_e u:u in W_e},
using the EXACT W_e and M_e from proof.md. Sort its J distinct indices. This uses the actual parity/complement action,not untransformed kernel labels. Define J_h(q) as the distinct coarse indices floor(i/h) hit by X(q). For each queried pair(j,v),with v=floor((i-jh)/4),let last_(j,v)(q) be its last requested index. The complete metadata cost of the fixed decoder is EXACTLY
F_(h,k)(q)=sum_(j in J_h(q),j>0)min(ell(min(jh,r-jh)),k)
 +sum_(queried(j,v),v>0)min(ell(4v),k)
 +sum_(queried(j,v))(last_(j,v)(q)-(jh+4v)+1).
The first sum is one full global field per queried noninitial coarse block,the second is one full local field per queried noninitial local subblock,and the third is its precise bitmap prefix scan. This formula handles every nondividing h/4 boundary and the actual short final block. Define
D_exact(h,k)=max_(0<=q<N) F_(h,k)(q).
This is a finite integer maximum over EVERY possible received mask. No average-mask or arbitrary-J-subset hypothesis is used. Unlike separate Top/scan bounds,the three terms are summed BEFORE taking one maximum.

Compute it explicitly:initialize all D values to0;for q=0..N-1,generate/sort X(q),and for each offered h group its entries by(j,v). On each new coarse j>0 add its global width once;on each new local v>0 add its local width once;charge the scan through its final requested index. For all clips0..b,update the corresponding D with the larger total. A width histogram and its suffix sums can compute all clipped field totals together. Retain only one mask's sorted list,current histograms and the polynomially many maxima. This algorithm is the profile definition,so exhaustion proves the upper bound for every mask without an unexecuted optimization claim. All public generation,sorting,arithmetic,allocations,copies and erasures are charged;the table is regenerated in each algorithm where required and is never supplied as free advice.

The guard N<=E^4 is ESSENTIAL:there are at most E^4 masks and J<=N<=E^4 entries per list. There are O(E^2) offered h and O(E) clips. Standard bit arithmetic on O(E)-bit counters,including divisions and sorting comparisons,gives a conservative O(E^12) profile-generation bound at a width and O(E^14) across all O(E^2) widths. Workspace is polynomial(E),and all of it is transient. No loop over an exponentially large mask cube is hidden in an unguarded case.

For completeness,the stated guard even implies the helper dimension is at most20,without an extra advice parameter. The actual base4 decomposition with only one coded helper has floor(n/B)<=N+15. Thus n<B(N+16)<=4E^2(E^4+16). At E=34,the latter is6179291648<2^33,contradicting n>2^(E-1). This failure persists at larger E because ((E+1)/E)^6<2 for E>=34. Therefore E<=33,N<=33^4=1185921,and N a power of4 implies N<=4^10,e<=20. The general polynomial bound above does not rely on ignoring any finite cost. The displayed finite inequalities have this completed integer certificate:

```python
assert 4*34**6+64*34**2 == 6179291648 < 2**33
assert 35**6 < 2*34**6
assert 33**4 == 1185921
assert 4**10 <= 33**4 < 4**11
```


## Complete decoder and correctness

After reading flag/count ONCE,regenerate its private format choice below. In a new row,use bases A_G=1+b,A_L=A_G+G,A_bitmap=A_L+W,A_payload=A_bitmap+r. Group the ORIGINAL sorted requests by coarse j and local v as above. Read a complete global field ONCE for j>0,at A_G+G_k(j-1),and recover the exact rare prefix R_j directly or as c minus the loaded rare suffix according to2jh<=r. Set R_0=0. Read a queried local v>0 field at
A_L+sum_(z<j)W_z+sum_(1<=w<v)min(ell(4w),k),
with width min(ell(4v),k);use local prefix0 for v=0. At s=jh+4v,add it to R_j for the rare prefix before s. Convert to ordinary rank by taking that prefix if the rare class is ordinary,and s minus it otherwise.

Scan actual exceptional-membership bits from s through last_(j,v)(q). At EACH scanned index FIRST process any requested output using the CURRENT ordinary rank:emit2^B on an exception,or read the FULL B-bit ordinary payload at A_payload+rank*B. AFTER the output step (or immediately at an unrequested index),increment rank once if the bit is ordinary. Stream canonical B+1-bit ring values in original sorted-index order. All header,field,bitmap and payload bits are charged persistent probes. Every address,rank update,computed output bit,temporary copy and erasure is charged work.

Stored interval counts give the exact rare prefix at each scan start. Its conversion gives the exact ordinary rank. Induction over scanned membership bits proves exact payload recovery,including both rare classes and every short coarse/local tail. This decoder is correct for arbitrary sorted distinct indices. For actual PIR queries its metadata reads are precisely F_(h,k)(q),so D_exact bounds them for EVERY DB,target and received mask. Full payload reads remain bounded by B min(J,r-f). No client association or coefficient changes:Query and Reconstruct retain every original u,chunk,phase and coefficient as in proof.md. The original ring identity then gives perfect bit retrieval.

## Private choice and exact public maximum

Let d_14(f) be the complete retained metadata price. Among eligible NEW rows choose the least tuple(D_exact,M,h,4,ell(h-1),Z),where Z is the exact total number of local fields. Use it ONLY if its D is STRICTLY smaller than d_14(f);otherwise execute the complete retained kind14 mode and tie convention. Thus the charged f and public parameters determine the whole representation without another bit. For f=0 keep flag0. Put
 d_15(f)=min(d_14(f),all eligible new D_exact),
 H_15(0)=1+BJ,
 H_15(f)=1+b+B min(J,r-f)+d_15(f),1<=f<=r,
 K_exact(B,r,J)=max_(0<=f<=r)H_15(f).
These are uniform upper envelopes;no claim is made that all separate bounds are jointly attained by a legal transformed input.

Retain every kind14 breakpoint,including singleton bounded-colex cases,cubic-colex guards,clips and eligibility cuts. Add ceil(M_(h,k)/B) for every new h and clip. Between cuts the new prices and eligibility sets are constant in f. Minima with these constants preserve the old nondecreasing,b-Lipschitz metadata envelope in c=min(f,r-f) on every nonsingleton interval. Old exceptional singletons stay isolated. Therefore evaluate H_15 at z=min(floor(r/2),r-J) clamped to each interval,every singleton,and f=0. The same explicit payload/metadata slope proof applies:B>=2b>b,on the sparse side the payload is constant then decreases by B per count,and on the dense side both c and payload are nonincreasing. Clip and eligibility jumps are explicit cut boundaries. This computes the EXACT maximum of the stated envelope in polynomial(E) work without scanning private counts.

Add PUBLIC kind15 ONLY under the public availability guard. Its T=2K_exact+d_raw,C=2(B+1)J+d_raw+2e,and fixed states are the unchanged formulas. Put type15 AFTER type14 in the same lexicographic(T,C,Ssum,kind,B) selector. Retain every earlier width/type and global RAW. All five algorithms regenerate this SAME choice;Preprocess and Answer execute the complete new encoding/decoder when selected,while Query/Reconstruct use the original masks and associations. The strict lower-bound public pruning from dyadic-query-partitions.md remains exact because K_exact>=H_15(0)=1+BJ;equality still retains every tie comparison. Since d_15<=d_14 pointwise,the extra type cannot increase selected T. Communication could change if another width wins;no universal finite C monotonicity is claimed.

## Joint resources and complete-view privacy

The fixed-state proof is unchanged:Smax<=n+1 and Ssum<=2n+2 for every private input. Public exhaustive profiling has the explicit charged polynomial(E) cost above. For every FIXED degree d,E^d=O(nE),since n>2^(E-1) and an exponential dominates a fixed power (for example use the degree d+2 term of (1+1)^E and adjust a finite prefix). Hence the added O(E^14) public work,plus the retained sequential fixed directory encoding,is included in P=O(n log2 n). This assertion charges the complete exhaustive computation;it does not make its possibly large finite constant free.

When a new row is selected,D_exact<d_14<=A_5<=b^2J. Its actual fields/scans are bounded accordingly. Query generation,sorting,full payload/reply processing,rank/address arithmetic,client ring operations,public profile regeneration,copies and erasures are all O((T+1)polynomial(E)). The original kind1 benchmark remains,so selected T<=n^gamma polynomial(E). K_exact>=1+BJ gives C<=2T+O(E^2). The unchanged explicit strict gamma<a certificate absorbs every fixed logarithmic power. Jointly T,C,U,L=O(n^a),S=O(n),P=O(n log2 n),with the stronger exact state bounds. No smaller exponent or finite online-work monotonicity is asserted;the new public computation can be substantial and is fully charged.

Setup remains deterministic and target independent. Each server's complete e-bit received mask is uniform at every requested bit,including RAW targets with dummy helper index0. Its full deterministic view,including profile regeneration,format choices,addresses,read values,branches,temporary work and replies,is a function only of that mask,public n and its fixed setup. The complete view therefore has exactly the same target-independent distribution. All temporary tables are erased with charged work,there is no persistent client hint or private payload cache,and the protocol remains stateless-client,one-round,two-physical-server and information theoretic.
