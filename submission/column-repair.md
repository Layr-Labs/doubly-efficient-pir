# Batched one-column refinement of finite codes

Add a refined companion to each eligible extended finite
layout of finite-layout.md. Keep its ordinary component
sizes, record widths, prefix, suffix and frequency block
widths. For every component and its fixed block width
$h$, try the same feasible dimensions $d$ and restricted
ranks $c$ as in the extended menu. Their exact stored
overhead depends only on $h$, so all those trials meet
the original storage bill if selected.

Start from the deterministic conditional-expectation
code for each trial. Require its original repeated
volume $A<M$ and a completed exact count of the raw
union under the guarded table in finite-layout.md.
A code failing either test adds no refined candidate.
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
spectral replies. The guard $A<M$ ensures full
generator row rank as before.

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
full spans. Sum counts at equal destinations. It is
idempotent, including when an update reaches full
rank. Adding this column maps $f$ to $(I+P_c)f$.
If the complete census $F$ is available, recover the
omitted-column census as $(I-P_c/2)F$, because
$P_cF=2P_cf$. The division is exact, and the result
has nonnegative counts. Every retained span occurs
already in $F$, because every subset avoiding the
removed column is a subset of the complete list.

Reuse the full table from the initial guard, or from
the preceding sweep. For the pair sweep cache the first
deletion by its column value and apply the rule again
for the second column. Drop zero counts after each pass.
After a chosen replacement use the saved or regenerated
removal table and add the new columns by the forward
recurrence. If the complete census exceeds the cap,
use the old guarded removal scans for that sweep.
The available complete census certifies that every
individual earlier removal scan would fit the cap, by
subset containment. Hence all candidate comparisons,
including ties and stopping, give exactly the old code.

Copy counts and accumulate their images in one pass,
charging span joins and addressed writes. Subtract in
one pass over the image entries. Extra
transient tables number at most $p+O(1)$ and each stays
under the same cap. At $(p,h,c,d)=(23,11,4,5)$ the first
pair sweep uses 110282 entry visits for deletions versus
675438 for fresh removal scans batched by type. For
$(26,14,6,6)$ the respective counts are 799573 and
4960120. These counts exclude the unchanged candidate
transforms and the guard census required by both methods.

## Selection, work and finite witness

Compare joint bills at the same $h$. Ties favor
the original component, then increasing $(d,c)$. Add the repaired layout to the
public minimum, after the eligible layout from
which it was derived, leaving the original prefix
feedback rule in place. Raw replies have the same
distinct sorted format as the extended finite
layouts. Rank-drop recovery and mask marginals are unchanged.

The removed-column table carries $O(p)$-bit counts
and is capped at $2^{3d}$ entries. Each addressed
lookup, insertion, elimination, weight calculation
and transform entry costs polynomial work in
$\ell$ using the same trie and integer transform
accounting as in finite-layout.md and proof.md.
All Walsh entries have $O(\ell)$ bits. At most a
polynomial number of positions and trial dimensions
are used and the sweep count is fixed. The total
new planning per tested component is therefore
$2^{3d}\operatorname{poly}(\ell)$, with
$d=\xi p+O(1)$. This is lower order in the claimed
resources by $3\xi<\theta$.

At $n=10^8$, use the eligible $B=8$ layout at
prefix 49990 with suffix 26. For $p=23,b=h=11,c=d=5$
the first sweep replaces position 16 from 3 to 18.
The raw count falls from 81268 to 76918 and $A=86656$.
Its new bill is $11(76918+2^{18})+12\cdot2^{12}=3778834$.
Keep the other codes to get 4360720 bits with the old
state lengths. The menu can choose cheaper trials.
The spectral lower bill still makes the main option
win eventually.
