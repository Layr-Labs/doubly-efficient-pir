## 39. Variable prefixes for 32 coefficients

Use the five-dimensional cosets of Section 37.
Let $K_0=5^{32}$ be the number of possible
mod-five chunk values and let $S_0=2^{75}-K_0$.
The ranges satisfy
$3K_0/5\le S_0\le2^{74}$, by direct integer
comparison. Each word $z'\in[0,K_0)$ has a
prefix code in a physical cell of 75 bits.
If $z'<S_0$, put $z'$ in the first 74 bits
and set the last bit to zero. Otherwise put
$S_0+\lfloor(z'-S_0)/2\rfloor$ in the first
74 bits and $(z'-S_0)\bmod2$ in the last.
The first 74 bits determine whether a read
needs the last bit. Prefixes in the second
case are below $2^{74}$ since
$K_0-S_0=2(2^{74}-S_0)$.
This is an exact inverse for every valid word.

For each orientation store five versions
of its layout. At version $j$ for $0\le j<5$,
store the prefix code of
$(z+jK_0/5)\bmod K_0$ for each radix-five
chunk integer $z$. The five shifted numbers
are equally spaced on the integer cycle.
An interval of length $S_0\ge3K_0/5$ contains
at least three of these five points.
Thus each chunk is short in at least three
versions. For each masked record index
$y\notin E$, setup chooses the version of its
orientation with the largest count of short
chunks among its required groups, breaking
ties by smallest version. It stores the
choice in three bits indexed by $y$.
Fill unused selector positions for $y\in E$
with zeros. There are $g=R/32$ requested groups
on a nonempty branch. At least
$\lceil3g/5\rceil$ of them are short in the
selected version, by summing the short
indicators over the five versions.

The Walsh role on a nonempty branch reads
and sends its three selector bits, followed
by precisely the probed prefixes from that
version. The client reads 74 bits at a time
and only takes the next bit when the prefix
requires it. It reverses the chosen shift,
unpacks the 32 residues, and performs the
same exact affine sum. On an empty branch
the server sends zero bits. All raw replies
use the padded record scheme of Section 33.
The trial has the public upper
\[
 V=B^{(2)}+3+75g-\lceil 3g/5\rceil
\]
on both probes and reply bits. Its upload
is $2p$. For $b$ orientations its Walsh
state is $5\cdot75bM/32+3M$ bits, and the
aggregate across both roles is that count
plus $n$. The selector contents and complete
adaptive probe trace are deterministic from
the database and local query, so the two
uniform query marginals preserve perfect
one-server view privacy. Correctness is
unchanged because the client recovers all
required coefficients exactly once.

## 40. Computing all selectors by restricted Walsh transforms

Consider one orientation and version during
setup. For each ambient record frequency
index $u$, let $a_u$ be one if it is the
pivot-zero representative of a short
chunk, and zero otherwise. This is a
temporary length-$M$ array from the
decoded transform values. For each
$y$ with this orientation and $y\notin E$,
its short count is
\[
  L(y)=\sum_{u\in L_y^\perp}a_u
      =2^{-d}\sum_{v\in\mathbb F_2^d}
                    F_a(y\odot c(v)),
  \qquad
  F_a(s)=\sum_u a_u(-1)^{u\cdot s}.
\]
Here all sums and divisions are integer
arithmetic with the displayed exact final
normalization. The second equality uses
orthogonality over the public linear code
and holds for all $y$ with its indicated
annihilator, including the ones where we
will discard this orientation's result.

Compute $F_a$ once. For a codeword $c(v)$
of weight $w$, restrict $F_a$ to the
coordinate subspace $U_v$ supported on
that word and take its integer Walsh
transform $G_v$ of length $2^w$.
By inversion,
\[
 F_a(y\odot c(v)) =
 2^{-w}\sum_{z\in U_v} G_v(z)(-1)^{z\cdot y}.
\]
Accumulate $2^{p-w}G_v(z)$ in an integer
array $A_z$ of global length $M$. After
doing so for every $v$, one final
integer Walsh transform of $A$,
divided by $2^{p+d}$, yields every
$L(y)$. Repeat for the finitely many
orientations and five versions. For each
$y$ use the five counts in its prescribed
orientation. The normalization is exact
and all accumulators have $O(m)$ bits,
since transform values are at most a
fixed power of $N$ in magnitude.

This setup has addressed bit cost
$O(n m^2)$ if $\sum_v2^{\mathrm{wt}(c(v))}$
is $O(N^\theta)$ with a fixed constant,
and also if that sum is $O(N)$.
For the two length-$M$ integer transforms,
each of $p$ stages performs $O(M)$
addressed additions or subtractions on
$O(m)$-bit words. They cost $O(Mm^2)$
including reads, writes, addresses and
arithmetic. For every $v$ the support
restriction is extracted with the
canonical Gray scan over its free
coordinate units, charging $O(m)$ per
address. Its transform has at most $p$
passes. The terms for the accumulator
use explicit bit padding for the shift
by $p-w$, and addresses over at most
$O(m)$ bits. This gives
$O(2^w m^2)$ work per $v$ including its
scan, transform, scaling and accumulation.
The codeword generation and support
rank calculation retain their earlier
sublinear bounds. Storing five layouts
and all their selectors has at most
$O(nm)$ extra bit work after the
counts are computed.

For the ordinary greedy prefix option
of Section 37, $d\le11$, so the
sum of the restricted transform lengths
is at most $2^{11}M$. For the length-16
Reed–Muller prefix option, use the
following altered conditional expectation.
At a prefix length $j$, write
\[
   A^-_j=\sum_{v\ne0}2^{j-\mathrm{wt}(c_j(v))},
   \qquad A^+_j=\sum_{v\ne0}2^{\mathrm{wt}(c_j(v))}.
\]
For a uniform next column both quantities
gain the expectation multiplier $3/2$.
Choose the least column minimizing
$10000 A^-_{j+1}+A^+_{j+1}$.
The common score term and the Walsh
transform with input
$10000\cdot2^{j-\mathrm{wt}(c_j(v))}-
2^{\mathrm{wt}(c_j(v))}$ for $v\ne0$
compute all scores exactly as in
Section 12. The $v=0$ input is zero.
In the fixed prefix, the negative-weight
and positive-weight expectations give
the same factor
$\kappa=1+30\cdot3^{-8}+3^{-16}$,
using the two character expansions
with signed means respectively $1/4$
for $2^{-\mathrm{wt}}$ or $-1/2$
for $2^{\mathrm{wt}}$ per coordinate.
The latter normalized signed ratio
is $-1/3$. Since every dual word has
even weight, the dual sums agree.
After dropping the zero message and
applying the column choices,
\[
 A^-_p\le (1+1/10000)\kappa 2^d(3/2)^p,
 \qquad
 A^+_p\le10001\kappa 2^d(3/2)^p .
\]
For the first prefix expectation the
factor $2^{16}$ in $A^-_{16}$ gives
the same unnormalized base $(3/2)^{16}$
as in $A^+_{16}$.
Thus both sums are $O(N^\theta)$, and
the setup for the new selectors fits
$O(n(\log_2 n)^2)$. The typed setup
branch of Sections 1–38 needs only
$O(n\log_2 n)$.

## 41. Final guard and rate

Try both prefix choices of Section 37 with
their stated dimensions and rank checks,
using the modified code of Section 40
for the Reed–Muller prefix. Compute the
ordinary comparison lower $Q$ and upload
$J$ of the preceding implementation.
For a fixed 75-bit chunk branch of
Sections 37–38, its direct upper
$B^{(2)}+75g$ is exact whenever some valid
record lies outside the raw union.
Otherwise take the raw lower $B^{(2)}$.
As before this exception is finite.
The guards are $V<Q$ and $2p+V\le Q+J$,
with $V$ from Section 39. Choose the least
$V$, then smaller persistent length,
then the smaller dimension, then the
same prefix order. The plan is public
from $n$, and the selected variant
bits are the only data-dependent choices
beyond the visible coefficient values.
They are read, stored, and sent with the
stated charges.

The new branch can use a larger linear
storage constant and $O(n(\log_2 n)^2)$
setup to save worst-case probes without
increasing worst-case communication.
The selected code has $R=\Theta(n^\theta)$
and a nonempty branch exists, so the
worst probe count remains $\Theta(n^\theta)$,
and the online scans and variant
handling fit $O(T(n)\log_2 n)$.
The structured preprocessing bound in
Section 6 for this option would use
$n(\log_2 n)^2$. The other five bounds
are as before.

At all sufficiently large sizes the
Reed–Muller choice with either $d_0'$ or
$d_0'+1$ offers the direct upper
$\sqrt{3\kappa' w}\,N^\theta+3$, where
$\kappa'=(1+1/10000)\kappa$ and
$w=(75-3/5)/32=93/40$.
This is the same convex comparison
as Section 38 with the stated new
raw constant and per-residue rate.
If it fails a guard, the earlier
upper is at most this plus
$N^\theta/[1000(\sqrt3-1)]+O(1)$,
including any shorter previous upload.
The sum of the two leading constants
is strictly below 2.649, by the integer
bounds on $\kappa'$ and the square root.
Thus the final worst-case probes are
below $2.649N^\theta$ at every sufficiently
large size.

At $n=2^{20}$ the ordinary greedy trial
at $p=19,d=5$ has raw cost 37640 and
$g=512$, so its direct upper is
$37640+3+75\cdot512-308=75735$.
At this width the preceding fixed-length option
can use only the ordinary prefix. Its candidate
dimensions 2 through 6 have direct costs
307708, 157776, 91712, 76040 and 110764,
respectively, by the same exact enumeration.
The exact minimum is 76040 and qualifies
by Section 38. The new trial
passes with the same upload and
therefore saves at least 305 probes.
