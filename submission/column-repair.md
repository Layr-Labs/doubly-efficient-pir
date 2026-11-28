# Batched one-column refinement of finite codes

Fixed extended geometry $h,d,c$. From conditional code with
$A<M$ and exact union, up to three best strict one-column improvements,
retaining $A<M$. Position/value ties. Low columns have last $d-c$
bits zero; high/canonical unrestricted.

## Replacement Walsh tables

Remove one column. On completed proper-span counts of $p-1$ columns
let $K$ be the total and $C_v$ the count at hyperplane $v^\perp$
(normal by elimination; zero at $v=0$ or absent). A proper span can
join $w$ except a hyperplane outside which $w$ lies; full stays full.
Thus
\[
 |E_w|=2K-\sum_{v:v\cdot w=1}C_v
      =2K-(\sum_v C_v-\widehat C(w))/2.
\]
With unnormalized binary Walsh, let $R_v$ be $2$ to the remaining
codeword zeros for $v\ne0$, and $R_0=0$. Join doubles the cube volume
iff $v\cdot w=0$: $A_w=(3\sum_v R_v+\widehat R(w))/2$.
Exact divisions certify both codes.
Try pair-column-repair.md too.

## Deletion census

Idempotent $P_c$ joins, sums and discards full spans.
$F=(I+P_c)f$ inverts $f=(I-P_c/2)F$ as $P_cF=2P_cf$.
Nonnegative integer counts, supported in $F$ by subset containment.
Append chosen columns after inversion; on cap overflow use old
guarded removal scan. Same trials/ties.

## Codimension layers

All layers only for chosen edits. Trials retain $K$ and codimensions
through four. A join drops codimension by $\le1$, so deletion through
$k$ needs input through $k+1$. $H_c$ counts hyperplanes without $c$;
$P_cF$ sums to $K-H_c$, deletion total $(K+H_c)/2$.

Single deletion: hyperplanes/total. Cache first removals by value
through three and total, second through two and total. Copy and
accumulate images in one pass, subtract. Selected full census old cap;
$p+O(1)$ cached tables.

Pair-sweep visits (layers, full, batched):
$(23,11,4,5)$: $(100613,110282,675438)$; $(26,14,6,6)$:
$(646863,799573,4960120)$. Exclude common census, scan and transforms.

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
Build once, cache first removals by value, repeat for pairs,
append selected edits. Each pass $2^d$ addressed updates in distinct
temporary tables, no new transform. Span caps/fallback independent.

At $(p,d)=(23,5)$ for 253 pairs, normal-column tests
$164703\to713$, butterflies $20240\to80$, extra updates $\le8832$.
At $(26,6)$ for 325 pairs, $491400\to1638$, $62400\to192$,
$\le22464$. Exclude candidate/raw counts.

## Selection and work

Compare at fixed $h$ after source, ties original then $(d,c)$.
Keep feedback, sorted distinct raw replies, masks and rank drop.
Counts use $O(p)$ bits. Trie, elimination, arithmetic, addresses and
transforms take $\operatorname{poly}(\ell)$ per entry:
$2^{3d}\operatorname{poly}(\ell)$ for all swaps, $d=\xi p+O(1)$, $3\xi<\theta$.

For $n=10^8$, $B=8$, prefix 49990, suffix 26,
$p=23,b=h=11,c=d=5$, first edit is position 16, $3\to18$.
Raw count $81268\to76918$, $A=86656$. New component bill
$11(76918+2^{18})+12\cdot2^{12}=3778834$.
Other codes fixed give 4360720 bits and old states. Spectral bill forces eventual loss.
