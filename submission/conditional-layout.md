# Deterministic grouped charts with conditional expectation

The selected finite inputs are n=b*2^q, with q=205 or 206 and
39<=b<=52, or q=207 and 40<=b<=52. The next finite dimensions
208 through 212 have their own exact lower width, always at
most 52, in conditional-layout-caps.json. The exact layout records
give rank d, low height h, low rank A, raw cap M and omission
floor F. The preceding full selector applies at other sizes.
The conditional certificate checks each complete quote against
the predecessor floor proved in conditional-floors.md.

## Public chart

Start with the d unit columns. In the trial distribution append
h-A independent uniform columns in the first A coordinates of
the rank-d space, then q-d-h+A independent uniform columns in
the full space. The units keep the chart full rank on every
outcome. For selector a let W_a be its binary word. Put
X=sum_(a!=0) 2^(q-|W_a|), Y=sum_(a odd) 2^(q-|W_a|), and
Z=sum_(odd a<b) 2^(q-|W_a OR W_b|), where odd means odd
bitcount. Use syndrome z with all d bits one. The distinct
rank-deficient set E has size at most X. The omitted-frequency
set O is the union of zero-subcubes of odd selectors, so
|O|>=Y-Z. Indeed a supported column span omits z exactly when
there is a selector orthogonal to that span and odd on z.
No allowed right fiber visits an omitted frequency.

The numerical records determine rational centers x0,y0 and
positive radii rx,ry,p. They obey x0+rx=M and y0-ry-p=F.
Define Phi=(X-x0)^2/rx^2+(Y-y0)^2/ry^2+Z/p. The exact
initial expectation is less than one. At each remaining
column choose the smallest value giving the minimum exact
conditional expectation of Phi. Its conditional expectation
is no larger than the uniform average over the allowed column
values. The resulting fully determined chart has Phi<1, which
gives X<M and Y-Z>F. No randomness is used to generate the
published protocol's chart. A sorted chart order puts the first
A units and the h-A constrained columns first, then the
remaining units and full-space columns. Prefix height H has
rank at most a_H=min(H,d,A+max(0,H-h)).

## Exact moment recipe

Conditional on the chosen prefix of length j, each selector
has an exact prefix weight and low projection. Write its
prefix incidence factor P_a=2^(j-|W_a(prefix)|). Each remaining
column multiplies incidence by 2 on a zero and 1 on a one.
The single-factor expectation is 2 for a zero restriction and
3/2 for a nonzero restriction. Its second moment is 4 or 5/2.
For two distinct selectors the incidence-product expectation
per column is 4 if both restrictions are zero, 3 if exactly
one is zero, 5/2 if the nonzero restrictions agree and 9/4
otherwise. The corresponding intersection-incidence factors
are 2, 3/2, 3/2 and 5/4. In the full-space remaining columns
all distinct nonzero selectors have independent restriction
bits. Multiply the applicable expectations across the
remaining independent columns and sum individual and pair
terms for EX, EX^2, EY, EY^2 and EZ. A prefix pair starts with
intersection incidence 2^(j-|W_a(prefix) OR W_b(prefix)|).
The moments give the expected rational potential by expansion.

For the unit prefix, group individual coefficients P_a and
P_a^2 by low projection. Off-diagonal covariance arises only
within the same nonzero low projection; its ordered products
sum to the square of that group's first sum minus its second
sum. Multiplicity by low weight and high weight uses ordinary
binomial coefficients. For the expected odd pairs at the unit
prefix track both selector parities, both low-zero flags, low
equality and full equality. Each pair bit contributes weight
2 for 00 and 1 otherwise. Keep distinct odd pairs, apply the
remaining intersection factors and divide by two. This gives
the short exact initial expectation calculation in
conditional_chart_replay.py. Its rational parameters are
obtained from the two moments and the recorded split of the
positive gap EY-F. The same program executes the conditional
minimum rule without using the short initial formula after
the initial unit prefix.

## Grouped encoding and reads

Let B=2^b and use arithmetic in the ring of odd modulus B+1.
The left state is the literal n-bit database. Store its
unnormalized Walsh transform on the right at all frequencies
outside O. Partition positions by their high q-H bits, using
H=h through the public cutoff in the layout record (43 when
omitted) and H=b otherwise. This is a public order of bins.
A bin has L kept fields in low-bit order. Put t=H-b>=0.
Choose the least label among all B+1 residues with count c at
most floor(L/(B+1)). Counting ensures one exists and c<2^t.
Store b+1 label bits, t count bits, then the colex rank of the
c label positions in ceil(log2 binom(L,c)) bits. Store all
other fields in b bits, relabeled by removing the chosen
label. The label positions take no payload. Pad to bL+G bits,
before the public discounts described below.
There is no auxiliary metadata or state for the group order.

For a right mask y of full rank solve the d equations
sum_j s_j y_j c_j=z by binary column elimination. Enumerate
all free bit assignments from a pivot solution, then sort the
K=2^(q-d) solutions in numeric order. Each hit group has at
least 2^(H-a_H) solutions since its fixed high index leaves an
affine kernel on the low bits. There are at most
K/2^(H-a_H) opened groups. For a group g, count omitted
positions below g*2^H by binary search on the sorted omitted
list, obtaining o. Its undiscounted start is b(g*2^H-o)+gG. The
omitted counts and L are public. Read its label/count and
colex rank once. Unrank the repeated positions; determine
each field's public retained ordinal and its nonlabel
payload ordinal by binary searches. A requested repeated
field returns the label and needs no payload probe. A
deficient right mask returns no fields.

Let z_c=floor(log2(c!)). Since binom(L,c)<=2^(Hc)/c!,
the colex width is at most Hc-z_c. It follows that the
following entire fixed caps suffice over 0<=c<2^t.

- G=H+1+max(t*c-z_c) reserve above bL.
- D=H+1+max(H*c-z_c) group opening debit.

Therefore T<=b(M+K)+D*K/2^(H-a_H), and right state is at
most b(2^q-F)+G*2^(q-H). Both roles use the two uniform
marginal masks x and y=x XOR i for the target record i.
The left reply has b|E| bits at x XOR E. Send the spectral
fields in public numeric order using the same base-(B+1)
frames as the small pure head, at most B/2 fields per
frame with one extra bit per frame. Total C is at most
b(M+K)+ceil(K/2^(b-1))+2q. No extra command or metadata
is needed. At full rank the signed Walsh average uses the
specified syndrome and K inverse. Every noncentral
correction has translated coordinate y AND NOT W_a in E.
At deficient rank y itself lies in E. Both algorithms
recover the exact target word and its requested bit.

The sorted distinct offset lists follow from enumerating
the zero-subcubes of nonzero selectors and sorting their
indices. Their repeated size is bounded by X. The
deterministic chart search uses at most q*2^d candidate
conditional evaluations with at most 2^(2d) terms each
and fixed polynomial bit arithmetic in q. The raw list,
frequency enumeration, colex addressing and parsing use their
actual public sizes with all integer work charged. Setup
can traverse all input bits, compute the Walsh transform
and physically write the retained format. Timings in the
finite evidence are reduced examples; the large rows use
the exact expectation and guard certificates. All new
sizes are in a fixed finite range, so the inherited
asymptotic 6-resource bounds retain uniform constants.
The stated state and probe/communication caps hold at
each selected length without a finite storage exception.


## Literal suffix intervals

For each selected pure head n0=b*2^q, also consider n=n0+t.
Let T,C,R be its proved caps and L its predecessor floor.
Use the same chart if 0<=t<=min(2^(q-7)-1,L-T-1,L-C).
The public intervals are disjoint: t<2^q separates widths
at a dimension, and bit length q+6 separates dimensions.
The predecessor floor is still L by conditional-floors.md.

Keep t suffix bits literally after the b*2^q raw bits on
the left. The right transform uses the same head alone.
For a head target choose its record index as i. For a
suffix target take i=0. Sample uniform x and send x to
the left and y=x XOR i to the right. Append all t literal
bits to the ordinary left raw reply on every query.
The client uses the head recovery at a head target and
indexes the appended suffix directly at a suffix target.
Both roles have uniform marginal masks, fixed local
encodings and deterministic view functions for fixed n
and database. No suffix selector is exposed to a server.

Full probe and wire caps are T+t and C+t. The two states
use n and at most R bits. Setup writes the t bits once;
the reply addresses and sends each bit with O(log n) bit
work. Public selection compares the exact integer interval
endpoint before generating its chart. All new sizes are
bounded, so the six established uniform envelopes apply.


## Coded suffix extension

Beyond the literal cap, try a suffix of length t under the
incumbent local Walsh component from proof.md, using width
b_t=11 ell_t, ell_t=t.bit_length(), ordinary sentinel state,
and baseline cube ranks. Set m=floor((t-1)/b_t) and
e=max(1,ceil(log2 m)). These added t are above 65536.
Use the state, address, reply and reconstruction algorithms
of that component, with no outer head split or local selector.
Its two states have lengths t and b_t m+1<=t.

For t<2^s, s>=17, let j be the least positive integer
with j^24>=(11s)^5 and u=ceil(sqrt(3^s)). The tail's
complete probe and communication caps are both at most
A_s=13s+2+10ju. Indeed e<=ell_t<=s and
4(e+1)+10 floor((e+2)/2)<=9ell_t+14<=b_t.
The local bounds give T,C<=13ell_t+2+10 b_t m^theta.
Since 3^12>2^19, theta>19/24, so b_t m^theta is at
most (11s)^(5/24) times sqrt(3^s). The integer j,u cover
this product exactly. A_s includes the tail's two uploads.

Choose largest s<=q-1 with A_s<=min(L-T-1,L-C).
Offer the coded path precisely above the literal limit
and below 2^s. Reuse the same cut geometry and L. The
overall caps are T+A_s, C+A_s; the left state is n and
the right fits R+t<=n. Pad the right head to its public
cap R with unread zeros and put the tail state after it.

Run both components in one round by concatenation. Use
independent uniform left masks for them. Choose the correct
target in its component and target zero in the other,
including the head for a coded-suffix target. Each role's
pair of marginal masks is independent and uniform, since
each component's shift is a fixed permutation for the
selected target. The fixed piece lengths, public addresses
and deterministic replies give perfect privacy of each
complete view. Decode only the designated component.
No added branch bit identifies the target component.
Both components' work and states are charged. Every new
input size is bounded, with the same six envelopes.

## Public finite validation before dispatch

Before enabling the conditional chart family, the public selector
checks the polynomial certificates and the integer and rational
cap comparisons. It uses the preceding selector on a failed check.
It also compares the proposed complete suffix bills and stored
length before choosing the coded or literal path. These are exact
public checks with bounded inputs, independent of the database,
target and masks. Under the submitted table, the executed ledger
shows that every named opportunity passes. The original fallback
applies if a finite candidate is unavailable.


## Shorter inputs with public zero padding

For the pure head n0=b*2^q and its proved right cap R,
also offer n=n0-s when 1<=s<=min(n0-R,2^(q-7)-1).
The original floor L applies by conditional-floors.md.
This interval is disjoint from all longer routes: even
the longest coded suffix ends below n0+2^(q-1), while
padding removes below 2^(q-7) from its own head. Widths
at one q are spaced by 2^q, and bit lengths separate q.

During setup treat the missing last s head bits as zero.
The right builds the ordinary groups for the padded values,
within R<=n. The left stores the true n bits. On each
addressed raw item generate the known zero bits locally,
without a persistent read; include their bits in the usual
raw reply. All genuine probes and full wire charges fit
the old T,C. Every legal target is a real head bit, so the
usual head query masks and complete recovery apply.
The public zero padding and omitted reads depend on the
local mask and n. One-server view privacy is preserved.
The virtual data has length at most 2n, with charged linear
setup overhead. Left state uses exactly n bits.
## Short public groups

An empty retained group stores zero bits and a full-rank
fiber never opens it. At H=b and 0<L<2^b, choose the same
least absent label. It is at most L because L+1 labels
cannot all occur in L slots, so use b label bits. All
nonempty taller groups keep the original coded headers.
Public group L and the omitted list determine the discount
from the preceding reserve. Before querying the state,
scan the public omitted list in group order to form the
group indices with discounts and cumulative discounts.
Subtract the corresponding prefix sum from each previous
group start. This scan and address arithmetic use transient
work proportional to the public omitted list up to
logarithmic factors. The list has size at most the odd
incidence Y and no greater than the raw incidence bound X.
No persistent address directory is introduced.

For H=b, at least ceil(F/2^H) groups have an omission and
each saves at least one bit. For H>b and H<h+d-A, at
least one of the remaining d-A unit columns lies outside
the first H coordinates. All first H columns have zero
in its coordinate, so no subset of them can span the
all-ones syndrome. The all-zero high-index group is
therefore empty and saves its entire reserve. These cases
give the explicit smaller R for all the declared widths.
Opening caps and wire remain valid. The coded suffix
starts at the new public R after unread padding. Both
masks, actual replies and reconstruction use the same
laws as before.

The right reserve used by the shorter branch is this
reduced R. Its new lower endpoint is n0 minus
min(n0-R,2^(q-7)-1). The added lengths are the difference
between this interval and that of the larger old reserve.
The same guard and zero-valued raw padding apply at these
additional lengths. The code prepares the short representation
of the padded Walsh values directly.
