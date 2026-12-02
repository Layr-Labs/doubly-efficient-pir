# Head and suffix

For n>=65536 set ell=ceil(log2(n+1)), N=n-1, M=2^q largest
<=N/(11ell), b=floor(N/M), r=N-bM; 11ell<=b<22ell, r<M.
Left n; right <=bM+1+r. Project uniform x,y=x+i per head,
agree on literals. Try even b at (2M,b/2).

Write e_m=max(1,ceil(log2 m)), e_0=1 and
G(e)=4(e+1)+10floor((e+2)/2). Caps including suffix:
T=1+2e_M+2+(3b+G(e_M))M^theta+A_T(r),
C=2ell+1+(3b+2)M^theta+A_D(r); see proof.md.
For d=d0,d0+1, d0=floor((1-theta)q), L_d=floor((2^d-1)3^q/2^q),
K_d=2^(q-d). Minimize (T_d,D_d,d) under D_d<=D_d0 for
T_d=bL_d+(b+G(e_M)/2)K_d, D_d=bL_d+(b+1)K_d.
At q>=6 the d0+1 moment <2M^theta<M proves injectivity.
Default adds 2q+2 probes and 2q wire bits. With r-R(r)>=q,
take least absent lambda in [0,M], recode u to u-[u>lambda]
modulo 2^b-1. Store q+1 label bits and M b-bit fields.
Full rank sends label/fields; subtract recoded corrections
from the signed mean and invert. Deficiency uses raw.
T=b(L_d+K_d)+q+1, C=T+2q before suffix/marker charges.

Try divisors 2^j|bM, 6<=j<=ell, widths in [2ell,44ell],
same space/marker/suffix. M>=256,b>=11ell,r<M;
head length>=M/4 gives projected suffix width>=4.
Try ranks max(1,d0-1)..d0+3 with (2^d-1)3^q<2^(2q),
K_d>q+1. Sort/deduplicate zero-submask union E. At q>=6
also try top five widths from floor((n-1)/M), r=n-bM-1<M.
Try inherited/local suffix widths/ranks and singleton/pair codecs
(pair saves b_t-1 or b_t with full prefix).
t>0 bills b_t|E_j|, K_j fields at b_t+G(e_t)/2 probes or
b_t+1 bits, r-b_tt literals, 2e_t+2 probe header and masks.
t=0 uses literals. Compare T,C,R over O(ell) widths and <=8M^theta candidates
in O(n^theta poly(ell)) work; setup O(n ell^2).

For b1=11ell,m1=floor((n-1)/b1), baseline caps
T=b1+2e_m1+2+(5/2)(3b1+G(e_m1))m1^theta,
C=2ell+b1+(5/2)(3b1+2)m1^theta.
b<2b1,M<=m1 save >=(33/2)ell m1^theta. For r>=2,
ell_t=ceil(log2(r+1)),2ell_t<=b_t<=11ell_t,G(e_mt)<=16ell_t.
theta>3/4,r<M give suffix costs <=(55/2)(11ell)^(1/4)m1^theta
<=(33/4)ell m1^theta. At r<2 suffix allowance zero.
Savings cover 2ell+3 probes and one bit.

# Compact bins

For n>=65536,b6..15,q<=22 use direct, base/admissible base+1,
optional prefix (1,2,4,8,16,32,64,128,179,188,93,118).
q<=18 also ranks<=min(6,q); four-column prefix for q>=12,d>=4.
h=min(b,q), low-zero stripe, ring 2^b+1. Full bins sum
zero; all 2^h labels sum nonzero. s retained slots:
ceil(log2(s+1)) absent-label bits and sb ranks, zero if empty.
F omits spans missing z; least nonzero z maximizing |F|, none
at d=0. Left sends x XOR E and stripe; deficiency raw. Else
read K fields, signed average minus x XOR (y AND NOT a) punctures.
Stripe corrections zero, actual stripe targets. Low rank A
bounds headers by K/2^(h-A). State b(2^q-|F|)+headers; bK
field probes. Frame c sentinels in k<=2^(b-1) fields using
c+1+c ceil(log2 k)+b(k-c)<=bk+1. Pad; three priorities under
whole caps, descending q, real tail and uploads once.
h=b<q<=18 greedily grow public low order by maximum coverage,
tie input order; permute masks,words,offsets,stripe. q19..24
ranks4..7 with/without prefix, q23 d6/z56.

With h=b+t and left stripe 2^(q-h), use short absent label if s<2^b.
Else B=2^b; first label with count<=a=floor(s/B)-[s=2^h].
Zero sum excludes all counts 2^t. t=1 presence,label,ordinal:
reserve bs+1+max(b,e), debit<=b+e+1 (e ordinal bits).
t>=2 label,k count bits,B_c bits for positions (ce literal or
ceil(log2 binom(s,c)) colex; sum_j binom(p_j,j), greedy inverse).
Reserve bs+b+k+max(B_c-bc); debit b+k+max B_c.
Skip label and earlier exceptions for other addresses.
Colex debit peaks at a; (s-c)/(B(c+1)) puts reserve peak at
min(a,floor((s+1)/(B+1))). Try t<=7, q21..24 also selected
t8..11,h<=q. Bill all headers,fields,stripe,frames,uploads.

q25..30 b6/8/10/12/15/16, base..base+2, both charts,
t5..11,0<=q-b-t<=9. Column c updates V to V+span(c).
High W retains low V if z in V+W. q31..35 b15/16/18/20,
t11,0..9 high, base..min(8,base+2), greedy/prefixed.
Largest fitting head and literal suffix. Left n, tail
masks agree. Five q25..27 rows in span-joint-columns.txt.
q25..35,d<=9 counts nonfull spans; greedy weight update
w_a(2-[a·c=1]) scores constant plus half Walsh, preserves ties.
Full balanced bins use compact-balanced-bin.md (no stripe).
Smaller tails use widths6/8/10/12/15, prior q<=20 modes and
literal residual. Concatenate state, project masks/target
difference. Keep nondominated suffix triples per continuation
and first-cube flag with nonnegative increments. Retain old
plan; strict T, weak C and R<=n. State max n, sum<=2n.
