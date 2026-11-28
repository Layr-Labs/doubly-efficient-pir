# Batched one-column refinement of finite codes

Add a companion to each eligible extended finite layout using its
component sizes, record widths, prefix, suffix and block widths $h$.
Try the same dimensions $d$ and ranks $c$. Overhead depends on $h$,
so storage is unchanged.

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
spectral replies. The guard gives full rank.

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

Also try pair-column-repair.md.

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

One deletion keeps hyperplanes and total. For pairs cache first
omissions by column value through codimension three plus total,
then keep layers through two and total. In one addressed pass
copy retained entries and accumulate images, then subtract images.
Update a selected edit's full census with the original cap.
Transient caches hold $p+O(1)$ tables.

First pair-sweep entry visits (layers, full deletions, type-batched
fresh scans): $(23,11,4,5)$ gives $(100613,110282,675438)$;
$(26,14,6,6)$ gives $(646863,799573,4960120)$.
Exclude common guard census, layer index scan and transforms.

For $d=\xi p+O(1)$ split message space into blocks
$d_j=\Theta(\log p)\ge12\log_2 p$. Use two copies of each
basis vector and each of $d_j$ independent uniform columns per
block, and $p-4d$ zeros. Expected nonzero-normal inverse-weight
sum per block is at most $(5/4)^{d_j}(5/8)^{d_j}=(25/32)^{d_j}$.
Markov gives choices $\le2^{-d_j/4}$. Product of one plus these
sums, minus one, is below one, so $A<2^p$.

The basis and distinct-column count bound proper spans between
$2^d-1$ and $2^{2d}$. One deletion leaves a full basis.
Spans are direct sums; at codimension at most four, at most four
blocks are deficient, with $\sum_{r=0}^4 2^{rd_j}$ choices each.
Per-deletion layer visits drop from exponential to polynomial.
Full guard and selected edit work retain their bounds.

## Reuse the repeated-volume guard transform

Keep the full-list Walsh table $S$ of the nonzero-normal
cube weights, with zero weight for the zero normal.
Deleting $c$ multiplies the weights by $(3-\chi_c)/4$.
Adding $c$ multiplies them by $(3+\chi_c)/2$. Thus the
omitted table at $u$ is $(3S(u)-S(u+c))/4$, and the
appended table is $(3S(u)+S(u+c))/2$. Each division is
exact. The projected-span tests may use their usual cap
and fallback independently of this guard.

Build $S$ once a trial. Cache first removals by column value.
For pairs apply another pass; for selected edits append the new
columns. Each pass takes $2^d$ short addressed updates with separate
input/output tables. Use the old candidate guard formulas without
a separate scan and transform per removal.

At $(p,d)=(23,5)$ for 253 pairs, normal-column tests
$164703\to713$, butterflies $20240\to80$, extra updates $\le8832$.
At $(26,6)$ for 325 pairs, $491400\to1638$, $62400\to192$,
$\le22464$. Candidate and raw-count work excluded.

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
