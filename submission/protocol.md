# FINAL U44: exact balanced-tree levels sharpen the public probe price

This file and proof.md specify ONE complete uniform stateless-client,one-round,two-server construction for every n>=2. All six claims refer jointly to these algorithms. This scheme retains the odd-ring,exception encoding and thin-width public selector. Answer retains the complete shared exception-tree search and public query-index reply order. The NEW component is an exact-level directory/payload upper price,computed uniformly from n without private data;the public width selector uses it. It uses only the original rational dyadic cone kernel,over the growing ring R_B=Z/(2^B+1). The reconstruction coefficient is the ring inverse of2,not the characteristic3 shorthand2. No prime search,prime gap theorem,irreducible polynomial or external packing lemma is assumed.

The quadratic retrieval principle and dyadic radial kernel are attributed to Henzinger and Ragavan,[arXiv2611.11859v1](https://arxiv.org/html/2611.11859v1),Section6. Their Lemma9.6 converts near-power-of-two prime-field records using their Theorem9.4 succinct encoding to obtain n+1 stored bits per server. Here we instead use the explicit possibly composite ring Z/(2^B+1),whose fixed B-bit payload alphabet has only ONE additional residue,an elementary exception-list encoding,and the complete O(nlog n) bit/address setup analysis. The resulting n+1-bit per-server bound matches,not improves,their published storage bound. The immediate predecessor U43 supplied the complete shared tree search,sorted client association,exception codec,public B in[2E,4E^2] portfolio,charged setup pointers and count-conditioned public probe envelope. U44 retains ALL those algorithms for each fixed width. It bounds the exact number of possible tree nodes at each level,and derives a closed worst-case directory/payload envelope. The proof also corrects the unconditional quadratic expansion by retaining Q(v+I) until the off-cone bracket cancels. No prior acceptance supplies a mathematical premise. No database payload is preloaded into an uncounted cache. The logical ring tables,kernel and base4/exception algorithms are unchanged once a width is fixed. This improves finite guaranteed probe budgets;the primary exponent is unchanged. The repeated binary-search metadata probes are all charged. No previous acceptance or external encoding theorem is a proof premise.

## Public parameters and exact layout

Let E=ceil(log2 n). Consider EVERY integer width B in[2E,4E^2],inclusive. For a fixed coded candidate put m=floor(n/B) and m_B=2^B+1. The selector below chooses the actual width or global RAW. All following ring/chunk/exception definitions first describe one fixed coded candidate. Represent every transient logical/reply ring element by its unique integer in [0,2^B],using EXACTLY B+1 bits,most significant first,including leading zeros. Represent an input B-bit record by its integer in [0,2^B). All arithmetic in R_B is modulo the odd integer m_B,even when that integer is composite. Powers of two are units. The original bit input has zero-based positions0..n-1,as obtained from external i by subtracting1.

Decompose m into base4. In descending k,create a chunk of exactly N=4^k records for each unit of the base4 digit,using at most three chunks per k. Only chunks with k>=2 are encoded by the helper;their dimensions are e=2k>=4. They occupy a contiguous prefix of records,starting at public record offsets s,with no gaps and NO padding. Put r=sum_chunks N. All remaining bits starting at bit position Br form one RAW suffix of length d_raw=n-Br. Since the omitted two lowest base4 digits contain at most15 records,and the unfinished record has fewer than B bits,
0<=d_raw<16B.
When no helper chunk exists,RAW is the entire database. The definitions and algorithms still apply.

For each physical server t,concatenate its helper F_t tables logically into an array V_t of EXACTLY r ring records,ordered by chunks and increasing x within each chunk. Logical index s+x therefore accesses the table point x in the chunk starting at record s. This logical array is TEMPORARY and is erased after the encoding below;it is not a second persistent state. Put w=ceil(log2(r+1)) when r>0. Because r<=n/B and a helper implies E>=2,we have w<=E and B>=2E>=2w.

## Complete fixed-length exception encoding

For ANY length-r vector V over [0,2^B],r>0,let f be the number of exceptional entries equal to2^B and list their increasing zero-based positions j0<...<j_(f-1). Every other entry is representable in exactly B bits. The stored array Enc(V) has EXACTLY rB+1 bits:

* If f=0,store a flag0 followed by all r ordinary B-bit values.
* If f>=1,store flag1,then f in exactly w bits,then the f increasing positions in exactly w bits each,then the r-f ordinary B-bit values in their original relative order. Append zero bits to reach rB+1.

The exceptional branch before padding uses1+w+fw+(r-f)B bits. Since f>=1 and B>=2w,we have(f+1)w<=2fw<=fB,so its length is at most rB+1. The count f<=r fits in w bits,and each position fits as well. Every padding bit is retained and charged. This proves encoding existence directly for all private vectors,not just typical transform outputs.

Here is the COMPLETE batched read algorithm used in the final scheme. For a physical query vector,generate EVERY requested logical table index g=s+(q_t xor M*u),one for each original label u in each helper. Retain its association with(chunk,u) and sort these indices increasingly. They are DISTINCT:within a chunk,M is invertible and labels are distinct;different chunks occupy disjoint ranges. Write the sorted list as i_0<...<i_(J-1),where J=sum_chunks p_e satisfies1<=J<=r for a coded choice. This query-index list is generated from n and received queries ONLY,before any private data is read.

Read the private flag ONCE for this whole Answer. If0,read the B-bit ordinary payload at1+i_j B for each sorted index and stream that value as B+1 bits. If1,read the w-bit count f ONCE and search its sorted exception positions as the implicit balanced binary-search tree. Define Search(lo,hi,a,b) for exception-array interval[lo,hi) and the sorted-query sublist i_a,...,i_(b-1),initially(0,f,0,J):

* If a=b,return immediately without reading a private position.
* If lo=hi,there is no exception remaining in this interval. Every query in this sublist has the SAME insertion rank lo. For j=a..b-1 in increasing order,read its B-bit ordinary payload at1+w+fw+(i_j-lo)B and immediately stream the canonical B+1-bit value.
* Otherwise let mid=floor((lo+hi)/2),read its w-bit private position v at1+w+mid*w,and find p=lower_bound(i_a..i_(b-1),v) by ordinary binary comparisons in the query-index list. Recurse Search(lo,mid,a,p). If p<b and i_p=v,stream the known exceptional value2^B and advance p by1. Then recurse Search(mid+1,hi,p,b).

The query sublists and exception intervals maintain exactly their standard predecessor-order relation. By induction,an empty exception interval has the stated insertion rank,and a matched exception returns its known value. The in-order traversal emits EXACTLY the requested J values in INCREASING logical-index order,independently of which private branches occur. Payloads are emitted one at a time;there is no database-valued result array or unencoded table. A normal value's leading zero is computed and its B payload bits are streamed;an exception emits1 followed by B computed zeros.

All private flag/count/position/payload reads are charged. The loaded header and current search path occupy O(E^2) transient register bits;they are loaded during THIS query from charged probes and discarded afterward. Sharing a tree node is part of the single search algorithm,not a claim that a sequence of separate logical table lookups becomes free through a persistent cache. All register copies,branch computations and stack work are charged U. The O(JE)-bit query-index list is independent of DB;sorting,partitioning and all its memory work are also charged U. No state is retained between requests.

The balanced exception tree has height at most w,since f<=r<2^w. At depth d,it has at most2^d nodes and at most J visited nodes,because each distinct query takes at most one path at that depth. Thus define the PUBLIC integer
V(w,J)=sum_(d=0)^(w-1) min(2^d,J).
At most V private positions are read,and each costs w probes. At most J ordinary payloads are read,each B bits. Including the one header read,the per-server probe count is at most
B*J+1+w+w*V(w,J).
The no-exception branch uses only1+BJ probes. Repeated reads,if any,are counted;the specified balanced traversal visits each selected position once.

## Exact-level joint exception/payload envelope

For f>=1 put h=ceil(log2(f+1))=floor(log2 f)+1. The specified median tree on f sorted positions has EXACTLY
N_d(f)=min(2^d,max(0,f-(2^d-1)))
nodes at depth d. To verify this,split the tree into left/right subtrees of sizes floor(f/2) and floor((f-1)/2). Induction gives full levels before the last and the displayed residual at the last;their sizes differ by at most one. Equivalently,levels0..h-2 are full and level h-1 has f-2^(h-1)+1 nodes. This includes h=1,whose earlier-level sum is empty.

Every visited depth-d node has a nonempty query sublist,and these sublists are disjoint. Thus at most min(N_d(f),J) such nodes are visited. Define W(0,J)=0 and,for f>=1,
W(f,J)=V(h-1,J)+min(f-2^(h-1)+1,J).
This bounds total private position reads and is at most min(f,V(h,J)). The query indices are DISTINCT,so at most min(J,r-f) ordinary payloads are read. The no-exception branch costs H_0=1+BJ;for f>=1 the per-server cost is at most
H_f=1+w+B min(J,r-f)+w W(f,J).
All flag,count,position and payload probes are included. No simultaneous attainability of these component bounds is asserted.

The public guaranteed per-server price is the mathematical maximum
K(B,r,J)=max(H_0,max_(1<=f<=r) H_f).
It has the following CLOSED uniform evaluation:
* If J=r, K=1+BJ.
* If J<r, K=1+w+BJ+w W(r-J,J).

Here is a proof avoiding any scan of all r dummy counts. The function W(f,J) is nondecreasing and its integer increments are0 or1. Within a fixed height this follows from the displayed min;at f=2^h-1 to f+1=2^h it increases by exactly1 because V(h,J)=V(h-1,J)+min(2^(h-1),J). Put f*=r-J. For1<=f<=f*,the payload term is BJ and H_f is nondecreasing. For f>=max(1,f*),each increment loses B payload probes and gains at most w position probes,so H_f is strictly decreasing since B>=2w>w. If f*>=1,the maximum is at f* and exceeds H_0. If f*=0,the maximum among f>=1 is H_1=1+BJ+2w-B<=H_0. This proves the two cases,including r=J=1. The symbol r-J is PUBLIC,not the actual private count.

Computing W needs at most w<=E powers/minima/additions with O(E)-bit counters. Thus K is uniformly computable in polynomial(E) bit work in every algorithm. The actual two servers may have different exception counts;their probes are bounded independently by the same public K. The new W bound is at most min(f,V(h,J)),so the new K is at most U43's count-conditioned envelope at EVERY fixed width. It also obeys
1+BJ<=K(B,r,J)<=BJ+1+w+wV(w,J).

Persist only Enc(V_t). Server0 then appends the RAW suffix bits;server1 appends nothing. The RAW start is the FIXED public bit position rB+1,independent of the private f and padding length. When r=0,use no encoding flag at all:server0 stores the entire RAW input and server1 stores nothing. Thus for r>0 the EXACT state lengths are
S0=rB+1+d_raw=n+1,
S1=rB+1=n-d_raw+1,
while for r=0 they are(n,0). Therefore Smax<=n+1 and Ssum<=2n+2 for EVERY n>=2. No logical transform,exception cache,client hint or other database-dependent state persists. All temporary copies are erased.

## Public width/global-RAW selection

For every B in the stated interval,compute its base4 helper chunks,r,w,d_raw and EXACT code-state lengths above,without examining DB. Discard a coded candidate with r=0,since global RAW supplies the same behavior. Compute its support counts and guaranteed budgets using
p_e=sum_(j=0)^floor(e/4)binom(e,j)+sum_(j=0)^(floor(e/4)-1)binom(e,j)
   =sum_(j=0)^floor(e/4)binom(e+1,j),
J=sum_chunks p_e,
T_B=2K(B,r,J)+d_raw,
C_B=2(B+1)sum_chunks p_e+d_raw+2sum_chunks e.
The count identity is Pascal's identity,and enumerates the two DISJOINT Fourier tails. Only public integer/binomial arithmetic is used.

Also include GLOBAL RAW with T=C=n,states(n,0),kind0 and bookkeeping width E^2. Choose the lexicographic minimum(T,C,S0+S1,kind,B),where coded candidates have kind1. Thus RAW wins any complete T/C/S tie and width breaks remaining coded ties. Regenerate this same choice in ALL five algorithms;it is a deterministic function of n only. Only the selected private encoding is built. There are4E^2-2E+1 widths and O(E) scales,so all price/count/comparison/layout work is polynomial(E),charged in every algorithm.

If global RAW wins,store DB only at server0,use two empty queries,have server0 read/emit all n bits and server1 nothing,and have the client extract its requested bit. Its exact T,C,S are(n,n,(n,0)). In this case r=0 and d_raw=n are BOOKKEEPING overrides;the coded-candidate inequality d_raw<16B is NOT assumed. State is at most n+1,and every RAW scan/output/client bit is charged. The ring/chunk algorithms below apply only when a coded candidate wins.

For every fixed coded width,the new K price is no larger than the preceding count-conditioned price. Taking the same public minimum,including RAW,proves selected T never increases relative to U43. Also
K<=BJ+1+w+wV(w,J)<=(B+w^2+w+1)J,
since V<=wJ and J>=1. Thus the available benchmark B=E^2 still supplies the asymptotic bound below. For E1 both schemes are RAW. These are comparisons of PUBLIC guaranteed envelopes,not data-dependent reply measurements or claims that their maxima are attained.

## Five complete algorithms

Preprocess(n,DB): regenerate the full public selector;on global RAW use its stated algorithm. Otherwise generate the selected B,base4 decomposition,modulus and all required public dyadic coefficients by proof.md. Split the input prefix into consecutive B-bit integer records. For each helper chunk apply proof.md's signed Walsh construction to its EXACT record vector and build BOTH original F_t tables. Concatenate the logical table entries for each t,scan for exceptions and encode that entire vector by Enc. Copy the RAW suffix to server0 after its FIXED encoded-array length. Erase every temporary input copy and transform. Computing both tables and every serialization/read/write/address/erasure is charged below.

Query(n,i): regenerate the full selector;on global RAW use its stated empty queries and local target state. Otherwise regenerate the selected public parameters. Let h=i-1. If h<Br,find its target record j=floor(h/B),its bit offset b=h mod B,and its unique helper chunk. For each chunk independently draw a fresh uniform e-bit r_s. Put I_s=j-s for the target chunk and I_s=0 for every other chunk. If h>=Br,use I_s=0 in EVERY chunk. Set q_(s,0)=r_s and q_(s,1)=r_s xor I_s. The query to server t is the concatenation of its e-bit q_(s,t) in chunk order. The RAW suffix has no query bits. Keep h,the target location in the public chunk layout and all query masks as ephemeral client state for Reconstruct. There is no communication other than these two messages and the two replies. Sampling bits and keeping this state are charged client work.

Answer_t(n,state,wire): regenerate the selector;on global RAW use its stated fixed scan. Otherwise parse ALL helper queries and generate/sort the complete distinct logical-index list above,retaining original chunk/u associations if useful for its generation. Execute the specified one-header shared Search on Enc(V_t),streaming its J canonical B+1-bit values in increasing logical-index order. Then server0 reads/emits every RAW suffix bit from the FIXED offset rB+1;server1 emits nothing further. Every private metadata/payload bit read and every computed output bit is separately charged. There is no unencoded field load,hidden lookup or query interaction.

Reconstruct(n,i,ephemeral_state,a0,a1): regenerate the selector. On global RAW extract its stated bit. Otherwise,for EACH server t,regenerate its requested pairs(g,chunk,u) from the SAME original q_(s,t) retained at Query,and sort by g. The g indices are distinct and this order is independent of DB. Parse exactly one B+1-bit residue per pair,then the known RAW suffix at server0. Thus every received field is associated with its ORIGINAL u and chunk despite the two servers' different sorted orders. For the target helper,accumulate server0's contribution c_u(-1)^Q(q_1+M*u)F_0(q_0+M*u) and server1's contribution c_u(-1)^(Q(q_0+M*u)+Q(I))F_1(q_1+M*u) using their respective associations. Add both sums and multiply by inverse2 in R_B,exactly(H). Commutativity of the finite sums permits separate sorted orders. Extract the target B-bit record bit. If the target is RAW,extract its known suffix bit after all J records. All incoming bits,sorting,cursors,original coefficients/phases,mask storage and arithmetic are charged L;no previous client hint is used.

## Correctness and complete-view privacy

The dyadic rational cone identity in proof.md maps to R_B because its only denominators are powers of two. It needs no field cancellation by an odd number. The generic reconstruction expansion uses ring addition,multiplication and the unit inverse2;for Q(v+I)=1 its two terms cancel exactly,and for Q(v+I)=0 the cone-delta identity leaves only v=I. Therefore the target chunk returns its EXACT ring record for every input and every mask. An input B-bit record is strictly below m_B,so equality of ring residues implies equality of the original integers and hence the requested bit. RAW extraction is direct. The shared Search induction restores precisely these original F_t values,and the client's per-server association preserves every original coefficient and phase. This proves perfect correctness for every n>=2 without an exceptional small-n assumption.

Fix a database and either server. Setup is deterministic and target independent. Each chunk query it receives is uniform over its e-bit cube for every target,including dummy index0. Masks across chunks are independent,so the COMPLETE query vector has the same product-uniform distribution for every bit target,chunk membership and within-record bit. In RAW-only cases the query vector is empty. All of the server's addresses,values,intermediate arithmetic,lengths,branches,reply bits and local work are deterministic functions of this vector,the public parameters and its fixed state. Thus its full view has exactly the same distribution for every requested bit. Revealing no within-record bit is sufficient even though the client can reconstruct a full record. The model does not require database secrecy against that client. There is no server-to-server message,private correlated setup,computational assumption or persistent client hint.

## Explicit bit/address model for packed transforms

No wide record is a single bit probe. A read or write of a contiguous w-bit record is implemented by w consecutive BIT accesses and charged w probes whenever performed online. Its bit work includes moving all w data bits,not one unit-cost ring lookup. Generate its start address by ordinary binary multiplication/addition on O(E)-bit integers;this costs O(E^2). Store that address in a transient cursor and increment it between successive bits. Across w successive binary increments,the number of changed cursor bits is O(w+E),by summing carries. Thus the address generation and maintenance cost is O(w+E^2),in addition to O(w) data work. Memory indexing uses the maintained explicit address cursor;the record is a specified contiguous bit interval,not an abstract cached field. The same argument applies to record writes and temporary arrays. Exception-list positions have only w<=E bits;their full start-address arithmetic,bit reads and binary-search comparisons are charged online,even though that width does not amortize an E^2 start address. The shared search visits at most V<=EJ positions. Each node may do polynomial(E) work,including binary partitioning of the query-index list and O(E)-bit path/register manipulation;all are covered by the online bound below. This is ordinary bit-RAM access with charged arithmetic;it assumes no unit-cost arbitrary-precision operation. Even a fresh O(E^2) start-address computation for EVERY record access is included.

All private tables and work arrays have polynomial(n) bits,so global address cursors have O(E) bits. Ring addition/subtraction and negation cost O(B) bit work,using B+2-bit intermediate sums and a constant number of reductions by m_B. No multiplication occurs inside a Walsh butterfly. The NEW preprocessing implementation avoids a fresh arbitrary record-index multiplication at each access,so B>=2E suffices.

Write h=B+1 for the width of a transient ring record. At Walsh stage j,each block has2^(j+1) records. Precompute the half-block address difference Delta=h*2^j by a binary shift,once for that stage. Keep left/right address cursors L,R,initially0,Delta,with each temporary-array base added. Inside a block,the two accessed records begin at L,R;after their complete loads/stores,increment both by h. This costs O(E) bit additions per butterfly. When the block ends,R is the next block's left start;set L=R and R=R+Delta. This costs O(E) per block. No base*h product is recomputed per pair. In-place butterflies keep their two loaded residues transient until both sum/difference outputs are formed. Array/base and stage initialization costs polynomial(E) over all chunks and is charged.

A full B+1-bit record load/store still makes that many bit accesses. Its initial cursor is already explicit;copying it costs O(E),and sequential bit increments cost O(B+E) in total by the carry argument. Thus each load/store and each modular butterfly cost O(B+E)=O(B),because B>=2E. All addresses,register copies and data movement are charged.

For phase/input preparation,compute Q(v) by accumulating Hamming weight MODULO4 with a two-bit counter while scanning the e input-label bits. This costs O(e),rather than forming every quadratic pair. Parity is available from that counter,and Mv is v or its e-bit complement,also O(e). Input/output records have sequential cursors advanced by h or B in O(E) bit work each. For the final M permutation at increasing x,maintain A=x*h by incrementing h. Precompute C=(N-1)h=(h<<e)-h once. Since Mx is x for even parity and N-1-x for odd parity,the source record starts at A or C-A;its address is obtained in O(E),without a new product. The destination advances sequentially. Phase negation and all copies/erasures cost O(B) per record. Global chunk offsets can likewise be advanced by N*h or N*B using their power-of-four shifts;any polynomial(E) initialization is charged.

Consequently BOTH original F_t tables take O(N e B) charged private bit work,plus polynomial(E) initialization,uniformly for EVERY width in the expanded interval. This is a statement about the specified pointer algorithm,not a unit-cost word or an uncounted preprocessing cache. Each temporary address is an explicit O(E)-bit integer. All uncompressed arrays are erased before the persistent Enc layout is returned.

Public coefficient generation involves only O(E) dimensions and polynomial(E+B)=polynomial(E) bit work by proof.md's rational/Pascal formula. Base4 decomposition,modulus construction,counters,layout and all other public parameter generation are also polynomial(E). Charge these in setup and every online/client algorithm;they are not offline advice. For any fixed degree c,E^c=O(nE) and E^c=o(n^epsilon) for every fixed epsilon>0. No exponentially large public array is constructed by Query or Reconstruct.

Building Enc for each server needs no sorting:scan its temporary logical vector in increasing index order to count f and collect already-sorted exceptional positions and ordinary values. Serialize flag/count/list/payload,write EVERY zero pad,and erase the temporary logical vector and collection buffers. The full data size is O(rB);there are O(r) record/counter updates. Maintain scan/write addresses by adding h,B or w rather than multiplying a fresh index;each update costs O(E)<=O(B). Computing private count-dependent layout starts once per state costs O(E^2),also charged. Thus complete encoding/copying/erasure costs O(rB) plus O(nE) conservative input/RAW work. No encoded copy and unencoded copy coexist persistently after Preprocess returns.

Summing N over chunks gives r<=n/B,and e<=E. The complete private preprocessing work is
O(sum_chunks N e B+nE)=O(r E B+nE)=O(nE).
Adding every public-generation cost preserves P=O(n log2 n). The addresses of bit probes are never treated as free,and the growing ring is used precisely so its B-bit arithmetic absorbs the explicit per-record address cost.

## Probes,communication and online work

Let p_e=|W_e| and J=sum_chunks p_e. The following are deterministic worst-case UPPER budgets,not necessarily attained reads:
T(n)=2K(B,r,J)+d_raw,
C(n)=2(B+1)J+d_raw+2sum_chunks e.
For global RAW use T=C=n with no helper or header terms. Reply length and order are fixed by n and queries;private paths may vary. Communication is NOT identified with actual private read counts. A header/position bit can be read without transmission,and an exceptional value's output bits can be computed without payload reads.

At the available benchmark B=E^2,the independent-lookup bound is O(n^gamma E^(2(1-gamma))+E^2). The refined K price is no larger than that coarse envelope,and the public selector minimizes over it. Hence SELECTED T satisfies this same bound. Global RAW is covered by that public minimum,not by assuming its suffix is short.

The refined price includes K>=H_0=1+BJ. Since B>=1,(B+1)J<=2BJ. Therefore for every coded choice,
C=2(B+1)J+d_raw+uploads<=2T+uploads<=2T+O(E^2).
For global RAW,C=T. This bound intentionally does not identify communication with actual private reads or rely on the previous coarser T price. It includes all computed canonical output bits.

Generating/sorting the J query-only indices,sorting the client's two associations,and all comparisons,copies and allocations cost O(J poly(E)),because log J<=E. The shared tree has V<=EJ nodes,with polynomial(E) work and O(E^2) current-header/path register bits;each ordinary payload or exception output costs O(B) data work. Metadata address arithmetic is charged even for short positions. The client uses the ORIGINAL coefficients and q/u phases after parsing its own sorted pairs,and may conservatively use polynomial(E) ring arithmetic per value. Private RAW scans and all consumed suffix bits are charged. Thus complete U,L are at most O((T+1)E^c+E^c) for one fixed c,including every transient memory/register operation and public regeneration. The query-time metadata path is erased;no payload cache persists or is precomputed for free.

The explicit strict rational margin gamma<a<0.9 in proof.md absorbs every fixed logarithmic factor in T,C,U,L. Thus the six declared full envelopes are jointly
T O(n^a), S O(n), C O(n^a), P O(n log2 n), U O(n^a), L O(n^a).
The stronger EXACT state inequalities Smax<=n+1 and Ssum<=2n+2 hold for every n>=2. All exception-list and fixed-state pads are included;the record decomposition has no helper padding loss. All admission caps hold. No smaller primary exponent,constant-probe bound,optimality,asymptotically attained maximum or prior accepted result is claimed.

The auxiliary executable prototype is supporting finite evidence,not a hidden checker or a universal theorem witness. The submission manifest has no declared computations;proofs above and in proof.md are the entire mathematical claim.
