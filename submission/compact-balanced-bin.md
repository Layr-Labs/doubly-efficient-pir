# Raw balanced bin marker

Put B=2^b,h=b+t,N=2^h,b,t>=2. With no qualifying
label (cap 2^t−1), all B labels have count 2^t.
Store raw bN bits. Use unused prefix 11 in the rank
for label0,count3, since 2^(3h−3)<binom(N,3)<3*2^(3h−4).
Read b+t+2 header bits. Count-one reserve bN+b+2t fits.
Keep public starts.

At q31..35,b15,16,18,20,0<=q−b−11<=9, try
max(2,q−b−9)<=t<=11. Same transform/masks; deduct
stripe b*2^(q−b−t) from T,C. Bill actual bins/raw.

## Canonical prefix bins

For selected L, put m=[L=2^(b+t)],cmax=floor(L/B)−m.
Use old short code at L<B; use marker if no label qualifies.
Write A_0=m,A_(c+1)=B(A_c+B binom(L,c)). At count c use
consecutive label-major colex ranks from A_c at width
d+bc, where d=ceil(log2(A_cmax+B binom(L,cmax)))−b cmax.
Marker is zero at width d. Earlier descendants occupy
exactly the initial A_c slots. Final ceiling plus preserved
Kraft measure gives prefix-freeness. Read d bits, test marker
and count interval, extending by b until a hit. Divide the
offset into label and rank.

Reached debit <=d+b cmax. Omit label payload. Reserve bL+d
in either format, zero for empty bins. Keep public starts.
Require weak reserve/debit improvements with one strict.
Bill largest reached debits and all raw, spectral, frame,
upload and true tail bits. All added sizes are bounded.

### Full heads and suffixes through q43

At q31..35 keep the chart, masks and tail. Try heights
t12..15, h<=q; bill largest 2^(q-d-h+r) headers for low
rank r. No stripe. Require strict T, equal C, R<=n.
Also try widths11..14,17,19..24 with q-b<=20,
t=min(11,q-b), shift zero and literals<=2^18.

At q36..39 try widths16..24 and rank<=8, same gates.
Count exactly by subset spans or dual subcubes with
inclusion–exclusion at deficit<=3. Keep real offsets,
masks and addressed costs.

For longer tails try five coded widths through q20/raw.
At q36..39 for b17,19,21,23 try 2..7 dyadic cubes,
two q>=21, largest specified with q-b<=20. Also use
largest such cube and largest distinct cube of rest
with width15..24, q1 in 25..q0, qj-bj<=20.
Bill max uploads once and all pieces, tails, fields,
headers, stripes and frames. For selected short tails
also try t12..min(15,q-b), strict T and equal C within R.

At q40..43 try widths20..27,q-b<=20, stripe-free rank<=9,
t=min(11,q-b), z≠0 and the same tail choices.
At widths21,23,25,27 try 2..7 pieces, two q>=21 and
largest q40..43. Charge all fields, state, max uploads,
stripes, headers, frames and tails.

### Rank-ten layouts

At q44..49 use b=q−18,d10,z511,t11,literal<=2^18.
Count by high spans and a·z=1 zero subcubes. Deficit
three: four singles minus six pairs plus three common.
Use direct one/two-selector counts or span recursion.
At q44/45,b26/27 try five coded tail widths through
q20/raw and 2..7 same-width dyadic pieces, two q>=21.
Code largest with rank10, smaller raw/compact.
Charge actual projected max uploads, fields, state,
headers, stripes, frames and tail. Require strict T
under C,R in the same signed rings and mask views.

### Rank-eleven full heads

At q49..54,b=q−18,d11,z1023,t11,literal<=2^18.
Intersect odd-on-z labels with selected annihilators;
recurse on use/skip, empty gives zero, surviving final
one. For sizes1,2,4 use low-slab zero-subcube unions.
Permute only to count. Charge actual finite resources.

### Ranks and heights

Try (q,d,z,h)=(53,11,779,b+13), then rank12 z2047 h=b+11
after tall q53 or fixed q54, then q54 z3080 h=b+13.
At q55,b37,d12,z2047 use h48, then 50,52 and full q in
sequence. Try z596 at h50. At q56,b38,d12,z2268 try h49
then full q. For (q,b,z)=(57,39,3098),(58,40,79) offer
full rank12 bins. Literal tails <=2^18. Bill real unions,
touched headers, fields, frames, uploads, strict T under C,R.

For prefix pricing set U_j=B^(k-j+1)binom(L,j).
Sum from U_k and marker mB^k. Recur exactly via
U_(j-1)=U_j Bj/(L-j+1). If Bj<=L-j+1, omit the
remaining j terms only when the ceiling log is unchanged
after adding jU_j. For q58,k>0 set V=B binom(L,k) and
let S,W be old Kraft sum and width. Choose largest s<=b
with S+(2^s−1)V<=2^W. Advance last payload by s bits,
leaving s unread zeros. Keep earlier fields, framing,
reservation and tails. Also use for rank13 full bins
(b,q,z)=(39,58,6351),(41,59,3649).

At q34..59,d9..13 use skip/take spans, dual subspace
inclusion-exclusion and low slabs. In q56..58 interval
counts, for each weight w sum M1=m, M2=binom(m,2),
M3=#dual 3-spaces, where m=2^k−1 nonzero survivors.
Each common-zero set of length l contributes binom(l,w).
Lower is M1−2M2/3; upper is M1+(168M3−(2a+2b−6)M2)/(ab)
for consecutive positive counts a,b, or equality. These
derive from 1−(m−1)(m−3)/3 and 1+(m−1)(m−a)(m−b)/(ab).
Rank14 uses singleton upper; q57 rank13 lower uses
1−(m−a)(m−b)/(ab). Clip and round out per w. Keep only
integer choices valid throughout the price box.

## Certified dimension 60

At b42,q60,d13,z1419 and tail<=2^18 add one full bin.
For w<d raw is certain. Else count single and unordered
pair zero-set containments at each weight. A surviving
rank r has total selector weights <=(q−w)2^(r−1); bound
below by the 2^r−1 smallest weights. Cap m by the
largest compatible M=2^r−1. For M>0 use
[m>0]<=m−2 binom(m,2)/M from (m−1)(1−m/M)>=0.
Sum, floor and clip per w; zero at M=0. For the pair
histogram count i<j<i+j triples once, with mass three
on their common zero set.

Use the largest odd-on-z zero subcube for an upper retained
length L. Store the actual retained fields in a partial bin.
The monotone count and rank bounds at L bound reserve and
debit. Short bins add <=b. Bill all state, fields, header,
frames, masks and tail. For q60, earlier finite windows end below n. Other heads
at p54..58 have width >=42*2^(60−p)−5 and rank
d0−1..d0+3. Removing n's endpoint costs one width,
variable cuts at most four, exact-volume divisors at
most two from the remainder below 2^55.
For m=2^r−1 use [m>0]>=m−2binom(m,2)/3, floor and
clip per weight. Both T,C pay raw floor and 2^(p−d)
fields times width. Compare to the least such floor;
require strict T, weak C and R<=n, else use fallback.

### Sized omissions at dimensions 60 and 61

For width42 q60 keep z1419, and add width43 q61 with
z7252. Use d13 and tail<=2^18. Among odd-on-z selectors
surviving w forced zeros the count m is zero or a
power of two >=2^max(0,d−w−1) when positive. For equal
or consecutive allowed powers a,c, 1−(m−a)(m−c)/(ac)
lower bounds [m>0]. Count singles and unordered pairs
by zero-set intersection. Ceil and maximize these
lower bounds per w, then sum to F. Price L=2^q−F by
the same monotone full-bin caps.

At q60 compare to the actual previous head. For q61..76,
earlier finite windows end below n. The baseline remainder
is below 2^(q−4), also after q71 increases height. Default,
doubled, variable and exact-volume cuts have widths in
[2ell,44ell], giving q−6<=p<=q−2. Widths are at least
b*2^(q−p)−5, allowing four bits for remainders and cuts.
Apply five-rank floors and spectral debit. For q76 use
b58,d16,z19122, floor148146267773097337226.
Strict T, weak C, R<=n or keep parent (STRUCTURAL_HEADS).

Medium Q62_LOW..Q93_LOW: zero skips. Disjoint from sized.
Split p=q−6 or q−7, tail 2^p−1. Cuts q−7..q−4,
also q−8 at (73,13) or q>=88. Width >=b*2^(q−p)−5.
Five-rank T,C floors; R<=n.

### Aggregate crops q128,129

q128: b110,d26,z50516991, tail<=2^18, ell135, baseline cut 2^124.
Width floor 110*2^(128-p)−5, p122..126. Project r to min(r,k):
k25 except k26 at (123,27),(124,27/28),(125,27/28) and p126;
k27 at (126,27). Projected deficiency implies true deficiency.
Zero-set moments A,B give raw floor A−ceil(2B/3); add 2^(p−r)
fields and multiply by width. For new raw use A. Odd moments J,K
omit >=max(0,J−K). Monotone bin caps price retained length.
Strict T under C floor and R<=n. Regenerate counts.

q129: b111,d26,z39316754,ell136,cut 2^125. Width floor
111*2^(129-p)−5,p123..127. At p127 use full ranks25/26;
project 27..29 to 27. Reuse shorter projections and incidence
bounds. On a selected q129 crop try d27,z103202069 with same
moments, tails and strict T under C,R.

## Isolated dimension 150

For n=b 2^150, b29..35, use a rank31 lift of the q149
rank30 greedy chart. LIFT150_ROW is zero in slots0..29
and one in30. XOR column30's lower bits into top-bit1
columns, giving 31 initial units. Append 2147483647.
Syndrome z=479103907. All other inputs retain their prior
route. Price the same stripe-free prefix bins, reading
K=2^(150−31) fields and K/2^(h−A) bins of low rank A
on full masks. Find A by binary elimination. Exact reserve/debit formulas are in code
and proof.md. At t=0 a full bin uses a b+1-bit absent label.
The positive t values 8,7,2,2 use the balanced-bin prefix
and its full escape. Charge both masks, raw, frames and fields.

For nonzero codewords, A=sum 2^(p−w) and U=sum u^w,
u=623488/2^20 with 8u^4>=1. The common-zero volume
for a,b is 2^(p−(wt(a)+wt(b)+wt(a+b))/2).
Hölder on pair projections (a,b),(a,a+b),(b,a+b)
gives pair mass <=2^(p−1)U^2. For the head restrict
a,b to odd-on-z and a+b to nonzero even. Bound odd
pairs by 2^(p−1)U_o^(4/3)U_e^(2/3)
<=2^(p−1)U_o(U_o+2U_e)/3. Odd single minus pairs
bounds omissions F. M sums per-weight single containments
clipped by binom(150,w). Use exact integer rounding.

At these n split_head gives width b0, M0=2^144 records
and a suffix of M0−1 bits. Exact-divisor cuts use fixed
head volume b0*M0. Variable cuts use the endpoint
floor((n−1)/2^p) and its four smaller widths within the
allowed menu and standard suffix record-count test.
Surviving p lie in 143..146, with w>=b*2^(150−p)−5.
The five ranks
are d0−1..d0+3, d0=floor((1−theta)p). Each T,C
pays width*(raw+2^(p−d)); take raw0 for ranks<=30.
R<=n is the state cap.

## Uniform raw floors

For p143/145/146 use the integer certificates below.
If |E|<=m, every nonzero word has w>=p−floor(log2 m).
The t-neighborhood of masks with rank deficit >t is in
E. By Harper's cube vertex isoperimetry, its size is at
most v_t, the largest initial simplicial segment whose
t-neighborhood has size <=m. Compute v_t by bisection:
an initial segment has all lower layers, then an initial
lex prefix in the last layer. Its t-neighborhood has
all layers below that layer+t, then its t-fold upper
shadow, counted by membership of each top set's
lexicographically first subset. Thus A<=m+sum_(t=1..d−1)
2^t v_t, by expanding 2^deficit−1 over deficits.
[Harper](https://doi.org/10.1016/S0021-9800(66)80059-5)

K_j(w)=[X^j](1−X)^w(1+X)^(p−w). Nonnegative averages
over a linear code follow from character orthogonality.
For lower P=sum c_j K_j verify P(w)2^w<=2^s at w>0;
A>=2^(p−s)(2^d c0−P(0)). For upper parameters
(k,beta,h_j) verify 2^74 u^w<=k+beta*2^(58−w)−sum h_j K_j(w)
at admissible nonzero weights. Summing gives U<=g(A),
where g is the positive affine function with numerator
k(2^d−1)+beta*2^(58−p)*A+sum h_j binom(p,j), denominator 2^74.
Multiplicity m'=2^r−1 satisfies [m'>0]>=m'−2binom(m',2)/3.
The resulting raw lower floor is floor(A−2^p g(A)^2/3).
Concavity makes the minimum at an A interval endpoint.
Both exact endpoint floors exceed m. For p144 puncture
to 143 coordinates keeping a rank-d basis, then extend
deficient masks with zero coordinates. Ranks33 at p145/146
inherit the rank32 bound via a subcode. These implications
need no greedy-prefix assumption on the incumbent.

p143/r31, m=98*10^32, s=99.
Lower coefficients  407843543177,120574333040,33264193259,8825137643,2204290225,520023758,113086653,22546651,3952767,601673,69364,6126
Upper parameters  45819951,616649953,0,0,628573,107702,57051,8047,2806,296,66,4
p143/r32, m=140*10^32, s=99.
Lower coefficients  437259166901,129460490057,35487183263,9598802480,2388482953,586763256,126778086,27388617,4704905,845529,90976,12299
Upper parameters  41681159,628777300,0,324241,616984,129465,56241,8986,2785,315,66,4
p145/r31, m=245*10^32, s=104.
Lower coefficients  7044505246502,2073675833866,566176137584,149294025496,36893424792,8629791997,1857104285,365557296,63549406,9454244,1089103,90415
Upper parameters  34600648,686159933,0,0,418918,73215,38690,5548,1982,211,49,3
p145/r32, m=450*10^32, s=104.
Lower coefficients  7587058380525,2228576991575,607320489254,162582631921,40299890825,9754331868,2105829167,445420860,76838919,13391885,1459541,188141
Upper parameters  34600648,686159933,0,0,418918,73215,38690,5548,1982,211,49,3
p146/r31, m=360*10^32, s=105.
Lower coefficients  10055465532475,2896986505140,776450458611,201368548345,48979182511,11260609868,2381948212,460597318,78697977,11497729,1310755,106253
Upper parameters  30101992,742826839,0,0,305835,57225,28493,4205,1447,153,35,2
p146/r32, m=720*10^32, s=105.
Lower coefficients  11363626134773,3366648649352,924145231317,249084964395,62045075679,15118531880,3264357780,693560525,119087223,20794438,2252405,288474
Upper parameters  30101992,742826839,0,0,305835,57225,28493,4205,1447,153,35,2

## Isolated dimension 158

At n=b2^158 for b30..35, append 678868081,1855224342,
1068559183 to the q150 rank31 chart. Lift at q153 via
LIFT153_ROW: first31 bits zero, bit31 set, XOR the pivot's
old value into top-active columns, leaving 32 initial units.
Append 2147483647,1834389297,866571146,4294967295,
3641128551, then lift via LIFT158_ROW by the same rule
with first32 bits zero and bit32 set. The 33 units give
rank33. Use z=479103907 and exact low ranks. Apply the same
M,F sector bounds and stripe-free codecs as above. At
positive excesses 7,6,2 the full escape fits; at t=0 the
full bin uses a b+1-bit absent label. Charge both masks.

The starting head has 2^152 records and the suffix has
2^152-1 bits. Exact divisors preserve the starting volume.
Variable cuts follow the same endpoint widths and suffix
record-count test as dimension150. Now p151..154 and
width >=b*2^(158-p)-5; at each cut rank is 30..34.
Take raw floor zero for r30/31. For p151/152 r34 use a
rank33 subcode. The quote uses the minimum of the field-plus-raw
floors, with strict T, nonincreasing C and R<=n.
Every other input retains its selector and protocol.

Each row below is m in units of 10^32, followed by
lower scale s, upper scale t, lower coefficients and
upper (k,beta,h1,...,h10). The dimension150 proof applies
with denominator 2^t instead of 2^74.

p151/r32 5400 107 78
P 10041158068130,2980422566229,816615856253,217740691006,54041215812,12939255488,2791796730,577457346,99703001,16622148,1833773,213244
U 135366109,16910193037,0,0,1526137,283827,139709,20588,7011,737,170,10

p151/r33 11200 107 78
P 10480715747004,3167478817835,853919300133,233588631580,56895540160,14266065770,2995141196,671747724,110720198,21330195,2150875,332227
U 135366109,16910193037,0,0,1526137,283827,139709,20588,7011,737,170,10

p152/r32 8200 107 86
P 7112779316843,2058200828207,555442766481,145226965499,35521362413,8303726595,1764336765,354053100,60279589,9623710,1055009,114155
U 27948812644,4624601929228,0,0,349908901,63212873,31974547,4646168,1572203,165496,37023,2205

p152/r33 18500 107 78
P 7824980789274,2380591006471,645532393115,178090170083,43669406757,10972906479,2316814099,517633466,85558524,16335786,1640525,251585
U 133531602,17588556195,0,0,1304986,244652,120934,18118,6202,666,155,9

p153/r32 12800 100 90
P 42402767152,12521533176,3404473117,900222760,221980757,52535026,11283437,2295943,396046,64443,7154,798,0
U 324911939650,81151013504485,0,0,3806501208,696262033,342339713,49740342,16854562,1749758,398618,23708

p153/r33 26700 100 90
P 44305908205,13343855177,3570011143,970891045,234388877,58435453,12140673,2708633,440903,84619,8402,1298,0
U 324911939650,81151013504485,0,0,3806501208,696262033,342339713,49740342,16854562,1749758,398618,23708

p153/r34 52000 100 90
P 45907755376,14676425710,3921941528,1121280293,270049161,71118079,14607752,3492358,551654,116772,10851,1966,0
U 324911939651,81151013504373,0,0,3806501208,696262033,342339713,49740342,16854562,1749758,398618,23708

p154/r32 18700 100 90
P 29778478998,8557396328,2296629740,594393182,144281802,33291423,7023910,1382192,234220,36197,3976,399,0
U 272929690580,86420599675974,0,0,3371528985,606692191,303586643,43837003,14687540,1531391,339736,19964

p154/r33 41000 100 78
P 33086038094,10039798062,2701585207,740614443,179974297,44949716,9390676,2086800,340621,64794,6408,983,0
U 85966660,20557572087,0,0,788133,146821,72043,10698,3634,386,89,5

p154/r34 77500 100 78
P 33746808357,10558986228,2784868949,785142194,185748851,48640025,9795427,2345245,363388,77515,7104,1298,0
U 85966660,20557572087,0,0,788133,146821,72043,10698,3634,386,89,5
