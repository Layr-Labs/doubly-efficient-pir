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

### Heights and widths

At q31..35 try t12..15,h<=q on selected full heads with
unchanged chart, omissions, masks and suffix. Debit largest
2^(q-d-h+r) headers for low rank r. No stripe; strict T,
equal C within R. Also widths11..14,17,19,21..24,q-b<=20,
h=b+min(11,q-b), literals<=2^18 with zero shift. Bill both
q-bit masks, head and real tail. Right is head; strict T
under C,R.

At q36..39 try widths16..24,q-b<=20,rank<=8, same height
and tail. Count spans at q36..40,d<=8. For eight higher
ranks recurse by span and prefix: zero keeps span, one adds
column. Full rank gives zero; too few columns give all
completions. Deficit one uses one dual subcube; deficit two
uses three singles minus twice common intersection. Bill
greedy chart and actual reads.

### Through39 layouts

At q36..39,rank<=8 and tail>2^18 within cap, try five
widths with direct or coded suffix through q20. For one
width17,19,21,23, use 2..7 true dyadic cubes, at least two
q>=21, largest q36..39 and q-b<=20. Code largest; use full
heads at q>=b+2 or smaller raw/compact pieces. For two
widths take largest b0=17,19,21,23 cube at q0=36..39,
then largest distinct b1=15..24 cube of the rest, with
25<=q1<=q0 and qj-bj<=20. Use literals<=2^18 or five coded
widths through q20 under larger cap. Project masks and
pay largest uploads once. Bill fields, headers, stripes,
frames, right pieces and tails. Keep nondominated offers,
strict T under C,R. Keep raw array and signed rings.
For selected short-tail head try t12..min(15,q-b), billing
largest reached headers at strict T, equal C within R.

### Near-pure full heads through dimension forty-three

At q40..43,b20..27,q-b<=20 offer stripe-free full
head, literals<=2^18 and exact rank9 or ranks<=8 with
their nonzero z. Bill all fields, headers, frames, masks
and tails. Keep strict T under C,R.

At q39..41,ranks9..11 group zero hyperplanes only to count
canonical spans. Deficit three uses seven line subcubes
minus twice seven plane intersections plus eight common.
Dual dimensions 1,2,3 give 1,3−2,7−14+8; zero gives zero.

### Through43 suffix and dyadic layouts

At q40..43,tail>2^18 within cap use five coded widths
through q20 and raw. At b21,23,25,27 also try 2..7 dyadic
pieces, two q>=21, largest q40..43 and q-b<=20. Code
largest, using raw/compact modes and rank9 at q>=40.
Charge actual fields, headers, stripes, frames, state, tail
and projected max uploads. Signed rings and views hold.
Require strict T within C,R.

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

At q53 reprice selected rank11 with z779 and h=b+13.
After the tall q53 or fixed q54 price, try rank12,
z2047,h=b+11 with the same true width and literal tail.
For the selected q54 rank12 also try z3080,h=b+13.
At q55 width37 and <=2^18 true literal bits offer rank12
z2047,h=48 under the earlier caps even without rank11.
After selection try h50, then h52 after h50. Count actual
raw/omitted unions, retained bins and touched headers;
charge fields, masks, frames and tail. Require strict whole T
under prior C,R, and keep the original locality and recovery.

For exact prefix pricing, with k=cmax put U_j=B^(k-j+1)binom(L,j).
Start with U_k and marker m B^k. Descend by
U_(j-1)=U_j B j/(L-j+1), an exact quotient. If B j<=L-j+1 then
all j unadded terms are <=U_j. Stop only when the current sum and
its upper bound with j U_j added give the same ceiling log.
This yields the same header prices for each fixed bin.

If height52 qualifies at q55 try one bin at h=q, merging
the same exact 2^q−F fields. Also try z596, summing
omissions over 32 height50 bins. Bill one new header,
unchanged fields, masks, frames and genuine tail.
Keep strict T within C,R.

At q56 offer width38, rank12, z2268, h49 and <=2^18 genuine
tail bits. Count actual raw offsets and target-span omissions.
Charge the whole price and keep strict T within prior C,R.

For predecessor replays at q56..58 use integer intervals
for unused expensive raw ranks. For subsets of w columns, m is
the number of nonzero surviving dual selectors, zero or 2^k−1.
Moments M1,M2,M3 sum m, binom(m,2), and linear 3-space counts.
A selector subspace with l common-zero columns contributes
binom(l,w). The nonempty count is at least M1−2M2/3 and at
most M1+(168 M3−(2a+2b−6)M2)/(ab) for consecutive positive
allowed a,b or a=b. Use indicator bounds 1−(m−1)(m−3)/3 and
1+(m−1)(m−a)(m−b)/(ab). Rank14 uses the singleton upper
bound. Clip and outward-round within [0,binom(q,w)], sum w,
and compare affine prices with fixed truth values over the box.
The selected predecessor output must have actual integer prices.

After the q56 height49 plan qualifies, try output height q.
The unchanged chart and z retain exactly 2^q−F fields in
one bin. Charge its actual header, all fields, same masks,
frames and genuine tail. Keep strict T within prior C,R.

For (q,b,z)=(57,39,3098),(58,40,79), offer one full-height
rank12 bin with <=2^18 true literal bits. Count actual raw
and omitted spans and charge fields, header, masks, frames,
tail and right state. Require strict T within prior C,R.

At q34..59,d9..13 compute the actual raw union by skip
and take on the column span. Small duals use subspace
inclusion-exclusion, and low slabs union eligible literal
zero masks. References are diagnostic.

For q58 let V=2^b binom(L,k) and S be the old Kraft sum
at final width W. For cap k>0 shorten the last header
by the largest 0<=s<=b with S+(2^s−1)V<=2^W. The same
descending integer bounds certify s. Shift b−s bits
into the last count interval and retain earlier headers
and marker. Its payload starts s bits earlier, leaving
s unread zeros. Bin size, fields, frames, masks and tail
are unchanged. Keep strict whole T within C,R.


### Two rank-thirteen heads

Try (b,q,z)=(39,58,6351),(41,59,3649) with at most
2^18 actual literal bits. Bill the computed raw count,
exact signed span omissions, one full-height bin, the
canonical header, both masks, frames and genuine tail.
Require strict whole T within prior C,R. At q57 rank13
the witness-only predecessor interval uses the lower
indicator 1−(m−a)(m−b)/(ab) for the same a,b. Below rank
all masks fail. Its signed interval tests must select
an integer old quote.

Apply the same terminal Kraft shortening to these rank13
bins. The actual raw and omitted addresses, earlier headers,
reservation, complete communication and literal tail stay
fixed. Charge the shorter last header under the same guard.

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

At dimension130 use width112, rank27 and syndrome23345530.
Here ell=137 and the baseline cuts at 2^126. The width
floor is 112*2^(130-p)-5 at p124..128. Apply the p127
projection rule at p128 too. Keep the same inherited
literal limits and whole T,C,R guards.

### Crops at q>=131

For n=b*2^q+r, q-18<=b<q and 0<=r<=2^(q-d),
take d=floor((1-theta)q) and z the next greedy
column following q columns at rank d. A zero column
doubles all positive nonzero-selector weights, strictly
worse than the average, so z is nonzero.

Here q<=ell<=1.1q. Since 16(b-1)>11ell>8(b+1), the
baseline cut is 2^(q-4). Its loss is at most that cut.
Widths for p<=q-7 exceed 44ell since 128b-8>44ell.
For p>=q-1 the width is below 2ell since 2b+1<2ell.
The tail is below 2^(q-6) and cannot change
these exclusions. The baseline loss is at most 2^(q-4).
Variable cuts lose four at p=q-4 where that loss costs
at most one width. The width floor is b*2^(q-p)-5 for
all p=q-6..q-2. For p>=127 project rank r to min(r,d0(p)+1).
Use the existing incidence floor and complete guards.

Each count uses greedy Walsh passes and at most
2^(2r) literal pairs, r<=d0(q)+3, with poly(ell) bit work
per pair. This public work is O(n^(2(1-theta)) poly(ell)).
Raw enumeration has M<=(2^d-1)(3/2)^q and the spectrum
has 2^(q-d) entries. The real literals are at most this
many, so all are O(2^(theta q)). At b=q-1 the omission
is at least one because frequency zero fails the nonzero
syndrome. Set L<=2^q-1 using max(1,J-K). Use ordinary
colex with cap one for lengths >=2^b, or the existing
short-bin packing below 2^b. The bin cap is at most 2^18.
Keep the exact
guards, signatures and masks, and both n-bit caps.
Both earlier fixed-width and short-tail branches are
preserved by the same formulas or the inherited fallback.


### Ordinary local suffixes beyond the spectral-size tail

For q>=131 the same widths and guard cover additional
tails 2^(q-d)<r<2^(q-6). The upper tail still lies below
every eligible older cut unit. Keep literal choices at
smaller r. For a longer suffix use the ordinary local
record width and descending power-of-two blocks from
proof.md, with one shared funded sentinel array. Its
upper raw charge in each dimension j and rank a is
floor((2^a-1)3^j/2^j) words by the greedy moment.
Bill the usual addressed sentinel cost per field, header
probes, raw literals and all suffix reply fields. The
suffix sends no extra masks. Append its right state of
width*word_count+1 bits, at most r, after the charged
public head allocation. Concatenate the replies. Each
component sees the low mask bits appropriate to its
dimension. A suffix target toggles the global mask by
its zero-extended local word index. Its own decoder is
unchanged. The head always receives uniform masks and
its irrelevant answer is still charged. Both complete
views are deterministic at a fixed database and mask.
The original guarded branch handles all smaller tails.


### Multiple bounded bins at lower widths

For q>=131 also try b<q-18 when 16(b-1)>11ell. The
upper width bound stays b<q. For r<2^(q-6) the baseline
remainder and q-4 cut still follow from
16(b-1)>11ell>8(b+1). Old dimensions p<=q-7 require
width >=128b-8>44ell. Dimensions p>=q-1 require width
<=2b+1<2ell. Reuse the p=q-6..q-2 floors and guards.

Split into G=2^(q-b-18) consecutive pre-omission bins
of dimension h=b+18. In each use its actual retained
length and the ordinary balanced codec. Its maximum
reserve and debit come from the pre-omission length
2^h by monotonicity. Charge all G headers and reserves
even if some query bins are unused. The common phase
still bills at most b(M+K) probes and field bits, plus
packet frames and both masks. Store bL+G*reserve bits
in the public right head allocation. Charge the same
literal or coded suffix and guard its complete price.

Enumerate the omitted addresses and merge them with
bin boundaries to compute exact lengths and starts.
During a query open each reached header once. The
public omission list determines addressed ranks and
starts, with no persistent directory. Stream packed
bins in setup. Because b>11ell/16, G=O(2^(5q/16))
and the bin cap stays fixed. These headers are
lower order in all the existing resource bounds.


### Exact prior shape menu at narrower widths

Also offer widths b>=ceil(q/4) when 16(b-1)<=11ell.
The baseline volume is V=b0*2^p0 with r0=n-1-V<2^p0.
As b<q and r<2^(q-6), p0<=q-4 and r0<2^(q-4).
For p<=q-8 an exact-volume width is at least
256b-17>=64q-17>44ell and a variable cut loses at
most five width units, also too wide. At p>=q-1
all widths are below 2ell. Enumerate p=q-7..q-2.
Include exact divisors of V in [2ell,44ell] (including
the baseline and eligible doubled shape). For variable
cuts try floor((n-1)/2^p) down through four less,
clipped into the same width interval. Include only
the valid suffix-word condition from composition.md.
Use these exact widths with the same incidence floors.
Process crop dimensions in increasing order. Any old
accepted narrow-free branch at a smaller dimension has
already been retained, and none at a larger dimension
has width satisfying its greater-than-11ell/16 bound.
Use identical head and suffix encoders and full guards.
Here G<=2^(3q/4), so setup and the four sublinear
resource indices remain within their bounds.
