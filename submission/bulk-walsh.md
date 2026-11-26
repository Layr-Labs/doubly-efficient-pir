## 34. A three-dimensional direction for every mod-five query

This option uses the padded two-bit words of Section 33.
Let $M=N/2=2^p$, $p=m-1$. Try an initial block of
$K=7$ or $14$ record coordinates. For $K=7r$ let
$P\subset\mathbb F_2^K$ be the three-dimensional
binary code whose generator columns are the seven
nonzero three-bit words in numerical order, repeated
$r$ times. Every nonzero word of $P$ has weight $4r$.
Choose the first $K$ columns of the public punctured-flat
code so that its message projects uniformly onto
$P^\perp$ on those coordinates. Specifically choose
the canonical binary nullspace basis of $P$ and use
the first $K-3$ message bits as coefficients in it.
This defines the initial generator columns
unambiguously. Continue by the exact conditional
expectation of Sections 1 and 12 for the remaining
$p-K$ coordinates. Try the dimensions from
$\max(K-3,\lfloor\xi p\rfloor-1)$ through
$\min(p-3,\lfloor\xi p\rfloor+3)$ when $p\ge K$.
Discard codes with repeated raw volume at least $M$.

For any $y$ outside the corresponding raw union,
let $Z$ be its set of zeros in the first $K$
coordinates. A standard unit vector at any
coordinate in $Z$ lies in $L_y^\perp$. So does
any vector of $P$ vanishing on $Z$, extended by
zero on the other $p-K$ coordinates: multiplication
by $y$ leaves that vector unchanged, and the
public code's prefix lies in $P^\perp$. If $|Z|\ge3$,
choose the coordinate span on the first three
zeros. If $|Z|<3$, choose all its coordinate
units and the first $3-|Z|$ vectors of the
canonical basis for $P\cap\{z:z|_Z=0\}$.
This space has dimension at least $3-|Z|$.
The two lists have disjoint supports, hence
their combined span $H_y$ is three-dimensional.
In either branch $H_y\subseteq L_y^\perp$ and
depends only on $Z$ or its first three entries.
The set of all possible directions has size at
most $\sum_{j=0}^3\binom Kj$.

For each such three-dimensional subspace,
store a separate Walsh layout in chunks of
eight coefficients, one chunk for each coset
of the subspace in the record index group.
Within a group encode the ordered coefficients
as the unsigned radix-five integer, using
exactly 19 bits since $5^8<2^{19}$.
Order the cosets by their representative with
the pivot coordinates zero, using binary
index order on the other coordinates.
Order the eight members by the coefficient
bits in the chosen canonical basis. Return
all chunks of the chosen layout contained in
$L_y^\perp$, using canonical Gray order on the
representatives. Every needed coefficient is
returned once because $H_y\subseteq L_y^\perp$.
This uses exactly $19R/8$ bit probes and reply
bits on every nonempty Walsh branch. An empty
Walsh branch stays empty. The client knows
$y$ and the full ordering and recovers the
same mod-five affine sum as before.

The raw role stores exactly $n$ bits and
uses the same padded two-bit record layout
and bit omission as in Section 33. The public
weighted raw maximum $B^{(2)}$ is computed as
in Section 31. Write $V=B^{(2)}+19R/8$ for the
direct upper on probes and replies for a trial.
Two $p$-bit queries give wire upper $2p+V$.
Perfect correctness follows by decoding every
returned coefficient and restoring the public
padding zeros. The local received query is a
single uniform mask of the record index,
and its local execution, including chunk
addresses, is determined by it and by setup.
This preserves full one-server view privacy.

## 35. Comparing the bulk options

Compute the actual predecessor choice from
Sections 1–33. If it is binary at a power size,
use its public lower witness from Section 27
and its upload $J=2m$. If it is the binary
dyadic plan, use the sum of lower witnesses
of Section 32 with its exact upload $J$.
If it is the plain odd-radix or paired power-size
option, its worst-case probes $Q$ are known
exactly from Sections 27 and 29 and its wire
cost equals $Q+J$.

For an earlier padded paired option, its direct
upper is $B^{(2)}+5R/2$. Test whether some valid
record index lies outside its raw union by
scanning the sorted raw list. If so this upper
is its exact worst case, since choosing that
record as target with raw mask zero attains the
raw maximum, and the point-mass record database
saturates all pair read counts. This also gives
exact wire cost $Q+J$. Otherwise use $Q=B^{(2)}$,
attainable as a raw lower at mask zero, and
the corresponding lower $Q+J$ on communication.
The latter fallback can occur only at finitely
many sizes, because every such raw union is
$O(N^\theta)$ and the valid record count has
order $N$. Thus at all sufficiently large sizes
the difference between the current direct upper
and its $Q$ is at most
$N^\theta/[1000(\sqrt3-1)]+O(1)$, by Section 32
and the power-size witness bound.

Accept a bulk trial only if $V<Q$ and
$2p+V\le Q+J$. Choose the one with least $V$,
then smaller persistent length, then the smaller
dimension, then the smaller $K$. If none passes, keep the previous
option. This preserves worst-case probes and
communication, with a strict probe saving
whenever a bulk trial is used. It allows a
larger constant in the linear Walsh storage.
For $b$ distinct orientations, the Walsh role uses
$b\cdot 19M/8$ bits and the raw role uses $n$ bits.
The aggregate is $n+b\cdot 19M/8$, at most
$n+470\cdot 19M/8$ on a bulk branch. Indeed for $K=14$ the
orientation bound is $1+14+91+364=470$, and
for $K=7$ it is 64. There is no persistent
directory or stored public comparison data.

## 36. Uniform work and direct estimate

The chosen $H_y$ uses only a fixed number of
low coordinates. Its orientations can all be
generated by a fixed finite algorithm by
enumerating $Z$ and using the specified
elimination. At setup create the Walsh transform
using Section 28's word planes and fill each
layout by its coset order. A coset rank and
its eight indices can be converted using a
constant number of masks, fixed shifts and
word operations because $K\le14$. Each value
can be extracted in $O(m)$ charged bit
operations with the two tile and lane portions.
Multiplication by 19 uses fixed shifts and
additions, and each of the 19 storage addresses
is charged. The total number of layouts and
coefficients per chunk is constant, giving
$O(Nm)$ setup, including the earlier public
planning. Online generate the representative
space by the previous canonical linear
elimination and maintain its address and coset
projection by Gray scans. Each chunk read,
unpacking and coefficient contribution uses
$O(m)$ work, including all actual addresses.
The public code and lower-witness computations
are charged as before. There are no new
messages or server-side state between queries.

For uniformly sampled message bits, the initial
words are uniform on $P^\perp$. Character
orthogonality in the binary group gives
\[
   \mathbb E_{z\in P^\perp}2^{-\mathrm{wt}(z)}
   =(3/4)^K\sum_{w\in P}3^{-\mathrm{wt}(w)}
   =(3/4)^K(1+7\cdot3^{-4r}).
\]
For the first equality, express the condition
$z\in P^\perp$ by the sum of characters from $P$
when averaging over all $z$. The constant per-bit
mean is $3/4$ and the signed per-bit mean is
$1/4$. Excluding the zero message can only
decrease the starting sum, and the later columns
give the usual factors $3/4$. Consequently all
trial raw volumes are at most
$\kappa 2^d(3/2)^p$ with $\kappa=1+7\cdot3^{-4r}$.
They are $O(N^\theta)$ and all trial dimensions
differ from $\xi p$ by bounded integers.
These facts give $R=\Theta(N^\theta)$ and
$O(N^\theta m)$ total online work. A nonempty
Walsh reply exists and takes $19R/8$ probes if
this trial is used, so the online bound remains
$O(Tm)$. The six structured envelopes remain
valid, with linear storage and $O(n\log_2 n)$
preprocessing.

Eventually the $r=2$ candidate is available at
$d_0'=\lfloor\xi p\rfloor$ and $d_0'+1$ and passes
their rank tests. Put $w=19/8$ and
$z=2^{\xi p-d_0'}\in[1,2)$. Before removing
out-of-range raw bits their direct uppers are
\[
   M^\theta(2\kappa/z+w z),\qquad
   M^\theta(4\kappa/z+w z/2).
\]
Their minimum, after dividing by $N^\theta$,
is at most $\sqrt{3\kappa w}$. Indeed the first
expression is smaller up to $z=\sqrt{4\kappa/w}$
and the second afterward. The crossing lies
in $[1,2]$. Convexity bounds each piece by its
endpoint costs, which are at most the crossing
cost $3\sqrt{\kappa w}$ before the common factor
$M^\theta$, as verified by squaring. Dividing
by $N^\theta/M^\theta=\sqrt3$ gives the bound.

If that trial loses the comparison to $Q$, the
earlier upper differs from $Q$ by at most the
joint witness gap of Section 35. A failure only
in the wire guard increases this comparison by
at most four bits, since the only smaller upload
is a plain odd-radix choice at a power size.
Thus the final worst-case probe constant is at
most $\sqrt{3\kappa w}+1/[1000(\sqrt3-1)]+o(1)$,
strictly below $2.673$ for the stated $r=2$.
This holds at all sufficiently large $n$ with
$N$ its padded length.

At $n=2^{20}$ the $K=7$ trial of width 19 and
dimension five has 18820 distinct raw offsets
and 16384 Walsh residues by exact enumeration.
It has upper $2\cdot18820+19\cdot16384/8=76552$.
The preceding power-size rule's exact count is
78600 at this size by its finite code comparison,
so the bulk candidate passes. This uses a larger
linear Walsh state to reduce the worst-case probes.
