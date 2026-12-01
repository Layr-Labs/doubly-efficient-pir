# Full head and smaller suffix

For n>=65536 put ell=ceil(log2(n+1)), N=n−1 and
M=2^q the largest power of two <=floor(N/(11ell)).
Let b=floor(N/M),r=N−bM, so 11ell<=b<22ell and r<M.
At even b also try (2M,b/2), pricing actual head, tail
and enlarged masks at strict T under C. Left stores n.
Right stores bM+1 head bits, extra bit funded by marker,
and <=r suffix bits. One uniform pair x,y=x+i projects
into components, y=x for literals. Public shape fixes
boundaries. Left includes marker and literals, and
both views are deterministic in data and local mask.

## Bounds and head selection

Put e_m=max(1,ceil(log2 m)) at m>0,e_0=1 and
G(e)=4(e+1)+10floor((e+2)/2).
Baseline T=1+2e_M+2+(3b+G(e_M))M^theta+A_T(r),
C=2ell+1+(3b+2)M^theta+A_D(r).
Use proof.md suffix bounds or r for r<2.
For d=d0,d0+1, d0=floor((1−theta)log2 M), put
L_d=floor((2^d−1)3^q/2^q),K_d=2^(q−d).
Base T_d=bL_d+(b+G(e_M)/2)K_d,D_d=bL_d+(b+1)K_d.
Minimize (T_d,D_d,d) with D_d<=D_d0. Keep actual
suffix, uploads and marker. Greedy raw <=L_d, full
queries read K_d fields and deficient queries none.
At q>=6, d0+1 moment <2M^theta<M gives injectivity.

With r−R(r)>=q choose smallest absent lambda in 0..M
using M+1 scratch flags. Map u to u−[u>lambda], use
mod 2^b−1 and store q+1 label bits and M b-bit fields.
Full queries send label, K_d fields, apply map to
raw corrections and invert signed average and label map.
Deficient queries use raw target. Funded T,C are
b(L_d+K_d)+q+1 with 2q extra in C. It saves K_d−q−1
reply bits at q>=6. Default T,C are T_d+2q+2,D_d+2q.
Try both ranks at baseline then doubled shapes. Keep
marker, volume and suffix, test funding, n-bit state,
strict T under C and O(n ell^2) addressed setup.

For V=b0*M0,M0>=256,b0>=11ell,r<M0, also visit
increasing (j,d), j=6..ell, 2^j | V, width in [2ell,44ell].
Both old shapes qualify. Cube length>=M0/4 allows
projection for suffix width>=4. Charge actual uploads
and funding against same marker/suffix. O(ell) comparisons
use poly(ell) bits before selected setup.

## Exact unions and variable raw cuts

Try ranks max(1,d0−1)..d0+3 under (2^d−1)3^q<2^(2q)
and K_d=2^(q−d)>q+1. Sort complement submasks of
nonzero words to get E. Replace bL_d by b|E| on each
offer, including prior plans. At q>=6 try head widths
b_max−4..b_max, b_max=floor((n−1)/M), in [2ell,44ell].
Keep marker and tail r=n−bM−1. Try inherited and local
suffix widths, ranks, singleton and two-word codecs.
Require t<M when the suffix has t words. Charge actual
suffix reserve R(r) in the funding gate r−R(r)>=q. The
two-word rule saves b_t−1 bits, or b_t for a full prefix.

For t>0 suffix words of width b_t, use
e_t=max(1,ceil(log2 t)). Sum real cubes' b_t|E_j| plus
(b_t+G(e_t)/2)K_j probes or (b_t+1)K_j reply bits.
Add literal r−b_tt and probe header 2e_t+2. For t=0
both costs are r. These fit A_T,A_D. Reuse projected
uniform masks, compare strict whole T under C, and
require R<=n. O(ell) widths and finite ranks with
<=8M^theta candidates cost O(n^theta poly(ell)) work.

For the baseline b1=11ell,m1=floor((n−1)/b1), old T,C
are b1+2e_m1+2+(5/2)(3b1+G(e_m1))m1^theta and
2ell+b1+(5/2)(3b1+2)m1^theta. Since b<2b1,M<=m1,
the new head saves at least (33/2)ell m1^theta.
At r>=2 let ell_t=ceil(log2(r+1)); use
2ell_t<=b_t<=11ell_t,G(e_mt)<=16ell_t. Both variable
suffix terms are <=(55/2)(11ell)^(1/4)m1^theta
<=(33/4)ell m1^theta from theta>3/4,r<M.
For r<2 there are no variable suffix terms. Added
overhead is <=2ell+3 probes and one reply bit, below
the remaining saving. Setup is O(n ell^2) or streamed.

## Compact odd-ring cubes

At n>=65536 try b6..15 through q22. Use direct, base
or admissible base+1 ranks, optionally prefixed by
(1,2,4,8,16,32,64,128,179,188,93,118). At q<=18 try
ranks up to min(6,q), and four-column prefix at q>=12,
rank>=4. Put h=min(b,q) and zero the low-zero stripe
before the mod 2^b+1 transform. A full bin sums to
zero; using all 2^h labels would give nonzero sum.
For s retained slots, reserve ceil(log2(s+1)) absent
label bits and s b-bit ranks; empty bins cost zero.

E is the nonzero-word submask union. Omit F when z is
outside the selected-column span. Use the smallest z>0
maximizing |F| and no omissions at rank zero. Left
replies with x XOR E and the stripe. Deficient y uses
the raw target. For full y read K fields, invert their
signed average and subtract punctures x XOR (y AND NOT a).
Stripe corrections use zero and the target uses actual
stripe. Bill largest K/2^(h-A) headers at low rank A,
bK probes and right state b(2^q-|F|) plus headers.
For k<=2^(b-1) fields and c sentinels a frame takes
c+1+c ceil(log2 k)+b(k-c)<=bk+1 bits, padded to bk+1.
Charge both masks once and actual tails. Try the three
price priorities under whole caps. Price dyadic cubes
by descending q with real tail and one full upload
pair on the first coded cube. Keep nondominated
triples by first-cube flag and require C and R<=n.

## Public column order and q23

At h=b<q<=18 start with zero or any column span.
Grow by maximum column coverage, ties in input order.
Move the first h slots, permuting all words, masks,
offsets and stripe together. Reached bins contain
2^(h-A) fields at low rank A; bill actual headers,
fields, stripe and frames. At q19..24 try ranks4..7
with/without prefix and q23 fixed rank6 z56.
E is the nonzero-row submask union, and F omits
spans missing z. Pay real bins, frames and masks.
Keep prior caps and small cubes. At a common
continuation remove later triples dominated in C,R.

## Ranked compact bins

Take h=b+t, zero the low-zero stripe and read its
2^(q-h) words on the left. For retained length s<B=2^b
use the short absent-label code. Otherwise choose the
first b-bit label occurring <=a=floor(s/B)−[s=2^h]
times. Full-bin zero sum excludes the case where
all B labels occur 2^t times. At t=1 charge presence,
label and exceptional ordinal when present, reserve
bs+1+max(b,e) and debit <=b+e+1 for e ordinal bits.
At t>=2 store label, count width k and exceptional
positions with width B_c. Literal ranks use B_c=ce;
colex uses B_c=ceil(log2 binom(s,c)) and rank
sum_j binom(p_j,j), inverted by greedy subtraction.
Reserve bs+b+k+max_c(B_c−bc), debit b+k+max_c B_c.
Read exceptions as label and skip label and earlier
exceptions for ordinary addresses.

Try t<=7 on the stated small-width options and fixed
q23 generator. On a selected ranked q21..24 chart try
t8..11 with h<=q. Keep prior whole caps and real tail.
For colex the largest header is at a, and consecutive
ratio (s−c)/(B(c+1)) gives reservation maximum at
min(a,floor((s+1)/(B+1))). Ceil log preserves the peak.
Low rank bounds visits. Bill the largest reached
headers, fields, original stripe, frames and uploads.

## Span counts and actual tails

At n=b*2^q try b6/8/10/12/15/16, q25..30, base through
base+2, both charts, t5..11 and 0<=q-b-t<=9. Each column
c moves subset counts from V to V and V+span(c). Deficient
spans give E. Choose smallest z>0 maximizing omissions.
For high span W keep low spans V with z in V+W to price bins.

Use the largest fitting cube and actual literal suffix.
Left stores n and sends actual tail bits. Tail masks have
zero difference and uniform marginals. Five fixed rows
in span-joint-columns.txt give q,rank,z,counts and columns
at q25..27. Verify rank/counts by the same recurrence and
charge actual slots, masks, headers, stripe, fields, frames
and suffix within whole caps.

## Wider full ranked heads through dimension 35

Try widths15,16,18,20, q31..35, t11 and 0..9 high coordinates.
Use base rank through min(8,base+2), conditional-mean and
prefixed charts, and the largest fitting head with a true tail.
At q25..35, rank<=9 may count the raw union as 2^q minus full
spans. Selector weight w_a updates by w_a(2−[a·c=1]); the score
is constant plus half its Walsh transform, preserving numeric
ties, charts and addresses. Pay real slots, stripe, headers,
packets, both uniform masks and tail within previous caps.

## Full input and a coded short remainder

Use compact-balanced-bin.md for the full-input alternative:
balanced full bins use the unused subset-rank prefix and cost
the charged parser with no stripe. Compare actual complete prices.

Also offer the actual smaller remainder in widths6,8,10,12,15
with its dyadic cubes through q20 and literal residual. Each
piece uses a prior direct or compact mode. Pay every raw and
stripe word, field, header and frame. Concatenate right states.
Project both full uniform masks and extend the target difference
for the selected smaller piece. Keep signed or direct recovery.

Keep nondominated additive suffix triples at each prefix
with common continuations and nonnegative increments.
Keep the old plan available. Compare complete T,C to it and
require R<=n. Max state is n and total <=2n. Bounded prefix,
height and width offers use compact-balanced-bin.md.
