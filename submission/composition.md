# Full head and smaller suffix

For n>=65536 put ell=ceil(log2(n+1)), N=n-1 and
M=2^q the largest power of two <=floor(N/(11ell)).
Let b=floor(N/M),r=N-bM, so 11ell<=b<22ell and r<M.
At even b also try (2M,b/2), pricing actual head, tail
and enlarged masks at strict T under C. Left stores n.
Right stores bM+1 head bits, extra bit funded by marker,
and <=r suffix bits. One uniform pair x,y=x+i projects
into components, y=x for literals. Public shape fixes
boundaries. Left includes marker and literals, and
both views are deterministic in data and local mask.

## Bounds and head selection

e_m=max(1,ceil(log2 m)) at m>0,e_0=1,
G(e)=4(e+1)+10floor((e+2)/2).
Baseline T=1+2e_M+2+(3b+G(e_M))M^theta+A_T(r),
C=2ell+1+(3b+2)M^theta+A_D(r). Use proof.md suffix
bounds or r for r<2.
d=d0,d0+1, d0=floor((1-theta)log2 M):
L_d=floor((2^d-1)3^q/2^q),K_d=2^(q-d).
T_d=bL_d+(b+G(e_M)/2)K_d,D_d=bL_d+(b+1)K_d.
Minimize (T_d,D_d,d), D_d<=D_d0. Bill suffix,uploads,
marker. Greedy raw<=L_d. Read K_d fields at full rank,
none if deficient. q>=6,d0+1 moment <2M^theta<M,
so chart injective.

For r-R(r)>=q mark M+1 flags, find least absent
lambda in 0..M, map u↦u-[u>lambda] mod 2^b-1.
Store q+1 label bits and M b-bit fields. Full queries
send label and K_d fields. Map raw terms, invert signed
average then label map. Deficient reads raw target.
Funded T=b(L_d+K_d)+q+1,C=T+2q. Reply saves
K_d-q-1 at q>=6. Default T=T_d+2q+2,C=D_d+2q.
Try both ranks at baseline then doubled shapes. Preserve
marker,volume,suffix,funding,n-bit state. Strict T
under C, O(n ell^2) addressed setup.

For V=b0*M0,M0>=256,b0>=11ell,r<M0 traverse (j,d),
j=6..ell,2^j|V,width in [2ell,44ell]. Both old shapes
qualify. Length>=M0/4 keeps projected suffix width>=4.
Bill actual uploads/funding, same marker/suffix.
O(ell) comparisons, poly(ell) bits.

## Exact unions and variable raw cuts

Ranks max(1,d0-1)..d0+3 require (2^d-1)3^q<2^(2q)
and K_d>q+1. Sort nonzero codeword zero submasks for E.
Replace bL_d by b|E| in all offers. For q>=6 try
b_max-4..b_max within [2ell,44ell], b_max=floor((n-1)/M).
Keep marker, r=n-bM-1. Try inherited/local suffix widths,
ranks, singleton/two-word codecs. Suffix t<M, funded
if actual r-R(r)>=q. Two words save b_t-1 or b_t with
full prefix.

t>0: e_t=max(1,ceil(log2 t)). Bill b_t|E_j| with
(b_t+G(e_t)/2)K_j probes or (b_t+1)K_j reply.
Add r-b_tt literals and 2e_t+2 probes header.
t=0 replies r. Project masks. Fits A_T,A_D.
Compare full T,C,R. O(ell) widths and <=8M^theta
candidates cost O(n^theta poly(ell)).

b1=11ell,m1=floor((n-1)/b1). Baseline
T=b1+2e_m1+2+(5/2)(3b1+G(e_m1))m1^theta,
C=2ell+b1+(5/2)(3b1+2)m1^theta.
b<2b1,M<=m1 save >=(33/2)ell m1^theta.
r>=2: ell_t=ceil(log2(r+1)),2ell_t<=b_t<=11ell_t,
G(e_mt)<=16ell_t. Suffix <=(55/2)(11ell)^(1/4)m1^theta
<=(33/4)ell m1^theta by theta>3/4,r<M. Zero for r<2.
Saving pays <=2ell+3 extra probes and one bit.
Setup O(n ell^2) or streamed.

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
