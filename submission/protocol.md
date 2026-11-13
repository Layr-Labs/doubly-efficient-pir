# FINAL U38: polynomially vanishing storage overhead from a fixed exponent margin

This file and proof.md specify ONE complete uniform stateless-client,one-round,two-server construction for every n>=2. All six claims refer jointly to these algorithms. Unlike preceding characteristic3 packet constructions,this scheme uses only the original rational dyadic cone kernel,over the growing ring R_B=Z/(2^B+1). The reconstruction coefficient is the ring inverse of2,not the characteristic3 shorthand2. No prime search,prime gap theorem,irreducible polynomial or external packing lemma is assumed.

The quadratic retrieval principle and dyadic radial kernel are attributed to Henzinger and Ragavan,[arXiv2611.11859v1](https://arxiv.org/html/2611.11859v1),Section6. Their Lemma9.6 converts suitably sized prime-field records into bit databases using primes near powers of two and the succinct encoding of their Theorem9.4,obtaining n+1 stored bits per server. Here we instead extend the dyadic identity to the explicit possibly composite ring Z/(2^B+1),use fixed B+1-bit residues with elementary base4 decomposition,and give the full O(nlog n) bit/address preprocessing analysis. Our overhead n+O(n/log²n) exceeds their n+1 bound;we claim no improved published storage record or primary exponent. Relative to the preceding submitted characteristic3 packet family,the changes are the growing odd ring,bit-block packing,near-input-size exact state and sharper preprocessing envelope. All needed identities are proved below and in proof.md.

The immediate submitted ring-packing predecessor U37 used B=E^2 and established n+O(n/log²n) maximum state with O(nlog n) setup. U38 retains its ring,dyadic kernel,record serialization,base4 chunks and five algorithms;the changes are the width schedule,explicit non-polylogarithmic public-generation accounting,and polynomially vanishing storage redundancy proved below. Its underlying intermediate probe exponent increases within the pre-existing rational margin;the declared a-envelope is unchanged. No previous acceptance is a proof premise.

## Public parameters and exact layout

Let E=ceil(log2 n),D=10^132,beta=1/D,
B=max(E^2,2^floor(E/D)),m=floor(n/B),and m_B=2^B+1.
D is one fixed public integer,independent of n and DB;computing floor(E/D) uses ordinary integer division. Constructing B and the B+1-bit modulus is charged,not unit cost. In particular B>=E^2 and B=Theta(n^beta) asymptotically,as justified below. Represent every ring element by its unique integer in [0,2^B],using EXACTLY B+1 bits,most significant first,including leading zeros. Represent an input B-bit record by its integer in [0,2^B). All arithmetic in R_B is modulo the odd integer m_B,even when that integer is composite. Powers of two are units. The original bit input has zero-based positions0..n-1,as obtained from external i by subtracting1.

Decompose m into base4. In descending k,create a chunk of exactly N=4^k records for each unit of the base4 digit,using at most three chunks per k. Only chunks with k>=2 are encoded by the helper;their dimensions are e=2k>=4. They occupy a contiguous prefix of records,starting at public record offsets s,with no gaps and NO padding. Put r=sum_chunks N. All remaining bits starting at bit position Br form one RAW suffix of length d_raw=n-Br. Since the omitted two lowest base4 digits contain at most15 records,and the unfinished record has fewer than B bits,
0<=d_raw<16B.
When no helper chunk exists,RAW is the entire database. The definitions and algorithms still apply.

Every server t in{0,1} stores its F_t table for every helper chunk,in descending chunk order,and within a chunk in increasing physical x0..N-1. Each table entry has B+1 bits. Server0 then stores the actual RAW suffix bits;server1 has no RAW suffix. No other database-dependent state persists. Therefore the EXACT two storage lengths are
S0=(B+1)r+d_raw=n+r,
S1=(B+1)r=n+r-d_raw.
In particular max(S0,S1)<=n+floor(n/B),and S0+S1<=2n+2floor(n/B). Every stored bit,including residue leading zeros,is counted. Public parameters and layouts are regenerated uniformly;no private state or hint persists at the client. Temporary DB copies,transforms,words and public-generation scratch are erased after serialization.

## Five complete algorithms

Preprocess(n,DB): generate E,B,the base4 decomposition,modulus and all required public dyadic coefficients by proof.md. Split the input prefix into consecutive B-bit integer records. For each helper chunk apply proof.md's signed Walsh construction to its EXACT record vector and build BOTH original F_t tables. Serialize table t into state t in the layout above. Copy the RAW suffix to server0. Erase every temporary input copy and transform. Computing both tables and every serialization/read/write/address/erasure is charged below.

Query(n,i): regenerate the public parameters. Let h=i-1. If h<Br,find its target record j=floor(h/B),its bit offset b=h mod B,and its unique helper chunk. For each chunk independently draw a fresh uniform e-bit r_s. Put I_s=j-s for the target chunk and I_s=0 for every other chunk. If h>=Br,use I_s=0 in EVERY chunk. Set q_(s,0)=r_s and q_(s,1)=r_s xor I_s. The query to server t is the concatenation of its e-bit q_(s,t) in chunk order. The RAW suffix has no query bits. Keep h,the target location in the public chunk layout and all query masks as ephemeral client state for Reconstruct. There is no communication other than these two messages and the two replies. Sampling bits and keeping this state are charged client work.

Answer_t(n,state,wire): regenerate the same public layout. For each chunk read its e query bits q. Enumerate W_e from proof.md by increasing weight0..floor(e/4) and lexicographic combinations of set positions,then complements of weights0..floor(e/4)-1 in that same order. This is a SPARSE label enumerator,not a scan over all N labels. For each u,compute x=q xor M*u,and read and emit ALL B+1 bits of that chunk's F_t(x) in order. Keep original label order even if its public coefficient reduces to zero. Count each repeated bit read separately. After all chunks,server0 reads/emits every RAW suffix bit in order;server1 emits nothing further. State boundaries and the fixed residue width determine every stream position,with no uncharged delimiter or header. Server0's RAW scan does not depend on the requested target.

Reconstruct(n,i,ephemeral_state,a0,a1): regenerate the public layout and coefficients. Chunk replies have the fixed known length (B+1)|W_e| per server. Parse every received bit. If the target lies in a helper chunk,interpret that chunk's residues and apply proof.md's identity(H) OVER R_B,using its original q0,q1,I and coefficients,with the factor inverse2=(m_B+1)/2. The result equals the original record as a ring element;its unique integer is below2^B. Extract its b-th bit in the original most-significant-first B-bit representation. If the target lies in RAW,extract the corresponding RAW suffix bit from server0's reply. Other chunks' replies may be parsed without evaluating(H). All input bits,cursors,target arithmetic,coefficient generation,query handling and parsing are charged. The client discards all ephemeral state after the request.

## Correctness and complete-view privacy

The dyadic rational cone identity in proof.md maps to R_B because its only denominators are powers of two. It needs no field cancellation by an odd number. The generic reconstruction expansion uses ring addition,multiplication and the unit inverse2;for Q(v+I)=1 its two terms cancel exactly,and for Q(v+I)=0 the cone-delta identity leaves only v=I. Therefore the target chunk returns its EXACT ring record for every input and every mask. An input B-bit record is strictly below m_B,so equality of ring residues implies equality of the original integers and hence the requested bit. RAW extraction is direct. This proves perfect correctness for every n>=2 without an exceptional small-n assumption.

Fix a database and either server. Setup is deterministic and target independent. Each chunk query it receives is uniform over its e-bit cube for every target,including dummy index0. Masks across chunks are independent,so the COMPLETE query vector has the same product-uniform distribution for every bit target,chunk membership and within-record bit. In RAW-only cases the query vector is empty. All of the server's addresses,values,intermediate arithmetic,lengths,branches,reply bits and local work are deterministic functions of this vector,the public parameters and its fixed state. Thus its full view has exactly the same distribution for every requested bit. Revealing no within-record bit is sufficient even though the client can reconstruct a full record. The model does not require database secrecy against that client. There is no server-to-server message,private correlated setup,computational assumption or persistent client hint.

## Explicit bit/address model for packed transforms

No wide record is a single bit probe. A read or write of a contiguous w-bit record is implemented by w consecutive BIT accesses and charged w probes whenever performed online. Its bit work includes moving all w data bits,not one unit-cost ring lookup. Generate its start address by ordinary binary multiplication/addition on O(E)-bit integers;this costs O(E^2). Store that address in a transient cursor and increment it between successive bits. Across w successive binary increments,the number of changed cursor bits is O(w+E),by summing carries. Thus the address generation and maintenance cost is O(w+E^2),in addition to O(w) data work. Memory indexing uses the maintained explicit address cursor;the record is a specified contiguous bit interval,not an abstract cached field. The same argument applies to record writes and temporary arrays. This is ordinary bit-RAM access with charged arithmetic;it assumes no unit-cost arbitrary-precision operation. Even a fresh O(E^2) start-address computation for EVERY record access is included.

All private tables and work arrays have polynomial(n) bits,so their global addresses have O(E) bits. In setup,there are only constantly many transforms/copies per chunk,and one may use out-of-place butterfly stages to avoid aliasing. Ring addition/subtraction takes O(B) bit work:use B+2-bit sums/differences and a constant number of comparisons and additions/subtractions of m_B. Negation also costs O(B). No multiplication is needed in a Walsh butterfly. Since B>=E^2,a load/store of a B+1-bit residue,its address arithmetic,cursor maintenance and each such ring operation together cost O(B).

The butterfly network has O(N e) such operations for each table,so BOTH original F_t transforms cost O(N e B),including private reads/writes and address work. Generating Q(v),M*v and the table permutation costs O(E^2) per record,absorbed by O(B);residue copies,serialization,input packing and erasures cost O(NB) plus the same charged addresses. Sequential input/output bit streams and the RAW suffix can alternatively be copied with full fresh O(E) address arithmetic per bit,still at most O(nE) total. Every bit and address operation is covered.

Public coefficient generation for all O(E) dimensions costs at most O(E^30(B+E^3)^4) bit work by proof.md. Base4 decomposition,counters and layout cost polynomial(E);building the B+1-bit modulus costs O(B). Charge all of these in setup and every online/client algorithm. Since B=O(n^beta),their total is O(n^(4beta) polylog n),which is eventually O(nE) and has polynomial index4beta<gamma. No N-entry public table is built by Query/Reconstruct,and the only growing public integers have their full bit lengths charged.

Summing N over chunks gives r<=n/B,and e<=E. The complete private preprocessing work is
O(sum_chunks N e B+nE)=O(r E B+nE)=O(nE).
Adding the preceding O(n^(4beta) polylog n) public-generation cost preserves P=O(n log2 n),since4beta<1. The addresses of bit probes are never treated as free,and the growing ring is used precisely so its B-bit arithmetic absorbs the explicit per-record address cost.

## Probes,communication and online work

Let p_e=|W_e|. The exact deterministic budgets are
T(n)=2(B+1)sum_chunks p_e+d_raw,
C(n)=T(n)+2sum_chunks e.
There is no data-dependent variable reply length. The RAW suffix always contributes its full physical read count. By proof.md,p_e<=2 N^gamma. At most three chunks occur per power4,so a geometric sum gives sum_chunks N^gamma=O(m^gamma+1),with an absolute constant since gamma>0. Hence
T=O(B(m^gamma+1))=O(n^gamma B^(1-gamma)+B).
Uploads are O(E^2),so C has the same bound plus O(E^2). There is no assertion that B is polylogarithmic in this version.

For the parameter estimates,2^floor(E/D)>=2^(E/D)/2>=n^beta/2. Also 2^floor(E/D)<=2^(E/D)<=2^beta n^beta,and E^2=O(n^beta) because any positive fixed exponential eventually dominates a polynomial. Therefore B=Theta(n^beta),and the exact storage inequalities imply
Smax<=n+floor(n/B)<=n+2n^(1-beta),
Ssum<=2n+2floor(n/B)<=2n+4n^(1-beta).
They ALSO retain Smax<=n+floor(n/E^2) because B>=E^2. The improvement is polynomially vanishing storage redundancy while keeping the same declared primary envelope;it is not an improved primary exponent or an n+1-bit claim. The switch to the second branch occurs only at enormous dimensions and is not inferred from a finite test.

Sparse label generation,addresses and phases cost polynomial(E) per recovered record. Ring operations in reconstruction may conservatively cost O(B^2 poly(E)) per record by schoolbook multiplication/division,including reading and parsing its B+1 bits. RAW work is O(B poly(E));query masks and client state cost polynomial(E). Thus the complete online server/client work is bounded by
O((m^gamma+1)B^2 poly(E)+n^(4beta) poly(E))
=O(n^(gamma+(2-gamma)beta) polylog n+n^(2beta) polylog n+n^(4beta) polylog n).
This deliberately upper-bounds both servers by the client's arithmetic allowance. Probe/communication exponents are at most gamma+(1-gamma)beta. Generating the long modulus/coefficients is included in the n^(4beta) term,not silently reclassified as polylogarithmic.

Finally,proof.md's EXACT certificate implies the quantitative gap a-gamma>10^-129. Indeed its numerator inequality gives
3ln3-4(2-a)ln2>10^-128,
so a-gamma>10^-128/(4ln2)>10^-129,using ln2<1. Since 2beta=2*10^-132<10^-129 and 0<gamma<1,
gamma+(2-gamma)beta<gamma+2beta<a.
Also4beta<gamma. Every displayed online exponent is STRICTLY below a,so all remaining fixed logarithms are absorbed by the corresponding positive margin,using the same exponential-series argument as proof.md. Therefore T,C,U,L=O(n^a),jointly with P=O(nlog2 n) and S=O(n). Storage has the stronger explicit n+O(n^(1-beta)) bound above. All six full envelopes and all admission caps concern this exact parameter choice. No smaller primary exponent,constant probes,optimality or attained maximum is asserted.

The auxiliary executable prototype is supporting finite evidence,not a hidden checker or a universal theorem witness. The submission manifest has no declared computations;proofs above and in proof.md are the entire mathematical claim.
