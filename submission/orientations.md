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

A retained plane uses the same addresses and residue order
in every top that selects it. The stated costs count every
retained plane, including any unused by the final choices.
Each queried top coset has two four-point child cosets,
so choosing the plane leaves the number of reply fields
fixed and each reply still contains eight residue values.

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


For the four three-dimensional prefixes, the independent
unit counts by size from the same sums are
$(1,7,21,28)$, $(1,8,27,40)$, $(1,10,42,77)$ and
$(1,9,34,56)$ in label order. Their sums are
$57,76,130,100$.
