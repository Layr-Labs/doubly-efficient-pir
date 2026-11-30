# A raw full bin marked in unused subset-rank bits

Put B=2^b,h=b+t,N=2^h,b,t>=2. If no label qualifies
for cap 2^t−1, every label occurs 2^t times with no sentinel.
Store the raw bN bits. In header label 0,count 3, use
unused top rank bits 11 as raw marker: N>=16 gives
2^(3h−3)<binom(N,3)<N^3/6<3*2^(3h−4)<2^(3h−2).
Read b+t+2 bits plus b per field. Existing reserve >=bN+b+2t
by count-one h-bit rank and b-bit field omission. Keep starts.

At q31..35,b=15,16,18,20,0<=q−b−11<=9, try
max(2,q−b−9)<=t<=11. Transform full input with unchanged
masks and recovery. Delete stripe b*2^(q−b−t) from T,C;
bill actual lower raw bits and original bins and caps.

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

At q31..35 try t12..15,h<=q on selected full heads.
Keep chart, omissions, masks and tail. Debit largest
2^(q-d-h+r) headers at low rank r. No stripe. Require
strict T and equal C within R. Also try widths11..14,
17,19,21..24, q-b<=20, t=min(11,q-b), literal tails
<=2^18 at zero shift. Bill both q-bit masks and tail.

At q36..39 try widths16..24, rank<=8, same height
and tail gates. Count with subset spans. Larger ranks
use prefix recursion and dual subcubes. Zero deficit
gives zero, one gives one subcube, two gives three
singles minus twice the common intersection. Deficit
three gives seven line subcubes minus twice seven
plane intersections plus eight common. Too few columns
to fill the deficit give all completions for raw counts.
Keep the actual chart, offsets and all addressed costs.

For longer tails try five coded widths through q20/raw.
At q36..39 for b17,19,21,23 try 2..7 dyadic cubes,
two q>=21, largest specified with q-b<=20. Also use
largest such cube and largest distinct cube of rest
with width15..24, q1 in 25..q0, qj-bj<=20.
Bill max uploads once and all pieces, tails, fields,
headers, stripes and frames. For selected short tails
also try t12..min(15,q-b), strict T and equal C within R.

At q40..43 use widths20..27,q-b<=20, stripe-free rank9
or <=8 heads, t=min(11,q-b), nonzero z and literals
<=2^18. Longer tails use the five coded widths/raw.
For b21,23,25,27 try 2..7 dyadic pieces, two q>=21 and
largest q40..43. Charge actual headers, fields, frames,
stripes, state, projected max uploads and tails.
Use the same signed rings and mask views throughout.

### Rank-ten layouts

At q44..49 use b=q−18,d10,z511,t11, literals<=2^18.
Count high spans and low choices with a·z=1 zero subcubes.
Deficit three: four singles minus six pairs plus three common.
Use direct counts for one/two selectors and span recursion
otherwise. At q44/45,b26/27 with longer tail within cap,
try five coded widths through q20 and raw. Same-width
dyadic menu has 2..7 pieces and two q>=21. Code largest at
rank10, smaller raw/compact. Project masks and bill largest
uploads plus fields, headers, stripes, frames, states and
tail. Signed rings persist; strict whole T under C,R.

### Rank-eleven full heads

At q49..54,b=q−18,d11,z1023,t11, literals<=2^18,
intersect a·z=1 with chosen high annihilators and skip
or intersect at each low position. Empty gives zero,
surviving final gives one omission. Use short unions
at sizes1,2,4; low slab counts surviving zero subcubes.
Permute for counting only. Bill actual fields, headers,
masks, frames, right slots and tails within whole caps.

### Ranks and heights

At q53 try rank11 z779,h=b+13. After tall q53 or fixed
q54 try rank12 z2047,h=b+11, then at q54 z3080,h=b+13.
At q55,b37,rank12,z2047 offer h48 and, after selection,
h50 then h52. If h52 qualifies try h=q. Also try z596
with omissions in 32 height-50 bins. At q56,b38,d12
try z2268,h49 and, if selected, h=q. At (q,b,z)=(57,39,3098)
or (58,40,79) offer full-height rank12. All tails are
literal <=2^18. Bill true unions, touched headers, fields,
frames and uploads. Use strict T under prior C,R.

For exact prefix pricing let U_j=B^(k-j+1) binom(L,j).
Start with U_k and marker m B^k. Descend by exact quotient
U_(j-1)=U_j B j/(L-j+1). If B j<=L-j+1, remaining j terms
are <=U_j. Stop only when adding j U_j cannot change the
ceiling log. For q58 with k>0 let V=B binom(L,k) and S
be the old Kraft sum at width W. Choose maximal 0<=s<=b
with S+(2^s−1)V<=2^W. Shift b−s bits into the last
interval, starting payload s bits earlier and leaving s
unread zeros. Preserve earlier headers, fields, reservation,
frames, masks and tail. Apply the same shortening to the
rank13 full bins (b,q,z)=(39,58,6351),(41,59,3649).

Compute raw union at q34..59,d9..13 by skip/take on
column span. Small duals use subspace inclusion-exclusion
and low slabs union eligible zero masks. For expensive
q56..58 predecessor intervals let m=2^k−1 count surviving
nonzero selectors at weight w. Sum M1=m, M2=binom(m,2),
M3=#dual 3-spaces. A common-zero set of length l
contributes binom(l,w). Lower nonempty count is M1−2M2/3;
upper is M1+(168M3−(2a+2b−6)M2)/(ab), with consecutive
positive allowed a,b or equality. These use indicator
bounds 1−(m−1)(m−3)/3 and 1+(m−1)(m−a)(m−b)/(ab).
Rank14 uses the singleton upper. At q57 rank13 use lower
1−(m−a)(m−b)/(ab). Clip and outward-round by weight,
and keep only exact integer choices whose affine price
comparisons hold throughout the resulting box.

## Certified dimension 60

At b42,q60,d13,z1419 and tail<=2^18 add one full bin.
For each weight w<d raw is certain. For w>=d and each
dual selector define its zero set. Count singles and unordered
pairs containing w-set by binomial weights. A surviving dual
space of rank r has total selector weights <=(q−w)2^(r−1);
the 2^r−1 smallest weights lower-bound it. Hence cap its
nonzero count m by the largest compatible M=2^r−1. When
M>0 the positive-m indicator is <=m−2 binom(m,2)/M by
(m−1)(1−m/M)>=0. Sum, floor and clip per w (zero at M=0).
The pair histogram counts triples i,j,i+j once at i<j<i+j:
all three nonzero pairs share the same common zero set.

Any selector odd on z omits all masks within its zero set.
The largest such subcube gives an upper length L. Store
the actual retained fields and use the ordinary partial-bin
codec. Its maximum header widths and reserves are monotone
bounds from L: count widths and binomial terms increase;
short bins add <=b. Bill bL+reserve, all fields, header,
frames, both masks and real tail. Within the q60 window, earlier finite heads or partitions
end below the input. Default, doubled, exact-volume and
variable cuts use q54..58 with width at least 42*2^(60−q)−5:
floor((n−1)/2^q) can lose one at zero tail; variable cuts
lose four. Exact-volume divisors lose at most two, from
the baseline remainder below 2^55. All ranks lie in
d0−1..d0+3. A surviving count m=2^r−1 gives
[m>0]>=m−2 binom(m,2)/3; floor and clip per w.
T,C each bill at least width times this raw floor plus
width*2^(q−d). Compare strict T and weak C with the
minimum structural floor, R with n. Keep the actual
prior fallback on failure or outside the window.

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
is below 2^(q−4), even after the baseline height increases
at q71. The default, doubled, variable and exact-volume
cuts have widths in [2ell,44ell], which exclude p<=q−7
and p>=q−1. For p=q−6..q−2 the widths are at least
b*2^(q−p)−5, including up to four bits of width loss
from exact-volume remainders and the variable cuts. Reuse the five-rank floors and
spectral debit, with right cap n. The width58 crop at q76 uses rank16 z19122 and
its certified T,C floor is 148146267773097337226. Evaluate the full prior guard,
requiring strict T and weak C and R, and keep the real
parent on failure. Each row of STRUCTURAL_HEADS gives
public width, dimension, rank and syndrome.

### Dimension-128 aggregate crop

Use width110, rank26, syndrome50516991 and at most 2^18
real literals. Here ell=135 and the baseline cuts at 2^124.
Its loss is at most 2^124. Thus the width proof gives p122..126 and
width at least 110*2^(128-p)-5. For each candidate rank r
project its actual greedy columns to min(r,k) low bits.
Use k25 except k26 at (p,r)=(123,27),(124,27),(124,28),
(125,27),(125,28) and p126; use k27 at (126,27).
Each nonspanning projected set also fails the full span.
For zero-set singles A and pairs B summed over all masks,
E>=A-ceil(2B/3) by the previous multiplicity inequality.
Add 2^(p-r) then multiply by the width floor.

On the new head raw union <=M=A by the union bound.
Odd-on-z incidences J,K give omission >=J-K by Bonferroni.
Price L=2^128-max(0,J-K) via the same bin budget. Use
only under strict T, the complete C floor and both n caps.
All incidence counts are exact public functions of n's
bounded geometry. Regenerate them as needed without storing them.

At dimension129 use width111, rank26 and syndrome39316754.
Here ell=136 and the baseline cuts at 2^125. The width
floor is 111*2^(129-p)-5 at p123..127. For p127 project
rank25 and rank26 fully, and ranks27 through29 to 27 bits.
All shorter cuts use the same projections and incidence
inequality. Use the same literal limit and strict whole
T with weak C and R under the prior guards.

For the selected dimension129 crop also price rank27
with syndrome103202069 and the same aggregate incidence
bounds and literal schedule. Require strict T and weak
C,R of the actual selected rank26 offer. Preserve the
prior choice when the guard fails.
