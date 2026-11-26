# A compact fixed prefix on three power-length phase intervals

This option is offered only when the entire
database is one full power-sized component,
$n=N=2^m$. It uses the same punctured-flat
recovery and shared masks. Let $p_0=m-1$,
$d_0=\lfloor\xi p_0\rfloor$, and
$z=2^{\xi p_0-d_0}$ as in record-widths.md.
For the indicated intervals, try just
the corresponding label $(c,h,b)$,
with $p=m-c$ and $d=d_0+h$.

| Phase interval | $(c,h,b)$ | Raw factor $A$ | Walsh factor $B$ |
|---|---:|---:|---:|
| $[1,69/64]$ | $(1,0,2)$ | $2$ | $19/8$ |
| $[21/16,45/32]$ | $(0,1,1)$ | $3$ | $13/8$ |
| $[25/16,2)$ | $(1,1,2)$ | $4$ | $19/16$ |

All interval tests are exact. In particular
$z^2=4^{p_0-d_0}/3^{p_0}$, so compare with
the squares of the rational endpoints by
integer multiplication on $O(m)$-bit data.
Outside the intervals retain the ordinary plan.

At an offered label use $L=3$, $K=30$, $q=8$.
The three parity generator rows have columns
given by four copies of the sequence of the
seven nonzero vectors of $\mathbb F_2^3$ in
numeric order, followed by vectors 1 and 2.
This defines the rank-three parity space $P$.
Each nonzero word has weight $16$ plus the
number of ones in its evaluations at the last two
columns. Each of the four evaluation pairs occurs
twice over all eight row combinations. Removing
the zero combination gives exactly
\[
 D(P)=3^{-16}\bigl(2(1+1/3)^2-1\bigr)
                      =23/3^{18}<10^{-7}.
\]
Use the same suffix conditional moments in
scalable-packed.md with this prefix. The
strict moment slack gives the same $\kappa_0$.
Retain the guards $p\ge128$, $K\le p$,
$d\ge K-L$, $p-d\ge L$, $A^-<M$ and
the legal-label guards. They all eventually hold.

## Exact small fields and storage

For each Walsh mask, its top orientation is
the independent rank-three choice of the same
independent-zero rule. Use only the levels
2 and 3 of the shared nested syntax.
The level-2 span is the first two directions
of its canonical top list, and the nested
pivots and child representatives have the
same definitions as in fixed-prefix-radix-chains.md,
starting elimination at rank two.
Encode its four ordered residues in radix
$2^b+1$. The two field widths and
the intervening alphabet are

| $b$ | $k_2$ | $Q_2$ | $k_3$ | $e_b=2k_2+k_3$ |
|---:|---:|---:|---:|---:|
| 1 | 3 | $\lceil3^4/8\rceil=11$ | 7 | 13 |
| 2 | 7 | $\lceil5^4/128\rceil=5$ | 5 | 19 |

The top field encodes the two high quotients,
so $k_3=\lceil\log_2 Q_2^2\rceil$.
These totals also satisfy
$2^{e_b-1}<(2^b+1)^8<2^{e_b}$.
The top and two low fields are all read and
sent. The compact trial's width guard is this
exact field calculation, with no test against
the ordinary large-prefix width ceilings.
The client uses the root's two quotients to
complete the child integers and recovers all
eight residues and their signed sum. Account
for the three charged field addresses per top
coset, the raw record scan, and the known masks
as in the earlier nested construction.

The independent key counts are exact for this
small prefix. The seven column types have
multiplicities $(5,5,4,4,4,4,4)$. There are
30 singleton subsets and 385 independent pairs,
counting all pairs of distinct column types
with their multiplicities. A triple is independent
exactly when its three types are distinct and
their binary XOR is nonzero. Summing the product
of their multiplicities over the $\binom73$ type
triples gives 2192. Hence $A_2=416$ and
$A_3=2608$ after including all smaller sizes.

There is one two-level field per appropriate
affine coset and key, so the exact spectral
data counts are
\[
\begin{array}{ll}
 M(3 A_2/4+7 A_3/8)=2594M,& b=1,\\
 M(7 A_2/4+5 A_3/8)=2358M,& b=2.
\end{array}
\]
The ordinary raw copy takes $n$ bits.
Because the component fills the physical cube,
$M=n$ for $b=1$ and $M=n/2$ for $b=2$.
Aggregate state is thus $2595n$ and $1180n$,
respectively. The bases, parameters and array
keys are regenerated from public size and code,
with no persistent directory. Charge setup,
addressing and the transform by the existing
fixed-width proof, with this smaller constant
prefix and the two levels.

## Exact probe guard and comparison

For the compact choice compute its public
probe bound from $b|E|+(e_b/q)2^{p-d}$,
using the existing exact repeat-suppressed count
on the full raw cube. Use the compact choice
only if all guards hold and this quantity is
strictly less than $(25528/10000)n^\theta$.
The test compares squares with
$(25528/10000)^2 3^m$, a positive rational.
Otherwise retain the ordinary plan. This extra
full component trial costs $O(n^\theta)$ public
planning, like the existing full trials. Build
only the selected state. The uniform prior
probe constants still hold under this rule.

The new label cost is eventually at most
$(A\kappa_0/z+Bz)/\sqrt3$ on the $n^\theta$
scale, using the full-cube negative volume
bound and the phase calculation in record-widths.md.
On each displayed interval the numerator
is convex in $z$. At its two endpoints the
exact rational numerators are

| Interval, in order | Left numerator | Right numerator |
|---|---:|---:|
| First | $21875001/5000000$ | $12187109887/2760000000$ |
| Second | $309296891/70000000$ | $1325546939/300000000$ |
| Third | $2207734503/500000000$ | $21875001/5000000$ |

Cross multiplication shows that the square of
each is strictly below $3(25528/10000)^2$.
On the upper open interval use its continuous
extension at 2. The margin is uniform and the
moment errors vanish, so eventually every
power length in those intervals selects the
compact trial. Irrational rotation of $\xi(m-1)$
gives infinitely many $m$ in each interval's
interior.

At every sufficiently large power length the
prior ordinary plan uses a qualifying larger
fixed prefix of width $p\ge m-1$ and rank
parameter at most 24. Its top spectral
field is at least 11 bits and its actual
top orientation count is at least
$283388748131518773$ by the code-specific
independent basis lower bounds. Its
spectral state alone is therefore at least
$11\cdot283388748131518773\cdot(n/2)/2^{24}$,
strictly more than $2595n$ by integer comparison.
This compares the actual ordinary and compact
states on the same selected subsequence, with
both complete schemes retaining the earlier
uniform rate guarantees and unchanged privacy.
