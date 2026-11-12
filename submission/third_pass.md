# Retained reference extension: a guarded third residual-pairing pass

This file defines the third-pass REFERENCE extension.
The actual FINAL scheme is defined in symmetric_groups.md. The complete proof.md is its
retained reference, including all helper algebra, public input partitions,
coefficients, code formats and the completed exact rational certificate.
Only existing nine-way COUPLED helpers of its Section15 may change here.
Everything else remains that reference algorithm. The six rational envelopes
remain T=n^a,S=n,C=n^a,P=n(log2n)^2,U=n^a,L=n^a for the SAME final scheme.
This improves guaranteed upper budgets with an explicit constant storage
increase; no attained maximum, pointwise monotonicity or lower index is claimed.

## Public pairs, exact counts and strict guard

For an eligible dimension e>=6, A is the unchanged active label set. Let
alpha_s=1[c_s!=0]. For a label u define Boolean indicators
B0(u)=alpha_|u|,
B1(u)=B0(u)(1-B0(u xor3)),
B2(u)=B1(u)(1-B1(u xor12)).
Thus B2 indicates exactly the reference residual U2 after its first two
passes. Keep its P1,P2 pairs unchanged. Put delta3=48 (bits5,6one), of
even parity, so J_e delta3=delta3 in both helper branches. Define
P3={u:B2(u)=1,u&16=0,B2(u xor48)=1},
U3={u:B2(u)=1,B2(u xor48)=0}, in inherited active-label order.
Pairs(u,u xor48) for u in P3 and U3 partition U2 disjointly. The involution
flips integer bit16, so its zero endpoint is the unique anchor. Together
with P1/P2 they cover A exactly once.

The count p3=|P3| is generated WITHOUT enumerating2^e input positions.
For first-six-bit pattern s and remaining weight t, define
b1(s,t)=alpha_(t+|s|)(1-alpha_(t+|s xor3|)),
b2(s,t)=b1(s,t)(1-b1(s xor12,t)). Then exactly

p3=sum_{0<=s<64:s&16=0} sum_{t=0}^{e-6}
       binom(e-6,t)b2(s,t)b2(s xor48,t).                       (TP)

The two tests put both endpoints in U2; splitting their six fixed coordinates
from the remaining ones proves(TP). For e<6 set p3=0 and do not upgrade.
All loops64 and indicator tests have fixed size; integer binomials/counts
have O(e)bits, hence fixed polynomial(e) bit generation. Online P3/U3
stream U2 with these same public weight tests in O(v polylog n).

Let P0=p1+p2,b0=|U2| and let the reference per-server budget be
J0=3P0+2b0+floor((29+2P0-3b0)/9).
Put P=P0+p3,b=b0-2p3 and
J3=3P+2b+floor((29+2P-3b)/9).
Select the third pass ONLY if J3<J0; otherwise retain the exact reference
codec and state. This fixed guard uses only n and public counts, never DB,
target, masks, histograms or measured timings. The existing two-pass upgrade
set/public partition is not enlarged or changed by this decision.

For A0=29+2P0-3b0, elementary integer algebra gives
J3=3P0+2b0+floor((A0-p3)/9),
so J0-J3=floor(A0/9)-floor((A0-p3)/9)>=floor(p3/9)>=0.
This proves monotonicity of the PUBLIC upper budget; the strict guard avoids
extra storage for a tied budget. Negative arguments use mathematical floor.

## Exact final representation and five algorithms

An upgraded helper uses the same logical F_t tables. Per server, concatenate:
3N one-hot flags I_a(x)=1[F_t(x)=a]; nine threshold planes for EACH of three
ordered words w_j(x)=3F_t(x)+F_t(x+delta_j), delta_j=3,12,48; and4N selector
bits. The threshold is T_(j,r)(x)=1[((w_j(x)-r)mod9)>=4]. EXACT state is
3N+27N+4N=34Nbits. All one-hot bits and short-header zero padding count;
there is no retained reference state, histogram or extra mode table.

At physical base B, flag a at x is B+3x+a. Threshold(j,r,x) is
B+(3+9(j-1))N+rN+x,j=1,2,3. Selector q starts B+30N+4q. Global bases sum
preceding encoded34N/25N/18N/5N/2N PADDED widths in original helper order,
not original input starts. The same raw input intervals follow on server0
only. All these DB-dependent bits are inside the stated exact lengths.

Preprocess regenerates only public reference metadata and this guard, then
builds only final states. Exact integer XOR convolution from proof.md
Section13 computes nine pair histograms H_j on each P_j and three symbol
histograms h_a on FINAL U3. For every q choose the LEAST r in0..8 minimizing

ell9(r)+sum_{j=1}^3[H_j(r+7)+H_j(r+8)]-h_(r mod3),             (TS)

with pair subscripts modulo9. Store its C9 header in four bits per q,
explicitly padding short headers0. This includes full header/payload cost.
Write all flags/thresholds and erase input, transforms, histograms, temporary
logical tables and scratch with charged work. Parent persistent states
are never built and retained alongside final ones.

Query is EXACTLY the reference target-or-dummy independent uniform shares
to EVERY helper. No extra query bits, selector knowledge or round is needed.
Answer on an upgraded helper reads/emits C9(r), three bits plus fourth iff111,
and sets a=r mod3. It emits P1 payloads, then P2, then P3 using the SAME r
and the exact Section14 cyclic-threshold chart, now on the corresponding
word/direction. Each emitted bit is one physical threshold read. It emits
all U3 values using a and one-hot flags, one/two probes per word. No extra
individual group/U header is emitted. Other codecs and ALL raw reads/replies
remain unchanged. Every selector, repeated read and data bit counts.

Reconstruct uses separate reply cursors and public group counts. Parse each
server's header, then P1/P2/P3 payloads and U3. Every pair yields the two
original F_t values and BOTH original(H)terms with their own labels,
coefficients, J offsets and phase factors. Consume all dummy helpers. Raw
extraction still uses the post-field server0 cursor, preceding raw lengths
and local input offset. Known counts/prefix codes give complete framing.
This is exactly A's original value list in another public order, so(H)
proves perfect correctness for every actual/padded input and every mask.

Setup remains target independent and query shares unchanged uniform. Stored
modes, threshold/flag addresses, branches and replies are deterministic
functions of local setup and received shares. Their COMPLETE one-server
view distribution is therefore target independent. There is no private hint,
computational assumption, extra round or persistent client state.

## All six joint resources and precise comparison

For fixed q the three pair groups cost3P+sum_j L_j(r) bits/probes, U3 costs
2b-h_(r mod3), plus header. Across NINE choices r, header lengths sum29,
long counts sum2P, and h_(r mod3) sums3b. Thus the least integer(TS) is at
most floor((29+2P-3b)/9), proving J3 per server,2J3 total. Actual reply bits
equal actual physical probes, including every header. Queries remain2Ebits,
so actual wire=2E+actual probes.

Summed positive public J0-J3 gaps reduce the reference guaranteed T/C upper
budgets by twice their sum. These remain UPPER budgets, not claimed attained
worst values. Individual zero-heavy executions can get worse; no pointwise
actual-cost comparison is asserted.

If M3 sums padded records of upgraded helpers and M_c,M_p,M_h,M_l those of
remaining25N,18N,5N,2N helpers, EXACT final states are
34M3+25M_c+18M_p+5M_h+2M_l+R_raw and the same minusR_raw.
They are at most34/25 times the respective reference states, including
combined storage. Total padded records/raw length remain O(n), hence maximum
and combined S=O(n). This explicit constant increase is fully charged.

There are FIXED thirty histogram convolutions per upgraded helper: nine for
each of three pair groups and three for U3. Section13's integer transform
proof gives O(e)-bit intermediates (inverse magnitude<=N^3), O(Ne^2) bit
work including products, exact shifts, explicit addresses/counters, nine-way
mode scan, all34N output writes/pads/copies and buffer erasure. Summed O(n)
records preserve P=O(n(log2n)^2). No histogram/optimizer is recomputed online.

Public counts, label streaming, addresses, selector/header reads, all pair/U
parsing and complete original weighted terms cost
O((V+R_raw+K+1)polylog n)=O(n^gamma polylog n). The strict completed
Section12 certificate gamma<a absorbs every fixed logarithmic factor into
n^a. All six original envelopes and indices therefore hold JOINTLY for this
one final scheme and every DB/index/randomness branch, with no cap weakened:
T=n^a,S=n,C=n^a,P=n(log2n)^2,U=n^a,L=n^a; indices a,1,a,1,a,a.

At n16384 the retained e14,v560 helper has p1=91,p2=67,b0=244,J0=919.
(TP) gives p3=47, so P205,b150,J3=615+300+floor(-11/9)=913.
Guaranteed budgets1838/1866 become1826/1854, while EXACT state409600each
becomes34*16384=557056each. This is an explicit budget/storage tradeoff;
finite physical tests are separate support, not the universal proof.
