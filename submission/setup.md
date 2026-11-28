# Setup and bounded-width streaming

Compute the public partition and matrices as in proof.md.
Store the original input unchanged on role zero. For
each right head, read its real input interval and map it
to its public virtual record positions, using zeros at
vacancies. The packed transform in transform.md supplies
all canonical residues. All widths, heights, repair group
sizes, and alias periods are bounded constants.

Scan packed $\Theta(\ell)$-bit pages at $O(\ell)$ per global
transfer. The bounded size of a local group allows it to
be held across page boundaries with a fixed number of
extra pages. Temporary local addresses cost $O(\log\ell)$.
For each group form the missing-label and rank fields
and the designated low-six sums. For the sheared reserve
heads, the first 28 frequency bits contain every changed
coordinate. Buffer one aligned $2^{28}$-frequency tile at
a time, retaining each input page across tile boundaries
until all its fields have been consumed. Pack output
streams across the same boundaries. This tile size and
every field width are fixed.
The raw eligibility table also uses only these bits.
Within a buffered tile use the original order for the
regular fields and apply the fixed $T^T$ permutation
when gathering the auxiliary sums. The bounded tile
positions and local page offsets require $O(\log\ell)$-bit
addresses. Every field contributes to one such sum.
Write canonical slots, ranks, labels and auxiliary sums
in independent sequential streams. A public counter
identifies the high bank and its retained auxiliary
fields and fixed packing positions. This adds
$O(n\log\ell)$ bit work. The state counts include every
retained field. Discard the buffering space, matrix
scores and transform lookups after setup.

Public code formation, chart lookup, address lengths and
low-rank computations cost at most
$O(n^\xi\operatorname{poly}(\ell))$ plus bounded-head work.
Together with the transform, this gives
$O(n\ell/\log_2\ell)$ preprocessing for both roles.
