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

For b,M=2^q,d set R(r)=b_t m_t+1 for suffix words else0.
Fund q+1 bits if r−R(r)>=q. M<2^b; delete least absent
lambda in [0,M] via u−[u>lambda], invert z+[z>=lambda]
over Q=2^b−1. Full rank sends label,K_d fields; relabel
corrections before averaging, raw on deficiency. Append
tail under n. Before marker/tail, funded
(T,C)=(b(L_d+K_d)+q+1,b(L_d+K_d)+q+1+2q), default
(T_d+2q+2,D_d+2q). d<=q/2,K_d>q+1 fund headers. Bill
M+1 flags and transforms, d0,d0+1, baseline then doubled,
strict T within C and n.

For V=b0M0,M0>=256,b0>=11ell,r<M0 also try 2^j|V,
j6..ell,b=V/2^j in [2ell,44ell]. Suffix width>=4 permits
projection from at least M0/4 records. Bound ranks
max(1,d0−1)..d0+3 with (2^d−1)3^q<2^(2q),K_d>q+1;
bill b|E|. <=8M^theta repeats, O(ell) choices, hence
O(n^theta poly(ell)) work with no state reads.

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

For n>=65536 use w8..10,q<=22. Raw sends all.
Try d0 and eligible d0+1 by conditional means and rank
test, seeding latter by rank-four kernel of
(1,2,4,8,16,32,64,128,179,188,93,118). Q=2^b+1,h=min(b,q).
Zero low-h-zero stripe. Full Walsh bins sum zero, while
all labels [0,2^h) sum 2^(h−1)(2^h−1)!=0 mod Q.
Delete absent h-bit label and store b-bit ranks. For s
partial fields use label 0..s at ceil(log2(s+1)); omit empty.

Build E by zero subcubes. For frequency f let B_f span its
columns. Choose least nonzero z minimizing containing spans;
omit F={f:z outside B_f}, with z=0,F empty at rank0.
Uniform masks differ by projected index; zero for direct.
Left sends stripe and translated E. Deficiency gives y in E.
Full rank sends K=2^(q−d) fields at z; signed average gives
zeroed inputs at i XOR (a AND y), sign from z. Subtract
nonzero-a terms at x XOR (y AND NOT a), zeroing stripe.
Use original stripe for its targets.

At low-h rank A bill J=K/2^(h−A) largest headers,
bK fields and b(2^q−|F|) right state. Batch k<=2^(b−1)
takes bk+1 bits: unary count, c ceil(log2 k)-bit positions,
b(k−c) data. Bill stripe,E,projections,tail,both masks.
Try three orders by (T,C,R) under prior C,R and n per role.
Views determined by own uniform mask and state.

## Wider menus and partition search

For quotient<=23 add w6,7,11..15. At q1..18 try
ranks1..min(6,q) and rank4 prefixes at q>=12.
Bill rank, E,F, stripe, labels and uploads. Start
literals, process dyadic blocks descending, pay masks
at first coding. Prune by C prefix minima on R
within upload flag.

For h=b<q<=18 start span zero/one column. Add first
outside column maximizing covered columns. Move first
h available columns forward, stable. Keep parent,
recompute E,F,stripe,A,labels,J.

Add quotients24,25 and q23,24 raw and eligible charts.
At q19..24 ranks4..7 with/without prefixes, span bitmaps.
Try q23/r6/z56, F union of odd-on-z zero subcubes.
Bill real counts under caps, retain incumbent.

## Bins with exceptions and ranked reservations

For b<q<=20 use h=b+t<=q. Zero 2^(q−h) stripe
before Walsh, originals at left. For s<B=2^b short bins.
Else some label occurs <=floor(s/B), or <=2^t−1 if full:
equal full counts force nonzero sum
2^(t−1)(Q−2)(Q−1) mod Q, contradicting zero sum.

At t1 reserve bs+1+max(b,e), debit b+e+1 (flag,label,ordinal).
At t2..4 reserve bs+b+k+a(e−b), debit b+k+ae at cap a.
Store b-bit label, k-bit count, e-bit ordinals skipping
exceptions and omitted f. At t2..7 also colex rank
sum binomial(p_j,j), invert via largest term.
For B_c=ceil(log2 binomial(s,c)) reserve
bs+b+k+max_c(B_c−bc), debit b+k+max_c B_c.

Also t2..7 at q21..24 incl. q23/r6, then t8..11 with h<=q.
Count omissions, stripe, actual exceptions and restricted
rank of touched bins. Rank width peaks at k<=s/2;
(s−c)/(B(c+1)) gives reserve peak at
min(k,floor((s+1)/(B+1))). Integral bc allows ceil last.
Bill headers, raw, fields, packets, uploads, tail, caps
and lex decrease at t8..11. See inverse-f64.md and
apn-packed-head.md.
