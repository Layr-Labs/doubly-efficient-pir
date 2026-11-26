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

Let $M=2^p$,
$H_p=\lceil\log_2 p\rceil$, and choose
\[
 K=\left\lfloor\log_2(p/H_p)\right\rfloor,
 \qquad \lambda=\log_2(3/2),\quad L=\lfloor\lambda K\rfloor-30.
\]
Compute $H_p$ and $K$ by integer
comparisons with powers of two. Compute
$L+30$ as the largest integer $j\ge0$ with
$2^{K+j}\le3^K$, also by exact integer comparisons.
Use this layout when $p\ge128$, $L\ge24$,
$d\ge K-L$, $p-d\ge L$, and $K\le a$,
where $2^a=B_0$ is the packed input word
capacity in batched-setup.md. These tests
eventually pass because $2^K$ is of order
$p/\log p$, while $B_0$ is of order $p$.
Set $q=2^L=\Theta((p/\log p)^{\lambda})$.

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

From each pair $w<v$, enumerate the
offsets $x\in E_w\cap E_v$ by Gray order
on the free axes. Append the marker $(v,x)$.
Sort and deduplicate the at most $D$ markers.
An offset remains in the block for its least
witness and is marked for every later witness.
The enumeration, sorting and all explicit
marker addresses cost $D\operatorname{poly}(p)$
bit work including the pair planning, since
each pair contains the zero offset and
therefore contributes at least one to $D$.
No database bits are needed.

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
ordinary block plus $D\operatorname{poly}(p)$,
using a sorted pointer rather than an
unaddressed membership operation on every lane.

The reply length equals the raw probe count
on every branch. For a full cube it is
exactly $b(A^--\#\mathrm{markers})=b|E|$,
counting the deduplicated unshifted marker list.

### Price the deduplicated hash buckets

For a padded cube let $Q=2^k$. Each $E_v$ has
equal fibers in the high hash coordinates.
Thus each unshifted bucket contains exactly
$A^-/Q$ offsets with multiplicity before
deduplication. Count the discarded copies by
high hash value. Specifically $m_j$ is the
number of distinct markers $(v,x)$ for which
the $k$-bit high hash of $x$ is $j$.
These counts use only public information.
An offset with more than one earlier witness
is marked once within its own message. Hence
the exact number of offsets of $E$ in bucket
$j$ is $A^-/Q-m_j$.

Write $s=t b2^{p-k}+h$ with
$0\le h<b2^{p-k}$ and $0\le t<Q$.
The real data contain the first $t$ whole
buckets followed by $h$ true bits in bucket
$t$. For a high hash value $a$ of the raw
mask, the logical bucket $j$ uses offsets
from unshifted bucket $j\mathbin{\mathrm{XOR}}a$.
Its whole-bucket probe count is exactly
$b(A^-/Q-m_{j\mathbin{\mathrm{XOR}}a})$.
The residual bucket contains at most $h$
true bits and the number probed is also
at most $b(A^-/Q-m_{t\mathbin{\mathrm{XOR}}a})$.
Use the following direct raw upper:
\[
 R_{\rm raw}=\max_{0\le a<Q}
 \left[
 b\left(t A^-/Q-\sum_{j<t}m_{j\mathbin{\mathrm{XOR}}a}\right)+
 \min\{h,\ b(A^-/Q-m_{t\mathbin{\mathrm{XOR}}a})\}
 \right].
\]
For a bucket-aligned length, this is the
exact worst raw count. The high hash is
surjective; any value $a$ occurs in some
mask and no partial bucket needs bounding.
All costs to build the $m_j$ and evaluate
the maximum are $O((D+2^{2k})\operatorname{poly}(p))$
with fully charged arithmetic and addresses.

Every pair-intersection offset for the
chosen pair has a marker at its later
message. The imposed rank property gives
at least $2^{g-k}$ markers in each bucket.
Consequently the new bound subtracts at
least $b t 2^{g-k}$ from the old $b\rho A^-$
upper. It is strict whenever $t\ge1$,
which holds eventually because the real
occupancy is bounded below and $k$ grows.
This subtraction concerns the same code
and counted layout. The bound also credits
the exact number of true bits in the
residual bucket when that is smaller.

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
$D\operatorname{poly}(p)$ marker work
fit the client bound below.

The raw server's bit work, apart from
uniform public plan generation, is
\[
 O\bigl(p2^{-L}A^-+p B^-+(2^d+D)\operatorname{poly}(p)\bigr).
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
as one base-$m_b$ integer, where $m_b=2^b+1$:
visit residues in the ordered basis lane order,
using the first residue as the least significant
digit. Use exactly
\[
                  e_b=\lceil\log_2(m_b^q)\rceil
\]
bits per chunk, including leading zero bits
within this width. Compute $m_b^q$ and
its bit length by exact integer arithmetic,
with polynomial work in $p$, since $q=O(p)$.
This is the minimum fixed width permitting every
length-$q$ residue vector. For comparison with the
previous fields, $q$ is divisible by $2^{24}$ and
\[
 \lceil q\log_2 m_b\rceil
       \le (q/2^{24})\lceil 2^{24}\log_2 m_b\rceil .
\]
The per-coefficient width approaches $\log_2 m_b$
and is eventually strictly below the prior fixed
inner-field ratio. Indeed $m_b$ is odd and
greater than one, so $\log_2 m_b$ cannot equal
that dyadic ratio.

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
addition and make one persistent transfer
of exactly $e_b$ meaningful bits per chunk.
The lookup table and local multiplication
workspace are temporary and do not contain
preprocessed database information.

The client reads each returned $e_b$-bit
field in one addressed packed transfer,
maintaining its running reply offset by
addition. To decode the field, divide
recursively into lower and upper halves
of the base-$m_b$ digits. For each power
of two $t\le q$ with $t\ge2$, compute
$B_t=\lceil\log_2(m_b^t)\rceil$,
$V_t=m_b^{t/2}$, and
$R_t=\lfloor 2^{B_t}/V_t\rfloor$
once in polynomial work in $p$.
They are public integer constants for the
component size and radix. If $0\le x<m_b^t$,
first compute
\[
       u=\left\lfloor x R_t/2^{B_t}\right\rfloor .
\]
Since $0\le x/V_t-xR_t/2^{B_t}<1$,
$u$ is the true integer quotient or one
less. Compute $x-uV_t$, and if it is at
least $V_t$, subtract $V_t$ once and
add one to $u$. The resulting quotient
and remainder encode the upper and lower
$t/2$ digits. Recurse lower half first
to obtain the original order.

With $\mu=\log_2 3$, Karatsuba
multiplication on $O(t)$-bit integers
uses $O(t^\mu)$ elementary bit operations:
split each into two halves and compute
$u_0v_0$, $u_1v_1$, and
$(u_0-u_1)(v_0-v_1)$, keeping the signs
of the differences separately. Their
absolute values fit in a half. The middle
coefficient is the first two products
minus the third. Assemble the result
by linear-length shifts, additions and
subtractions. Padding the initial bit
length to a power of two changes
complexity by a constant factor.
The reciprocal step above uses two such
multiplications and linear work. In the
recursive digit split there are two
half-size blocks, giving
$O(q^\mu)$ elementary work before addressing.
A polynomial-size local workspace in $p$
suffices for all arrays and scratch.
Explicit indexing adds at most $O(\log p)$
per elementary operation. Since
$\mu<8/5$ by $3^5<2^8$ and
$\lambda=\mu-1<3/5$, we have
$\lambda\mu<24/25$. Thus
$O(q^\mu\log p)=o(p)$
at the chosen $q=O((p/\log p)^\lambda)$.

The client precomputes its $q$ sign bits
once for the ordered chunk basis and the
physical target, in polynomial work in
$p$. For each outer block it computes the
base sign in $O(p)$ work and reads the
$q$ sign bits in a charged packed transfer.
Streaming these signs and the decoded
residues and maintaining the signed ring
sum costs $O(q\log p)=o(p)$ with explicit
local addressing. All charged online
work per outer block, including its
reply and scratch transfers, is $O(p)$.
The old correctness
proof applies to the recovered coefficients
and the puncture values in the raw reply.

The spectral probe cost is
$(e_b/q)2^{p-d}$, with the width ratio upper certified in the phase estimate below.
Its online bit work for the Walsh role and client is
$O((p/q)2^{p-d})$, apart from
public generation and polynomial per-query
initialization.

## Charged setup and joint costs

The suffix-only address map lets the
batched setup transform the logical vector
directly. There is no need for the
temporary frequency permutation used
by batched-setup.md for general $J$.
### Assemble orientations inside packed input words

The input and output arrays are scanned in
order of the suffix coordinates. Each input
word contains complete $K$-coordinate prefix
cubes, since $K\le a$. For each selected raw
or spectral orientation, the desired order
of residues within a prefix cube is a
fixed permutation. A raw block puts its
chosen axes first in the lane order and
uses the remaining axes for representatives.
For Walsh encoding, use the pivot-zero
representatives of the chunk subspace,
followed by the lanes of the chosen
ordered basis. These permutations do
not depend on the suffix.

Construct one temporary lookup table
per orientation for the whole packed
input word. For raw layouts its entries
permute records within each prefix cube,
keeping the cube order. For Walsh layouts
each entry permutes the input residues
and packs every complete chunk into its
base-$m_b$ field, concatenating the resulting
fields at their exact widths. Every input
word contains an integral number of chunks:
its record capacity is a power of two
at least $2^K$, and $q=2^L$ divides $2^K$.
The output of one lookup has $O(p)$ bits.
Form the table by enumerating all
input bit patterns and computing the
permutation and, for Walsh, the radix
arithmetic in $\operatorname{poly}(p)$
work per entry. Input patterns with invalid
residue digits give a fixed zero output.
They do not occur in the packed transform.
With input
width at most $p/64$ bits its size and
construction cost are at most
$2^{p/64}\operatorname{poly}(p)$.
This remains $o(M)$ after summing
over all orientations.

Each global input read and table
transfer charges its full address
and $O(p)$ bits of data. Stream the
result in lane order. For raw arrays,
stop after the $R$ complete cubes, truncating
the last packed transfer at that public
boundary. A final full-width input or
lookup transfer can be charged at $O(p)$
per array even if fewer output records
are kept. Store the common $h$-bit tail
once from the unpermuted input, with
$O(2^K+p)$ charged work using packed
input words. For Walsh arrays each lookup
returns its field stream already packed,
so append those bits at the current output
offset in one packed transfer. Advance the
explicit output offset by the fixed table
output size in $O(p)$ bit work. Both roles
move $O(p)$ addressed data per input word
and make $O(M/p)$ such transfers per
orientation, giving $O(M)$ charged work
per materialized orientation.
All temporary tables and buffers are
released. The materialization
work and raw data state of the raw role
are $O(M2^{K-L})$, including the common tail
and the subleading temporary permutation
tables for these layouts. The exact
raw array identifiers and base addresses
also use only $2^{K-L}\operatorname{poly}(p)$
public planning work and subleading state
if retained. The total layout setup and
the maximum persistent data state are
$O(M2^K)=O(Mp/\log p)$, and the batched
Walsh transform has the same setup order.

The public generation for each candidate
costs at most
$\bigl(2^d+2^{O(K^2)}+D+2^{2k}\bigr)\operatorname{poly}(p)$.
Here $1-\theta<\theta$,
$D=O(2^{(\theta-1/32)p})$, and
$2k\le (1-\theta)p/2$, so the work
is subleading on the query scale.
A padded component uses the hash-bucket
upper $R_{\rm raw}$ plus $(e_b/q)2^{p-d}$.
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

Since $q=\Theta((p/\log p)^{\lambda})$,
the raw and Walsh address work, including
client parsing, is
$O(M^\theta p^{1-\lambda}(\log p)^{\lambda})$
on a growing component.
Rank computation and public generation
are strictly subleading. Summing the
selected components gives server and
client work
\[
 O\bigl(n^\theta(\log_2 n)^{1-\lambda}
                    (\log_2\log_2 n)^{\lambda}\bigr).
\]
Since $2^{K-L}=\Theta((p/\log p)^{1-\lambda})$,
the raw role's actual state globally is
$O(n(\log_2 n/\log_2\log_2 n)^{1-\lambda})$.
The geometric sum of legacy work from
components of size $O(\sqrt n)$ is
$o(n^\theta)$. Both preprocessing and
persistent state have the actual
upper $O(n\log_2 n/\log_2\log_2 n)$,
with all materialized orientations
charged. This version pays the
additional online logarithmic factor
while lowering both setup and state
relative to the probe-scale layout.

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
all of the probed fixed lower fields. A
length-one component sends its raw bit after
one probe. No layout needs an extra data-memory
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

For $b=1,2,3,5$ the corresponding strict rational uppers on $e_b/q$ are
$1.5849626,2.3219282,3.1699251,5.0443942$.
For example, with $t=(x-1)/(x+1)$ and
$F(x)=2\sum_{j=0}^{31}t^{2j+1}/(2j+1)$,
\[
 F(x)<\ln x<F(x)+\frac{2t^{65}}{65(1-t^2)}
          \quad (x>1).
\]
Use the upper at $x=(2^b+1)/2^b$ and
the lower at $x=2$ to verify the four
strict comparisons with
$\log_2(2^b+1)+2^{-24}$. Since
$q\ge2^{24}$, the rounding of the
whole field contributes at most
$1/q\le2^{-24}$. Also the negative moment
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
