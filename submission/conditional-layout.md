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
with the fixed G given below. The same rule handles L=0.
There is no auxiliary metadata or state for the group order.

For a right mask y of full rank solve the d equations
sum_j s_j y_j c_j=z by binary column elimination. Enumerate
all free bit assignments from a pivot solution, then sort the
K=2^(q-d) solutions in numeric order. Each hit group has at
least 2^(H-a_H) solutions since its fixed high index leaves an
affine kernel on the low bits. There are at most
K/2^(H-a_H) opened groups. For a group g, count omitted
positions below g*2^H by binary search on the sorted omitted
list, obtaining o. Its bit start is b(g*2^H-o)+gG. The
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


## Exact cumulative coded tail guard

Above the literal limit use the baseline local Walsh
component of proof.md, with width b_t=11ell_t, ordinary
sentinel state and its dyadic partition. Here t>=65536,
ell_t=t.bit_length() and m=floor((t-1)/b_t). Its left
and right states use t and b_t*m+1<=t bits.

To cap all tails of a fixed bit length a up to a bound u,
let b_t=11a, M=floor((u-1)/b_t), e=max(1,ceil(log2 M)),
and g=2(e+1)+5floor((e+2)/2). For cube dimension j the
baseline rank d_j gives raw bound
E_j=floor((2^d_j-1)*3^j/2^j) and spectral count
K_j=2^(j-d_j). Use weight W_j=b_t*E_j+(b_t+g)*K_j.
The ordinary codec pays at most g above each spectral
field. Its charged header is at most 2e+2 bits, which
also covers both upload lengths in the communication
bill because each is at most e. The trailing bits
cost at most b_t. Thus both resources are bounded by
b_t+2e+2 plus the greatest sum of W_j over the
set bits of any word count m<=M. This maximum
is exact for the weights: either m=M, or the most
significant differing one of M is cleared and all
lower bits are set, since the weights are nonnegative.

Let A(t) be the maximum of these bounds over public
bit lengths a=17..t.bit_length(), taking
u=min(t,2^a-1). It is nondecreasing in t. Against
the prior coarse cap at t<2^s, observe that
g*2<=b_t, E_j<=2^(theta*j), K_j<=2*2^(theta*j),
and the weighted sum is at most 10b_t*M^theta
by the local geometric series in proof.md.
The additive term is at most 13s+2. Consequently A(t)
is at most the predecessor's bound
13s+2+10 ceil((11s)^(5/24)) ceil(sqrt(3^s)).
This preserves its entire coded menu and every prior
resource ceiling.

For the actual t, take its own bit length ell, b=11ell,
m=floor((t-1)/b), e=key_width(m), and trailing size s=t-bm.
Use A_exact(t)=s+2e+2+sum_j W_j over the set bits of m,
using these actual b and e. This upper-bills every charged
local resource by the same per-block inequalities and is
at most the preceding A(t), which took the maximum over
prefix lengths, used b for the trailing field, and used
the largest applicable key width. Hence all prior coded
suffix lengths and their declared guards remain valid.
Above the literal limit offer any t<2^(q-1) whose exact
bill is at most min(L-T-1,L-C). These new allowed lengths
can include groups of integers beyond the old endpoint.

For each local dyadic dimension j, also test d_j+1
when its singleton sum is below 2^j, ensuring injectivity.
At either rank d use raw cap floor((2^d-1)3^j/2^j),
K=2^(j-d), probe cap bE+(b+g)K and wire cap bE+(b+1)K.
Take the higher rank exactly when probes decrease and
the wire cap does not increase. Use the chosen probe
caps in A_exact, while preserving the common header and
trailing charge. This bounds both resources since g>=1.
The right stores the same Walsh residues in the same
representation, and the rank-dependent raw and spectral
addresses are computed by the existing chosen-rank
decoder. Charge every mask and reply as before.

The public suffix width now minimizes the same joined
probe and wire bill over b=k times the suffix bit length,
for k in {6,8,9,10,11,12,13,14,16}. Prefer the old k=11
on ties, then the smaller k. Each choice uses its own
word count floor((t-1)/b) and charges the actual trailing
bits. A right Walsh encoding fits in b times that count
plus one, at most t for every choice. Servers use the
public optimal width and corresponding tile ranks when
forming their marginal queries and replies. The complete
head-plus-suffix upper quote cannot increase because the
old width remains among the choices. The asymptotic bill
retains the inherited bound by this same comparison.

For evidence, at a fixed suffix bit length bisect the
length interval above the sharp prefix and below 2^(q-1).
For each width, partition its corresponding word counts
into disjoint aligned dyadic blocks. Use their common
high bits to lower-bound the count bill, and add all
possible lower set bits at the largest key width to
upper-bound it. Include lower or upper trailing and
header charges. A whole interval is new if the old
width fails at its lower bound and any candidate width
fits at its upper bound. At the subdivision limit,
tested endpoints can be counted as individual lengths.
The sum counts disjoint certified lengths outside the
complete signed rank-selected menu.

The right head is padded
to its public cap R with unread zeros, then the local
tail state. The states use n and at most R+t<=n.
Use the requested target in its component and zero
in the other, and independently sample two uniform
left masks. The two corresponding shifted right
masks are still independent and uniform. Concatenate
the queries and the addressed replies in fixed order.
The client uses the corresponding component decoder.
Everything is charged, and all six uniform envelopes
hold since this family of lengths is bounded.


The public exact preflight and selected cap rechecks from the
signed coded candidate continue to gate all grouped offers.
A failed public validation uses the preceding selector.
