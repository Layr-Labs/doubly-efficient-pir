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
Apply the five-rank floors and spectral debit. Width58
q76 uses rank16 z19122 and floor148146267773097337226.
Require strict T, weak C and R<=n, retaining the parent on
failure. STRUCTURAL_HEADS lists the public parameters.

Medium widths use Q62_LOW..Q85_LOW (zero = absent). Disjoint from sized windows.
Split p=q−6, or q−7 at (73,13), with tail 2^p−1. Cuts give q−7..q−4
(q−8..q−4 at (73,13)), widths >=b*2^(q−p)−5. Five-rank T,C floors; R<=n.

### Aggregate crops q128,129

At q128 use b110,d26,z50516991,tail<=2^18,ell135,
baseline cut 2^124. Earlier widths >=110*2^(128-p)−5
at p122..126. Project actual rank r to min(r,k): k25
except k26 at (123,27),(124,27/28),(125,27/28) and
p126, with k27 at (126,27). Projected deficiency
implies true deficiency. Zero-set singles/pairs A,B
give raw floor A−ceil(2B/3). Add 2^(p−r) fields and
multiply by width. For the new head use raw cap A.
Odd moments J,K omit >=max(0,J−K); price the retained
length by monotone bin caps. Use strict T under the
complete C floor and n-state caps. Regenerate all counts.

At q129 use b111,d26,z39316754,ell136,baseline cut
2^125. Width floor 111*2^(129-p)−5,p123..127. At
p127 project ranks25/26 fully and 27..29 to 27 bits.
Reuse shorter projections and incidence bounds.
Then on a selected q129 crop try d27,z103202069
with the same moments, tails and strict T under C,R.
