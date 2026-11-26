# Shared lower radix chains for sparse compact layouts

For the selected sparse adaptive compact layout with
$p<128$ and $1\le d\le5$, keep every top
five-dimensional orientation and its exact sparse
cosets. This is a final public layout trial.
Use it only on full components or those satisfying
the padded simultaneous-maxima guard of compact-order.md.
The code, raw order, upload, and top orientation
assigned to each translated query stay fixed.

Enumerate all the top spaces $H$ of the selected rule
that pass its public nonempty rank pretest. For each
$H$, list its four-dimensional subspaces. Each is the
kernel of a nonzero linear functional in a canonical
basis of $H$. Repeatedly choose the four-dimensional
space contained in the largest number of currently
unassigned top spaces, breaking ties by increasing
integer encoding of its elements in the designated
support. Assign it to all those unassigned top spaces.
This yields a public four-dimensional child $W(H)$.

Apply the same rule to the selected distinct $W$
using their three-dimensional subspaces, giving
each such $W$ a child $V(W)$. All spaces stay on
the original fixed support, and every top chain
satisfies $V(W(H))\subset W(H)\subset H$. A
shared four-dimensional space has just one
lower child. Three- and four-dimensional arrays
can now be shared by different top orientations.

On each coset of $V$ order its eight Walsh residues
by their public address and pack in base five.
Store 11 low bits and pass high quotient in an
alphabet of size 191. On a coset of $W$ concatenate
the two child quotients in order of their canonical
representatives, in base 191. Store eight low bits
and pass the high quotient in an alphabet of size
143. At a top coset concatenate the two child
quotients in base 143, then use exactly the
old 12 lower bits and four top test bits.
The final high quotient has alphabet size five.
These are the same radix recurrences and counts
as in layouts.md. The earlier selectors can choose
the best of the same four modes using the newly
computed top test bits. Each reply has the earlier
upper for the same number of chunks.

## Exact low-array sparsity

For any selected low space $L$, let $\mathcal H_L$
be all top spaces assigned to a chain containing $L$.
Retain a pivot-zero representative $u$ of an $L$
coset if there exists $H\in\mathcal H_L$ and a query
in the corresponding public coordinate subcube
satisfying $u\in L_y^\perp$. As in the preceding
sparse test, a witness in $E$ may be retained and
does not invalidate the upper. All top queries
used by an active execution satisfy this test for
every required low coset. The witness for a parent
also retains every child coset since the parent
space is inside its annihilator and the assigned
chain contains the child.

To count and rank these cosets, fix the
representative bits $a$ on the designated support.
The pivot positions are on that support. Every
coordinate outside it is a free query position
in every top orientation. Let $S$ be the span
of the outside columns chosen by the other
representative bits. For each candidate top
orientation $H\in\mathcal H_L$, use its known
coordinate subcube. Write $w_H(a)$ for the sum
of the chosen fixed-one generator columns on
the support, and $F_H(a)$ for the span of the
chosen free columns on the support.
The representative is retained precisely if
\[
      w_H(a)\in F_H(a)+S
              \quad\text{for some }H\in\mathcal H_L .
\]
The right side is a public Boolean table
indexed by the support bits and one outside
span. It permits exact existence without
encoding any query witness or asking for
simultaneous satisfaction of several orientations.

The rank suffix recurrence carries the partial
support word and the span of outside selected
columns. Each processed bit sets one support
position or extends the span. Pivots force
zero. At the last position use the displayed
Boolean table. The state count is fixed since
the support and message dimension are bounded.
It therefore uses the same charged bit-order
counting and addressing as layouts.md. Its
root count is the exact sparse length. The
same recurrence can calculate the rank of any
representative used in a response. It does not
store a persistent directory. Correctness uses
the same high-to-low quotient inverse on the
assigned chain.

## Guard and finite storage comparisons

Choose the chain alternative only if the sum of
its exact 11-bit and eight-bit low arrays, 16-bit
top records and two-bit selector slots is smaller
than the preceding Walsh state. All data and
selector construction uses the assigned public
layout and costs the preceding bounds at bounded
$p$. The choice depends only on public parameters.
Positions reconstructed in each chunk are exactly
the same Walsh coset, with a new internal order.
At a guarded component, arbitrary coset sums are
attainable at a raw maximizing mask. Hence the
same quotient witness from compact-order.md proves
equality of both actual worst-case probe and total
message counts before and after the change. The
full-support dummy argument and the state guard
give the joint comparison over the complete plan.

At the width-19 dimension-five example the
preceding storage-tied trial replaces column 16
by 17 with the same $|E|=18820$ and raw volume.
The 338 top spaces choose 107 four-dimensional
and 54 three-dimensional spaces. The retained
coset counts from the suffix recurrence are
$(2820734,2431864,2657024)$ at levels three,
four and five. The state falls from 124120265
to 94006306 bits while keeping 75734 worst-case
probes and the same upload at $s=2^{20}$.

At $s=2^{23}$ after the storage-tied column
replacement, 338 top spaces select 108
four-dimensional and 55 three-dimensional
spaces. Their retained counts are
$(26725710,25272624,36119776)$. The state falls
from 1639830698 to 1082357262 bits while keeping
416308 worst-case probes and 44 upload bits.
Both numerical cases illustrate the public rule.
