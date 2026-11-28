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
and the designated low-six sums. Write canonical slots,
ranks, labels and auxiliary sums in independent sequential
streams. A public counter identifies the high bank and its
retained auxiliary fields and their fixed pack positions. Its bounded
relevant bits can be tested in the local page. This adds
$O(n\log\ell)$ bit work. The state counts include every
retained field. The streaming banks, matrix scores and
transform lookups are temporary.

Public code formation, chart lookup, address lengths and
low-rank computations cost at most
$O(n^\xi\operatorname{poly}(\ell))$ plus bounded-head work.
Together with the transform, this gives
$O(n\ell/\log_2\ell)$ preprocessing for both roles.
