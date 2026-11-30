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

At q>=6 and M=2^q offer floor((n−1)/M)−4 through
floor((n−1)/M) in [2ell,44ell] with the same rank guards.
After bM+1 bits recompute suffix r=n−bM−1 and its actual
width b_t, t records, state R(r), and codec. Require t<M and
r−R(r)>=q. Both uniform queries retain their projected masks.
With t=0 suffix charges are r. Otherwise let
e_t=max(1,ceil(log2 t)) and K_j=2^(j−floor((1−theta)j))
for each actual block, with exact translated union E_j.

    B_T=r−b_t t+2e_t+2+sum_j(b_t|E_j|+(b_t+G(e_t)/2)K_j),
    B_D=r−b_t t+sum_j(b_t|E_j|+(b_t+1)K_j).

Both are within A_T,A_D. Reprice complete head, marker,
suffix and both uploads, strict T under current C. No
persistent geometry reads. The O(ell) cuts preserve online work.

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

Keep head, cut, width, ranks and masks. Use proof.md's
singleton rule to free one right bit on a one-word suffix,
or the pair sum to free b_t−1 per pair (b_t when the whole
prefix is a pair). Retest funding from actual suffix state.
A newly funded head lowers charges and moves the right
suffix start. Marker, cut, caps and 2ell upload bound hold.

For comparison, the earlier multi-block width-\(b_1\) route
has bounds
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

Widths are O(ell). Addressed local transforms and
singleton copy cost O(n ell²) setup. Exact planning and
online work cost O(n^theta poly(ell)) for all actors.
Bill actual probes, replies and shared uploads.

## Compact odd-ring options

At n>=65536 retain the preceding offer. Also try widths
8,9,10, partitioning floor(n/b) into dyadic words and the
real remainder, with q<=22. A direct cube only sends its
left raw words. Coded cubes use d0 or the eligible
rank d0+1 chart seeded with the rank-four kernel of the
eight-row matrix with column integers
(1,2,4,8,16,32,64,128,179,188,93,118).
Its first eight columns are the identity. Complete the
chart by conditional-mean minimization and test full rank.
Use Q=2^b+1, so all powers of two have inverses.

Let h=min(b,q). The left retains every original word. Set
the low-h-zero stripe to zero in X' before the right Walsh
transform. In each full bin, summing low characters leaves
only an input stripe term, hence the coefficients sum to
zero. At least one label in 0..2^h-1 is absent because their
sum 2^(h-1)(2^h-1) is nonzero mod Q. Store its h-bit label
and b-bit ranks relative to it. In a partial bin with s
retained fields, use a missing label in 0..s with
ceil(log2(s+1)) bits and b-bit ranks. Empty bins use zero
bits. The public sorted omissions determine dense addresses.

Generate E as the union of submasks of the zero positions
of nonzero codewords. Let B_f span the columns selected
by f. Choose the first nonzero z minimizing the number
of B_f containing it (full B_f contribute equally).
Omit F={f:z outside B_f}, because a masked syndrome at f
lies inside B_f. Rank zero uses z=0 and F empty.

XOR the target's zero-extended cube index into a uniform
mask at the largest coded dimension, using zero for a
direct target. Project both masks onto each cube. Left
sends the full original stripe and b-bit words at x XOR f
for f in E. Deficiency gives y in E. At full rank the
right sends the K=2^(q-d) entries with masked syndrome z.
The signed Walsh average on X' sums words at
i XOR (a AND y), with signs from the z inner product.
For nonzero codeword a, the left correction at
x XOR (y AND NOT a) is available. Zero it on the stripe.
Subtract the signed corrections to recover the X' word.
For stripe targets take the unconditional original word.

If A is the rank of low-h columns, charge up to
J=K/2^(h-A) largest headers and bK entry probes. State
is b(2^q-|F|) plus the actual headers. Canonical spectral
batches of k<=2^(b-1) have padded length bk+1:
the unary count of c sentinels, their ceil(log2 k)-bit
ordinals and the ordinary fields fit because
(c+1)+c ceil(log2 k)+b(k-c)<=bk+1. Charge stripes, raw
offsets, the tail and two full uploads. Positions depend
only on n; views depend on own uniform mask and state.

Compare the three prior local priority orders and the
incumbent by whole (T,C,R) under its C and R caps.
Both states fit n. The menu is bounded and uses the
same transformations, addresses and affine decoder.

## Wider menus and exact partition search

At quotient bit length <=23 add widths 6,7,11..15.
For 1<=q<=18 try ranks 1..min(6,q), with rank-four
prefix variants for q>=12,d>=4. Test rank and bill actual
offsets, stripe, omissions, labels and uploads.

Process descending dyadic blocks from the literal tail.
Pay both uploads on the first coded choice. Prune dominated
(T,C,R) within each upload flag, which determines continuation
increments, via sorted C prefix minima on R. Keep the
incumbent and whole caps.

At h=b<q<=18 grow the zero or one-column span by the first
outside column maximizing real columns in the new span.
Move the first h available positions forward with stable
orders; retain the original option. Permute chart, E and F
together, and recompute stripe, low rank A, labels and J.

Extend quotient lengths to 24,25 and dimensions 23,24
to direct, greedy and eligible prefix charts. At q19..24
try ranks 4..7 with and without prefix, testing rank and
billing exact omissions and headers via span bitmaps under
the same caps. At q23 offer the shipped rank-six chart and
syndrome 56 after rank check. F is the union of zero cubes
of selectors odd on 56, since omission means 56 outside B_f.
Enumerate E,F and bill stripe, rank and headers. These
finite menus preserve all six bounds.

## Compact bins with exceptional occurrences

At b<q<=20 choose h=b+t<=q. Zero the 2^(q-h) low-zero
stripe on the right and read its words on the left. For s<B=2^b retained
fields use the short code. Otherwise some label occurs at
most floor(s/B), or 2^t-1 for full bins: equal counts 2^t
give nonzero sum 2^(t-1)(Q-2)(Q-1) mod Q=B+1, contrary
to the full-bin zero-sum lemma.

At t=1 reserve bs+1+max(b,e) for flag, label and ordinal,
reading at most b+e+1 header bits; e indexes s slots.
At t=2..4 store b label bits, k count bits and c increasing
e-bit ordinals. For cap a reserve bs+b+k+a(e-b), reading
at most b+k+ae header bits. Marked slots get the label;
other ordinals skip omissions and use the reduced alphabet.

At t=2..7 also rank ordinals by sum binomial(p_j,j) and
invert greedily from the largest term. Pascal partitions
ranks 0..binomial(s,c)-1 by largest p_c into consecutive
intervals of length binomial(p_c,c-1). For B_c=ceil(log2
binomial(s,c)), reserve bs+b+k+max_c(B_c-bc) and read at
most b+k+max_c B_c header bits. Pad to public bin starts.

Dimensions 21..24 allow t=2..7 on established full-rank
charts, including the fixed q23 rank-six chart. Use actual
syndrome omissions, stripe and per-bin retained counts.
Restricted column rank bounds touched bins. Bill headers,
translated raw offsets, stripe, fields, packets, uploads
and literal tail. Minimize T within prior C and R caps,
keeping the incumbent. Public layouts and uniform projected
masks preserve private signed recovery.

## Larger ranked bins with exact reservation peaks

For selected dimensions 21..24 try t=8..11 with h<=q,
preserving chart, b, masks, word order and other charges.
Zero the real new stripe and read it separately. Require
lex decrease with all three prices within original caps.

For s>=B and exception cap k<=s/2 the largest rank width
is at k. Consecutive binomial(s,c)/B^c terms have ratio
(s-c)/(B(c+1)); the reservation peak is at
min(k,floor((s+1)/(B+1))). Integral bc lets us ceil after
taking the maximum. Keep short bins and bill maximum
header debit via the distinct-bin bound plus real fields
and packets. The finite menus preserve all six bounds.

See inverse-f64.md and apn-packed-head.md for other finite charts.
