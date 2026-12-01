# Local exact-state Walsh component

Deterministic replies. ell=ceil(log2(n+1)).
Default b=2ell below65536, else11ell; shape selects b.
B=2^b,Q=B+1,m=floor((n-1)/b), tail s=n-bm in [1,b].
Words in [0,B); descending set bits of m give blocks
2^q indexed by F2^q at public offsets.

## Right state

Store unnormalized mod-Q Walsh residues, sentinel B. Left n bits;
right bm+1 when m>0, otherwise empty. Flag0: b-bit fields.
Flag1: gamma(k>0), rho=floor(log2 k)+1 and g=2rho-1 bits
(rho-1 zeros then k MSB-first). Pad all-sentinel k=m.
Set e=max(1,ceil(log2 m)). For 0<k<m use bitmap and rho-bit
prefixes per e slots after the first if g+m+rho floor((m-1)/e)<=kb.
Else h=max(1,ceil(log2(m/k))), B0=ceil(m/2^h). Store boundary
rho-bit prefixes, sorted bucket/key records, payload/pad. Records
have h MSB-first key bits and h-1 closer-prefix thresholds.
Midpoint starts (-1,k_i), threshold0, moves one endpoint per child.
rho<=e,h+rho<=e+1,B0<=k give g+(B0-1)rho+(2h-1)k<=2ek<=bk.
For k=m use g<=2k.

Flag/count <=2e+2 probes. Dense counts preceding keys via directory
and partial group and reads payload at j minus count, <=b+e+rho.
Bucket reads two counts in <=2rho. With query-to-endpoint prefix s
and shared endpoint prefix r, pivot after r chooses nearer endpoint.
Compare threshold to s, test equality by key bits, update endpoints
and prefixes (replay.py). Each prefix advances at most h times.
At most min(rho,h+1) pivots cost five extra probes each. Field cost
<=b+2rho+2h+5min(rho,h+1)<=b+2(e+1)+5floor((e+2)/2), poly(ell) work.

## Generator

\(\theta=(\log_2 3)/2,\xi=1-\theta\), d0=max{d:4^d3^q<=4^q}.
Greedy c:F2^d→F2^q minimizes conditional M=sum_(a≠0) 2^(q-wt(c(a))),
least ties, future factor 3/2. Thus M<=(2^d-1)(3/2)^q<=2^(theta q)
at d0. Rank0 is unique. Sort E, the nonzero-word zero-submask union.
Send uniform x at max dimension (zero if none), y=x+i (zero extend),
and x to both for tail. Project low q. Left reads x_q+E and literals. Deficient y sends no spectrum;
else read orthogonal fields in public order with b+1 bits each.

## Rank and width

Try ranks max(0,d0-1)..min(q,d0+3) with (2^d-1)3^q<2^(2q), so no kernel.
Enumerate E in 8*2^(theta q)poly(ell). For K=2^(q-d) charge
b|E|+(b+G(e)/2)K probes, b|E|+(b+1)K bits, G(e)=4(e+1)+10floor((e+2)/2).
Require strict T under C, q0 rank0. Distinct dyadic blocks cost
O(n^theta poly(ell)) work, no rank state. For standalone s use
ell_s=ceil(log2(s+1)) and b in [2ell_s,min(s,44ell_s)]. For
m=floor((s-1)/b)>0 bill ranks, one header, s-bm and both
floor(log2 m)-bit masks, else raw. Strict T, weak C,R. Selection
cost O(s^theta poly(ell_s)).

## Small blocks

For odd m store the final word raw (b bits/probes). Prefix
m'=m-(m mod2) uses bm'+1 if nonempty, key width max(1,ceil(log2 m')).
Keep ranks/masks/literals. Right lengths bm+1/b/0 for m>=2/1/0.
q1/d1: moment3<4; one raw and one field. T=2b+G(e)/2 and C=2b+1
improve 2b+G(e),2b+2. Mask0 uses raw; mask1 selects DC mod Q.
With m2=m-(m mod4), pack prefix, then sum/singleton. Reserve
bm2+[m2>0]+(b+1)[m mod4>=2]+b[m mod2=1]. Sum costs <=2b+1;
smaller prefix can shorten keys. Copy/add at public offsets.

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
Includes masks/header/tail; m=0 literals. Gates keep O(n^theta ell^(1-theta)).

## Large width comparison

For n>=65536, N=n-1, word/key counts (m_i,e_i) at b=2ell,11ell.
Then e1<=e0, m0>=256,e0>=ell/2, m1/m0<=2N/[11(N-2ell)]<=11/60.
For ell>=17, N>2ell(2^floor(ell/2)+1),242ell by checking 17/18
then stepping by two (left grows >=4, right <3). Monotone G and
G(e0)>=(9/2)ell imply 33ell+G(e1)<=(25/7)(6ell+G(e0)).
2^19<3^12 and 11^19*15^24<60^19*4^24 give theta>19/24,
(m1/m0)^theta<4/15, variable ratio <20/21 and savings
(5/4)ell*m0^theta>9ell. Wire keeps b=O(ell).

## Charged bit work

Constant sequential tapes charge moves, reads and writes, O(n ell)
for addressed transfers. At stage j copy and rewind halves, pair
words and emit mod-Q sums then buffered differences. Ripple/rewind
costs O(b+1) per pair: bit i moves O(ceil(H/2^i)) over H increments,
with O(2^j) reset for j interval bits. Stage O(N(b+1)) gives O(n ell)
over all blocks and stages. Ordered directories cost O(n) dense or
O(m ell) prefixes and O(k ell^2) trees, all O(n ell). Bill both writes;
discard scratch. See setup.md.

Set u_0=0,u_a=2^(j-wt(c_(<j)(a))) and M_j=sum u_a. At greedy step j
column v yields (3M_j+Walsh(u)(v))/2. Future factors cancel. Take least
minimizer. Walsh uses O((d+1)2^d) O(ell)-bit operations. Across q
steps and raw-offset sorting, elimination and affine enumeration,
charge 2^(theta q)poly(ell) work including data. The client regenerates
order and binary searches corrections. Total U,L=O(n^theta poly(ell)).

## Prior work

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

### Funded and colex cubes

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
At q>=92 use q-len(r) greedy columns plus r=medium_tail(q).
h=b+t. The 56 Q31..37 width rows, including q34 overrides,
have h=b except q37/b9, whose h=11. The selector asserts
the exception. For it short L<512 has label width <=9.
Otherwise L<=2048, cap<=3 and k<=2 count bits. The colex
widths for c=0,1,2,3 are <=0,11,21,31. Header b+k+w
costs <=42; deleting c fields gives overhead <=15.
Successive binomial ratios give peak min(cap,floor((L+1)/513)).
At L=2048 the c=1 overhead budgets the 13-bit escape.
Since binom(2048,3)<3*2^29, prefix 11 is free. Thus 17/44
cover each bin and R=b(2^q-F)+17*2^(q-h) before R<=n.
For h=b store one absent label among 2^b+1 symbols,
in bit_length(L)<=b+1 bits, then bL ranked bits.
For later positive t, c<2^t, t count bits,
<=hc-floor(log2(c!)) position bits. Reserve bL+h+
max_c(tc-floor(log2(c!))); debit h+max_c(hc-floor(log2(c!))).
Full escape h+2 fits t>=2. Short bins use absent label,
offsets from L. Low rank A gives K/2^(h-A) bin visits.
Otherwise h=b; field frames as above.
