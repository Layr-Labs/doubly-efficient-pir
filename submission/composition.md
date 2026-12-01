# Full head and suffix

For n>=65536 take ell=ceil(log2(n+1)), N=n-1, largest
M=2^q<=N/(11ell), b=floor(N/M), r=N-bM. Then
11ell<=b<22ell, r<M. Even b tries (2M,b/2) under strict
T and weak C. Left n, right bM+1 for head/marker plus <=r.
Uniform masks x,y=x+i projected at each head, y=x for literals.

## Selection and bounds

Let e_m=max(1,ceil(log2 m)), e_0=1,
G(e)=4(e+1)+10floor((e+2)/2). Caps including suffix are
T=1+2e_M+2+(3b+G(e_M))M^theta+A_T(r),
C=2ell+1+(3b+2)M^theta+A_D(r) (proof.md).

Try d=d0,d0+1, d0=floor((1-theta)q).
L_d=floor((2^d-1)3^q/2^q), K_d=2^(q-d).
Minimize (T_d,D_d,d) under D_d<=D_d0, where
T_d=bL_d+(b+G(e_M)/2)K_d, D_d=bL_d+(b+1)K_d.
At q>=6 the d0+1 moment <2M^theta<M proves injectivity.
Raw<=L_d. Only full rank reads K_d fields. Default adds 2q+2
probes and 2q wire bits.

If r-R(r)>=q, mark M+1 labels and choose least absent
lambda in [0,M]. Recode u to u-[u>lambda] modulo 2^b-1.
Store q+1 label bits and M b-bit fields. Full rank sends
label and fields. Subtract recoded raw corrections from the signed
mean, then invert the recoding. Deficiency uses raw. T=b(L_d+K_d)+q+1, C=T+2q, saving
K_d-q-1 reply bits before marker, upload and suffix charges.

Use both ranks on initial and doubled heads. Try 2^j|b0*M0,
6<=j<=ell, width b0*M0/2^j in [2ell,44ell], keeping n-bit
state, marker and suffix. M0>=256,b0>=11ell,r<M0; head
length>=M0/4 ensures projected suffix width>=4. Strict T
under C. O(ell) comparisons on poly(ell)-bit data; setup O(n ell^2).

## Exact unions and cuts

Try max(1,d0-1)..d0+3 with (2^d-1)3^q<2^(2q),K_d>q+1.
Sort/deduplicate zero submasks E and bill b|E|. At q>=6
try the five largest legal widths starting at floor((n-1)/M).
For r=n-bM-1<M try local/inherited suffix widths/ranks,
singleton or two-word codecs and the same funding rule.
Two-word saving b_t-1 or b_t with full prefix.

For t>0 suffix bills b_t|E_j| and per-field costs for K_j fields
b_t+G(e_t)/2 probes or b_t+1 reply bits, e_t as above.
Add r-b_tt literals, header 2e_t+2 probes and projected
masks. At t=0 use r literals. These fit A_T,A_D.
Compare whole T,C,R over O(ell) widths and <=8M^theta
candidates in O(n^theta poly(ell)) work.

For baseline b1=11ell,m1=floor((n-1)/b1), the caps are
T=b1+2e_m1+2+(5/2)(3b1+G(e_m1))m1^theta,
C=2ell+b1+(5/2)(3b1+2)m1^theta.
Since b<2b1,M<=m1 save >=(33/2)ell m1^theta.
For r>=2 let ell_t=ceil(log2(r+1)),2ell_t<=b_t<=11ell_t,
G(e_mt)<=16ell_t. From theta>3/4,r<M, suffix costs
<=(55/2)(11ell)^(1/4)m1^theta<=(33/4)ell m1^theta.
At r<2 suffix allowance is zero. Savings cover 2ell+3
extra probes and one bit. Setup O(n ell^2) or streamed.

## Compact odd-ring cubes

n>=65536,b6..15,q<=22: direct,base/admissible base+1,
optional prefix (1,2,4,8,16,32,64,128,179,188,93,118).
q<=18 admits ranks<=min(6,q); four-column prefix for
q>=12,d>=4. h=min(b,q). Zero low-zero stripe; transform
mod 2^b+1. Full bins sum zero; all 2^h labels sum nonzero.
Retained s slots use ceil(log2(s+1)) absent-label bits
plus s b-bit ranks. Empty costs zero.
E unions nonzero-word zero-submasks. F omits spans missing
z. Least z>0 maximizing |F|, none at d=0. Left sends x XOR E
and stripe. Deficient y reads raw target. Else read K fields,
invert signed average, subtract x XOR (y AND NOT a) punctures.
Stripe corrections use zero, stripe targets actual.
Bill largest K/2^(h-A) headers, low rank A; bK probes,
state b(2^q-|F|) plus headers. At k<=2^(b-1), frame c sentinels
in c+1+c ceil(log2 k)+b(k-c)<=bk+1 bits. Pad. Three priorities
under whole caps. Descend q, bill real tail, one upload pair
on first cube. Keep nondominated triples by first-cube flag.

### Public order and q23

h=b<q<=18: grow from zero or column span by maximum coverage,
tie input order. Permute slots,words,masks,offsets,stripe.
Each reached bin has 2^(h-A) fields. Bill headers/fields/stripe/
frames. q19..24 try ranks4..7 with/without prefix, q23 d6/z56.
Same E,F and actual bins,masks,spectra. Keep caps/small cubes.
At common continuation prune C,R dominated triples.

## Ranked compact bins

h=b+t. Zero low-zero stripe, read its 2^(q-h) left words.
s<B=2^b uses short absent-label code. Else first label
with count<=a=floor(s/B)-[s=2^h]. Full-bin zero sum
excludes B counts all 2^t. t=1: presence,label,exception
ordinal; reserve bs+1+max(b,e), debit<=b+e+1, e ordinal bits.
t>=2: label,k count bits,B_c bits for positions. B_c=ce
for literals or ceil(log2 binom(s,c)) for colex. Rank
sum_j binom(p_j,j), invert by greedy subtraction.
Reserve bs+b+k+max_c(B_c-bc), debit b+k+max_c B_c.
Exceptions decode as label, skip label/earlier exceptions
for other addresses. Try t<=7 at stated widths or fixed
q23. Selected q21..24 try t8..11,h<=q. Keep caps/real tail.
Colex debit peaks at a. Ratio (s-c)/(B(c+1)) puts reserve
peak at min(a,floor((s+1)/(B+1))) under ceiling log.
Low rank bounds visits. Bill headers,fields,stripe,frames,uploads.

## Span counts, tails and wider heads

n=b*2^q,b6/8/10/12/15/16,q25..30,base..base+2, both
charts,t5..11,0<=q-b-t<=9. Column c updates V and V+span(c).
Deficient spans give E. Least z>0 maximizing omissions.
High W retains low V with z in V+W. Largest fitting cube
and literal suffix. Left holds n,sends tail. Tail masks
agree, remain uniform. Five q25..27 rows in span-joint-columns.txt
give q,rank,z,counts,columns. Check recurrence and finite bills.
q31..35 b15/16/18/20,t11,0..9 high coordinates,
base..min(8,base+2),greedy or prefixed. Largest fitting
head and actual tail. At q25..35,d<=9, E counts nonfull spans.
Update w_a by w_a(2-[a·c=1]); score constant plus half
Walsh entry, preserves ties. Bill slots,stripe,headers,frames,
masks,tail under prior caps.

## Full input and a coded short remainder

compact-balanced-bin.md: full balanced bins use unused subset-rank
prefix, charged parser, no stripe. Compare whole prices.
Actual smaller tails use widths6/8/10/12/15, prior q<=20 modes
and literal residual. Bill raw/stripe,fields,headers,frames.
Concatenate states, project uniform masks, extend target
difference per piece and recover as above.
Keep nondominated suffix triples at each common continuation
with nonnegative increments. Retain old plan. Gate full T,C,
R<=n. Max state n, sum<=2n. Bounded offers in compact-balanced-bin.md.
