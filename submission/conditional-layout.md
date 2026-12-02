# Deterministic grouped charts with conditional expectation

The selected head sizes are b*2^q, dimensions
205 through 241, and bmin<=b<=52 from each exact row
in conditional-layout-caps.json. The exact layout records
give rank d, low height h, low rank A, raw cap M and omission
floor F. The shorter input guard below also uses these heads.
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
actual public sizes with all integer work charged. Setup transforms the input and writes the retained states.
The finite gates preserve each established envelope.

Before enabling this finite family, the public selector
verifies the polynomial witnesses and every layout's exact
cap comparisons. A failed preflight uses the preceding
selector. The complete guard is checked on the selected row.
The finite arithmetic is charged as transient public work.


## Short groups and shorter heads

Empty groups store no bits and no full-rank fiber opens
them. For H=b and 0<L<2^b, the least absent label is at
most L so its header uses b bits. Other nonempty groups
keep their former header. Subtract all preceding public
group discounts from each address. Group lengths and a
scan of omitted positions give the prefix sums using
transient work, with no stored directory.

At H=b at least ceil(F/2^H) groups have omissions and each
saves at least one bit. At H>b the all-zero high group is
empty. The first H columns omit an independent unit
coordinate, making the all-ones syndrome unreachable in
that group. Its reserve is saved. Subtract this proved
saving from R. The full opening and wire cap still apply.

For n=n0-delta, n0=b*2^q, serve the sharper head if
0<=delta<=min(n0-R,2^(q-7)-1). The right encodes the
zero-extended data. Each virtual raw read emits a known
zero as an ordinary reply bit, without probing any
unstored address. The left stores only the actual n bits.
Both uniform marginal masks and the exact head decoder
are unchanged. All true targets lie inside n. The two
role states fit n, with the original complete T and C.
