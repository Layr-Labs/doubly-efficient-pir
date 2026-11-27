# Batched one-column refinement of finite codes

Add a refined companion to each eligible extended finite
layout of finite-layout.md. Keep its ordinary component
sizes, record widths, prefix, suffix and frequency block
widths. For every component and its fixed block width
$h$, try the same feasible dimensions $d$ and restricted
ranks $c$ as in the extended menu. Their exact stored
overhead depends only on $h$, so all those trials meet
the original storage bill if selected.

Start from the conditional-expectation code with
$A<M$ and exact guarded raw-union count.
Apply at most three sweeps of strict exact-union
improvement. Within one sweep find the minimum raw
union size among single allowed column replacements
that also satisfy $A<M$. Keep only a strict
improvement, breaking ties by column ordinal and
then replacement ordinal. If there is none, end
the sweeps. In a low column the permitted replacement
has its last $d-c$ bits zero. Outside the restricted
block any $d$-bit column is permitted. A canonical
trial has unrestricted columns. Thus the code keeps
the low-column rank restriction used to charge
spectral replies. The guard ensures full rank.

## Two Walsh transforms for all replacements

Fix a removed column position. Use the guarded
proper-span counts of the remaining $p-1$ columns.
Let $K$ be the sum of the completed proper-span
counts. For a nonzero dual vector $v$, let $C_v$
be the count of subsets with span exactly the
hyperplane $v^\perp$. Obtain its unique nonzero
normal by elimination, and use count zero for an
absent hyperplane and at $v=0$.

For a proposed new column $w$, each proper-span
subset can leave the new bit zero. It can also
use the new bit one while keeping a proper span,
except when the old span is a hyperplane and
$w$ lies outside it. Previously full spans
remain full. Thus the exact raw union size is
\[
 |E_w|=2K-\sum_{v:v\cdot w=1}C_v
      =2K-\frac{\sum_v C_v-\widehat C(w)}2 .
\]
Here the Walsh transform uses unnormalized signs
in ordinary binary ordinal order. Dividing the
displayed even numerator gives an integer count.
One Walsh transform gives all replacement volumes.

For the repeated-volume guard, let $R_v$ for
$v\ne0$ be two to the number of zero codeword
bits on the remaining columns, with $R_0=0$.
Adding $w$ multiplies its cube volume by two
when $v\cdot w=0$ and by one otherwise. Consequently
\[
             A_w=\frac{3\sum_v R_v+\widehat R(w)}2.
\]
A second Walsh transform checks every replacement
against the exact repeated-volume guard. The
client and both servers regenerate the same code
by public arithmetic and tie rules. The final
repaired code is used for both the raw offsets
and the spectral subspace.

The companion also considers the two-column trials in
pair-column-repair.md.

## Remove columns from one census

On proper-span count tables define $P_c$ by sending
each span $R$ to $R+\langle c\rangle$ and discarding
full spans. Sum counts at equal destinations. It is idempotent even on discarded updates. Adding this column maps $f$ to $(I+P_c)f$.
If the complete census $F$ is available, recover the
omitted-column census as $(I-P_c/2)F$, because
$P_cF=2P_cf$. The division is exact, and the result
has nonnegative counts. Every retained span occurs
already in $F$, because every subset avoiding the
removed column is a subset of the complete list.

After choosing an edit, add the new columns to its
full inverse table or its old removal-scan table.
Use the old guarded scans whenever the full census
is over cap. If it fits, all earlier removal scans
fit by subset containment. This preserves all trials
and tie order.

## Keep only the required codimensions

Update all layers only for a selected edit. For trial
counts retain the full total $K$ and the layers through
codimension four. A join lowers codimension by at most
one, so to obtain layers through $k$ after a deletion
only the input layers through $k+1$ are needed.
If $H_c$ is the count on hyperplanes not containing
$c$, then the sum of $P_c F$ is $K-H_c$.
The new total is exactly $(K+H_c)/2$.

For one deletion keep only the resulting hyperplanes
and the total. For two, cache the first omission by
column value with layers through three and its total,
then keep the layers through two and the new total.
These are exactly the data needed by both repair
formulas. Copy retained entries and accumulate images
in one addressed pass, then subtract on the image.
The full census for a selected edit and its next update
use the original cap. Transient caches have at most
$p+O(1)$ such tables.

At $(p,h,c,d)=(23,11,4,5)$ the first pair sweep visits
100613 entries, versus 110282 by full deletions and
675438 by fresh scans batched by type.
For $(26,14,6,6)$ these counts are 646863, 799573
and 4960120. The comparisons exclude the common
guard census, its one scan to index the layers,
and the unchanged candidate transforms.

A conditional family with $d=\xi p+O(1)$ splits its
message space into blocks of dimensions
$d_j=\Theta(\log p)\ge12\log_2 p$. In each block use
two copies of each basis vector and of each of $d_j$
independently sampled uniform columns. Fill the remaining
$p-4d$ positions with zeros. The expected inverse-power
weight sum for nonzero normals in a block is at most
$(25/32)^{d_j}$: basis choices contribute at most
$(5/4)^{d_j}$ and the random choices $(5/8)^{d_j}$.
Choose each block with sum at most $2^{-d_j/4}$ by
Markov's inequality. The product of one plus these
sums, minus one, is below one, giving $A<2^p$.

There are between $2^d-1$ and $2^{2d}$ proper spans,
by the basis and by the number of distinct columns.
After one deletion a copy of each basis vector remains.
Each span is a direct sum of local spans. In codimension
at most four, at most four blocks are deficient, and
each has at most $\sum_{r=0}^4 2^{r d_j}$ possible
local spans. Thus each trial's layer visits drop from
exponential to polynomial in $p$ on this family.
This concerns the per-deletion census work on a fixed
code. The full guard and chosen edits still have
their earlier costs.

## Reuse the repeated-volume guard transform

Keep the full-list Walsh table $S$ of the nonzero-normal
cube weights, with zero weight for the zero normal.
Deleting $c$ multiplies the weights by $(3-\chi_c)/4$.
Adding $c$ multiplies them by $(3+\chi_c)/2$. Thus the
omitted table at $u$ is $(3S(u)-S(u+c))/4$, and the
appended table is $(3S(u)+S(u+c))/2$. Each division is
exact. The projected-span tests may use their usual cap
and fallback independently of this guard.

Build the initial $S$ once per repair trial. Cache each first deletion by column
value, do a second pass for each pair, and use those
tables in the prior candidate guard formulas. For a
chosen edit, update its removal table by the additions.
Each pass uses $2^d$ short addressed updates and
separate transient input and output. The repair guard
therefore needs no separate weight scan and butterfly
transform for every removed position or pair.

For $p=23,d=5$ with all 253 pairs tested, normal-column
tests go from 164703 to 713 and guard butterflies from
20240 to 80. The extra deletion updates use at most
8832 entries. For $p=26,d=6$ at 325 pairs the analogous
counts are 491400 to 1638, 62400 to 192, and at most
22464 new updates. Candidate and raw count work is excluded.

## Selection, work and finite witness

Compare joint bills at the same $h$. Ties favor
the original component, then increasing $(d,c)$. Add the repaired layout to the
public minimum, after the eligible layout from
which it was derived, leaving the original prefix
feedback rule in place. Raw replies have the same
distinct sorted format as the extended finite
layouts. Rank-drop recovery and mask marginals are unchanged.

Capped censuses use $O(p)$-bit counts. All trie,
elimination, arithmetic, address and transform work
is polynomial in $\ell$ per entry. Thus each component
costs $2^{3d}\operatorname{poly}(\ell)$ across swaps,
with $d=\xi p+O(1)$ and $3\xi<\theta$.

At $n=10^8$, use the eligible $B=8$ layout at
prefix 49990 with suffix 26. For $p=23,b=h=11,c=d=5$
the first sweep replaces position 16 from 3 to 18.
The raw count falls from 81268 to 76918 and $A=86656$.
Its new bill is $11(76918+2^{18})+12\cdot2^{12}=3778834$.
Keep the other codes to get 4360720 bits with the old
state lengths. The menu can choose cheaper trials.
The spectral lower bill still makes the main option
win eventually.
