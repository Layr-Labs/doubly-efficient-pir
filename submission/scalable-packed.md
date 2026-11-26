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
 K=\left\lfloor\tfrac{27}{32}\log_2 p\right\rfloor,
 \qquad L=g=\lfloor 19K/64\rfloor.
\]
The first floor is found by comparing $2^{32K}$
with $p^{27}$. Only use $p\ge128$, $K\ge16$,
$d\ge K-L$, $p-d\ge L$, and $2^K\le B_0$
for the record word capacity $B_0$ in
batched-setup.md. That last test eventually
passes because $2^K\le p^{27/32}$ and
$B_0=\Theta(p)$. In particular a whole
prefix cube fits in one aligned packed word.
For a parity space $P$ of dimension $L$ define
\[
 \begin{split}
 F(P)&=2^{L-K}\sum_{\substack{x\in P^\perp\\
                \#\{j:x_j=0\}<L}}2^{-\mathrm{wt}(x)},\\
 F_*&=2^{-K}\sum_{\substack{x\in\mathbb F_2^K\\
                \#\{j:x_j=0\}<L}}2^{-\mathrm{wt}(x)}.
 \end{split}
\]
Select the first full-rank $L$ by $K$ generator
in binary order whose parity space has every
nonzero word of weight at least $3K/16$ and
satisfies $F(P)\le 2F_*$. These are exact rational
comparisons using at most $2^K$ local words
per generator. Omit the trial if no such
generator exists. This construction costs
$2^{O(K^2)}\operatorname{poly}(p)$ bit work.

To prove eventual existence, take a uniform
$L$-dimensional subspace of $\mathbb F_2^K$.
For any nonzero $x$, its probability of
belonging to $P^\perp$ is
$(2^{K-L}-1)/(2^K-1)<2^{-L}$ by symmetry
and counting nonzero elements. The restricted
sums exclude $x=0$. Thus
$\mathbb E[F(P)]\le F_*$, and Markov gives
probability at most $1/2$ of failure of
the $F(P)\le2F_*$ test. For the distance
test, a nonzero word belongs to $P$ with
probability $(2^L-1)/(2^K-1)<2^{L-K}$.
If $X\sim\operatorname{Bin}(K,1/2)$,
the expected number of deficient nonzero
words is at most $2^L\Pr[X<3K/16]$.
Apply Markov to $(13/3)^{-X}$ to bound
this by
$(2^{19/64}(8/13)(13/3)^{3/16})^K$.
The base is strictly below one by the
exact comparison
$2^{19}(8/13)^{64}(13/3)^{12}<1$.
Eventually this failure probability is
strictly below $1/2$, so both tests can
hold simultaneously.

Prescribe the first $K$ generator columns of the
puncture code as a fixed generator onto $P^\perp$,
with zero rows up to message dimension $d$.
Call a nonzero message bad when its prescribed
code coordinates contain fewer than $g$ zeros.
For the full code word $c(v)$, let
\[
 A^-=\sum_{v\ne0} 2^{p-\mathrm{wt}(c(v))},\qquad
 B^-=\sum_{v\text{ bad}}2^{p-\mathrm{wt}(c(v))},\qquad
 A^+=\sum_{v\ne0}2^{\mathrm{wt}(c(v))}.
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
the known initial bad flags. The unbiased
remaining columns give the factors $3/4$ for
$2^{-\mathrm{wt}}$ and $3/2$ for $2^{\mathrm{wt}}$
per column. Integer comparison after clearing
denominators determines each selected column.

A uniform message with zero included projects
uniformly onto $P^\perp$. The expansion via
the parity characters of $P$ bounds each
ordinary local moment relative to its unbiased
value by
$\kappa_p=1+2^L3^{-3K/16}=1+o(1)$.
For the positive moment take absolute values
of its signed parity coefficients.
For the bad negative moment the selected
space has $F(P)\le2F_*$. Under the
unconditioned negative-weight tilt, the
number of zeros is $Z\sim\operatorname{Bin}(K,2/3)$.
Markov on $5^{-Z}$ gives
$\Pr[Z<L]\le ((7/15)5^{19/64})^K$.
Thus the extra weighted term $2^LB^-$
contributes at most the fraction
$2\cdot 2^L((7/15)5^{19/64})^K=o(1)$
of the unbiased expected negative moment.
The strict decay follows by raising to
power 64 and testing
$2^{19}(7/15)^{64}5^{19}<1$.
Likewise $\kappa_p=1+o(1)$ follows
from $2^{19}<3^{12}$.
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

Keep a copy of the ordinary raw array for
individual record accesses. For every possible
$g$-subset of the first $K$ axes, also store
the raw array in consecutive affine cubes
along those axes. Each cube is ordered by its
fixed $g$ bits; enumerate representatives by
the other logical bits. These arrays may
include zero padding. A record occupies $b$
bits, including any final padding bits.
The number of raw arrays of $bM$ bits is
at most one more than the sum
$V_K=\sum_{j\le L}\binom Kj$.
Using $w=19/45$ in the binomial sum gives
\[
 V_K\le w^{-19K/64}(1+w)^K
     =((45/19)^{19/64}(64/45))^K
     \le 2^{113K/128}.
\]
The last inequality is the explicit rational
comparison $(45/19)^{38}(64/45)^{128}<2^{113}$.

For each nonzero code message, the raw role
returns the $b$ bits of every record in $E_v+r$.
Include repeated records across messages.
Return zero in any position outside the
real data, without a persistent probe.
For a good message choose the first $g$
zero coordinates within the prefix. Enumerate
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
the $b2^g$ bits in one contiguous block,
charging its $O(p)$ address and payload bits.
If outside the data, return all zeros.
At most one $K$-coordinate prefix cube meets
the cutoff per component. For a given
message, process all its records in this
boundary cube individually, at most $2^K$,
including any partial last record. Each bad
message is enumerated one record at a time
in Gray order, with the same zero convention.

The fixed reply length is $bA^-$, and the
probe count is at most $b\rho A^-$. Indeed
the real records of each translate lie
within the permitted number of whole high
hash buckets, and each bucket contains the
same number of positions from its own $E_v$. Both roles
continue to use the same linear mask split.
The client knows the offsets of all message
blocks, rank by inverse Gray code, and the
order of the lanes. Each specific puncture
value can therefore be read from its
message's block in $\operatorname{poly}(p)$
charged work. In the fallback branch
$y\in E$ use the first message witnessing
membership. The $2^d\operatorname{poly}(p)$
puncture accesses fit the client budget below.

The raw server's bit work, apart from
uniform public plan generation, is
\[
 O\bigl(p2^{-g}A^-+p B^-+2^d\operatorname{poly}(p)\bigr).
\]
The polynomial term covers boundary cubes and
per-message initialization. This estimate
includes the fixed zero output for missing
records, since $2^g\le p$, and the padded
probe bound did not count any such output.

## Walsh blocks

Use the independent-zero evaluation rule
of independent-orientations.md with parity
space $P$. It gives an $L$-dimensional
subspace of each queried annihilator.
There are at most $V_K$ possible spans,
since each is determined by an independent
set of at most $L$ coordinate evaluations.
For each such span, store all its affine
chunks of $q=2^L$ coefficients in a fixed
radix field of
$e_b=\lceil\log_2(2^b+1)^q\rceil$ bits.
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
Compute the field bit offset using sufficiently
wide ordinary integer multiplication by
the $O(\log p)$-bit length $e_b$.
This uses $O(p\log_2 p)$ bit work per chunk
including its address, packed probe charge
and reply. Each bit of the field is one
probe. The client can decode the radix
field by successive division by the fixed
modulus in $O(q^2)$ bit operations per field.
Within a chunk, parity signs use one
initial dot product and the precalculated
dot products for coordinate toggles.
The addresses of stored reply fields cost
at most $O(p\log_2 p)$ per field, and
$q^2\le p$ eventually. The old correctness
proof applies to the recovered coefficients
and the puncture values in the raw reply.

The spectral probe cost is
$(e_b/q)2^{p-d}$, with
$e_b/q\to\log_2(2^b+1)$.
Its online bit work for either role is
$O(p\log_2 p\,2^{-L}2^{p-d})$, apart from
public generation and polynomial per-query
initialization.

## Charged setup and joint costs

The suffix-only address map lets the
batched setup transform the logical vector
directly. There is no need for the
temporary frequency permutation used
by batched-setup.md for general $J$.
A full low-prefix cube has $2^K\le p^{27/32}$
records. Process these cubes in packed
word scans, using temporary tagged banks
with $O(\log p)$-bit local indices. At
large widths each global input word
contains whole prefix cubes. Make a
sequential scan for each raw or spectral
orientation. Reorder raw lanes locally
and stream consecutive output blocks,
charging data bits, local indices and
global addresses. For Walsh chunks the
radix integer is computed by a sequence
of multiplication and addition by fixed
constants at cost $O(q^2)$ per chunk
before local addressing. Accounting
for local indices, the materialization
cost over all orientations is at most
$O(M V_K q\operatorname{poly}(\log p))$.
The exponent of $p$ inside $V_K q$ is at
most $4077/4096<1$. This is absorbed by
the batched $O(Mp/\log_2 p)$ setup.
The persistent size is $O(MV_K)$ on
each server, and also in aggregate.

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

Since $q=\Theta(p^{513/2048})$ and $g\ge L$,
the actual server and client online
work are both
\[
 O\bigl(n^\theta (\log_2 n)^{1535/2048}
               \log_2\log_2 n\bigr).
\]
This includes addressing, reply parsing,
puncture enumeration, plan generation,
and the shared queries even when the
plan has two padded components.
Actual preprocessing still costs
$O(n\log_2 n/\log_2\log_2 n)$.
The storage envelope is now
$O(n(\log_2 n)^{3051/4096})$, paid on both
sides including all raw and spectral
orientation copies. Communication is
$O(n^\theta)$ with the fixed raw reply,
including the output zeros and the
unchanged order of upload growth.

## Exact padded-scale constant

For $b=1,2,3,5$ the corresponding eventual
strict rational uppers on $e_b/q$ are
$1.5849626,2.3219282,3.1699251,5.0443942$.
For example, with $t=(x-1)/(x+1)$ and
$F(x)=2\sum_{j=0}^{31}t^{2j+1}/(2j+1)$,
\[
 F(x)<\ln x<F(x)+\frac{2t^{65}}{65(1-t^2)}
          \quad (x>1).
\]
Use the upper at $x=(2^b+1)/2^b$ and
the lower at $x=2$ to verify the four
strict comparisons with $\log_2(2^b+1)$.
The rounding contribution to $e_b/q$
tends to zero. Also the negative moment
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
