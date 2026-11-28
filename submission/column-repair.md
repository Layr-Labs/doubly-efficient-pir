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

## Codimension layers

Update all layers only for chosen edits. Trials keep total $K$
and layers through codimension four. A join lowers codimension
by at most one, so deletion output through $k$ needs input through
$k+1$. For $H_c$ counting hyperplanes without $c$, the sum of $P_cF$
is $K-H_c$, giving total $(K+H_c)/2$.

One deletion keeps hyperplanes and total. Cache first removals by
value through layer three plus total, then keep through layer two and total. Copy entries and accumulate images in one pass, then subtract images.
Update a selected edit's full census with the original cap.
Use $p+O(1)$ cached tables.

First pair-sweep visits (layers, full deletions, type-batched scans):
$(23,11,4,5)$: $(100613,110282,675438)$; $(26,14,6,6)$:
$(646863,799573,4960120)$. Exclude census, layer scan and transforms.

At $d=\xi p+O(1)$ use message blocks $d_j=\Theta(\log p)\ge12\log_2 p$.
Each contains two copies of each basis vector and of each of $d_j$
independent uniform columns; add $p-4d$ zero columns.
Expected local nonzero-normal inverse weights sum to at most
$(5/4)^{d_j}(5/8)^{d_j}=(25/32)^{d_j}$. Markov gives choices with
sum $\le2^{-d_j/4}$. Product of one plus the sums, minus one, is below
one, so $A<2^p$. Basis and distinct-column bounds give $2^d-1$ to
$2^{2d}$ spans; after one deletion a full basis remains. They split
into local spans. In codimension $\le4$ at most four blocks are deficient
with $\sum_{r=0}^4 2^{rd_j}$ choices each, so visits per deletion are
polynomial. Full guard and selected-edit work retain their bounds.

## Reuse the guard transform

Let $S$ be the cube-weight Walsh table (zero weight at normal zero).
Removing or adding $c$ multiplies weights by $(3-\chi_c)/4$ or
$(3+\chi_c)/2$, respectively. Thus updates at $u$ are
$(3S(u)-S(u+c))/4$ or $(3S(u)+S(u+c))/2$, exact divisions.
Build once per trial, cache first removals by value, repeat for pairs,
append for selected edits. Each pass has $2^d$ addressed updates
with distinct transient tables, without another transform.
Span caps and fallback are independent.

At $(p,d)=(23,5)$ for 253 pairs, normal-column tests
$164703\to713$, butterflies $20240\to80$, extra updates $\le8832$.
At $(26,6)$ for 325 pairs, $491400\to1638$, $62400\to192$,
$\le22464$. Candidate and raw-count work excluded.

## Selection and work

At fixed $h$, compare bills after source layout. Ties original then $(d,c)$.
Keep feedback.
Keep sorted distinct raw replies, masks and rank drop.
Counts use $O(p)$ bits. Trie, elimination, arithmetic, addresses and
transforms cost $\operatorname{poly}(\ell)$ per entry, giving
$2^{3d}\operatorname{poly}(\ell)$ for all swaps, $d=\xi p+O(1)$, $3\xi<\theta$.

For $n=10^8$, $B=8$, prefix 49990, suffix 26,
$p=23,b=h=11,c=d=5$, first edit is position 16, $3\to18$.
Raw count $81268\to76918$, $A=86656$. New component bill
$11(76918+2^{18})+12\cdot2^{12}=3778834$.
Other codes fixed give 4360720 bits and old states. Spectral bill forces eventual loss.
