# Batched one-column refinement of finite codes

Add companions to extended finite layouts, preserving sizes, widths,
prefix, suffix, $h$ and allowed $d,c$. Storage depends on $h$.

Start at the conditional-expectation code with $A<M$ and exact guarded
union. Up to three sweeps choose the minimum exact union among allowed
single replacements with $A<M$. Stop if no strict improvement.
Ties by position then replacement ordinal. Low columns keep their last
$d-c$ bits zero; other and canonical columns are unrestricted.
Thus rank restriction remains and the guard gives full rank.

## Walsh tables for replacements

Remove one position. On completed proper-span counts of $p-1$ columns,
let $K$ be their sum and $C_v$ the count at hyperplane $v^\perp$,
using its nonzero normal from elimination; $C_0$ and absent counts zero.
A proper span can add the new bit except if it is a hyperplane
not containing the new column $w$. Full spans stay full. Thus
\[
 |E_w|=2K-\sum_{v:v\cdot w=1}C_v
      =2K-(\sum_v C_v-\widehat C(w))/2 .
\]
Use unnormalized binary-ordinal Walsh signs. For repeated volume,
set $R_v$ to two raised to the remaining zero positions of codeword $v\ne0$, $R_0=0$.
Appending $w$ doubles it iff $v\cdot w=0$, so
$A_w=(3\sum_v R_v+\widehat R(w))/2$.
Both numerators are even. The two transforms certify every replacement.
All parties regenerate the public code for raw offsets and spectral subspace.
Also try pair-column-repair.md.

## Remove columns from one census

Let $P_c$ send each span to its join with $c$, sum equal destinations,
discard full spans. It is idempotent, so addition $F=(I+P_c)f$
inverts as $f=(I-P_c/2)F$ by $P_cF=2P_cf$.
Counts are exact nonnegative integers with support in the full census.
Append chosen columns to the inverse census or guarded removal scan.
When full census exceeds cap use old guarded scans. Otherwise any
removal fits by subset containment. Preserve trials and tie order.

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

Compare joint bills at fixed $h$: original wins ties, then $(d,c)$.
Place each repair after its source layout, keeping feedback.
Use sorted distinct raw replies, the original masks and rank drop.
Counts use $O(p)$ bits. Trie, elimination, arithmetic, addresses and
transforms cost $\operatorname{poly}(\ell)$ per entry, giving
$2^{3d}\operatorname{poly}(\ell)$ for all swaps, $d=\xi p+O(1)$, $3\xi<\theta$.

At $n=10^8$, $B=8$, prefix 49990, suffix 26, the first sweep at
$p=23,b=h=11,c=d=5$ changes position 16 from 3 to 18.
Raw count $81268\to76918$, $A=86656$. New component bill
$11(76918+2^{18})+12\cdot2^{12}=3778834$.
Other codes fixed give 4360720 bits with the old states.
Public minimum can improve it. Main wins eventually by the spectral lower bill.
