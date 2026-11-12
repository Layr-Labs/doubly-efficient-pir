# Retained reference: a guarded shifted-quadratic full helper

This file defines the shifted-full REFERENCE.
The actual FINAL scheme is defined in quad_equivariant.md. proof.md and third_pass.md
together define its completely retained reference R. The first file includes
the original algebra, all public layouts and the completed exact entropy
certificate; the second adds its guarded third pairing pass. Their algorithms
are used verbatim on the fallback branch. This appendix supplies every override
on the new branch. All six envelopes remain
T=n^a,S=n,C=n^a,P=n(log2 n)^2,U=n^a,L=n^a with the same exact rational a.
No smaller index, optimal support, attained worst cost or pointwise actual-cost
monotonicity is claimed. The new branch has strictly smaller guaranteed T
and no larger guaranteed C or physical state than R at that SAME n.

## 1. Uniform public kernel by small exact linear algebra

Let e>=2 be even, N=2^e, m=e-1. Bit0 is the least significant binary
coordinate. Write x=(b,y), b in F2 and y in F2^m. Retain
Q(x)=|x|(|x|+1)/2 mod2, its polar B and M from proof.md. Define

Q'(x)=Q(x)+b.

Its polar is still B(x,z)=<Mx,z>, M is symmetric and M^2=Id. Direct expansion
gives Q'(b,y)=Q(y)+b*pi(y). Unlike the old helper, ALWAYS set J=M,
regardless of e modulo4. No assertion that M preserves any cone is needed.

For t,s in0..m define the INTEGER Krawtchouk count
K_s(t)=sum_j (-1)^j binom(t,j)binom(m-t,s-j),
with invalid binomials zero. Let rows be increasing t with
t(t+1)/2 even. Let columns s be ordered increasingly by
(binom(m,s),s), using exact integer comparison. Solve over F3

2 sum_s d_s K_s(t)=1[t=0] for every such row.                 (SK)

Specify the solution uniquely by this deterministic greedy elimination:
process columns in the stated order. Reduce the current column by the
normalized basis in increasing pivot-row order, carrying its expression
in original columns. If the remainder is nonzero, normalize its first
nonzero row (inverse1=1,inverse2=2) and insert it as a basis vector.
Maintain the residual target and an initially zero coefficient vector.
After each basis insertion, subtract its pivot coefficient times the new
normalized vector from the residual target, adding the same multiple of
the carried column expression to the coefficient vector. Stop when the
residual is zero. Map the coefficients back to their original s labels.
All operations here are in F3; all row/column ties have been resolved.

This algorithm always terminates with (SK), not a numerical approximation.
Indeed d_s=2^(-e) for every s is already a feasible solution: summing
K_s(t) over s gives (1-1)^t(1+1)^(m-t), equal to2^m at t0 and zero at t>0.
Thus 2*2^(-e)*2^m=1 in F3. Normalized elimination preserves the exact
linear relation between columns, the residual target and accumulated
coefficients. A residual left after all columns would contradict feasibility.
There is no minimum-support assertion and no exponential subset optimization.

Let A'={u:d_|u>>1| !=0}, coefficients c'_u=d_|u>>1|, and
v'=2 sum_{s:d_s!=0} binom(m,s), p=v'/2.
Each active label u has its mate u xor1 with the SAME coefficient.
Anchors P' are the members with bit0zero. Enumerate anchors by increasing
s and lexicographic support among coordinates1..e-1, skipping d_s=0;
within each anchor emit u, then u xor1. This is a complete disjoint pairing.

The Fourier polynomial g'(x)=sum_u c'_u(-1)^<u,x> is identically zero
when b=1, because each pair contributes the factor1+(-1)^b. When b=0
it equals 2 sum_s d_s K_s(|y|). If Q'(0,y)=0, (SK) says this is1[y=0].
For b=1 on the Q' cone it is zero, including y0. Consequently

g'(x)=1[x=0] whenever Q'(x)=0, and
sum_{u in A'}c'_u(-1)^B(Mu,x)=g'(x)=1[x=0] on that cone.       (SE)

The last equality uses M^2=Id and symmetry, not cone preservation.
It also gives sum_u c'_u=1. Notice that both members are retained even
when their coefficient2 represents the field element-1.

All parameters are generated uniformly from e. Pascal integers have O(e)
bits. The K matrix, elimination with carried expressions, volume counts,
sorting and verification use a fixed polynomial(e) number of bit operations
and polynomial(e) workspace; the loose bound O(e^12) suffices. No large
advice, floating rank computation, random solver or persistent coefficient
table is used. Enumerating an active weight class uses ordinary combinations,
O(e)-bit counters and O(poly(e)) work per emitted label.

## 2. Public full-layout guard and all five algorithms

For n>=2 first regenerate R's complete public plan and guaranteed budgets
T_R,C_R and exact two state lengths S_R0,S_R1. Its server0 contains any
raw suffix, so S_R0>=S_R1. Let e be the least EVEN integer with N=2^e>=n.
Thus N<4n. Test 13N<=S_R1 first; if this fails use R exactly.
Otherwise compute the deterministic kernel above and put

J'=3p+floor((29+2p)/9), T'=2J', C'=2e+2J'.                   (SG)

Use the new full helper ONLY when T'<T_R and C'<=C_R.
If either fails, use R exactly. These comparisons depend only on n and
the specified public algorithms. They never depend on DB, i, masks,
histograms, measured running times or a solver's empirical choices.
This replaces the ENTIRE layout on the selected branch, not one component.
It can therefore replace several smaller reference helpers by one full
helper. The reference partition/guards need not themselves admit that dimension.

Preprocess on this branch pads the n actual bits with N-n public zeros,
indexed by v in F2^e. On server t in{0,1} form the logical table

F'_t(x)=sum_v z_v(-1)^(Q'(x+v)+t Q'(v)) in F3.               (SF)

Compute it by the same exact Walsh transform proof as proof.md Section4:
h_t(v)=z_v(-1)^((t+1)Q'(v)),
H_t=Walsh(h_t), F'_t(x)=(-1)^Q'(x) H_t(Mx).
The added linear term changes signs but not the polar form or butterfly.
Both servers are preprocessed without any target dependence.

Put Delta=M1 (the vector M applied to bit0), which is nonzero and generally
is NOT integer1. For each server let
w(x)=3F'_t(x)+F'_t(x xor Delta), an integer0..8.
Store nine threshold planes and a four-bit selector per q, in that order:

T_r(x)=1[((w(x)-r)mod9)>=4], r=0..8, x=0..N-1;
selector(q)=the padded C9 encoding of r(q).

EXACT per-server state is9N+4N=13N bits. There are NO retained logical
fields, one-hot flags, residual symbol modes, raw intervals, public metadata
tables or copies of R's state. At base0, a threshold is at rN+x and the
selector at9N+4q. A C9 code is binary000 through110 for j0..6 and
1110/1111 for j7/8. Pad each short stored selector with one0; all padded
bits count in state even when not probed.

For each q define H_j(q)=#{u in P': w(q xor Mu)=j}, j0..8.
Choose the LEAST r0..8 minimizing the FULL extra cost
ell9(r)+H_(r+7 mod9)(q)+H_(r+8 mod9)(q).                     (SS)
Here ell9 is3 for0..6 and4 for7/8. Compute all histograms by the exact
integer XOR convolution of indicator P'_physical={Mu:u in P'} with
indicator[w(x)=j], exactly as proof.md Section13. Counts are integers;
no F3 reduction of these histograms is used. Output all threshold/selector
bits, charge copies/writes/zero padding, then erase input, logical tables,
all transforms, histograms, coefficient scratch and buffers with charged work.

Query for external i in[n] sets I=i-1, draws a fresh UNIFORM e-bit mask r
and sends q0=r, q1=r xor I as e raw bits each. No selector is known to
the client before replies. This is one round with no persistent client state.

Answer on server t reads/emits the C9 selector at9N+4q_t: read three bits,
and the fourth iff the first three are111. Call the decoded value r_t.
For each anchor u in P' in its specified public order, set x=q_t xor Mu
and transmit C9((w(x)-r_t)mod9). Generate its bits by these exact physical
reads, the same cyclic-threshold chart proved in proof.md Section14:

a=T_(r_t)(x);
b=T_(r_t+2)(x) if a=1, otherwise T_(r_t-2)(x);
c=T_(r_t+2(2a+b)-3)(x);
if abc=111, d=T_(r_t+4)(x).
All threshold subscripts are modulo9. Emit a,b,c and d iff present.
Every emitted bit costs ONE counted physical bit probe. The fourth stored
selector pad is never charged as a read when the prefix is short; it is
nevertheless counted in storage. Repeated reads are charged repeatedly.
The server does not load a logical F' value or rebuild a histogram online.

Reconstruct regenerates the same public branch/coefficients and maintains
two separate reply cursors. Parse each selector r_t. For each public anchor,
parse C9(j_t), put w_t=(j_t+r_t)mod9, and obtain original fields
a_t(u)=floor(w_t/3), a_t(u xor1)=w_t mod3. These are precisely F'_t at
q_t+Mu and q_t+M(u xor1), since M(u xor1)=Mu xor Delta.
Apply the following formula to BOTH terms of each pair:

z_I=(1/2) sum_{u in A'} c'_u [
 (-1)^Q'(q1+Mu) a_0(u)
 +(-1)^(Q'(q0+Mu)+Q'(I)) a_1(u)] in F3.                     (SH)

The received field value is binary at the requested actual index. Divide
by2 using inverse2 in F3. All actual positions satisfy I<n; the padding
is never requested. Complete framing follows from known p and the prefix
code; parse all fields and both header lengths. There are no raw replies
or dummy components on this full branch. On fallback ALL five algorithms,
including dummy shares and raw extraction, are exactly R.

## 3. Correctness, privacy and six simultaneous resource bounds

The expansion proving proof.md(H) applies to every quadratic with zero
constant and polar B. Replace Q by Q', J by M and the original coefficient
identity by(SE). For explicitness, the two signed contributions of record v
in(SH) differ by (-1)^Q'(v+I). If Q'(v+I)=1 they cancel. Otherwise their
remaining coefficient sum is
sum_u c'_u(-1)^B(Mu,v+I)=1[v=I] by(SE).
At v=I the external phase is1, the equal terms sum to2 and division by2
returns z_I. This proves perfect correctness for every database, actual
index and mask, not just sampled rows or measured instances. The prefix
chart recovers the two original logical values exactly, so compression
does not change this identity.

For each server q_t is uniform on F2^e independently of I. Setup, all
histograms and stored selectors depend on DB and n only. Every physical
address, prefix branch, reply and complete local execution is a deterministic
function of local setup and q_t. The COMPLETE one-server view therefore has
exactly the same distribution for every requested index. The public branch
itself depends only on n. Fallback has the same property by R. No private
hint, computational assumption, extra server, extra round or client cache
is introduced.

At fixed q the p payload words cost3p+H_(r+7)+H_(r+8), plus ell9(r).
Over the nine rotations, headers sum29 and each word is long twice, so
the sum of extra costs is29+2p. The least integer cost is at most its
floored average. Thus J' bounds each server and T'=2J' bounds both.
Actual reply bits EQUAL actual probes, including headers; query bits are
exactly2e. Therefore C' bounds all wire bits. The strict public guard
makes the FINAL guaranteed T strictly smaller wherever this branch is
used and C no larger. These are guaranteed upper budgets, not assertions
of exact attainment or pointwise actual-cost improvement.

Each new state has exactly13N<=S_R1<=S_R0 bits. Both maximum and combined
physical storage are therefore no larger than R's exact state costs.
Since N<4n the direct bound is also S=O(n). Raw input and all discarded
temporary data are absent from final state; all DB-dependent threshold
bits, selector bits and pads have been counted.

There are nine fixed integer histogram convolutions. As proved for the
reference, Walsh intermediates have O(e) bits, inverse magnitudes are at
most N^3, exact products/shifts and explicit address generation are charged.
The transforms, logical tables, mode scan,13N output writes/pads and all
erasures cost O(Ne^2) bit operations. The O(e^12) public solver cost is
O(N), because sup_{e>=2}e^12/2^e is a finite absolute constant.
Computing R's public plan is the same already charged reference planning;
none of R's database-dependent states need be built. Consequently the
same P=O(n(log2 n)^2) envelope holds.

Since J'>=3p, the guard gives v'=2p<=T_R/3. The retained reference proves
T_R=O(n^gamma) up to fixed logarithmic factors, gamma<a. Enumerating all
new labels, evaluating their d_s, forming M offsets and Q' phases, every
threshold address, selector/payload read, parse, query mask and reconstruction
term therefore takes O(n^gamma polylog n), including all fixed polynomial(e)
coefficient/planner work. The COMPLETED strict rational certificate in
proof.md Section12 absorbs every such fixed logarithmic power into n^a.
Thus U,L=O(n^a), and the guard directly preserves T,C=O(n^a).
All six bounds hold for this SAME final scheme and every randomness branch:
T=n^a,S=n,C=n^a,P=n(log2 n)^2,U=n^a,L=n^a,
with exact indices a,1,a,1,a,a. No cap is relaxed.

## 4. Explicit improvement and limits

At e16 the specified solver returns d_s=2 at s2,3,12,13 and0 elsewhere.
(SK) is checked by its exact integer K sums for the eight cone weights
t0,3,4,7,8,11,12,15. Here v'=2(105+455+455+105)=2240 and p1120.
Then J'=3360+floor(2269/9)=3612, T'=7224,C'=7256,S'=851968each.

At n65535, R uses four e14 padded helpers. Its guaranteed budgets are
T_R7304,C_R7416, with exact2228224bits each. All three guard tests hold.
The final scheme instead uses one e16 shifted helper, actual length65535,
with budgets7224/7256 and851968bits each. The same holds at n65536.
These strictly lower upper budgets and state constitute the finite
improvement. They do not prove a smaller exponent than a or a new optimal
PIR bound. Some dimensions' solver supports are worse; the public guard
rejects those cases. Individual databases may have longer actual replies
than R despite a smaller proved upper budget. No pointwise claim is made.
