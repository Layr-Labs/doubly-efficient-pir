# Local exact-state Walsh component

Deterministic replies. ell=ceil(log2(n+1)).
Default b=2ell below65536, else11ell; shape selects b.
B=2^b,Q=B+1,m=floor((n-1)/b), tail s=n-bm in [1,b].
Words in [0,B); descending set bits of m give blocks
2^q indexed by F2^q at public offsets.

## Right state

Concatenate unnormalized mod-Q Walsh residues, sentinel B,
singleton below. Left n, right bm+1 if m>0, else empty.
Flag0 indexes b-bit fields. Flag1 gamma k>0: rho=floor(log2 k)+1,
g=2rho-1, rho-1 zeros then k MSB-first. Pad if k=m.
e=max(1,ceil(log2 m)). At 0<k<m use bitmap and rho-bit
prefixes per e slots except first if g+m+rho floor((m-1)/e)<=kb.
Else h=max(1,ceil(log2(m/k))),B0=ceil(m/2^h). Store
rho-bit boundary prefixes, bucket/key ordered sentinel
records, then fields/padding. Each record has h MSB-first
key bits and h-1 closer-prefix thresholds. Midpoint starts
(-1,k_i), threshold0, moves one endpoint per child.
rho<=e,h+rho<=e+1,B0<=k give metadata
g+(B0-1)rho+(2h-1)k<=2ek<=bk; all-sentinel g<=2k.

Read flag/count in <=2e+2 probes. All-sentinel has no body.
Dense checks j, counts smaller keys by directory/partial
group, reads payload j minus count with <=b+e+rho probes.
Bucket reads two counts in <=2rho. Track query-to-endpoint
prefix s and shared endpoint prefix r. Pivot after r
chooses closer endpoint; test threshold vs s, compare
on equality, update prefixes/endpoints (replay.py).
Each prefix advances <=h times; <=rho_i=min(rho,h+1)
pivots cost five other probes each. Per field pay
<=b+2rho+2h+5rho_i<=b+2(e+1)+5floor((e+2)/2), poly(ell) work.

## Generator

\(\theta=(\log_2 3)/2,\ \xi=1-\theta\).
Baseline \(d_0=\lfloor\xi q\rfloor=\max\{d:4^d3^q\le4^q\}\).
Greedy \(c:F_2^d\to F_2^q\) minimizes conditional mean
\(M=\sum_{a\ne0}2^{q-\mathrm{wt}(c(a))}\); each future
uniform column contributes 3/2. Least ties. Thus
\(M\le (2^d-1)(3/2)^q\le2^{\theta q}\) at \(d_0\).
Unique rank-zero map.
E sorts the zero-submask union of nonzero chart words.
At max block dimension sample uniform x, zero if none;
send x,y=x+i (zero extend), x to both for tail.
Project low q bits. Left reads x_q+E and s literals.
Deficient y_q sends no spectrum. Else read orthogonal
fields in public order, b+1 bits each. Singleton direct.

## Rank and width

Standalone/suffix ranks max(0,d0-1)..min(q,d0+3)
satisfy (2^d-1)3^q<2^(2q), forbidding a nonzero kernel.
Enumerate E in 8*2^(theta q)poly(ell). K_d=2^(q-d).
Bill b|E_d|+(b+G(e)/2)K_d probes and b|E_d|+(b+1)K_d
bits, G(e)=4(e+1)+10floor((e+2)/2). Strict T under C.
Pay shared header/tail once; q0 rank0. Distinct dyadic
blocks cost O(n^theta poly(ell)) work, no rank state.
Standalone s: ell_s=ceil(log2(s+1)), width
[2ell_s,min(s,44ell_s)]. If m=floor((s-1)/b)>0 bill
ranks,header,s-bm,both floor(log2 m)-bit masks, else raw.
Gate strict T, weak C,R. Select in O(s^theta poly(ell_s)).

## Small blocks

Odd m reserves raw final word, b probes/bits. Prefix
m'=m-(m mod 2) takes bm'+1 bits if nonempty, count width
max(1,ceil(log2 m')). Retain ranks,masks,literals. Right
bm+1 at m>=2, b at m=1, zero at m=0.
q1/d1: moment3<4, one raw and one field. T=2b+G(e)/2,
reply=2b+1 vs 2b+G(e),2b+2. Mask0 deficient, raw target.
Mask1 selects DC, sum mod 2^b+1. Usual raw correction.
Combine: m_2=m-(m mod 4), pack prefix then sum/singleton.
Reserve bm_2+[m_2>0]+(b+1)[m mod 4>=2]+b[m mod 2=1].
Sum costs <=2b+1 probes/bits. Shorter prefix can lower
count width. Copy/add at public offsets.

## Correctness and privacy

Read tail directly. Deficiency gives a≠0 with y_q⊙c(a)=0,
so y_q∈E and raw gives f(i). At full rank let K=2^(q-d)
and S_y consist of u with u·(y_q⊙c(a))=z·a for all a.
Ordinary heads take z=0. By orthogonality,
\[
 K^{-1}\sum_{u\in S_y}(-1)^{i\cdot u}\widehat f(u)
 =\sum_a(-1)^{z\cdot a}f(i+y_q\odot c(a)).
\]
Odd Q makes K invertible. Subtract signed a≠0 raw terms
at y_q⊙(1+c(a))∈E. The a=0 coefficient is one.
For every i both masks are uniform and local views
are determined by n, local mask and stored state.

## Worst-case work

Baseline ≤2*2^(theta q) fields, ≤2^(theta q) raw.
Sum over distinct q ≤m^theta/(1-2^(-theta))<(5/2)m^theta.
T<=b+2e+2+(3b+G(e))(5/2)m^theta,
C<=2ell+b+(3b+2)(5/2)m^theta.
Masks/header/tail included; m=0 literals. Gates keep bounds.
Both bounds are O(n^theta ell^(1-theta)).

## Large width comparison

At n>=65536, N=n-1. Use m0,m1 and key widths e0,e1 at
b=2ell,11ell. Then e1<=e0, m0>=256,e0>=ell/2 and
m1/m0<=2N/[11(N-2ell)]<=11/60. For ell>=17,
2^(ell-1)-1 exceeds 2ell(2^floor(ell/2)+1) and 121(2ell):
check 17,18, then every two increments the left grows
by >=4 and the right by <3. Floor for the caps.
G nondecreasing, G(e0)>=9e0+9>=(9/2)ell, hence
33ell+G(e1)<=(25/7)(6ell+G(e0)). Since 2^19<3^12
and 11^19*15^24<60^19*4^24, 19/24<theta and
(m1/m0)^theta<4/15. Variable ratio <20/21; saving
(5/4)ell*m0^theta>9ell absorbs added probes. b=O(ell)
keeps the wire bound.

## Charged bit work

Use constantly many sequential bit tapes, count head moves,
reads/writes. Addressed transfer/writes cost O(n ell).
At stage j copy/rewind each half of 2^j words, pair with
second half, emit mod-Q sums then buffered differences.
Swap tapes. Ripple and rewinds cost O(b+1) per pair.
Across H increments bit i moves O(ceil(H/2^i)) times,
and reset j interval bits in O(2^j). Each stage on N=2^q
costs O(N(b+1)); across stages and blocks O(n ell).
Scan ordered keys/payload. Dense O(n), prefixes O(m ell),
bucket trees O(k ell^2) incl. keys/addresses. Directory
O(m ell^2)<=O(n ell) from b>=2ell. Bill both writes,
discard scratch. See setup.md.

After j columns u_0=0,u_a=2^(j-wt(c_(<j)(a))),M_j=sum u_a.
v doubles a·v=0 terms. Next moment (3M_j+Walsh(u)(v))/2.
Common future factors cancel; choose least minimizer.
Each transform uses O((d+1)2^d) operations on O(ell)-bit
values/addresses. Over q steps cost 2^(theta q)poly(ell).
Sort raw offsets by charged comparisons. With elimination
and affine traversal, enumerate right frequencies in
2^(theta q)poly(ell). Bill addresses, headers and fields.
Client regenerates order and binary searches corrections.
At O(ell) bits per term, total U,L are O(n^theta poly(ell)).

## Published work and mathematical novelty

The first paper uses Hasse finite differences. The second
uses valence-formula cone deltas. Here binary rank charts
and odd-ring Walsh sums recover from translated raw records.
The q58/59 prefix saves are 8 and 7 at equal C,R. At q60
use binary pair moments and odd-selector omissions.
[Henzinger and Ragavan](https://eprint.iacr.org/2025/2008)
[Henzinger and Ragavan](https://arxiv.org/abs/2611.11859)

## Finite medium bin guards

Regenerate E as the nonzero-row zero-submask union and F
as the union for rows oddly paired with z. The stripe-free
tight prefix stores 2^q-|F| fields. Require the actual
predecessor and full quote. Use full right mask on zero
data; count reached headers and all selected fields.
Choose left mask to minimize raw and stripe overlap.
Direct cubes pay their actual bits. Require strict T,
weak C,R, except R<=n at n917504 and n12582912.

For grouped bins, publicly permute b columns to the low
positions, moving both roles, masks and geometry together.
For length L<=B=2^b store the absent label in bit_length(L)
bits and b-bit ranks except its omitted label. Empty bins
cost nothing. With low rank A, a full query visits at most
K/2^(b-A) groups. Charge the largest such headers, raw
reads, K fields and full wire.

Wrong-parity rare sets avoid selected fields and their
fixed ones avoid omissions. Invert disjoint subcubes with
<=3^popcount(c)+1 residues for c zeros. Shift omitted DC
if needed and charge label0 with the position header. Use BALANCED_RARE at
q21/22 height12 and outlier frequency15; use high-parity
1024-rare inversion at q23 b8..12 and q24 b8..10.
Exact grouped debit maximizes the signed Walsh average
of public widths over full-rank high masks. In a rank
loss, at most half the groups occur. Apply the sorted
width cap as well.

### Refined and wider rank-six cubes

q23/24 b8..12 use refined chart, syndrome, order.
Grouped parent: all low bits plus maximizing high mask.
q24 b11/12: colex, zero data. Joint colex h=b+11 at q25
b8/10/12/15/16 and q26 b10/12; q25 b8 uses b15/q24/h24.
Zero-data raw+field floors except q26 b10:
1024-rare floor16918975. Strict T, weak C, R<=n.

### Dimension-27 charts and high-parity rare spectra

q27 b8: zero-data raw+field floor of b16 q26 colex. At b10/12
split rare row low w/high v; fix ones in both cosets, toggle
the varying w-bit-one pivot if v·g=1. The 1024 rare/bin avoid
query parity and omissions; special value sets sum zero.
High inverse: half-sum at 0, half-difference at v (one if v=0).
Both stripes vanish. Numerators 0 or ±scale*1024 with DC
adjustment give legal digits. Retained fields and headers
avoid left probes. Strict T, weak C, R<=n; b10 30157931→29931950.

### Funded and colex cubes through dimension 93

q27 b9/11/13/14/15/16; q28..32 b9..16.
Fund q27..30 b9/11/13/14,q31 b9/10: d6 at q-3,
width8b-2 at q27 else8b-1. Suffix (124,2^25-1) at q27/28,
else (254,2^(q-3)-1). Zero data/full mask floor
width*(exact_raw_count(q-3,6)+2^(q-9)).
Other q27..30 colex index0 at q27, d6/7/7 at q28/29/30,
h=b+11. b10 high58/76/332 floors 55851307/96121525/163560475.
Full low span separates raw/stripe at all-ones low.
q31 d7,K=2^24,header b+1, K/2^(b-A) visits,2^(31-b) stored.
Fund b9/10; others z61,h=b+11,no stripe.
q32 b9..11 floor 2b*(10427872+2^24) from q31/2b.
b12..16 d7,z70,h=b+11,canonical through b14.
Q31/Q32_RARE have 1024 rare/bin by parity.
q33..36: b9..12 use width2b/q-1, others same width,no stripe,
t=min(11,p-w), taller q36/b16. Floor w*(raw+2^(p-rank)).
d7 for q33/q34 b9..12, else8. Fund q34 b13,q35 b13/14,
q36 b13..15. At d8,z182: append212 to Q33 for q34,
Q35_COLUMNS for q35, q36 b9 Q36_WIDTH9, else append51
at b10 or182. q37..40 b9..12 width2b/q-1 (two words at
q40/b9), others both floors. q41..61 old head or two-word
raw+field floor. q37..39 d8/z182,q40..43 d9,q44..50 d10/z511.
q45/b13,q47/b14,q49/b15 use width2b/q-1,d10.
q51..54 width q-18,d11,z1023, b10..16 at q51 else11..16.
q51/b16 matches q50/b32. q55..63 use high_group_counts:
d12 through q58 then13, b11..16 except b12..16 at
q58/60/61/62 and b13..16 at q63.
q62..93 structural T,C and R<=n. q64..93 ranks14..19 end at
q68/72/78/82/85/88, then20. Q masks throughout.
At q>=92 use q-len(r) greedy columns plus r=medium_tail(q)
for both moment bounds on the same chart.
h=b+t. The 56 Q31..37 width rows, including q34 overrides,
have h=b except q37/b9, whose h=11. The selector asserts
the exception. For it short L<512 has label width <=9.
Otherwise L<=2048, cap<=3 and k<=2 count bits. The colex
widths for c=0,1,2,3 are <=0,11,21,31. Header b+k+w
costs <=42; deleting c fields gives overhead <=15.
At L=2048 the 13-bit escape fits. A c=3 rank is below
binom(2048,3)<3*2^29 so prefix 11 is free.
The exact length/count check verifies the serializer's
peak-based reserve dominates all 4612 normal cases and
the escape. Thus 17/44 cover every bin. Summing bL plus
17 per bin gives R=b(2^q-F)+17*2^(q-h), before R<=n.
For h=b store one absent label among 2^b+1 symbols,
in bit_length(L)<=b+1 bits, then bL ranked bits.
For later positive t, c<2^t, t count bits,
<=hc-floor(log2(c!)) position bits. Reserve bL+h+
max_c(tc-floor(log2(c!))); debit h+max_c(hc-floor(log2(c!))).
Full escape h+2 fits t>=2. Short bins use absent label,
offsets from L. Low rank A gives K/2^(h-A) bin visits.
Otherwise h=b; field frames as above.
