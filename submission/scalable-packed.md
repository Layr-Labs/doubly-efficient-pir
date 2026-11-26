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

Let $M=2^p$, and choose
\[
 K=\left\lfloor\tfrac{12}{7}\log_2 p\right\rfloor,
 \qquad L=\lfloor 7K/12\rfloor.
\]
The first floor is found by comparing $2^{7K}$
with $p^{12}$. Use $p\ge128$, $L\ge24$,
$d\ge K-L$, and $p-d\ge L$. For the
packed input width $B_0=2^a$ in
batched-setup.md, also require
$a\le L$ and $2a-K\ge24$.
These conditions eventually hold, since
$a=\log_2 p-O(1)$ with a fixed width
factor from the batched transform,
$L=\log_2 p-O(1)$, and
$2a-K\ge(2/7)\log_2 p-O(1)$.
In particular $a\le L$ eventually
since $2^a\le p/(64\tau)$ while
$2^L\ge p/4$. Put $q=2^L$. Then
$p/4\le q\le p$ at these widths.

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
Use conditional expectation on the suffix
columns, with the objective
\[
          H(A^-+2^L B^-)+A^+,\qquad
          H=2^{\lfloor(1-\theta)p/2\rfloor}.
\]
One can evaluate each exact conditional
expectation by summing over all nonzero messages
for every proposed column. This costs
$2^{2d}\operatorname{poly}(p)$ bit work, with
the known initial bad flags and weights. The unbiased
remaining columns give the factors $3/4$ for
$2^{-\mathrm{wt}}$ and $3/2$ for $2^{\mathrm{wt}}$
per column. Integer comparison after clearing
denominators determines each selected column.

A uniform message with zero included projects
uniformly onto $P^\perp$. The expansion via
the parity characters of $P$ bounds each
ordinary local moment relative to its unbiased
value by $\kappa_p=1+D(P)=1+o(1)$.
For the positive moment take absolute
values of its signed parity coefficients.
In fact $D(P)\le 3\,2^L(2/3)^K$
decays by the integer comparison
$2^7(2/3)^{12}<1$.

For the bad negative moment the selected
space has $F(P)\le3F_*$. Under the
unconditioned negative-weight tilt, the
number of zeros is $Z\sim\operatorname{Bin}(K,2/3)$.
The extra factor of $2^{-Z}$ on the bad
event has expectation at most its
unrestricted mean $(2/3)^K$. Thus the
added weighted term $2^L B^-$ contributes
at most the fraction $3\cdot 2^L(2/3)^K=o(1)$
of the unbiased expected negative moment.
Dropping the zero message
only lowers these bounds. In particular
the selected code satisfies
\[
 A^-\le(1+o(1))2^d(3/2)^p,\quad
 B^-=O(2^{-L}2^d(3/2)^p),\quad
 A^+/M=O(M^{-(1-\theta)/2}).
\]
The $o(1)$ is uniform over the fixed trial labels.
Omit a trial failing $A^-<M$. This test eventually
passes and makes the code injective.

For padded layouts construct the hash rows in
balanced-order.md using only suffix coordinates
beyond the first $K$. The number of freely
varying coordinates in $E_v$ is reduced by
at most $K$, so the new-row failure sum is
bounded by $2^{K+j}A^+/M$ at stage $j$.
Use the stricter test $2^{K+k-1}A^+<M$,
with the same $k$ as balanced-order.md.
This eventually passes since $2^K$ is polynomial
in $p$. Complete the rows within the suffix
and keep the first $K$ low coordinates fixed
in the logical order. This gives the same exact
fiber sizes and occupancy upper $\rho$.
For a full physical cube use $J=I$ and $\rho=1$.

## Raw block layout and reply

For each subset of at most $L$ prefix axes,
store the raw array in consecutive affine
cubes along those axes. The empty subset
gives ordinary single-record ordering.
Each cube is ordered by the bits on its
chosen axes. Enumerate representatives by
the other logical bits. These arrays may
include zero padding. A record occupies $b$
bits including any final padding bits.
There are at most $2^K$ arrays of $bM$ bits.

For each nonzero code message, the raw role
returns each true bit of every record in $E_v+r$.
Include repeated records across messages.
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
message, process all its records in this
boundary cube individually, at most $2^K$,
including any partial last record.

The reply length equals the raw probe
count on every branch, which is at most
$b\rho A^-$. The real records of each
translate lie within the permitted number
of whole high hash buckets, and each bucket
contains the same number of positions from
its own $E_v$. Both roles continue to use
the same linear mask split.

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
per rank.

The client determines each message block
length this way with $u_0=2^{a_v}$ and keeps
their prefix sums. It can invert the affine
map by inverse Gray rank and lane rank for
each requested record. Its prefix bit count
inside the shortened block identifies the
record's true bits, and any absent padding
is reconstructed as zero. For $y\in E$ use
the first message witnessing membership.
The growing component lengths are functions
of the known public plan and client masks.
Parse concatenated replies in order, using
those lengths for growing components and the
existing self-delimiting fields for legacy
components. There are no new headers.
The $2^d\operatorname{poly}(p)$ rank and puncture
access costs fit the client bound below.

The raw server's bit work, apart from
uniform public plan generation, is
\[
 O\bigl(p2^{-L}A^-+p B^-+2^d\operatorname{poly}(p)\bigr).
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
of $q$ coefficients. Subdivide each one
into subchunks of fixed size $q_0=2^{24}$
using the first 24 directions in the basis
ordered as in the setup below. Encode
each subchunk independently in
$e_{b,0}=\lceil\log_2(2^b+1)^{q_0}\rceil$
bits. Order them by the remaining basis
bits, and concatenate their fields into a
single outer block of $e_b=(q/q_0)e_{b,0}$
meaningful bits.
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
Give a field a persistent slot of width
$E_b=2^{\lceil\log_2 e_b\rceil}$, using
zero padding after its $e_b$ meaningful
bits. These padding bits are charged to
persistent storage and setup. A field bit
address is the chunk index shifted by
$\log_2 E_b$, with a public array base
address added. This takes $O(p)$ bit
work. Read and return only the $e_b$
meaningful bits, charging every probe.
The client scans the returned outer blocks
in order, using a running bit offset
updated by addition. Read its $e_b$ meaningful
bits in one addressed packed transfer before
streaming the inner fields to fixed-width
scratch. Decode the inner fields one at a time by
successive division by the fixed modulus.
The inner length is constant. Arithmetic
and local indexing in this fixed-width
scratch cost a constant per decoded value.
The client precomputes once per query the
$q$ sign bits for the ordered chunk basis
and its physical target index, in
$\operatorname{poly}(p)$ work. For each
outer block, it computes the phase of the
physical base in $O(p)$ work and reads
the packed $q$ sign bits in one charged
transfer. Stream these bits alongside the
decoded residues to accumulate the signed
sum. All charged work per outer block is
$O(p+q)=O(p)$.
The old correctness
proof applies to the recovered coefficients
and the puncture values in the raw reply.

The spectral probe cost is
$(e_b/q)2^{p-d}$, with the fixed ratio $e_{b,0}/q_0$ certified below.
Its online bit work for the Walsh role and client is
$O(2^{p-d})$, apart from
public generation and polynomial per-query
initialization.

## Charged setup and joint costs

The suffix-only address map lets the
batched setup transform the logical vector
directly. There is no need for the
temporary frequency permutation used
by batched-setup.md for general $J$.
### Stream aligned intersections

Within a fixed low-prefix cube, the packed
input words are the affine cosets of the
coordinate subspace $U$ of its first $a$
axes. For a raw layout let $V$ be
the span of the first $a$ axes in
the final raw record lane order,
including further representative axes
as needed when the raw block dimension
is smaller. The remaining axes are
enumerated in the original order, so
this grouping does not change the stored
raw layout. For a Walsh orientation
let $V=H$ be its $L$-dimensional chunk
span. Both $U$ and $V$ lie in the
$K$-coordinate prefix. Their common
subspace $W=U\cap V$ has dimension
$t\ge2a-K\ge24$ by dimension counting.
Choose a canonical echelon basis of
$W$. For a Walsh chunk extend it to
an ordered basis of $V$ using vectors
zero on the pivots of $W$ in the
extension. The first 24 directions
for the fixed inner fields belong
to $W$. The usual pivot-zero affine
representatives for $V$ also have
zero on the pivots of $W$, since the
pivot positions of $W$ lie among
those of $V$.

For a fixed orientation, apply the
following scan independently in each
prefix cube. Read each packed $U$ word
in one global transfer. A fixed lane
permutation places its constituent
$W$ cosets consecutively and gives
each the canonical lane order
relative to its pivot-zero
representative. This permutation is
the same in all $U$ words, since the
representative outside $U$ has zeros
on its low axes. Apply it using a
temporary table indexed by the
original packed input bits. Each word
uses at most $p/64$ input bits as
in batched-setup.md. The table is
explicitly constructed by permuting
each of its at most $2^{p/64}$
input patterns in polynomial bit
work. Charge its full address and
payload at access. The total table
construction across all orientations
is $2^{p/64}\operatorname{poly}(p)=o(M)$.
Use the returned word as a sequential
bit stream, writing its $W$ coset
fields into a tagged temporary bank
by their pivot-zero representatives.

The bank's bit size is polynomial
in $p$ within a prefix cube.
Enumerating a $W$ field index from
the public prefix matrices costs
$\operatorname{poly}(\log p)$ bit
work, including the local address
and lane boundary counters. Each
such field contains $2^t$ residues.
Here $t\ge(2/7)\log_2 p-O(1)$, so
the addressing overhead is absorbed
by copying the field's data bits.

For each $V$ coset in its output
order, read the appropriate $W$
fields from the bank. The basis and
pivot convention means each field
already has the desired lane order.
For a raw output, concatenate these
fields in the auxiliary $W$-first order.
Restore the original raw lane order
with a second fixed permutation table.
Its input and output widths are at most
$\tau2^a\le p/64$ bits. The output
uses the specified $b$-bit raw record
width and keeps any stored zero padding.
For a Walsh output, stream each
returned $W$ field through a fixed
scratch buffer, processing its
$q_0$-coefficient inner radix fields
consecutively. This costs constant
bit work per residue, since $q_0$
and the modulus are fixed. The
scratch addressing of one inner
field is constant-width. The bank
address was paid once for the
larger $W$ field. Append the
$n$-dependent outer slot padding
as needed and stream consecutive
global packed output blocks with
full addresses charged. Every
orientation uses $O(M)$ work,
since each input word and output
block has width $\Theta(p)$ and
the indexed $W$ field transfers
cost $O(M)$ in aggregate. There
are at most $2^K$ orientations
per server. All their materialized
state and their layout setup are
$O(M2^K)$, and their temporary
banks and permutation tables
are released when finished.

The public generation for each candidate
costs at most $2^{2d}\operatorname{poly}(p)
+2^{O(K^2)}\operatorname{poly}(p)$.
This is subleading to the query-scale
work because $2(1-\theta)<\theta$. The
exact plan comparison can use probe
bounds $b\rho A^-+(e_b/q)2^{p-d}$.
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

Since $q=\Theta(p)$, both the raw
block-address work and the spectral
work are $O(M^\theta)$ on a growing
component. Rank computation and
public generation are strictly
subleading. Summing the selected
components gives both server and
client online work $O(n^\theta)$.
The geometric sum of legacy work from
components of size $O(\sqrt n)$ is
$o(n^\theta)$, including the charged
public trials. Actual preprocessing
is now $O(n(\log_2 n)^{12/7})$
including the batched transform and all
materialized orientation scans. The
storage envelope is
$O(n(\log_2 n)^{12/7})$, paid on both
sides and in aggregate. The state envelope agrees with
the preceding probe-scale online
layout and the charged setup removes the factor
$\log_2\log_2 n$.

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

For $b=1,2,3,5$ the corresponding strict rational uppers on $e_{b,0}/q_0$ are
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
$\log_2(2^b+1)+2^{-24}$. The fixed
radix rounding contributes at most
the added $2^{-24}$. Also the negative moment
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
joint certificate gives $2.8513n^\theta$
on the real-length scale.
