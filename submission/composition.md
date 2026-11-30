# A full record cube and one smaller suffix

For n<65536 use proof.md. Else ell=ceil(log2(n+1)),
N=n−1, m1=floor(N/(11ell)), M=2^q the largest power
of two <=m1, b*=floor(N/M), r=N−b*M.
Then r<M and 11ell<=b*<22ell since N/(11ell)<m1+1<=2M.
For even b* also try (2M,b*/2), width>=2ell and q+1<=ell,
keeping volume and tail. Require strict T and weak C via
(T_d+2q+2,D_d+2q) at each shape. Later choices may vary it.

Records precede one marker and r suffix bits. Left stores
n raw bits. Default right uses b*M+1 head bits and <=r
ordinary suffix bits (none at r<2); the marker funds the
extra bit. All cuts are public. Funded heads use free right bits.

The baseline fixed suffix has fewer than M/4 words. Variable
cuts require actual t<M. Send uniform x and y=x+i in F2^q,
zero-extending the word index; for marker or direct use y=x.
Project masks to each cube's low coordinates. Reply all
publicly ordered fields plus left marker and literal bits.
Parse by lengths and right rank; decode requested field by
proof.md. Every shift permutes masks. Setup and each full
local view are determined by the database and local mask.

## Whole-resource bounds

Let e_m=max(1,ceil(log2 m)) for m>0 and e_0=1, and let
G(e)=4(e+1)+10floor((e+2)/2). Write A_T(r), A_D(r) for
the local suffix probe and reply-only bounds from proof.md
at r>=2, both r otherwise. The baseline head uses <=M^theta
raw and <=2M^theta right fields. The coarse whole prices are

    T_split=1+2e_M+2+(3b*+G(e_M))M^theta+A_T(r)
    C_split=2ell+1+(3b*+2)M^theta+A_D(r).

Bill marker, local headers and one upload pair in C.
Headers are local. Try d in {d0,d0+1}, where
d0=floor((1−theta)q) is largest with 4^d0 3^q<=4^q. Set

    L_d=floor((2^d−1)3^q/2^q), K_d=2^(q−d),
    T_d=b* L_d+(b*+G(e_M)/2)K_d,
    D_d=b* L_d+(b*+1)K_d.

Minimize (T_d,D_d,d) under D_d<=D_d0. Greedy uses <=L_d
raw and K_d spectral fields at full rank, none on deficiency.
Raised rank has unrounded moment <2M^theta<M (q>=6);
a nonzero zero-codeword contributes M, so the rank is d.
L_d0<M^theta,K_d0<2M^theta. Bill T_d,D_d in place of
coarse head terms. Both ranks use the stored full spectrum
and the same shift and decoder, so the comparison below holds.

## Funded head and exact choices

For b,M=2^q,d, put R(r)=b_t m_t+1 for suffix words or zero.
Fund q+1 bits when r−R(r)>=q. As M<2^b choose least absent
lambda in [0,M], map u→u−[u>lambda], and invert z→z+[z>=lambda]
over Q=2^b−1. Full rank sends label and K_d fields. Relabel
corrections before averaging; deficiency reads raw. Append
true suffix within n. Before marker and suffix, funded
(T,C)=(b(L_d+K_d)+q+1,b(L_d+K_d)+q+1+2q), default
(T_d+2q+2,D_d+2q). Headers fit by d<=q/2,K_d>q+1.
Bill M+1 flags, relabeling and transform. Try d0,d0+1,
baseline then doubled, strict T under C and n state.

For V=b0M0 with M0>=256,b0>=11ell,r<M0, also try
2^j|V at j6..ell, b=V/2^j in [2ell,44ell]. Suffix
width>=4 permits mask projection with at least M0/4 records.
Keep caps and funding. Try max(1,d0−1)..d0+3 with
(2^d−1)3^q<2^(2q),K_d>q+1, debiting actual b|E|.
At most 8M^theta repeated offsets per offer and O(ell)
choices give O(n^theta poly(ell)) work without state reads.

## Joint prices under variable raw cut

For q>=6,M=2^q try widths floor((n−1)/M)−4 through
floor((n−1)/M) in [2ell,44ell] with prior rank guards.
Recompute r=n−bM−1, actual b_t,t,R(r) and suffix codec.
Require t<M and r−R(r)>=q, using the same projections.
At t=0 bill r. Else e_t=max(1,ceil(log2 t)),
K_j=2^(j−floor((1−theta)j)) and actual E_j per block.

    B_T=r−b_t t+2e_t+2+sum_j(b_t|E_j|+(b_t+G(e_t)/2)K_j),
    B_D=r−b_t t+sum_j(b_t|E_j|+(b_t+1)K_j).

These fit A_T,A_D. Bill head, marker, suffix and uploads;
strict T under C. O(ell) cuts use no persistent geometry.

## Joint suffix ranks, width and head funding

Use proof.md's exact suffix rank menu on the incoming
and earlier variable cuts. All spectra stay stored, so R(r)
is rank-independent. Compare under incoming C, retaining
the upgraded incoming plan. For r>=2 also try standalone
widths at r with selected head and cut, else direct tail.
Use actual ranks, count t<M, field width and literal tail.
R=b_t t+1 if t>0, else zero. Retest r−R>=q. Bill the actual
head, marker, suffix and shared upload pair. Append after
actual head state with funding at n. Input offsets and mask
projections stay fixed. Require strict T under incoming C.
Logarithmic outer and width menus and constant local ranks
preserve O(n^theta poly(ell)) work.

## Singleton and pair suffix layouts

Keep head, cut, width, ranks and masks. The singleton
saves one right bit, and pair sum saves b_t−1 (b_t for
a whole pair prefix). Retest funding on actual suffix
state and move the suffix start after a newly funded head.
Marker, caps and 2ell uploads hold.

The prior width-\(b_1\) multi-block bounds are
\[
\begin{aligned}
 T_{\rm parent}&= b_1+2e_{m_1}+2+(5/2)(3b_1+G(e_{m_1}))m_1^\theta,\\
 C_{\rm parent}&=2\ell+b_1+(5/2)(3b_1+2)m_1^\theta .
\end{aligned}
\]
Since b*<2b1 and M<=m1, each head's variable term is
at most twice the parent's corresponding coefficient with
its 5/2 removed. The saving is >=(33/2)ell m1^theta.

At r>=2 set ell_t=ceil(log2(r+1)). Then
2ell_t<=b_t<=11ell_t<=11ell, m_t<=r/b_t and
G(e_m_t)<=9ell_t+14<=16ell_t. The suffix variable
probe and reply terms are at most
(5/2)(3b_t+G(e_m_t))m_t^theta
<=(55/2)(11ell)^(1/4)m1^theta
<=(33/4)ell m1^theta, since theta>3/4, r<M<=m1
and 11*10^4<=81ell^3 at ell>=17. The bound includes
the zero variable term at r<2. Additive suffix terms
are <=13ell+2 for probes and <=11ell for replies.
The head header fits the parent's bound. Adding marker
and subtracting the parent's 11ell gives additive
increases <=2ell+3 and <=1. Remaining variable savings
are >=(33/4)ell m1^theta, so both whole bounds improve.

Widths are O(ell). Setup costs O(n ell²) and other work
O(n^theta poly(ell)). Bill all probes, replies and uploads.

## Compact odd-ring options

For n>=65536 try widths 8..10 with dyadic q<=22.
Direct cubes send raw. Coded ranks d0 and eligible d0+1
use conditional-mean completion and full-rank test,
seeding the latter by the rank-four kernel of the matrix
(1,2,4,8,16,32,64,128,179,188,93,118).
Put Q=2^b+1 and h=min(b,q). Zero the low-h-zero stripe
before right Walsh. Full bins sum to zero by orthogonality.
All labels 0..2^h−1 would sum to the nonzero
2^(h−1)(2^h−1) mod Q. Store an absent h-bit label and
b-bit deletion ranks. For s partial fields use label
0..s with ceil(log2(s+1)) bits. Omit empty bins.

Build E by selector zero subcubes. Let B_f span columns
selected by f, and choose least nonzero z minimizing
containing spans. Omit F={f:z outside B_f}; at rank0
use z=0,F empty. Uniform masks differ by zero-extended
target, zero shift for direct. Project into each cube.
Left sends original stripe and translated E. Deficiency
gives y in E. Full right sends K=2^(q−d) fields of
syndrome z. Its signed average of zeroed input sums
i XOR (a AND y) with signs from z. Subtract nonzero-a
terms from x XOR (y AND NOT a), zeroing stripe terms.
Use original word on stripe targets.

For low-h rank A bill J=K/2^(h−A) largest headers,
bK fields and b(2^q−|F|) right field state. A canonical
batch k<=2^(b−1) uses bk+1 bits since unary count, c
ceil(log2 k)-bit positions and b(k−c) data fit. Charge
stripe, E, projections, tail and both masks. Compare
three priority orders by (T,C,R) under prior C,R;
both states fit n. Views use own mask and fixed state.

## Wider menus and exact partition search

At quotient length<=23 add widths6,7,11..15. At
q1..18 try ranks1..min(6,q) and eligible rank4 prefixes
for q>=12,d>=4. Check rank and bill all offsets, stripe,
omissions, labels and uploads.

Process descending dyadic blocks from real literals.
Pay both uploads on first coding; prune dominated
(T,C,R) by upload flag via C prefix minima on R.
Keep caps and incumbent. At h=b<q<=18 adjoin first
outside column maximizing real columns in span, starting
from zero or one column. Move first h available columns
forward in stable order; keep original option. Permute
E,F and chart, recomputing stripe, A, labels and J.

Add quotient lengths24,25 and q23,24 direct, greedy and
eligible prefixes. At q19..24 try ranks4..7 with/without
prefix, testing rank and exact omissions by span bitmaps.
Try shipped q23 rank6 and z56, after rank check. Its F
is union of zero cubes of selectors odd on 56, since
56 lies outside B_f there. Compute E,F, stripe and headers
under existing caps. These choices are finite.

## Bins with exceptions and ranked reservations

For b<q<=20 try h=b+t<=q, zeroing the 2^(q−h) stripe
before Walsh and reading originals on left. Use short
bins for s<B=2^b. Otherwise some label occurs at most
floor(s/B), or 2^t−1 in a full bin. Equal full counts
2^t force nonzero sum 2^(t−1)(Q−2)(Q−1) mod Q,
contradicting the zero-sum lemma.

At t=1 reserve bs+1+max(b,e) with flag/label/ordinal,
debit b+e+1. At t2..4 reserve bs+b+k+a(e−b) for cap a,
debit b+k+ae. Store b label bits, k count bits and sorted
e-bit ordinals, skipping both exceptions and omitted f.
At t2..7 also colex-rank the c ordinals by sum binomial(p_j,j).
Invert by the largest term (Pascal intervals). With
B_c=ceil(log2 binomial(s,c)), reserve bs+b+k+max_c(B_c−bc)
and debit b+k+max_c B_c at public bin starts.

Use t2..7 also at q21..24 in established full-rank charts
including rank-six q23, then t8..11 with h<=q. Keep actual
omissions, stripe, counts and restricted rank for number
of touched bins. Maximum rank width occurs at k<=s/2.
The ratio (s−c)/(B(c+1)) puts the reservation peak at
min(k,floor((s+1)/(B+1))). Integral bc permits ceil last.
Bill all headers, translated raw, fields, packets, uploads
and tail. Keep the original caps and lex decrease at
t8..11. See inverse-f64.md and apn-packed-head.md.
