# Keep only independent parity-coordinate orientations

For each fixed wide layout, replace the orientation rule
after selecting the public plan. This replacement does not
change the code, raw state, record order, dimension, upload,
or fixed number of bits in a queried Walsh chunk.

Let $P$ be the prescribed space of dimension $L$, with
a canonical basis. On each designated coordinate $a$, let
$\ell_a$ be its coordinate evaluation functional on $P$.
For the query's coordinate zero set $Z$, scan its coordinates
in increasing order and choose $a$ exactly if $\ell_a$
is outside the span of the previously chosen evaluations.
Call the resulting independent list $J$, of length $r$.
Its evaluations span all of those in $Z$. Use the coordinate
units at positions $J$ followed by the canonical basis of
\[
             P_J=\{f\in P:f_a=0\text{ for }a\in J\}.
\]
Every $f\in P_J$ vanishes on all of $Z$, since the
remaining evaluations on $Z$ are linear combinations
of those in $J$. Thus $f\odot y=f$, and its membership
in $P$ proves $f\in L_y^\perp$. All unit directions
are also in $L_y^\perp$, since their positions are zero
in $y$. The two lists are independent because the
latter vanishes on the unit positions. Their total
size is $r+(L-r)=L$.

At level $j$, the initial span depends on the first
$\min(j,r)$ selected positions. If this number is
less than $j$, they are all of $J$ and determine
the remaining parity basis. The possible unit subsets
are all independent with size at most $j$. We may
materialize the array for each such subset. The
initial spans descend by deleting the last unit if
all directions are units, or by retaining the unit
list and removing the last parity direction. As in
layouts.md, $P$ has no coordinate unit, so the unit
positions of any span are exactly its selected units.
This makes the predecessor unique whenever a
descendant array is shared.

## Fixed wide layouts and shared radix fields

Write $K_j$ for the number of independent subsets of
at most $j$ evaluations. It can be counted by visiting
the subsets in increasing order and keeping each
extension only when its evaluation increases binary
rank. Here $K$, the total coordinate count, is 32,
and all counts and operations are constant in $n$.
Replace the preceding dense state formula for a
radix schedule $(k_j)$ by
\[
                 \frac{M}{512}
                     \sum_{j=0}^9 k_j K_j\, 2^{9-j}.
\]
The flat case is the schedule with only $k_9$
positive. Since $K_j\le\sum_{i\le j}\binom{32}{i}$,
every preceding schedule now uses no more state.
It uses strictly less whenever it has a positive
field at a level $j\ge4$. Indeed, choose independent
$a,b\in\mathbb F_{32}$ such that all three quadratic
polar forms vanish at $(a,b)$. For nonzero $a$,
the common kernel for $b$ has dimension at least
two, and contains $a$, so such a $b$ exists. The
four points $0,a,b,a+b$ form a dependent set of
evaluation columns, by summing the constant,
linear and quadratic evaluations. They were counted
by the old dense formula. All four preceding schedules
have a positive field at level at least four.

Also allow the following shared low-field schedules,
choosing the smallest exact stored length among them
and the previous schedule after orientation filtering.
The expressions in each row are $(k_0,\ldots,k_9)$
and $(Q_0,\ldots,Q_9)$ for the same recurrence as
layouts.md. Every $Q_9=1$ and the weighted widths
$\sum_j 2^{9-j}k_j$ equal the fixed chunk length.

| Alphabet size | Low widths | High alphabets | Chunk bits |
|---:|:---|:---|---:|
| 3 | \(0,0,0,2,13,11,8,7,0,0\) | \(3,9,81,1641,329,53,11,1,1,1\) | 812 |
| 5 | \(0,0,0,9,8,16,7,7,1,15\) | \(5,25,625,763,2275,79,49,19,181,1\) | 1189 |
| 9 | \(0,0,2,13,11,8,7,0,0,0\) | \(9,81,1641,329,53,11,1,1,1,1\) | 1624 |
| 33 | \(0,0,0,0,0,156,0,0,0,87\) | \(33,33^2,33^4,33^8,33^{16},43,43^2,43^4,43^8,1\) | 2583 |

The table uses exact integer division and can be
checked without an optimization search. It is only
a set of admissible schedules. Every query's number
of inspected residues and direct bits is unchanged.
For illustration the cumulative ranks at 32 positions
are
\[
 (K_0,\ldots,K_9)=
 (1,33,529,5489,41329,239345,1096817,3987569,
                      11114609,21297265).
\]
At alphabet size five, the displayed schedule and
rank filter together replace $883529689 M/512$
bits by $589776085 M/512$. At alphabet size three,
the corresponding counts are $1089384652 M/512$
and $241868396 M/512$. At alphabet sizes nine
and 33 the revised upper counts are respectively
$111307992 M/512$ and $2450267175 M/512$.
These finite factors
are illustrative and the resource proof relies
on the uniform rank argument.

## Guarded application to the compact layout

For a selected sparse adaptive compact layout of
dimension $d\le5$, use the same candidate orientation
rule at its designated support. Test this alternative
only at a full component or at a padded component
satisfying the highest-column and size conditions
of compact-order.md. All raw bits and addresses,
the fallback threshold, and selector slots are
unchanged.

Its exact sparse layout test uses a new coordinate
subcube for each candidate level-$j$ unit list.
Fix zeros at selected positions. For every other
designated coordinate before the last selected one,
fix a one if its evaluation is outside the span of
the selected evaluations strictly before it. At
later positions, apply that rule too when the list
length is below $j$; if the list length is $j$,
the later coordinates are unconstrained. An
evaluation in the earlier span has a free query
bit. All other physical coordinates remain free.
These constraints characterize the level-$j$
greedy prefix, since a zero outside that earlier
span would have been selected. They are a
coordinate subcube, so the same exact nonempty
orientation and retained coset rank tests apply.

The new arrays may have different sparse coset
counts, even after reducing the number of unit
subsets. Compare both exact lengths via the same
public suffix rank and choose the new layout only
if strictly shorter. Descendants of any retained
coset are still retained because the witness query
uses the corresponding predecessor orientation
and the entire parent coset is in its annihilator.
The mode selectors are rebuilt with the new
orientations, in unchanged slots. All chunk codes
and their upper lengths stay unchanged.

Each legal query outside $E$ at a power size can
realize arbitrary coset sums, since every coset has
at least two records. The same holds for at least
one legal translated query at any padded raw mask
under the guard: pick $y$ outside $E$ and outside
the logical highest-row kernel, as in compact-order.md.
This works whether the selected layout uses the
standard order or its triangular address order.
For either orientation rule one can realize the
worst compact mode length at a raw maximum.
Thus the two actual maxima for probes and all
message bits are equal before and after the
orientation trial, while admitted storage falls.
Full-support dummies give that comparison for
the whole plan.

For the illustrative compact layout of width 19
and dimension five in rates.md, the original
number of retained arrays' cosets at levels
three through five are
$5701471,5341455,3875693$. The revised counts
are $5701471,5263029,3533068$. Thus its state
decreases from $168469845$ to $162360437$ bits.
All trial comparisons and addresses are charged
using the fixed support, fixed dimension and
bounded-width suffix rank costs in layouts.md.
The declared probe and resource bounds apply
to the revised complete plan.
