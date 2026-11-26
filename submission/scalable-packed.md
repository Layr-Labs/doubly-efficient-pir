# Growing packed blocks for online bit work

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

Let $M=2^p$ and $H_p=\lceil\log_2 p\rceil$.
Let $K$ be the least nonnegative integer with
$3^K\ge 2^{K+H_p+30}$, and put
\[
  \lambda=\log_2(3/2),\qquad
  L=\lfloor\lambda K\rfloor-30 .
\]
The minimum choice gives $L=H_p$, since
$\lambda(K-1)<H_p+30\le\lambda K<H_p+31$.
Use integer comparisons to compute these
parameters exactly. Thus $q=2^L$ is between
$p$ and $2p$, and $2^K=\Theta(p^{1/\lambda})$.

Use this layout when $p\ge128$, $L\ge24$,
$K\le p$, $d\ge K-L$, $p-d\ge L$,
$a\le L\le K$ and $2a>K$ for
$2^a=B_0$ the packed input capacity from
batched-setup.md, and when the exact
spectral width test below passes.
They eventually hold since
$a=\log_2p+O(1)$, $K=(\log_2 p)/\lambda+O(1)$,
and $\lambda>1/2$.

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
by the fixed-width streaming code below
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
Store the fields consecutively with exact
stride $e_b$. A packed table for a small
digit multiplication pays for the variable
stride. Let $w=\lceil\log_2(p+1)\rceil$ and
build the table on $(u,c)$ with
$0\le u<2^w$ and $0\le c<e_b$. Its entry
gives the low $w$ bits and the high carry
of $u e_b+c$. The carry is below $e_b$,
since $u e_b+c<2^w e_b$.
This table is constructed locally once
per component query in polynomial bit work,
independent of the database. Pad the carry
range and entry width to powers of two for
addressing. Its whole local workspace has
polynomially many bits in $p$. Each explicit
relative address and the transferred $O(w)$
bits therefore cost $O(\log p)$ bit work.
The padded slot address uses concatenation
of the digit and carry indices and shifting
by the slot size exponent.

Process the $O(p)$-bit chunk index in
$w$-bit digits from low to high, with
initial carry zero. Each step uses one
table transfer and forwards the new carry.
The input and product workspace is also
polynomial in $p$; charged transfers of
each digit and updates of their local
addresses cost $O(\log p)$. After the final
carry, the product is $e_b$ times the
chunk index, using $O(p)$ total bit work.
Add the public array base with an $O(p)$-bit
addition. The fixed codec uses one persistent
transfer of exactly $e_b$ meaningful bits per
chunk. Both short-field codecs below
use the same stride at their stored mode.
A rotated field uses at most two transfers.
A shared product field uses at most nine
initial fragments plus eight single-bit reads.
The lookup table and local multiplication
workspace are temporary and do not contain
preprocessed database information.

The client maintains its running reply
offset. With the fixed codec it reads each
returned $e_b$-bit field in one addressed
packed transfer. With the short-field codec
it parses the mode and prefixes as below.
Both codecs then decode the streaming field
with fully charged local memory operations.

### Entropy-width streaming fields

Use the following normalization trial for a
$q$-residue field over the fixed alphabet
$m=m_b$. Keep the older field below as
a fallback whenever the public precision guard fails. Write
\[
 V=m^q,\quad e=\lceil\log_2 V\rceil,\quad
 \Delta=2^e-V,\quad
 H=\max\left(p^2,\left\lceil
                12(q+1)V/\Delta
               \right\rceil\right).
\]
These are public exact integer computations
with $O(p)$-bit data. All alphabets are odd,
$q$ is an even power of two, and $e\ge3$
at the eligible widths. Thus
$V\equiv1\bmod 8$ and $\Delta\equiv7\bmod8$,
so $\Delta\ge7$.

Use the earlier group size $h$ and let
$\ell=h+\min\{j\ge0:m^j\ge H\}$.
Put $F=m^\ell$. Enable this trial if
$H\le p^4$ and $\ell\le q$.
Check $H\le p^4$ before generating any
of this trial's tables. Otherwise use
the earlier fixed-width field. Seed the state with $F+a_0$,
where $a_0$ is the base-$m$ word of the
last $\ell$ residues. Group the first
$q-\ell$ residues in order into groups of
$h$ and a final shorter group if needed.
For the remaining groups in reverse order,
use exactly the normalization recurrence
below with group radix $B=m^r$ for the
current width $r$. Now $B$ divides $F$
and $F/B\ge H$ for every group.
The same inversion holds for every
state in $[F,2F)$.

Use one binary integer for all the emitted
bits and the final normalized state $x$.
If their total emission length is $s_0$,
let $R$ have those stack bits in decoder
order, most significant first, including
any leading zero bits in the fixed
$s_0$-bit representation. Define
$Z=2^{s_0}x+R$.
The encoder forms $R$ by writing each
removed word at the next available low
integer bit position in emission order.
Append $x$ above the last such word.

For one step, write its prior state as
$2^t x'+u$, $0\le u<2^t$. The next state is
$Bx'+a$, $0\le a<B$. Its growth after
the bit emission, divided by $B$, is
\[
 \frac{2^t(Bx'+a)}{B(2^t x'+u)}
   =\frac{1+a/(Bx')}{1+u/(2^t x')}.
\]
This is between $(1+1/H)^{-1}$ and
$1+1/H$, since $x'\ge F/B\ge H$.
The ratios telescope. The seeded
state divided by $F$ is in $[1,2)$.
Adding $R$ to $2^{s_0}x$ increases
it by a factor below $1+1/x\le1+1/H$.
There are at most $q$ group factors
and one extra stack factor. As
$(q+1)/H\le1/2$ at the admitted $p$,
the binomial expansion bounded by a
geometric series gives
$(1+1/H)^{q+1}\le1+2(q+1)/H$.
Set $\epsilon=2(q+1)/H$. Therefore
\[
 V(1-\epsilon)\le Z<2V(1+\epsilon).
\]
The public interval
$[A_0,A_1)=[\lfloor V(1-\epsilon)\rfloor,
\lceil 2V(1+\epsilon)\rceil)$ has
integer width at most
$V(1+3\epsilon)+2\le V+\Delta/2+2
\le2^e$, by the choice of $H$ and $\Delta$.
Store exactly $e$ bits for $Z-A_0$.
No length or state header is read from
persistent memory. This width equals the
information minimum for a fixed-length
representation of every list of $q$
residues.

For decoding, add $A_0$ and find the
unique $s_0\ge0$ for which
$F2^{s_0}\le Z<2F2^{s_0}$.
If $j$ is the highest set position of
$Z$ and $f$ that of $F$, first try
$j-f$ and decrease by one if the
resulting high part is below $F$.
Then $x=Z\mathbin{\rm div}2^{s_0}$.
Decode the public group lengths in order
from the stack below $x$. Each inverse
step recovers the next residue group and
the preceding state. After the last one,
subtract $F$ to recover $a_0$ and read
its last $\ell$ residues. The seed and
group residues also admit the same
signed-sum tables as in the older field.

### Charged operations and admissibility

The guard $H\le p^4$ proves that
$\ell=O(\log p)$ and $F=p^{O(1)}$ on
every enabled trial. These bounds follow
directly from the stated integer choice
of seed length and $h=O(\log p)$.
The computations of $V$, $\Delta$, $H$ and
the guard use $O(p)$-bit integers and
polynomial bit work before any trial table
is generated. The earlier fixed-width
field is used when the test fails, even
at arbitrarily large widths. Its stride
over $q$ still tends to $\log_2 m$.
Every shorter-field option using the
entropy interval also requires this guard.

Each local group width, residue digit
conversion, state coordinate and group
lookahead has $O(\log p)$ bits. Use the
earlier charged group tables for the
full and shorter radix, plus a table
mapping the $\ell$ seed digits to $a_0$
and one mapping $(a_0,\text{seed signs})$
to the signed residue sum. Their entries
and addresses use $O(\log p)$ bits and
their uniform generation costs
$\operatorname{poly}(p)$. Use packed
local words with a fixed power-of-two
width at least the local group and state
widths and of order $\log p$. A local
word address, carry, or data transfer
then costs $O(\log p)$. Generate local
splice tables for a window or insertion
of one local word. A key includes the
bounded adjacent words, the within-word
offset, the window length and, for
insertion, the replacement bits.
An entry returns the extracted word
or the updated adjacent words.
Use these tables also for sign windows
and partial words with public zero fill.
Each key and result use $O(\log p)$
bits, so the tables have polynomial
size and can be generated by explicit
index and bit loops. Charged lookahead,
window and emission steps cost
$O(\log p)$ and there are
$O(q/\log p)$ groups.

Constructing or scanning the complete
field costs $O(p)$ by sequential
packed local words. Allocate $e+2$
bits before the translation since
$Z<2V(1+\epsilon)<4V$. Add or subtract
$A_0$ by one carry scan. Find the
highest set bit by scanning words
from the high end for the first
nonzero word, then find its high bit
by a linear-size Boolean priority
encoder. Compare and extract only the
$O(\log p)$-bit window for each of
the at most two candidate shifts.
The rest of $Z$ remains in its
addressed buffer as the stack, so no
full-width variable shift is needed.
Reading or writing the full persistent
field and its explicit global address
costs $O(p)$. These operations keep
the setup and query costs in the same
bounds as the preceding codec.

At a growing label, use this field
whenever enabled, otherwise use the
older field. Its width $e_b=e$ is
smaller than the preceding width for
the same field parameters. Both codec
trials use the same exact width test
$e_b/q<W_b$, so any earlier eligible
growing label remains eligible.
The state and replies contain fixed
strides of exactly $e_b$ bits, and
low-order costs in the direct rate
certificate remain bounded by the
stated rational widths.

### Earlier fixed fields and the normalization recurrence

The recurrence in both trials is the equal-weight
case of range asymmetric numeral systems [Duda](https://arxiv.org/abs/1311.2540).
Let $h$ be the largest power of two at most
$\lfloor\log_2 p\rfloor$, so $h=\Theta(\log p)$
and $h$ divides $q$ at the eligible widths.
Group ordered residues into $h$ consecutive
base-$m_b$ digits, first digit least significant.
Each group is an integer $a$ from $0$ to $B-1$,
where $B=m_b^h$. Set $F=Bp^2$ and initialize
the encoder state at $F$.
For a normalized state $x\in[F,2F)$ and the
next group $a$ in reverse desired output
order, choose the least $t\ge0$ with
\[
        x'=\lfloor x/2^t\rfloor<2F/B .
\]
Emit the $t$ removed low bits and set
$y=Bx'+a$. The choice of $t$ gives
$x'\ge F/B$: for $t>0$ halve the first
previous value at least $2F/B$, and
for $t=0$ use $x\ge F$.
Because $F/B$ is integral, $F\le y<2F$.

Write the emitted bits, most significant
first, by decrementing the pointer into
a fixed stack and making one packed write.
This puts the last emitter's word first
in the occupied stack. Decode from $y$
by obtaining $a=y\bmod B$ and
$x'=\lfloor y/B\rfloor$. Append bits
from the stack from left to right until
the state reaches $F$. The first crossing
recovers exactly $x$. Before the final
appended bit every truncated value is
below $F$ because $x<2F$, and no bits
are appended if $t=0$. The groups
are therefore recovered in increasing
desired output order.

For the fixed length, write
$x=2^t x'+s$ with $0\le s<2^t$.
Then
\[
 t+\log_2 y-\log_2 x
   =\log_2 B+\log_2(1+a/(Bx'))
                -\log_2(1+s/(2^t x')) .
\]
Both logarithmic corrections lie between
zero and $2/p^2$ because $x'\ge p^2$.
Their difference has absolute value at
most $2/p^2$. Summing over $q/h$ groups,
the logarithms of the normalized
states telescope with difference below one.
Since $q<2p$, the total bit count is
below $q\log_2 m_b+1+4/p$.
Use a stack of
$B_{\rm stk}=\lceil\log_2(m_b^q)\rceil+2$ bits
and leave its unused prefix zero.
Initialize the stack by packed local writes
of $O(\log p)$ bits, charging $O(p)$ bit
work in total per field.
Store the final normalized state and the
starting stack index in fixed-width
headers of $\lceil\log_2(2F)\rceil$ and
$\lceil\log_2(B_{\rm stk}+1)\rceil$ bits.
Compute all widths by integer powers and
bit lengths. The full addressed stride
$e_b$ is their sum with $B_{\rm stk}$.
Thus $e_b=q\log_2 m_b+O(\log p)$.
All headers and unused stack bits in
the field count as probes and reply bits.
Require the public exact inequality
$e_b/q<W_b$ for the rational width
$W_b$ stated below. It holds eventually.

Both encoder and decoder use uniformly
generated temporary tables at fixed $p,b$.
For the encoder, index by $(x,a)$ and return
$(y,t,\text{emitted bits})$. For the decoder,
index by $y$ and a packed lookahead of
$\lceil\log_2(2B)\rceil$ stack bits and
return $(a,t,x)$.
This lookahead suffices because
$x'\ge F/B$ and $x<2F$, so $2^t<2B$.
Pad the lookahead by public zeros when it
reaches the end of the field. In the encoder
use an additional table converting $h$
packed residue digits to $a$.
All these inputs and outputs have $O(\log p)$
bits and all tables have polynomial size in $p$.
Allocate padded power-of-two strides for
local index concatenation. Construct the
tables explicitly in polynomial bit work
per candidate or query as needed, by
integer arithmetic and finite loops.
Their data are independent of the database.
The field workspace is polynomial in $p$.
One group step charges $O(\log p)$ work
for all local table and packed stack addresses,
pointer changes, and data bits moved.
There are $q/h$ steps, with $O(q)$ total
charged bit work after the per-component
table generation.

The client precomputes once the $q$
sign bits for the ordered chunk basis and
its physical target. It reads these bits
and the whole returned field in two
addressed packed transfers per chunk.
For each decoded integer $a$, use a
public table keyed by $a$ and the packed
$h$ sign bits to sum its $h$ signed residues
modulo $m_b$. Its key and payload use
$O(\log p)$ bits, so table construction
is polynomial and the charged cost of
a group is $O(\log p)$. Apply the base
phase, computed in $O(p)$ bit work, and
accumulate the resulting ring sums.
All per-chunk work is $O(p)$.
The same puncture identity recovers
the desired record from those residues.

The fixed-codec spectral probe cost is
$(e_b/q)2^{p-d}$, and query bit work
for the Walsh role and client is
$O((p/q)2^{p-d})$, with all public
and polynomial initializations charged
separately.

## Short fields with stored query modes

For an eligible entropy-width field, use
the same public interval $[A_0,A_1)$
and let $D=A_1-A_0$ and $s_*=2^{e_b}-D$.
Here $D\ge m^q>2^{e_b-1}$ since all
residue lists encode injectively in it,
so $0\le s_*<D$. Let
$g=2^{p-d}/q$ be the number of requested
fields when the Walsh reply is nonempty.
Offer this extra codec if some
$j\in\{2,3,4\}$ satisfies $j s_*\ge D$
and $\lceil g/j\rceil>\lceil\log_2 j\rceil$.
Use the smallest such $j$. Keep the exact
single-codec path at every width.
The extra codec costs a constant factor
more Walsh state and adds the preprocessing
below. Only the selected state is built.

### Rotated codebook field syntax

At each orientation and field store $j$
versions of the same normalized integer
$z=Z-A_0\in[0,D)$. For mode
$i\in\{0,\ldots,j-1\}$ let
$u_i=(z-i s_*)\bmod D$.
If $u_i<s_*$, store $u_i$ in the
first $e_b-1$ bits, followed by one
unused zero. Otherwise store $u_i+s_*$
as a full $e_b$-bit integer, high bits
first. In the latter case the integer
is at least $2s_*$ and is at most
$D-1+s_*=2^{e_b}-1$, so its high
$e_b-1$ bits are at least $s_*$.
Thus the high prefix indicates whether
to request the final bit. It is part
of the ordinary stored field.

For every $z$, at least one $i$ is
short: the intervals of length $s_*$
beginning at $i s_*$ cover $[0,D)$
because $j s_*\ge D$.
For any Walsh query with $g$ fields,
the sum of the numbers of shorts over
all $j$ modes is therefore at least
$g$. At preprocessing, store for each
physical Walsh mask the least mode
that maximizes its short count.
The query first reads and sends that
mode in $d_*=\lceil\log_2 j\rceil$
bits and then reads only that mode's
field prefixes plus the last bit of
each long field. A Walsh mask in $E$
still has an empty reply and does not
read the mode table.

The resulting direct Walsh price is
\[
          g e_b-\lceil g/j\rceil+d_*,
\]
strictly below $g e_b$ on that trial.
Try this price in its public layout
comparison. The bound applies on each
database, whatever mode is stored.
For a fixed large component and layout
this also gives a strict reduction
in actual worst-case total probes:
choose a raw mask maximizing the
preceding raw count and a true
record target that makes its Walsh
mask outside $E$. Such a target
exists since at least $M/2$ true
records are available and $|E|<M/2$
eventually. In the earlier fixed
codec that simultaneously attains
the raw maximum and all $g e_b$
Walsh bits. The new maximum is
bounded by the same raw maximum
and the strictly lower expression.
The comparison does not require
one particular outer partition
to be selected at all sizes.

The client reads the mode, recognizes
short fields from their same addressed
prefixes, and recovers $u_i$ either
from the prefix or by subtracting
$s_*$ from the full integer.
Inverting the mode offset modulo
$D$ gives the $z$ for the earlier
entropy decoder. The mode offsets,
rank comparisons, and additions use
$O(p)$ bits and a bounded number of
charged carry scans and transfers.
The extra per-field cost is $O(p)$,
and the mode read and all masks use
$O(p)$ addressed work once. This keeps
both online-work bounds. The mode bits
and all actually probed field bits
are transmitted, so the reply length
still equals the actual probes.
The stored mode and all length branches
are deterministic functions of the
server's local mask and database state.
Nothing in the query encoding changes.

### One state copy with multiple erased tail bits

Also try entropy-width codebooks
whose modes share one stored field.
Use a nonempty tuple of at most eight
tail blocks of lengths $t_a=2^{r_a}-1$
with $r_a\ge2$. Require
$T_*=\sum_a t_a\le
\min(e_b,\lfloor\log_2 p\rfloor)$.
A block of length $t_a$ indexes its
coordinates by the nonzero vectors
of $\mathbb F_2^{r_a}$ in integer
order. Its syndrome is the sum of
the indices of its set bits. The
syndrome map has rank $r_a$ since
the indices include the coordinate
units. Require a nonzero syndrome
in every block. The number of
admitted tail words is
\[
 A=\prod_a(2^{t_a}-2^{t_a-r_a}).
\]
Use $j=\operatorname{lcm}_a(t_a)$
modes and require
$j\le\lfloor\log_2 p\rfloor$.
Write $\mu=\sum_a 1/t_a$.
A trial of this tuple is eligible if
$D\le A 2^{e_b-T_*}$ and
$\lceil g\mu\rceil>\lceil\log_2 j\rceil$.
All tests are exact integer or rational
comparisons. The number of possible
tuples is polynomial in $p$ because
there are at most eight blocks and
only lengths up to $\log_2 p$.
The one-block tuple, the fixed
entropy codec, and the rotated
trials remain eligible under their
earlier tests.

Divide the entropy-interval integer $z$
by $A$ with quotient $Q$ and remainder
$a$. Store $Q$ as the high $e_b-T_*$
bits and the $a$-th admitted tail
in increasing order as the low
$T_*$ bits. The guard ensures that
$Q$ fits. Public forward and inverse
tail tables have at most $2^{T_*}\le p$
indices and are constructed by
explicit enumeration of all tails
and their block syndromes.

A mode $i\in[0,j)$ omits the bit
at column $1+(i\bmod t_a)$ in
block $a$. The server starts by
reading the other bits of the
whole field in order, using at most
nine addressed intervals at its
fixed stride. Within each block,
the two candidate words differ by
toggling that nonzero column. If
one has zero syndrome, infer the
other word. If both are nonzero,
read and send the omitted bit.
Send the initial fragments in order,
then send the needed omitted bits in
block order. The client checks the
same condition, reconstructs the
full tail and looks up its rank $a$,
then recovers $z=QA+a$ for the
entropy decoder.

Each field saves a bit in a block
exactly when its syndrome equals
the omitted column. Among the $j$
modes each column occurs exactly
$j/t_a$ times in block $a$.
Thus the sum of savings over modes
for every field is exactly $j\mu$,
without an independence assumption
on its different block syndromes.
For a Walsh reply of $g$ fields
the stored maximizing mode has
savings at least $\lceil g\mu\rceil$.
Read and send only its
$d_*=\lceil\log_2 j\rceil$ bits
when the Walsh reply is nonempty.
The direct Walsh price is
\[
          g e_b-\lceil g\mu\rceil+d_* .
\]
Compare all these prices and keep a
least priced trial, preferring one
persistent field copy to rotated
copies on a tie. Use a fixed public
order for other ties.

In addition to the one-block savings,
two blocks of length three fit when
$D/2^{e_b}\le9/16$. Their common
three modes save at least
$\lceil2g/3\rceil-2$ net probes,
because $\mu=2/3$.
At sufficiently large $g$ this is
strictly greater than the previous
two-rotation saving $\lceil g/2\rceil-1$.
All other previous codebooks for the
same layout have a direct saving
at most $\lceil g/2\rceil-1$.
This is a comparison of certified
direct prices on the same layout.

For example the two length-three
blocks pass the capacity test at
$p=q=2^u$ for
$(b,u)=(1,548),(2,537),(3,547),(5,515)$.
In all four cases the fractional part
of $q\log_2(2^b+1)$ is in $(1/32,1/8)$,
verified by the same 340-term rational
logarithm computation described below.
Then $V/2^{e_b}<55/100$ by
$100^8<2^7 55^8$. The relative
gap ensures $H=p^2$ and
$D/V<1001/1000$, exactly as
in the next capacity comparison.
Their product is below $9/16$.
These comparisons are for the codec
guard at the indicated widths.

The extra trial can also pass the
capacity test where none of the
rotated modes does. For example, let
$p=q=2^u$ for the following pairs
$(b,u)$:
\[
           (1,579),\quad(2,534),
           \quad(3,578),\quad(5,513).
\]
At each pair the fractional part of
$q\log_2(2^b+1)$ lies strictly between
$3/4$ and $25/32$. To verify the
comparisons, use the positive
logarithm series at $2$ and at
$(2^b+1)/2^b$ from the width
certificate below with 340 terms
and the corresponding first-omitted
remainder bound. Multiply the two
ratio endpoints by $q$ and subtract
the integer part of the lower one.
Then $4/5<V/2^{e_b}<87/100$ by
$2\cdot 4^4<5^4$ and
$100^{32}<2^7 87^{32}$.
Here $H=p^2$ because
$\Delta/V>1/10$ and $p^2>120(q+1)$.
The integer interval proof gives
$D/V<1001/1000$. It follows that
$D/2^{e_b}$ is above $4/5$ and
below $7/8$. Thus the seven-mode
shared codebook fits the interval,
and none of the at most four
rotated modes covers it. These
are capacity comparisons for
the codec tests, independent
of outer layout selection.

Each field uses $O(p)$ addressed encode
and decode work. To compute the division
by $A$, scan the $O(p)$-bit input in
$w=\lceil\log_2(p+1)\rceil$-bit digits
from its high end. The recurrence
maps a remainder $c<A$ and next
digit $x$ to the quotient digit
and remainder of $2^w c+x$ modulo $A$.
For multiplication and addition
$QA+a$, scan in the other direction
using the analogue of the existing
stride table and initialize its
carry to $a$. Since $A<2^t\le p$,
both input and output in each table
have $O(\log p)$ bits. Generate these
tables by exact integer arithmetic;
the table sizes and generation work
are polynomial. An addressed table
transfer costs $O(\log p)$ per
digit. Tail arithmetic and each
adjacent-word splice are also
table lookups of that cost.
Read and send the mode index once
from a padded power-of-two stride
of $O(d_*)$ bits per mask, probing
only its $d_*$ significant bits.
The stride is computed by a fixed
shift with charged full addresses.
Every probed bit is transmitted.

### All query modes by Walsh and subset transforms

For a growing component and a fixed
prefix $\sigma\in\mathbb F_2^K$ of the
physical Walsh mask, the span $V_\sigma$
of the chosen orientation is determined
by $\sigma$. Fix a mode $i$. On each
coset of $V_\sigma$ define a flag $f_i$
equal to one if its field in mode $i$
is short, and zero otherwise. For the
shared field use instead the
integer number of block erasures
saved in that mode, at most eight. Regard
$f_i$ as an integer function on the
quotient by $V_\sigma$. Generate its
values during setup from the field's
integer or stored tail according to
the codec. A quotient
Walsh transform costs $O((M/q)p^2)$
bit operations: there are at most $p$
stages of $O(p)$-bit addressed
butterflies on $M/q$ flags.
A quotient character corresponding
to a frequency vector $\eta$ on the
original cube is indexed by its
evaluations on a public complement
basis, for $\eta\in V_\sigma^\perp$.

For any $y=(\sigma,\tau)$ and all
code messages $v$, the frequency
$y\odot c(v)$ annihilates $V_\sigma$.
The expression
\[
       2^{-d}\sum_{v\in\mathbb F_2^d}
               \widehat f_i(y\odot c(v))
\]
using this quotient Walsh transform
is exactly the number of field bits saved on the
Walsh query. Indeed, expand the
transform on the cosets. Averaging
the signs over messages gives one
precisely on those cosets in the
annihilator of $y\odot C$, and
zero on the others.

For each $v$, the summand as a function
of the suffix $\tau$ depends only on
the support $S_v$ of the suffix of
$c(v)$. Read its values on that small
cube from the transformed flags.
Perform the integer subset Möbius
transform on $S_v$ to turn these values
into coefficients $a_v(B)$, $B\subseteq S_v$,
so the summand at a suffix support
$X$ is $\sum_{B\subseteq X\cap S_v}a_v(B)$.
Accumulate $a_v(B)$ into a single
suffix array at subset $B$. The full
subset zeta transform of that array
gives the numerator for every
$\tau$ at once. Divide by $2^d$ and
compare the counts of the selected
codec's modes at each mask, using the
least maximizing mode for the table.
Reuse one suffix work array and retain
the best count and index so far.
All these transforms are integer
addition and subtraction. Intermediate
counts have $O(p)$ bits since each
transform and sum magnifies the
maximum by at most a constant number
of cube cardinalities. All memory
addresses and frequency-coordinate
calculations are explicitly charged.

The small-cube calculations of one
prefix cost $(1+A^+)\operatorname{poly}(p)$,
since $\sum_v2^{|S_v|}\le1+A^+$.
This is $o(M)$ by the positive
moment bound and fixed exponent gap.
Each final suffix transform costs
$O(M2^{-K}p^2)=O(Mp)$, and the
quotient Walsh transform costs
$O(Mp)$ because $q\ge p$. Reading
flag inputs in the quotient order
costs at most $O(p^2)$ per field
including conversion of public
basis coordinates, also $O(Mp)$.
There are $2^K$ possible prefixes
and $O(\log p)$ modes. Total
additional setup is $O(Mp2^K\log p)$.
With the shared field the persistent
mode array costs $O(M\log\log p)$
bits and there is one spectral copy.
With the rotated trial the mode
array costs $O(M)$ bits and there
are at most four spectral copies.
Both fit the previous persistent
state order. Temporary transform
arrays are released. In aggregate
the actual bound for preprocessing
is $O(n(\log_2 n)^{1+1/\lambda}\log_2\log_2 n)$.
For plans without either extra trial
the earlier setup bound still holds.

## Charged setup and joint costs

The suffix-only address map lets the
batched setup transform the logical vector
directly. There is no need for the
temporary frequency permutation used
by batched-setup.md for general $J$.
### Stream aligned intersections in a prefix cube

The following aligned scan uses the
common-subspace construction of the
probe-scale layout. Within a $K$-axis
prefix cube, each packed input word is
a coset of $U$, the coordinate subspace
on its first $a$ axes. For a raw orientation,
let $V$ span the first $a$ axes in the
final raw lane order, including representative
axes after the selected raw axes if needed.
Their cosets form contiguous words in the
ordinary raw layout. For a Walsh orientation
use $V$ equal to the $L$-dimensional chunk
span. Let $W=U\cap V$. Its dimension is
$t\ge 2a-K=(2-1/\lambda)\log_2p-O(1)$,
a positive multiple of $\log p$ eventually.

Choose a canonical echelon basis of $W$.
For Walsh chunks extend it to a basis of $V$
by vectors with zeros on the pivots of $W$.
Pivot-zero representatives for $V$ use
those pivot zeros as well. Within each
$U$ input word a fixed permutation arranges
the cosets of $W$ in its canonical lane order.
Realize this permutation by a table indexed
by the whole packed input word, with
input width at most $p/64$ bits. Construct
each entry explicitly in polynomial bit
work. The tables over all orientations
cost $2^{p/64}\operatorname{poly}(p)=o(M)$.
All input and table accesses charge their
$O(p)$ address and data widths.

Copy the permuted $W$ fields into a
local bank indexed by their pivot-zero
representatives in the current prefix cube.
The bank is polynomial in $p$ because
$2^K=\operatorname{poly}(p)$. Each local
field address and basis-coordinate
calculation uses $\operatorname{poly}(\log p)$
bit work. Its field contains $2^t$
residues, which absorbs that addressing
cost. For each $V$ coset collect its
$W$ fields in order. For the raw role,
a second fixed permutation table of
input width at most $p/64$ can restore
its original raw lane order and true
$b$-bit record width. Stop each orientation
after all whole true prefix cubes, and
store the true boundary tail once in
logical order, independently of orientations.
This yields the same exact raw slots.

For a Walsh coset, the $W$-first order
is the chosen basis lane order. Assemble
the $q$ residues in a packed local word,
then apply the streaming field encoder
above in $O(q)=O(p)$ charged work after
building its polynomial-size tables.
Write the field's full fixed width
at the running bit offset; advancing
that offset and addressing both cost
$O(p)$. Each ordinary $U$ word and
raw or Walsh output word uses $\Theta(p)$
bits, making this $O(M)$ total work for
one orientation, including the local
field payload and indexing work.
The number of spectral orientations
is at most $2^K$, and the number of
reachable raw orientations is at most
$2^{K-L}$. Temporary workspaces and
tables are released. The base materialized
setup and maximum persistent state
are $O(M2^K)$. The extra stored mode
uses the additional setup above. Raw state alone is
$O(M2^{K-L})$. The input transform
$O(Mp/\log p)$ and all charged temporary
table construction fit that setup upper.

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
A padded component adds its applicable
raw price to the applicable Walsh price.
A full component adds the exact deduplicated
raw term to its Walsh price. The stored
mode price is bounded by the fixed field
price $(e_b/q)2^{p-d}$.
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

With $q=\Theta(p)$, raw and Walsh addressed
transfers and client parsing take $O(M^\theta)$
on a growing component. Code generation,
marker processing and feasibility ranks are
strictly subleading. The geometric sum over
all selected components yields actual
$O(n^\theta)$ server and client work.
The geometric legacy contribution from
components at most $O(\sqrt n)$ is subleading.
For the same public choices the total setup
cost is
$O(n(\log_2 n)^{1+1/\lambda}\log_2\log_2 n)$,
including the eligible stored mode arrays.
The maximum persistent state is
$O(n(\log_2 n)^{1/\lambda})$, and the raw
role alone uses
$O(n(\log_2 n)^{1/\lambda-1})$ persistent bits.
The faster variant uses more setup and spectral
state than the shorter-prefix whole-radix
layout. Every actually read field or mode bit,
including any headers in the fallback
codec, is counted in exact probes and
communication.

## Exact communication relative to probes

A growing raw response sends each true bit
as probed. The growing Walsh response sends
each read mode and field bit as probed. The
legacy raw modes also send only the true
bits that they read, by the original
omitted-zero rule. The legacy fixed Walsh
modes send each read fixed field. In the
compact modes the two stored mode bits and
every adaptive test bit are sent along with
all of the probed fixed lower fields. A parity-table
component transmits its two probe bits.
A length-one component sends its raw bit
after one probe. The choice of which
field bits to read depends only on the
public plan, the local mask, and the
mode and prefixes already read and sent.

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
respectively. They are strictly larger than $\log_2(2^b+1)$.
For a rational $x>1$, set $z=(x-1)/(x+1)$
and $L(x)=2\sum_{j=0}^{31}z^{2j+1}/(2j+1)$.
Use
\[
 L(x)<\ln x<L(x)+\frac{2z^{65}}{65(1-z^2)}
\]
from the positive integrated geometric
series. In each case, use the upper at
$x=(2^b+1)/2^b$ and lower at $x=2$.
Exact cross multiplication verifies
the four strict inequalities.
They remain valid for the streaming layout
at eligible widths by the public width
test $e_b/q<W_b$. The test eventually
passes because both field widths divided
by $q$ converge to $\log_2(2^b+1)$.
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
