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
fixed banks directly in setup and query processing. Each parent has one prescribed
child, so the shared coset order is well-defined. Initializing
and selecting from these fixed tables has constant effort per
component and does not change any advertised work envelope.


## Count the top banks independently of the endpoint tables

For the prefix with multiplicities $(0,1,1,2,2,3,3)$,
the counts of independent unit lists by size are
$1,12,58,120$. The last two follow by summing
$m_i m_j$ over distinct types and $m_i m_j m_k$ over
triples of distinct types with nonzero sum. For the
twice-repeated seven-type simplex, the analogous
counts are $1,14,84,224$: of the 35 distinct type
triples, seven are dependent, and each independent
triple has eight realizations.

On all fifteen four-bit types, independent triples and
quadruples number $420$ and $840$. One type belongs
to $84$ triples and $224$ quadruples. A pair belongs to
$12$ triples and $48$ quadruples. Removing the three
types on a line removes them by inclusion–exclusion.
The triple intersection is zero in both sizes because
the removed three types are dependent. This leaves
$420-3(84)+3(12)=204$ independent triples and
$840-3(224)+3(48)=312$ independent quadruples.
Adding the empty, singleton and pair counts gives
$1+12+66+204+312=595$. For the thirteen-coordinate
prefix subtract only two types, giving
$1+13+78+264+440=796$.

For each independent unit set $I$, a unit outside $I$
could belong to $V(I)$ only if some nonzero parity word
had support contained in $I$ plus that one coordinate.
All four prefixes have minimum parity weight at least
six, while $|I|+1\le5$. Thus $V(I)$ contains exactly
the unit axes of $I$, and all counted tops are distinct.
