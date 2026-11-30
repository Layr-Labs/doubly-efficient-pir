# A full record cube and one smaller suffix

At n<65536 use proof.md. Else ell=ceil(log2(n+1)), N=n−1,
m1=floor(N/(11ell)), M=2^q largest power <=m1,
b*=floor(N/M), r=N−b*M. Then r<M and 11ell<=b*<22ell
since N/(11ell)<m1+1<=2M. At even b* try (2M,b*/2)
if b*/2>=2ell,q+1<=ell. Keep volume and tail, strict T,
weak C via (T_d+2q+2,D_d+2q). Later cuts can vary.

Records, one marker, r suffix bits. Left n raw; right
b*M+1 head bits plus <=r ordinary suffix bits (zero
if r<2). The marker funds one bit. Public cuts may
release right bits to fund heads.

Fixed suffix has <M/4 words; variable cuts need t<M.
Send uniform x,y=x+i in F2^q, zero-extending index.
Marker/direct uses y=x. Project low bits; return ordered
fields, marker, literals, parse by sizes and ranks in
proof.md. Both views are functions of uniform masks.

## Whole-resource bounds

Let e_m=max(1,ceil(log2 m)) for m>0 and e_0=1, and let
G(e)=4(e+1)+10floor((e+2)/2). Write A_T(r), A_D(r) for
the local suffix probe and reply-only bounds from proof.md
at r>=2, both r otherwise. The baseline head uses <=M^theta
raw and <=2M^theta right fields. The coarse whole prices are

    T_split=1+2e_M+2+(3b*+G(e_M))M^theta+A_T(r)
    C_split=2ell+1+(3b*+2)M^theta+A_D(r).

Bill marker, headers and uploads. Try d0 or d0+1, where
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
Keep caps. Try max(1,d0−1)..d0+3 with
(2^d−1)3^q<2^(2q),K_d>q+1; bill actual b|E|.
<=8M^theta repeats per offer, O(ell) choices and
O(n^theta poly(ell)) work without state reads.

## Joint prices under variable raw cut

At q>=6,M=2^q try widths floor((n−1)/M)−4 through
floor((n−1)/M), within prior width/rank guards. Recompute
r=n−bM−1, b_t,t,R and suffix. Require t<M and r−R>=q.
At t=0 bill r. Else e_t=max(1,ceil(log2 t)) and
K_j=2^(j−floor((1−theta)j)), with actual E_j.

    B_T=r−b_t t+2e_t+2+sum_j(b_t|E_j|+(b_t+G(e_t)/2)K_j),
    B_D=r−b_t t+sum_j(b_t|E_j|+(b_t+1)K_j).

Fit A_T,A_D. Bill head, marker, suffix, masks. Strict T under C;
O(ell) cuts need no persistent geometry.

## Joint suffix ranks and funding

Use proof.md's suffix ranks and widths on both cut types
(direct at r<2). R=b_t t+1 at t>0 else zero. Require t<M,
r−R>=q, append after head under n. Bill head, marker,
tail and projected masks. Strict T under prior C;
O(ell) cuts/widths with fixed rank menus preserve work.

## Singleton and pair suffix layouts

Singleton saves one right bit; pair sum saves b_t−1
(b_t for whole prefix). Recheck funding from actual tail
and place it after funded head. Preserve masks and caps.

The prior width-\(b_1\) multi-block bounds are
\[
\begin{aligned}
 T_{\rm parent}&= b_1+2e_{m_1}+2+(5/2)(3b_1+G(e_{m_1}))m_1^\theta,\\
 C_{\rm parent}&=2\ell+b_1+(5/2)(3b_1+2)m_1^\theta .
\end{aligned}
\]
With b*<2b1,M<=m1, the head variable terms save
>=(33/2)ell m1^theta. At r>=2 put ell_t=ceil(log2(r+1)).
Here 2ell_t<=b_t<=11ell_t, m_t<=r/b_t, and
G(e_m_t)<=9ell_t+14<=16ell_t. Suffix variable T,C are
<=(5/2)(3b_t+G(e_m_t))m_t^theta
<=(55/2)(11ell)^(1/4)m1^theta<=(33/4)ell m1^theta
since theta>3/4,r<M<=m1,11*10^4<=81ell^3 at ell>=17.
Zero variable cost at r<2. Additive suffix T<=13ell+2,
replies<=11ell. Head header fits parent. With marker
and parent 11ell removed, additive increases <=2ell+3
and <=1. Remaining variable savings cover both.
Widths O(ell); setup O(n ell²), other work
O(n^theta poly(ell)). Bill uploads.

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

## Wider menus and partition search

At quotient<=23 add widths 6,7,11..15. At q1..18 try
ranks1..min(6,q) and eligible rank4 prefixes at q>=12.
Bill rank, E,F, stripe, labels and uploads. Start from
literals and process descending dyadic blocks. Pay both
uploads on first coding; use C prefix minima on R to prune
dominated triples by upload flag.

For h=b<q<=18 grow a span from zero or one column,
adjoining the first outside column maximizing covered
columns. Move the first h available columns forward in
stable order. Keep the original option and recompute E,F,
stripe, A, labels and J after permutation.

Add quotient24,25 and q23,24 direct and eligible charts.
At q19..24 try ranks4..7 with and without prefixes, testing
rank and omissions by span bitmaps. Try fixed q23 rank6
z56 with F the union of zero subcubes odd on z. Bill
actual counts under all caps, retaining the incumbent.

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
