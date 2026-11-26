## 52. Retaining only relevant Walsh layouts and cosets

After choosing the Sections 1–51 plan, apply this
storage refinement within each executed nested layout
of Sections 48–49. Do not change any public plan
decision, code, query, chunk directions, stored radix
digits at retained slots, or online decoding order.
For a chosen layout coordinate set $I$, let $J$ be the
selected zero-coordinate unit set of a level-$j$
orientation $H_j$ from Section 48.

There is a simple public test for whether the orientation
can occur on a nonempty query. If $|J|<j$, then the zero
set on $I$ must equal $J$. If $|J|=j$, the first $j$
zeros on $I$ must be precisely $J$. In both cases the
masked point with zeros exactly at $J$ and all other
bits one has the largest possible support giving that
orientation. A point avoids $E$ exactly when the
generator columns on its support span the whole
message space. Therefore this orientation ever appears
in a nonempty reply if and only if the columns outside
$J$ span the message space. Every masked point can
occur at any fixed legal target by the uniform mask.
Omit an orientation if the test fails. Predecessors
of a retained orientation are retained, since a
single nonempty query realizes the entire chain.
If the columns outside $I$ already span the message
space, all orientations pass immediately.

There is a further uniform slot filter on components
with $p<128$ and $d\le5$. For a retained orientation,
write $Y$ for the set of all masked points inducing
it, including points that may lie in the raw union.
This is the coordinate subcube described by its
selected zero units. If $|J|<j$, bits in $J$ are
fixed zero, the other bits in $I$ fixed one, and
all bits outside $I$ free. If $|J|=j$, bits in $J$
are fixed zero, the other bits in $I$ up to the last
index in $J$ fixed one, and all remaining bits free.
For $j=0$ the orientation is universal and all bits
are free. Use increasing original coordinate
indices for the pivot order and the zero-set order.

At a possible coset representative $u$, set
\[
 w(u)=\sum_{\substack{i:\ y_i\text{ fixed one in }Y\\u_i=1}}g_i,
 \qquad
 S(u)=\operatorname{span}
       \{g_i:y_i\text{ free in }Y,\ u_i=1\},
\]
where $g_i\in\mathbb F_2^d$ is the public
generator column of coordinate $i$. Retain
this coset if and only if
\[
                         w(u)\in S(u).
\]
Indeed $u\in L_y^\perp$ asks for
$\sum_i u_i y_i g_i=0$ in $\mathbb F_2^d$,
and its solvability over $y\in Y$ is exactly
that span test. This may retain extra cosets
feasible only at $y\in E$. It retains every
coset needed at every nonempty query, which
is sufficient. A pivot-zero representative
is valid for the test because $H_j\subseteq
L_y^\perp$ for all $y\in Y$.

Every retained parent coset's two children
are also retained. In detail, a masked point
$y\in Y$ witnessing the parent's span test
also gives the correct child orientation
and annihilates all points in the parent
coset. It therefore witnesses each child's
span test. Even if this $y$ lies in $E$, the
child orientation passes the separate
orientation-only filter because some
nonempty query realizes the parent
orientation and hence its predecessor.
Thus setup can build all retained records
from their two available child quotients.

For a compact layout store its two-bit
mode entry only for $y\notin E$, in
numerical order. Its logical index is
$y-|\{x\in E:x<y\}|$. The sorted public
offset list is already computed, so its
rank requires only a binary search with
explicit comparisons. The nonempty branch
still reads and sends two mode bits; the
omitted ones were never probed. In setup
run the same mode transforms as before.
For a deleted top-level coset use zero
as its temporary short flag. No nonempty
query ever needs that flag, because the
coset fails the span test or its orientation
is unused. All counts for the actually
selected orientation at queries outside
$E$ remain exactly the same. The stored
selectors and all emitted radix bits for
every used query are therefore unchanged.

## 53. Public address ranks and exact finite bit accounting

Store the retained cosets of a level
orientation contiguously in numerical order
of their pivot-zero representatives. Its
array size and each address are computable
from the public code, without probes to an
address directory. At the small-width slot
filter, scan the bits of a representative
from highest to lowest. A state consists
of the span $S$ accumulated from chosen
free positions and the sum $w$ accumulated
from chosen fixed-one positions. A pivot
bit of $u$ has only the zero transition.
At a nonpivot bit, a zero leaves the state
unchanged, and a one either leaves it
unchanged, inserts its column in $S$, or
adds its column to $w$, in the three
possible statuses of the corresponding
$y$ bit. A dynamic program stores, for
each state and suffix, the number of
completions that finish with $w\in S$.
The empty suffix contributes zero or
one according to that test. At each
nonpivot bit the count is the sum of the
two transitions' counts, and at a pivot
use the zero transition's count alone.
The empty starting state gives the
array count. To compute the rank of
a retained word, visit the word's bits
in the same order and add the count
of the zero transition whenever the
actual bit is one.

For $d\le5$ the state space is an absolute
constant. Use canonical row-reduced
descriptions of subspaces of $\mathbb F_2^d$
and enumerate the finite subspaces and
message sums uniformly. Each integer
counter has $O(p)$ bits. An addressed
array count or rank, after forming
these public suffix tables, takes at
most $O(p^2)$ bit operations including
addresses. Prefix sums of the public
array counts identify each orientation's
base. These tables are generated by
each actor as needed, never charged
as unprobed persistent data. The number
of public orientations at each level
is already bounded by an absolute
constant. When only entire orientations
are deleted, ordinary ranks within
retained arrays apply. Computing the
public orientation rank tests and accumulated
array lengths then takes a fixed polynomial
in $\log_2 n$ bit operations even at
unbounded widths.

Setup and online processing charge the
slot rank work explicitly. At $p<128$ it
is at most a fixed constant times the
existing addressed scan costs. If a
component of that width sits in a
larger database with address width $m$,
its per-rank addressed work is $O(pm)$
and thus $O(m)$ with the fixed cap on $p$.
In setup one may enumerate all potential
slots, computing the same eligibility
predicate and writing only the retained
ones. At larger widths only entire
orientations are deleted, each retained
layout using its original fixed-width
addressing. It follows that uniform
setup remains $O(n\log_2 n)$ and each
online actor remains within $O(T(n)\log_2 n)$.
The compact selector rank lookup uses
$O((\log_2 n)^2)$ bit operations and
is absorbed by the same bound. The
same number of raw and Walsh data bits
are probed on every database and mask,
and the query and reply bits are unchanged.
Addresses are deterministic from the
same role-local data, so the complete
one-server privacy argument applies.
No new persistent directory is used.

For an exact example, take $n=2^{20}$,
so the selected compact nested layout
has $p=19,d=5$ and $M=2^{19}$. Section 44's
normal order first chooses the normal
represented by the integer 2, and the
original coordinate indices of its
nine retained layout positions are
$0,2,3,4,8,9,10,15,17$. The selected
generator columns are listed in that
section. To reproduce the slot counts,
compute the canonical nested basis and
pivot set for each indicated zero-unit
subset. Separate the nonpivot coordinates
according to the three statuses of $y$.
Let $A$ be the span of generator columns
in the fixed-one coordinates. As the
corresponding $u$ bits vary, their sum
ranges over $A$ with equal multiplicity.
For every subset of the free coordinates,
compute its span $S$ and include
$|A\cap S|$ such possible sums. Multiply
the sum over subsets by the common
fixed-one multiplicity and by the number
of choices of $u$ at fixed-zero
coordinates. This is the same exact
count as the suffix dynamic program.

The level-three, level-four, and level-five
retained array sizes summed over all their
orientations are respectively $5701471$,
$5341455$, and $3875693$ records. The
respective unfiltered counts were
$8519680$, $8388608$, and $6258688$.
There are $18820$ offsets in the raw
union, so the new Walsh length is
\[
  11(5701471)+8(5341455)+16(3875693)
          +2(524288-18820)=168469845
\]
bits, versus $262012928$ bits before
filtering. This saves $93543083$ persistent
Walsh bits at the same exact worst-case
$75734$ probes and unchanged worst-case
communication.
The raw length is still exactly $n$
bits. At every size the state bounds
are no larger and all six structured
envelopes and the $2.641N^\theta$ bound
continue to hold.
