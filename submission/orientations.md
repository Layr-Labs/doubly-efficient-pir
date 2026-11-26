# Finite deterministic covers for shared spectral fields

A prefix orientation is a binary subspace of the fixed
prefix cube, represented by its sorted list of numerical
elements. The candidate top spaces are the spans of
the unit axes of each independent zero-coordinate list
together with the parity kernel vanishing at those units.
This enumerates all greedily constructed query orientations.
Each such space has dimension equal to the parity dimension.
Duplicates, if any, need only one field array.

Use the explicit orientation banks and child assignments in
orientations-certificate.md and its companion JSON. Each recorded
plane is contained in its parent. Each recorded middle space is
contained in its top. The endpoint witnesses are part of the
submission. They are charged finite algorithm data of constant
size with respect to the database length. The stored database
states contain only arrays for these explicit banks, together with
the top arrays. The public algorithms may initialize the fixed
tables in charged working memory and access them there.

Choosing children based only on the parent guarantees that
the field for a selected coset is shared across all its
ancestors. The covered certificate sizes count every
selected space, even if it is unused after that assignment.
The resulting bit lengths of a top query remain the same
as before, since each top coset is partitioned into the
same number of child cosets of the same dimensions.

To generate the ordered top keys, visit every subset of at most
the parity dimension of the fixed prefix axes. Keep each subset
whose evaluation columns are linearly independent. Form the
binary span of its coordinate units and the words of the
prescribed parity space vanishing on those coordinates. Write
the resulting subspace as its increasing list of vector labels.
Sort these lists lexicographically and deduplicate. This gives
all top orientations because the query construction chooses such
an independent zero-coordinate subset. This rule also specifies
the top order used for the endpoint assignments.

The claimed array counts are the actual numbers of rows in the
four explicit witness banks. The indexed assignment covers every
entry of the top family. The membership check described and
demonstrated in orientations-certificate.md uses at most sixteen
vectors per parent. The setup and query algorithms use these
fixed banks directly during setup and retrieval. Each parent has one prescribed
child, so the shared coset order is well-defined. Initializing
and selecting from these fixed tables has constant effort per
component and does not change any advertised work envelope.


## Top cardinalities from the prefix type counts

For multiplicities $m_i$, the number of independent
pairs is the sum of $m_i m_j$ over distinct types.
For triples sum $m_i m_j m_k$ over triples of distinct
types and subtract those on a binary line. Each retained
top orientation uniquely identifies its unit set $I$.
Indeed the parity component of a vector of $V(I)$
vanishes on every coordinate in $I$. If an outside unit
belonged to $V(I)$, its unit component on $I$ would be
zero and the outside unit itself would lie in the parity
space. Every nonzero parity word here has weight at
least four. Thus the coordinate units in $V(I)$ are
exactly those of $I$.


For labels one and two the independent unit counts by
size from these sums are $(1,10,42,77)$ and
$(1,12,61,136)$, totaling 130 and 210.
For the four-bit simplex the unrestricted triple and
quadruple counts are 420 and 840. A fixed type belongs
to 84 triples and 224 quadruples. Two fixed distinct
types belong jointly to 12 triples and 48 quadruples.
Three fixed independent types extend to 8 quadruples.

Label three removes four types consisting of three
points on a line and one extra point. Among the four
removed triples exactly three are independent. The
quadruple intersection is empty because of the line.
Inclusion–exclusion leaves $420-4(84)+6(12)-3=153$
triples and $840-4(224)+6(48)-3(8)=208$ quadruples.
Together with the zero-, one- and two-element sets
this gives $1+11+55+153+208=428$ top orientations.
Label five removes only the three types on the line,
giving $420-3(84)+3(12)=204$ triples and
$840-3(224)+3(48)=312$ quadruples. Thus it has
$1+12+66+204+312=595$ top orientations.
