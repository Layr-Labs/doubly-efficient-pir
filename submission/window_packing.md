This is a retained reference appendix; cyclic_windows.md defines the actual final scheme.

# FINAL sliding-window word packing

The complete reference R is block_packing.md and all its retained proofs. This appendix changes only original radial helper branches. It keeps every quadratic phase, coefficient, offset, query, raw layout and original public guard. Its canonical CYCLIC code, full predicate storage, common selector, averaging budget and five algorithms are exactly those of block_packing.md, with the following explicitly specified replacement public partition. This is a finite guaranteed probe/wire tradeoff with all storage/setup costs charged, not a smaller polynomial growth index. T,C,U,L remain O(n^a), S O(nlog²n), P O(nlog⁴n), simultaneously.

## Overlapping windows and exact partition

Use the same consecutive coordinate pairs j=0..m-1, m=e/2. For each admissible B=2^h with M=3^B<=6561e and h<=m, consider EVERY consecutive window of h pairs, starting t=0..m-h. A label with any window all mixed is assigned to its FIRST successful window, rather than the first successful disjoint block. The B-element orbit flips any subset of its window's coordinate pairs by delta_j=3*2^(2j). The anchor's lower bit is zero in each such pair; offsets are indexed by h-bit integers. Flipping preserves the mixed/nonmixed status of EVERY coordinate pair, so the first successful window is unchanged, weight and active membership are preserved, and each orbit has exactly one anchor. All anchors for a fixed t form one group. There are at most m-h+1 nonempty large groups.

Labels without any successful window are partitioned by their first two mixed pairs, exactly one mixed pair, or no mixed pairs, just as in block_packing.md. The no-success condition is invariant under all corresponding flips. Thus all original active labels are partitioned disjointly with v=B Q_B+4Q_4+2P+b, and every original weighted reconstruction term is retained. In particular this construction does not assume free low label coordinates or change the original radial Fourier kernel.

## Exact uniform polynomial counts

Let alpha_s=1[c_s!=0], and D(f)=sum_s alpha_s[z^s]f as in the reference. To count pair patterns containing no h-consecutive-mixed run, maintain h polynomial states f_0,...,f_(h-1), where the index is the trailing mixed-run length. Initialize f_0=1 and the others zero. Process pairs in order with one of three types:

- A: a specified mixed orientation, mixed factor z and nonmixed factor0;
- N: mixed forbidden, mixed factor0 and nonmixed factor1+z²;
- U: unconstrained, mixed factor2z and nonmixed factor1+z².

For each state r add f_r times the nonmixed factor to new state0; when r+1<h, add f_r times the mixed factor to state r+1. Discard a transition to run length h. Denote the sum of final states by Avoid_h(types). This exact transfer recurrence counts every allowed label once with its weight. Its degrees are <=e and integer coefficients have O(e) bits.

For a large group at window start t, the prefix of t pairs must avoid h-runs and, if t>0, its LAST pair must be nonmixed. Otherwise an earlier window would end before the selected window. Conversely this condition suffices: any earlier window crossing into the selected window would include that preceding nonmixed pair, while any earlier window entirely in the prefix is excluded by Avoid. Thus its anchor count is
D(z^h * Prefix_t(z) * (1+z)^(2(m-t-h))),
where Prefix_0=1 and Prefix_t=Avoid_h(U repeated t-1)*(1+z²) for t>0. The h selected orientations each contribute z.

The count of all no-success residual labels is D(Avoid_h(U repeated m)). For a residual quartet with first two mixed pairs j<l, use type A at j,l, type N at every other position before l, and type U afterwards, and apply D(Avoid_h(types)). Sum these values for Q_4 and count the positive values for G_4. Exactly-one-mixed and no-mixed counts are unchanged from the reference: for h>=2, P=m sum_t C(m-1,t)alpha_(1+2t), G_2=m if P>0 else0; b=sum_t C(m,t)alpha_(2t). For h1 there are no residual mixed labels, so P=Q_4=0. Sum the large counts for Q_B and count positive entries for G_B. The recurrence proves v=B Q_B+4Q_4+2P+b and all group lists are generated deterministically in public lexicographic order. Straightforward polynomial arithmetic over O(e²) pair constraints and h<=m states is polynomial(e), with no free metadata, expected-time hash table or N-sized online enumeration.

## Selection, physical algorithms and joint bounds

For each helper regenerate the full selected R plan FIRST. Consider every admissible B and compute k=floor(log2 M), K=2^(k+1)-M, A_M=(k+1)M-K. The guaranteed per-server budget and exact retained state are

J=floor((A_M(Q_B+1)+520(M/81)Q_4+29(M/9)P+5(M/3)b)/M),

S=(k+1+3*1[b>0]+M G_B+81G_4+9G_2)N.

The quartet term is zero for B2. Choose the candidate minimizing (2J,S,B). Use it only if2J<T_R, or2J=T_R and S<S_R. Otherwise preserve the reference helper exactly. Query lengths are unchanged, so total C cannot increase. State can increase on a strict probe gain and is fully charged.

Preprocess, Query, Answer and Decode are precisely the five algorithms in block_packing.md applied to the new partition and counts. Each group stores ALL cyclic-threshold predicate planes at ALL N physical positions. Group word digits are the original logical fields at the enumerated XOR offsets, in the same offset order at setup, answer and decode. There is ONE FULL (k+1)N-bit common selector; modes project modulo81,9,3. A group predicate address is its public base+rN+x, with flags3N only when b>0. All selector pads are counted. Full-cost minimization includes the header; it is built by aggregated histograms by alphabet, cyclic window updates, projected costs and least-mode tie-breaking. There is no group-wise stored selector or orbit compression. Every emitted bit has exactly one persistent physical read. Prefix parsing recovers each word, then applies (H) separately to every original label with its own coefficient and signs. Raw handling is identical to R. Hence perfect correctness and complete-view one-server privacy follow by the same fieldwise equality and uniform-mask argument for all DB/targets/masks, without computational assumptions. Both client and server regenerate the public partition and counts with charged polynomial(e) work; private hints and persistent client state remain absent.

Because G_B<=m, M<=6561e, G_4=O(e²),G_2=O(e), the same exact state formula is O(Ne²). The total number of histogram convolutions is O(e²), so the reference O(Ne⁴) bit-operation setup bound holds; full threshold construction, histogram aggregation before cyclic windows, selectors, reference copies and erasures are charged. Only the selected branch is physically constructed after public candidate selection. All tested integer arrays have explicit finite size limits; the formal proof uses O(e)-bit exact arithmetic. Public candidate/count work remains polynomial(e). Summing over the reference's O(n) padded length and O(n^gamma polylog n) helper/group work gives simultaneous S O(nlog²n),P O(nlog⁴n). Nonincreasing guaranteed T and unchanged query lengths yield T,C O(n^gamma), and U,L O(n^gamma polylog n)=O(n^a) by the completed Section12 certificate. The same exact a and bounds AST are retained.

The scoped radial-helper leading estimate2log2(3)+o(1) from block_packing.md remains valid. A label without any successful sliding window in particular has no successful window among the disjoint subset of starts0,h,2h,... . Therefore its bad-label count is bounded by the SAME disjoint-block tilted generating bound proved there. The top-coefficient lower estimate on v is unchanged. This is only an upper leading coefficient on original radial helpers; no all-n global constant, optimality, matching lower bound or improved polynomial exponent is claimed.

## Finite public results and limits

Exact count recurrence was compared with complete active-label grouping for even e4..18 and B2,4,8, and polynomial counts/identities were checked through e34. At e18,B8 the guaranteed helper T is16186 versus16192 for the disjoint B8 candidate; R's mixed B4 choice has16188, so this gives a strict2-probe gain. At e20,B8 T70258 versus R70320. At e22,B8 T142866 versus R142984, a118-probe gain. Exact state factors multiply N:48940 at e18,56239 at e20,63619 at e22. These larger retained states are explicitly charged and were not physically built on this VM. The benchmark is proof-only. The finite prototype forces smaller helpers to exercise window assignment, common-mode prefix decoding and weighted reconstruction, and reports those tests separately from public large-dimension planning. No large-state execution or smaller polynomial score follows from these finite results.

Finite forced implementation tests:72 successful retrievals on(e,B)=(8,4),(10,2),(12,8), zero/random actual lengthN-1, four targets and three masks. Public n2^22 plan T142866,C142910,S266837426176bits/server versus R T142984,C143028,S101724454912. No large state was built.
