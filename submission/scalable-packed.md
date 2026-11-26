# Fixed entropy-width fields with linear persistent state

For a component with physical address width $p$,
use the growing layouts below on eligible labels
from record-widths.md when $2p\ge\log_2 n$.
The other components retain the previous layouts.
Replace the older wide trials on a component
whenever at least one growing trial is available
at a qualifying width. For each such component
compare the eligible growing trials with the
same direct probe selector. Generate the growing
plans first without enumerating any legacy raw
offset list at a qualifying component. Only if
every growing trial is ineligible use legacy
planning for that component. The partition
portfolio of rates.md is unchanged. The finite
compact layouts are excluded from the growing
trials. All the indicated growing labels
eventually pass the public tests below, uniformly
at their permitted occupancies.

## Code with many raw batching directions

Let $M=2^p$, $H_p=\lceil\log_2p\rceil$,
$\lambda=\log_2(3/2)$, $L=24$ and $q=2^L$.
Let $K$ be the least integer with
$3^K\ge2^{K+L+30}$. Both $L$ and $K$ are
absolute constants. Use the layout when
$p\ge128$, $K\le p$, $d\ge K-L$ and $p-d\ge L$.
Retain the same exact spectral width test below.
All these conditions eventually hold.

Write $Z(x)=K-\mathrm{wt}(x)$ for the local
number of zero positions. For a parity space
$P$ of dimension $L$ define
\[
 \begin{split}
 F(P)&=2^{L-K}\sum_{\substack{x\in P^\perp\\
                \#\{j:x_j=0\}<L}}2^{-\mathrm{wt}(x)-Z(x)},\\
 F_*&=2^{-K}\sum_{\substack{x\in\mathbb F_2^K\\
                \#\{j:x_j=0\}<L}}2^{-\mathrm{wt}(x)-Z(x)}.
 \end{split}
\]
Also define the absolute parity moment
\[
             D(P)=\sum_{x\in P\setminus\{0\}}3^{-\mathrm{wt}(x)}.
\]
Select the first full-rank $L$ by $K$ generator
in binary order that satisfies both tests
\[
        F(P)\le 3F_*,\qquad
        D(P)\le 3\,2^L(2/3)^K .
\]
These are exact rational comparisons using
at most $2^K$ local words per generator.
Omit the trial if no such generator exists.
The construction costs
$2^{O(K^2)}\operatorname{poly}(p)$ bit work.

To prove existence, take a uniform
$L$-dimensional subspace of $\mathbb F_2^K$.
For any nonzero $x$, its probability of
belonging to $P^\perp$ is
$(2^{K-L}-1)/(2^K-1)<2^{-L}$ by symmetry
and counting nonzero elements. The restricted
sums exclude $x=0$. Thus
$\mathbb E[F(P)]\le F_*$.
A nonzero word belongs to $P$ with
probability $(2^L-1)/(2^K-1)<2^{L-K}$,
so
\[
 \mathbb E[D(P)]\le 2^{L-K}((4/3)^K-1)
                   <2^L(2/3)^K .
\]
By Markov, each test fails with probability
at most one third, so some space passes
both. Every chosen generator and test is
public and independent of the database.

Prescribe the first $K$ generator columns of the
puncture code as a fixed generator onto $P^\perp$,
with zero rows up to message dimension $d$.
For message $v$, let $Z_v$ be the number
of zeros in its prescribed prefix. Call it
bad when $Z_v<L$. For the full code word
$c(v)$, let
\[
 \begin{split}
 A^-&=\sum_{v\ne0}2^{p-\mathrm{wt}(c(v))},\\
 B^-&=\sum_{v:\,Z_v<L,\;v\ne0}2^{p-\mathrm{wt}(c(v))-Z_v},\\
 A^+&=\sum_{v\ne0}2^{\mathrm{wt}(c(v))}.
 \end{split}
\]
Also use the pair intersection volume
\[
 D=\sum_{0<v<w}2^{p-\mathrm{wt}(c(v)\mathbin{\mathrm{OR}}c(w))}.
\]
Here $0<v<w$ orders distinct nonzero binary
messages, and the OR takes the union of
their codeword supports. This is the exact
sum of sizes of $E_v\cap E_w$ over pairs.
Use conditional expectation on the suffix
columns, with the objective
\[
          H(A^-+2^L B^-+W D)+A^+,\qquad
          H=2^{\lfloor(1-\theta)p/2\rfloor},\quad W=2^{\lfloor p/32\rfloor}.
\]
Evaluate all proposed columns' exact conditional
objectives together by the transforms below,
at $2^d\operatorname{poly}(p)$ bit work.
The unbiased remaining columns give the factors $3/4$ for
$2^{-\mathrm{wt}}$ and $3/2$ for $2^{\mathrm{wt}}$
per column. For distinct $v,w$ the bits from
one uniform column give an independent uniform
pair, because the two binary messages are
linearly independent. Thus the suffix factor
in $D$ per remaining column is
$1/4+(3/4)/2=5/8$.
Using only the bound one for each prefix factor,
the initial expectation is at most
\[
 2^p 2^{2d}(5/8)^{p-K}
   = O\bigl(2^{\gamma p}\operatorname{poly}(p)\bigr),
 \qquad \gamma=\log_2(5/3).
\]
Since $(5/3)^4<2^3$ and $2^{25}<3^{16}$,
$\gamma+1/32<\theta$, so the weighted
term $W D$ adds $o(2^{\theta p})$ to the
objective after division by $H$.
Integer comparison after clearing denominators
determines each selected column.

A uniform message with zero included projects
uniformly onto $P^\perp$. The expansion via
the parity characters of $P$ bounds each
ordinary local moment relative to its unbiased
value by $1+D(P)$. For the positive moment
take absolute values of its signed parity coefficients.
The choice of $L$ gives
\[
             2^L(2/3)^K\le 2^{-30},
             \qquad D(P)\le 3\cdot2^{-30}.
\]

For the bad negative moment the selected
space has $F(P)\le3F_*$. Under the
unconditioned negative-weight tilt, the
number of zeros is $Z\sim\operatorname{Bin}(K,2/3)$.
The extra factor of $2^{-Z}$ on the bad
event has expectation at most its
unrestricted mean $(2/3)^K$. Thus the
added weighted term $2^L B^-$ contributes
at most the fraction $3\cdot2^{-30}$
of the unbiased expected negative moment.
Dropping the zero message
only lowers these bounds. In particular
the selected code satisfies
\[
 A^-\le(1+6\cdot2^{-30}+o(1))2^d(3/2)^p,\quad
 B^-=O(2^{-L}2^d(3/2)^p),\quad
 A^+/M=O(M^{-(1-\theta)/2}),\quad D=O(2^{(\theta-1/32)p}).
\]
The $o(1)$ comes from the $A^+$ term
divided by $H$ and the weighted pair expectation,
both normalized by the unbiased negative moment.
It is uniform over the fixed trial labels since $d=(1-\theta)p+O(1)$ and
$H=2^{\lfloor(1-\theta)p/2\rfloor}$.
Also $6\cdot2^{-30}<10^{-7}$, leaving strict
slack for the same eventual $\kappa_0$.
At this $K$, the exponent $\lambda$ saturates
the packing rate allowed by a bounded ordinary
parity moment. In fact the zero word in the
negative-moment average on $P^\perp$ gives
$1+D(P)\ge 2^L(2/3)^K$, requiring
$L\le\lambda K+O(1)$ if the moment stays bounded.
Omit a trial failing $A^-<M$. This test eventually
passes and makes the code injective.

### Compute every suffix-column price by transforms

At each step write $w_v$ for the current
prefix weight of $c(v)$, based on all
fixed columns. Update this weight on
selecting the next column, by its scalar
product with $v$. Set
\[
  F_v=2^{p-w_v}\bigl(1+2^L\mathbf 1_{Z_v<L}2^{-Z_v}\bigr),
  \qquad G_v=2^{w_v}
  \quad(v\ne0),\qquad F_0=G_0=0.
\]
Use ordinary Walsh transforms on the
message cube, with $\widehat F(g)=
\sum_v F_v(-1)^{g\cdot v}$ and the same
convention for the other transforms below.
For a proposed column $g$, its fixed
factor for the negative term at $v$ is
$3/4+(-1)^{g\cdot v}/4$.
Its positive factor is
$3/2-(-1)^{g\cdot v}/2$.
Thus $\sum F_v$ and $\widehat F(g)$ give
the two parts of the conditional negative
term, including the truncated block-cost
moment, and $\sum G_v$ and $\widehat G(g)$
give the positive term. Multiply each by
the corresponding unbiased factor to the
power of the number of still unfixed columns
after this proposal.

For the pair term use the integer polynomials
\[
 A_v(z)=z^{w_v}\quad(v\ne0),\qquad A_0(z)=0,\qquad
 C_t(z)=A_t(z)\sum_u A_u(z)A_{u+t}(z).
\]
Compute the XOR convolution inside $C_t$
by one forward Walsh transform of the
polynomial array $A$, pointwise polynomial
squares, and an inverse transform.
All $C_t$ have degree at most $3p$.
In a nonzero summand, the three labels
$u,t,u+t$ are distinct and nonzero.
Their weights add to twice the size of
the union of supports of any two of them.
This follows at each fixed column because
the three bits sum to zero in $\mathbb F_2$;
either all vanish or exactly two are one.
In particular all nonzero monomials of $C_t$
have even exponent. Evaluating at $z=2^{-1/2}$
therefore uses only exact dyadic rationals.

Write $c_t=C_t(2^{-1/2})$. The current
sum of normalized pair weights is
$S=\tfrac12\sum_t c_t$. Each unordered pair
contributes its product weight twice in
this sum before division, once for either
first label. The weight sum of unordered
pairs whose label triple contains $t$ is
$J_t=\tfrac32 c_t$. Indeed each unordered
triple containing $t$ contributes twice
to $c_t$, while its three pairs have the
same weight. The proposed column factor for
the pair $(u,v)$ is
\[
 \frac{5+(-1)^{g\cdot u}+(-1)^{g\cdot v}
                  +(-1)^{g\cdot(u+v)}}{8}.
\]
It is one if both bits are zero and one
half otherwise. So the exact pair term for
proposal $g$ is
$2^p(5S+\widehat J(g))/8$ multiplied by
$(5/8)$ to the power of the number of
still unfixed suffix columns. This is the
same conditional objective as direct pair
enumeration, including every proposal and
the same deterministic tie-breaking.

The transforms have $O(d2^d)$ butterflies.
The coefficient degrees and integer bit
lengths in the polynomial transform and
pointwise squares are $O(p)$, since
$d=O(p)$ and the input coefficients are
zero or one. Multiplication and exact
inverse divisions by $2^d$ cost
$\operatorname{poly}(p)$ per polynomial.
All subsequent rational arithmetic can
clear denominators with $O(p)$ bits. Hence
the full code generation over all suffix
steps costs $2^d\operatorname{poly}(p)$
charged bit work, including explicit
addresses and the weight updates.
The same last polynomial convolution can
be performed on the completed code.
Its smallest degree with a nonzero
coefficient over all $C_t$ is twice
the minimum size of a pair's
union support. Find the smallest $t$ with
that degree and one partner by scanning
all other messages in increasing order.
This selects a maximum intersection and
can use the lexicographically first pair:
each optimal triple represents all
three of its pairs.

For a padded trial choose a pair $v_*,w_*$ of
distinct nonzero messages maximizing
$g=\dim(E_{v_*}\cap E_{w_*})$, with canonical
tie-breaking using the exact transformed
score above. The pair exists at eligible
large dimensions. If a generator column
is nonzero, exactly $2^{d-1}-1$ nonzero messages
have zero there. For a uniform unordered pair
of distinct nonzero messages, the probability
that both are zero at that column equals
\[
 \frac{(2^{d-1}-1)(2^{d-1}-2)}{(2^d-1)(2^d-2)}.
\]
The probability is one on a zero column.
Averaging over pairs and summing over columns
gives $g\ge p/5$ for all sufficiently large widths.

Construct $k=\lfloor(1-\theta)p/4\rfloor$ hash
rows by balanced-order.md on the suffix coordinates
beyond the first $K$. Require independent
restrictions on every $E_v$ and also on
$E_{v_*}\cap E_{w_*}$. In the conditional
failure sum add one contribution for this
additional coordinate subspace. It has at least
$g-K$ free suffix coordinates. Thus the initial
new-row failure sum at stage $j<k$ is bounded by
\[
 2^{K+j}\bigl(A^+/M+2^{-g}\bigr).
\]
Use the test $2^{K+k-1}(A^+/M+2^{-g})<1$ and
$k\ge1$. They eventually pass since $K=O(\log p)$,
$g\ge p/5$, and $A^+/M=O(M^{-(1-\theta)/2})$.
The stage computation and restriction rank tests
from balanced-order.md charge one additional
subspace. Complete the rows within the suffix
and keep the first $K$ low coordinates fixed
in the logical order. This gives the same exact
fiber sizes and occupancy upper $\rho$.
For a full physical cube use $J=I$ and $\rho=1$.

## Raw block layout and reply

For each prefix word $x\in P^\perp$, form the
axis set of its first $\min(Z(x),L)$ zero
coordinates. Build an array only for
each distinct set on this list. There are
at most $2^{K-L}$ arrays. Enumerate the
$2^{K-L}$ prefix words from the public
basis and deduplicate their axis masks.
Every code message has one of these
prefixes and selects its listed set.

Write $s=R b2^K+h$ with $0\le h<b2^K$.
For an axis set, store the first $R$
complete logical prefix cubes in order
of their suffix indices. Within a cube
order records first by the other low
axes and then by the selected axes.
The formula thus leaves all complete
prefix cubes at their original
logical starting bit offsets.
Store the last $h$ true bits once in
ordinary logical order in a common tail
used by all raw layouts. Neither the
raw arrays nor this shared tail contain
any padding. The exact raw data length
is $R b2^K$ times the number of arrays,
plus $h$.

For each nonzero code message, the raw role
returns the true bits of those records in $E_v+r$
whose offset belongs to no earlier message.
A given record appears at most once in a component reply.
Omit positions outside the real data,
which the client interprets as zero.
For message $v$ choose the first
$g_v=\min(Z_v,L)$ zero coordinates within
the prefix, with $g_v=0$ giving one record
per block. Enumerate
the affine cubes along these axes in the
Gray order of the remaining free coordinates
of $E_v+r$, followed by lexicographic lanes
on the chosen axes. Here the Gray order uses
the free bits of the unshifted offsets, and
the lexicographic order uses the actual
translated lane coordinates.
For each planned cube, maintain its logical
representative by $O(p)$ bit XOR updates
per Gray toggle. If its entire $K$-coordinate
prefix cube lies inside the real data, access
the $b2^{g_v}$ bits in one contiguous block,
charging its $O(p)$ address and payload bits.
If outside the data, append nothing.
At most one $K$-coordinate prefix cube meets
the cutoff per component. For a given
message, access its true bits in this
boundary cube individually from the common
tail, using the original logical low
coordinates and the public cutoff $h$.
There are at most $2^K$ such records,
including any partial last record. Keep
their output order in the orientation's
lane order specified above.

### Remove repeated offsets with a short marker list

For an offset $x$ let $\Delta(x)$ be the
nullity in message space of the equations
$v\cdot G_j=0$ for all $j$ in its support.
The witness count is $2^{\Delta(x)}-1$.
An offset produces discarded copies
only when $\Delta(x)\ge2$, in which case
the exact marker count there is
$2^{\Delta(x)}-2$. The offsets with
$\Delta(x)\ge2$ form a downset under
support inclusion, since deleting
equations cannot decrease nullity.

Enumerate that downset by starting at
the empty support and recursively adding
axes in increasing order, pruning any
addition whose nullity drops below two.
Every qualified support is reached once:
its unique increasing path consists of
subsets with at least its nullity.
Each visited node tries at most $p$
extensions, with polynomial work for
each binary rank test and address.
At a qualified node compute a nullspace
basis, enumerate its nonzero messages,
and emit $(v,x)$ for every message other
than the least one. The enumeration and
finding the least cost
$2^{\Delta(x)}\operatorname{poly}(p)$,
which is $O((2^{\Delta(x)}-2)\operatorname{poly}(p))$
for $\Delta(x)\ge2$. There are no repeated
markers from this generation.
If $J_*$ is the total exact marker count,
the full work is $O(J_*\operatorname{poly}(p))$.
The pair sum $D$ remains the proved upper
on $J_*$: at a point of multiplicity $m$
the number $m-1$ of discarded copies is
at most $\binom m2$. None of these steps
reads database bits.

Both the raw server and the client know $r$.
For each marker compute its index $u$ in the
message's nominal reply order by inverting
the Gray map on the unshifted free axes
and taking the translated lane bits, exactly
as in the affine map below. Translate the
offset to its logical record and determine
the number of real bits there using the
public component cutoff. Sort the resulting
records by $(v,u)$. In the raw scan, merge
with this list to process complete blocks.
For a full block with $m$ marks, read only
the contiguous runs between marked records,
using at most $m+1$ transfers, each charged
its full address and actual length. The
boundary block running order is unchanged
and marked records are skipped there too;
fully padded blocks read nothing. The
additional work is at most $O(p)$ per
ordinary block plus $J_*\operatorname{poly}(p)$,
using a sorted pointer rather than an
unaddressed membership operation on every lane.

The reply length equals the raw probe count
on every branch. For a full cube it is
exactly $b(A^--\#\mathrm{markers})=b|E|$,
counting the deduplicated unshifted marker list.

### Fine buckets for the preceding padded trial

The original $k$ high hash rows stay
at the front of the logical address
order. For a padded trial, use also
the first $k'=\lfloor p/2\rfloor$ high
rows of the completed invertible
map, with $Q'=2^{k'}$. These finer
rows do not need to have full
restriction rank on every offset
subspace. Let $b_j$ be the number
of distinct offsets of $E$ in
unshifted fine bucket $j$.

Compute the repeated bucket histogram
as follows. For each $E_v$, restrict
the fine projection to its free
coordinate axes and find a basis
for its image by elimination. If
the image rank is $r_v$, enumerate
its $2^{r_v}$ bucket values (for
example, by Gray steps). Add
$2^{\dim E_v-r_v}$ to each of those
values. The fiber count is uniform
on that image by rank-nullity.
Each iteration charges an addressed
counter increment. Finally subtract
one in the projected bucket of
every canonical marker from the
downset scan. The histogram now
contains the exact $b_j$.
Its computation takes
$O((2^{d+k'}+J_*)\operatorname{poly}(p))$
bit work, and uses only the public
code, address map and marker list.

Write $s=t b2^{p-k'}+h$ with
$0\le h<b2^{p-k'}$ and $t<Q'$.
For a raw mask whose fine high
value is $a$, let
$F(a)=\sum_{j<t}b_{j\mathbin{\rm XOR}a}$.
This gives the exact number of
unique offsets in all complete
logical buckets. Compute all $F(a)$
at once by integer XOR convolution
of the $b_j$ with the indicator
of $[0,t)$ on the $k'$-bit cube.
Two Walsh transforms, pointwise integer
multiplication and an inverse transform
with exact division by $Q'$ give
$O(2^{k'}\operatorname{poly}(p))$ bit work.
The lengths of the intermediate
integers and every full array
address are $O(p)$.
The per-high-mask raw upper is
\[
 g(a)=b F(a)+\min\{h,\ b\,b_{t\mathbin{\rm XOR}a}\}.
\]
The single-component direct raw price
is $\max_{0\le a<Q'} g(a)$. Keep the
public profile $g$ for the joint plan
comparison when two padded components
both use this growing fine layout.
If $h=0$ this is the exact worst
raw count. In general any $a$
occurs under some raw mask by
invertibility of the address map.
For each $a$, full buckets already
contribute $b F(a)$ for every
choice of its remaining mask
bits. The price therefore exceeds
the true worst raw count by at
most $b2^{p-k'}=O(\sqrt M)$.
At a full physical cube use $b|E|$.

This bound on the same layout
does not exceed the earlier coarse
one. Fix a fine mask value and
its induced $k$-bit coarse value.
All full coarse buckets are
exact sums of their fine bucket
counts. Within a partial coarse
bucket, the sum of complete fine
counts and the fine partial upper
is at most the original number of
true bits there, since complete
fine counts cannot exceed their
capacity. This sum is also at most
the full unique capacity of that
coarse bucket because all its
fine buckets are disjoint. It is
therefore at most the coarse
partial upper. The earlier strict
improvement over the repeated
volume bound remains in force
from the distinguished pair's
hash balance.

### Deep exact bucket counts and a small residual

Keep the previous padded trial and
include one further public layout trial
for the same code. Both trials start
the logical order with the same $k$
dense rows. Set $k_m=\lfloor23p/32\rfloor$
and $k_d=\max(k_m,p-d-2H_p)$.
For the extra layout, make the next
$k_d-k$ rows coordinate checks on
selected suffix axes. Complete with
suffix coordinate rows in increasing
order wherever rank increases, keeping
the first $K$ low axes fixed as before.
This changes the address map and is
a separate eligible choice.

### Sparse completion of the dense hash

Find $k$ pivot columns for the dense
rows within the suffix. Exclude those
columns and the $K$ prefix axes.
Of the resulting $R=p-K-k$ available
coordinates, choose $l=k_d-k$ to form
the set $I$. Exclude the new trial if
$l<0$ or $l>4R/5$. Both inequalities
eventually hold since $K=O(\log p)$,
$k=\lfloor(1-\theta)p/4\rfloor$, and
$k_d\le\theta p+O(1)$ with
$\theta<4/5$. Any such $I$ gives rows
independent jointly with the dense rows:
a linear combination of the dense rows
vanishing on their pivot columns must
be zero.

For every $v\ne0$, let $F_v$ be the
coordinates free in $E_v$. Find $I$
by minimizing conditional expectations
of
\[
       B(I)=\sum_{v\ne0}2^{|I\cap F_v|}
\]
under the uniform size-$l$ selection.
The conditional expectation considers
the axes in increasing order. Given a
partial selection, the contribution
for a message is its existing power
of two times the expected $2^j$ of a
hypergeometric integer $j$ counting
the free axes in the remaining subset.
Compute it by binomial coefficients,
including the cases with forced choices.
Each feasible outcome can be compared
using exact integers of polynomial bit
length in $p$. Choose one of least
expectation with fixed ties. This takes
$2^d\operatorname{poly}(p)$ bit work.

For an initial uniform fixed-size
subset and a fixed set of available
free axes $F$, expand $2^{|I\cap F|}$
as the sum of the indicators
$S\subseteq I$ for $S\subseteq F$.
The probability that $S$ is selected
is at most $(l/R)^{|S|}$ by sampling
without replacement. Thus the bound
is $(1+l/R)^{|F|}\le(9/5)^{|F|}$.
With $\beta=\log_2(9/5)<7/8$, the
power-mean inequality bounds the chosen
moment by
\[
 B(I)\le (2^d-1)^{1-\beta}(A^-)^\beta .
\]
Here the available free set is a subset
of all free axes and
$A^-=\sum_{v\ne0}2^{|F_v|}$.

### Exact deep histogram and price

Let $b_j$ be the number of distinct
offsets of $E$ in deep bucket $j$.
For each $E_v$, restrict the deep
projection to its free coordinate
axes and find a basis of its image
by elimination. If the rank is $r_v$,
enumerate the image by Gray steps.
Each increment to its histogram adds
$2^{\dim E_v-r_v}$, the uniform
fiber count by rank-nullity. Use a
running $O(p)$-bit Gray counter
and bucket coordinate. Finding the
next changed axis by a linear-size
Boolean priority encoder, reading its
$O(p)$-bit basis vector with its
full address, XORing that vector
into the running coordinate, and
incrementing the addressed big
counter cost $O(p)$ per image value.
The rank is at most $k+|I\cap F_v|$,
so the updates cost $O(p2^kB(I))$.
Indeed each deep projection is made
of the $k$ dense rows and the selected
coordinate checks.
The exponent of $2^k B(I)$ is at most
\[
 (5/4)(1-\theta)+(7/8)\lambda
       =3/8+\theta/2 <\theta,
\]
using $A^-=O(2^d(3/2)^p)$ and
$\theta>3/4$.
Basis calculations cost
$2^d\operatorname{poly}(p)$.
Finally subtract one in the projected
bucket of every canonical marker
from the downset scan. The histogram
now contains the exact $b_j$.

Put $Q=2^{k_d}$ and write
$s=t b2^{p-k_d}+h$ with
$0\le h<b2^{p-k_d}$. For a padded
trial $t<Q$. The deep profile is
\[
 g_d(a)=b\sum_{j<t} b_{j\mathbin{\rm XOR}a}
            +\min\{h,b b_{t\mathbin{\rm XOR}a}\}.
\]
The sum counts exactly all offsets in
the complete logical buckets. Compute
it at all $a$ by integer XOR convolution
of the histogram with the indicator
of $[0,t)$. Two Walsh transforms,
pointwise integer multiplication and
the inverse transform with exact
division by $Q$ suffice. All
intermediates and addresses use
$O(p)$ bits. Each Walsh butterfly
costs $O(p)$ with fully charged
addresses, so the transforms cost
$O(2^{k_d}p^2)$. Elementary
pointwise multiplication fits the
same upper. As $p-d=\theta p+O(1)$,
\[
  2^{k_d}p^2=O(2^{\theta p}),
]
using the $2H_p$ subtraction and
the strict exponent gap for $k_m$.

For fixed $a$, only the last bucket
is upper bounded. Its contribution
to this upper over the exact count
for every complete mask is at most
$b2^{p-k_d}$. Thus the single-component
upper $\max_a g_d(a)$ is exact at
aligned lengths. For all lengths
its additive error is
$O(M^{1-\theta}p^2)$ since
$k_d\ge p-d-2H_p$ and $d=(1-\theta)p+O(1)$.
Use $b|E|$ at a full physical cube.

The deep bound is pointwise at most
the bound calculated from any coarser
initial segment of the same projection.
Indeed, in the partial coarse bucket,
the complete deep counts and the one
partial deep upper sum to at most both
the coarse true capacity and the coarse
unique capacity. All complete coarse
buckets are exact sums of deep counts.
The earlier strict improvement over the
repeated-volume bound therefore stays
in force from the distinguished pair's
hash balance.

For a two-padded trial also form
$g_m(a)$ as the maximum of $g_d$
over the deep high values with
middle high value $a$.
One sequential pass with addressed
maxima costs $O(2^{k_d}p)$.
Use $g_m$ to select a public shift,
then evaluate that shift with
$g_d$ as in shared-queries.md.
This keeps one deep histogram and
does not materialize a second
histogram from the offset union.

### Exact prefix ranks in the shortened reply

For a fixed mask $r$ and message $v$, let $a_v$
be the dimension of $E_v$. View the ordered
record list of $E_v+r$ before clipping as
indexed by $u\in[0,2^{a_v})$. The high index
bits are the Gray counter for the free axes
outside the block, and the low $g_v$ bits
are the actual lane values. The physical
record address is an affine injection
of these binary bits because the Gray
mapping is linear and invertible, followed
by fixed lane placement and translation.
The logical address $P_v(u)$ remains an
affine injection after applying $J$.

For a chosen prefix $u<u_0$, count the full
real records by the simultaneous conditions
\[
                 u<u_0,\qquad P_v(u)<\lfloor s/b\rfloor .
\]
A binary integer below an interior cutoff
belongs to one of the disjoint prefix slices
associated to its set bits. For each set
bit of the cutoff, fix all higher bits to
the cutoff's higher bits and fix that bit
to zero. There are at most $p$ such slices.
A zero cutoff selects none, and a cutoff
equal to the whole cube selects it with
no constraints. The intersection of one
slice on $u$ and one on $P_v(u)$ gives an
affine linear system over $\mathbb F_2$ on
the bits of $u$. Count it by elimination,
getting zero if inconsistent and a power
of two from its nullity otherwise. Sum
over all slice pairs. If $s\bmod b>0$,
test the partial record by equality
$P_v(u)=\lfloor s/b\rfloor$ with the
same $u$ cutoff. Multiply the full count
by $b$ and add the partial bit count.
All systems and exact counts require
$\operatorname{poly}(p)$ charged work
per rank. From this count subtract the
real bit counts on markers with index
less than $u_0$ in the message. Compute
marker prefix sums once for the known mask
and use a binary search at each rank, at
$\operatorname{poly}(p)$ work including
addresses. This gives the exact rank
in the deduplicated shortened reply.

The client determines each message block
length this way with $u_0=2^{a_v}$ and keeps
their prefix sums. For each needed record
use its first witness. Given offset $x$,
the messages witnessing $x\in E_v$ are
exactly the nonzero solutions of
$v\cdot G_j=0$ at all coordinates $j$ with
$x_j=1$, where $G_j$ is the generator column.
Find the least nonzero solution in binary
integer order by trying its highest set bit
from low to high, fixing all higher bits to
zero. At the first feasible choice, fix each
remaining bit in decreasing significance
order to zero when feasible and one otherwise.
Each feasibility test uses binary elimination.
There are at most $2d$ tests on a system of
size $\operatorname{poly}(p)$, so this gives
the first witness in $\operatorname{poly}(p)$
work per requested record.
Invert the affine map for that
message by inverse Gray rank and lane rank.
Its prefix bit count inside the shortened block identifies the
record's true bits, and any absent padding
is reconstructed as zero. For $y\in E$ use
the first message witnessing membership.
The growing component lengths are functions
of the known public plan and client masks.
Parse concatenated replies in order, using
those lengths for growing components and the
existing self-delimiting fields for legacy
components. There are no new headers.
The $2^d\operatorname{poly}(p)$ witness,
rank and puncture access costs and the
$J_*\operatorname{poly}(p)$ marker work
fit the client bound below.

The raw server's bit work, apart from
uniform public plan generation, is
\[
 O\bigl(p2^{-L}A^-+p B^-+(2^d+J_*)\operatorname{poly}(p)\bigr).
\]
Indeed for $Z_v\ge L$ the number of block
addresses is $2^{-L}$ times its number of
records. Otherwise that number is
$2^{p-\mathrm{wt}(c(v))-Z_v}$, exactly its
summand in $B^-$. The polynomial term
covers boundary cubes and per-message
initialization. This work bound
includes recognizing empty and boundary
blocks and emitting all real replies.

## Walsh blocks

Use the independent-zero evaluation rule
of independent-orientations.md with parity
space $P$. It gives an $L$-dimensional
subspace of each queried annihilator.
There are at most $2^K$ possible spans,
since each is determined by a subset of
coordinate evaluations.
For each span, lay out all its affine chunks
of $q$ coefficients. Encode each full chunk
by the fixed-width radix code below
at radix $m_b=2^b+1$. The residues follow
the ordered basis lane order.

Fix and order the basis for each span and
use its pivot-zero representatives for the
affine chunks. A chunk basis lies inside
the fixed low prefix. The suffix-only $J$
sends physical frequencies to logical
frequencies by $J^{-T}$, preserving the
basis exactly. The physical query coset is
enumerated by Gray steps on a complement
to the chunk span in the query annihilator.
Each step can update the logical
representative and quotient index in
$O(p)$ bit work using precomputed columns.
Store fields consecutively with stride
$e_b=\lceil\log_2(m_b^q)\rceil$. A field encodes
the ordered residues $x_0,\ldots,x_{q-1}$ as
$\sum_{j=0}^{q-1}x_jm_b^j$ in exactly $e_b$ bits.
Decode by successive divisions by $m_b$.
All these integers have fixed width. Ordinary
integer arithmetic implements each operation
with an absolute bit-work bound, and there
are exactly $q$ digits. The constants may be
large, but all operations are uniform and
charged. Unused bit patterns are never sent.

Compute the global field address by multiplying
its quotient index by the fixed integer $e_b$.
The constant number of binary shifts and adds
on $O(p)$-bit indices costs $O(p)$ including
workspace transfers on packed words. Add the
public base and read the whole field. The client
advances its addressed reply cursor by the same
fixed stride, decodes the digits, and adds
each residue with the sign given by the physical
frequency dot target. Precompute the lane signs
once in $O(qp)=O(p)$ work and compute the
base phase in $O(p)$ bit work each chunk.
All captured signs implement the earlier
Walsh recovery identity. The total probe cost
on the nonempty branch is $(e_b/q)2^{p-d}$.
Every addressed transfer and phase calculation
is included in $O(p2^{p-d})$ online work.

## Charged setup and joint costs

The suffix-only address map preserves the
whole low prefix. Compute the packed logical
Walsh transform by batched-setup.md, without
the extra address permutation for a general $J$.
It takes $O(Mp/\log_2 p)$ charged bit work.
Each stored spectral orientation corresponds
to at most one of the $2^K$ mask prefixes.
Inside each logical prefix cube its layout
is the same fixed permutation into the affine
chunks followed by their fixed radix maps.
Scan the packed transform in aligned groups
of $\max(B_0,2^K)$ residues, where $B_0$ is the
packed input capacity in batched-setup.md.
For large $p$ this is $B_0$, so each group
comes from a single $O(p)$-bit accessed word.
For the finitely bounded smaller widths simply
read every packed word in the group. Process
one full prefix cube at a time in an addressed
local bank. With cube size fixed, applying its
permutation and codec costs $O(1)$ arithmetic
work plus $O(\log_2 p)$ local address and
buffer work per input residue. Stream all the
resulting fields in order into consecutive
$\Theta(p)$-bit packed writes, followed by
one partial write. Each write costs $O(p)$.
All orientations together cost
$O(M\log_2 p)$ for layout, since their number
is fixed. The output padding of the last
packed write is excluded from the layout:
write only its remaining number of bits.
The raw orientation permutations are fixed
within each full prefix cube as well. Apply
the same aligned scan to the true logical
raw input and retain its partial prefix cube
once as a common tail. There are at most
$2^{K-L}$ raw permutations. Each state
therefore has $O(M)$ persistent bits.
All transposition banks and transform tables
are temporary. The previous finite setups
are used below the packed transform's guard.

Public generation of the extra trial
costs at most
\[
 O(p2^kB(I)+2^{k_d}p^2)+
 (2^d+2^{O(K^2)}+J_*)\operatorname{poly}(p).
\]
Here $J_*\le D=O(2^{(\theta-1/32)p})$.
The sparse completion and histogram
have fixed exponent slack, and the
transform costs $O(M^\theta)$.
The previous fine trial still uses
the same $\lfloor p/2\rfloor$-row
completion and histogram rule,
at an additional
$O((2^{d+\lfloor p/2\rfloor}+J_*)\operatorname{poly}(p))$.
A full trial needs neither profile.
A padded component uses its applicable
raw price plus $(e_b/q)2^{p-d}$.
A full component uses the exact deduplicated
raw term plus the same spectral term.
The temporary marker and bucket memory is
charged to the time needed to write it and
is not retained in the server states.
A leading fixed prefix and any residual
mixed cut each use a bounded number of
trials per width, and the ordinary
residual power lengths decrease
geometrically. Larger components have
$p$ within constant factors of $\log_2 n$.
All remaining components of sizes at
most $O(\sqrt n)$ have subleading
legacy costs in aggregate. All tested
large layouts in the fixed phase table
eventually qualify at every indicated
size. The normalized raw and Walsh factors
are eventually below their new rational
bounds in the phase table at the end of
this proof. The real-length certificate
uses those bounds with the same partition
and endpoint argument.

With fixed $q$, raw and Walsh addressed
transfers and client parsing take $O(pM^\theta)$
on a growing component. The raw work bound
above uses the exact repeat markers, and includes
all addressed bits. Code generation, marker
processing and feasibility ranks remain
subleading. Summing geometrically gives total
server and client online work $O(n^\theta\log_2 n)$.
The smaller legacy components at most
$O(\sqrt n)$ have aggregate state and setup
$O(\sqrt n\operatorname{polylog}(n))$ before
grouping, and subleading online work. The full
merged parity tables, including any table
with $\Theta(n)$ stored bits, use $O(n)$ setup
and state by the packed scan in layouts.md.
Thus total setup is
$O(n\log_2 n/\log_2\log_2 n)$ asymptotically,
including the public planning, and each state
and their aggregate have $O(n)$ persistent bits.

## Exact communication relative to probes

A growing raw response sends each true bit
as probed. The growing Walsh response sends
each meaningful field bit as probed. The
legacy raw modes also send only the true
bits that they read, by the original
omitted-zero rule. The legacy fixed Walsh
modes send each read fixed field. In the
compact modes the two stored mode bits and
every adaptive test bit are sent along with
all of the probed fixed lower fields. A parity-table
component transmits its two probe bits.
A length-one component sends its raw bit
after one probe. No layout needs an extra data-memory
probe to determine response syntax, since
the address plans and ranks are public.

Thus on every branch of every selected
partition, the two downloads have combined
length equal to the combined bit probe count.
The upload width $2w(n)$ in shared-queries.md
is fixed by the selected public plan. Taking
the worst case on both quantities gives
\[
                   C(n)=T(n)+2w(n),\qquad
                   w(n)=O(\log_2 n).
\]

## Exact padded-scale constant

For $b=1,2,3,5$ choose the width ceilings
$W_b=1.5849626,2.3219282,3.1699251,5.0443942$
respectively. For $x>1$ write $z=(x-1)/(x+1)$ and
$L(x)=2\sum_{j=0}^{31}z^{2j+1}/(2j+1)$.
The integrated geometric series gives
\[
 L(x)<\ln x<L(x)+\frac{2z^{65}}{65(1-z^2)}.
\]
Use the upper at $x=(2^b+1)/2^b$ and
the lower at $x=2$. Exact cross multiplication
verifies $b+\ln((2^b+1)/2^b)/\ln2+1/q<W_b$
for the four labels. Hence $e_b/q<W_b$
even at this fixed field size, using
$\lceil x\rceil<x+1$.
Also the negative moment
factor is eventually bounded above by
$\kappa_0=10000001/10000000$.
These bounds are below the four
wide-4096.md constants and its moment
multiplier, respectively.

Using these rational widths in the
full-occupancy list of wide-4096.md
gives the following exact padded-phase
estimates. Let $v=z^2$. Insert the active
interior switches of the lower envelope
between $1$ and $4$. They come from
equating neighboring lines
$A\kappa_0+Bv$. At each endpoint and
switch, test the minimum of their
squared prices $(A\kappa_0+Bv)^2/(3v)$.
The right column is the least integer
strictly above $10^8$ times the square root.

| $v$ | Rounded numerator |
|---:|---:|
| $1$ | 249526653 |
| $10000001/7369656$ | 255285357 |
| $10000001/4239985$ | 253315116 |
| $4$ | 249526653 |

Each comparison follows by squaring the
rounded integer and clearing denominators.
On every intervening branch the price
is convex in $z$, so the joint padded
upper is strictly below $2.55286$ after
absorbing uniform vanishing terms.
The full-occupancy price also bounds
smaller occupancy for the same virtual
length because each branch increases
with occupancy and remains eligible.


## Rational occupancy lists for the joint certificate

Write $W_1,W_2,W_3,W_5$ for the four rational
width uppers above. Use the same eligible
labels as wide-4096.md with these widths
and the common multiplier $\kappa_0$.

| Occupancy upper | Ordered list $(A,B)$ |
|---|---|
| $U\le5/8$ | $(8/3,W_3/2),(32/9,W_5/4),(16/3,W_3/4)$ |
| $5/8<U\le3/4$ | $(8/3,W_3/2),(4,W_2/2),(16/3,W_3/4)$ |
| $3/4<U\le1$ | $(2,W_2),(3,W_1),(4,W_2/2),(6,W_1/2)$ |

In each row the consecutive equality switches
$(A_{i+1}-A_i)/(B_i-B_{i+1})$ are increasing
by rational cross multiplication. This
identifies the lower envelope of the lines
$A\kappa_0 U+Bv$. With these inputs the exact
joint certificate gives $2.85127n^\theta$
on the real-length scale.
