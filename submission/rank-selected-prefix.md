## 44. Exact compact worst cases and shorter orientation supports

Let $\ell(g)=\lceil3g/5\rceil$. For any $g$ one
can prescribe $g$ chunk integers for which the best
compact mode has exactly $\ell(g)$ short chunks.
To see this, write $g=5t+u$, $0\le u<5$, and use
$t$ copies of each quotient, with remainder zero.
All five quotient values occur in the alphabet since
$4\cdot2^{72}<5^{32}$. Then add $u$ distinct
quotients as follows. For $u=0,1,2$ take any such
set. For $u=3$ take $\{0,1,2\}$, and for $u=4$
take $\{0,1,2,3\}$. Each compact mode's long
pair includes two of the first $5t$ quotients
per five-copy cycle. At $u=3,4$ the residual set
meets all four long pairs. Thus the least long
count over the modes is at least
$2t+\lfloor2u/5\rfloor=\lfloor2g/5\rfloor$.
Together with Section 42 this proves the claim.

In a selected compact plan the raw maximum
$B^{(2)}$ occurs with raw mask zero, so a valid
target record outside $E$ attains the maximum
raw reply and a nonempty Walsh reply at once.
There is a database realizing any prescribed
mod-five values on its annihilator whenever
every coset of $L_y$ contains at least two
fully in-range record slots. Indeed assign
each coset any desired residue sum using two of
its independent digits from 0 through 3.
The quotient Walsh transform is invertible
over $\mathbb Z/5\mathbb Z$, so the coset
sums determine arbitrarily prescribable
annihilator values. At power sizes all slots
are in range and $d\ge1$, which suffices.
At a padded size it suffices that $d\ge2$,
the highest generator column is nonzero, and
a valid record with high bit one lies outside
$E$. For this target $L_y$ has a vector with
high bit one, so every coset intersects the
fully in-range lower half in $2^{d-1}$ slots.
The validity and absence test may restrict to
fully in-range records, by a scan of the sorted
raw union for a missing integer above $M/2-1$.
In these cases the exact compact worst-case
probe and reply counts both equal
$V_{\mathrm{compact}}$. Communication adds
the fixed $2p$ upload bits.

For every other enabled size, the lower-half
witness of Section 43 remains available.
Choose the $g/2$ independent chunks with the
quotient construction above, then duplicate
them across the highest frequency as in
Section 43. The best compact mode now has
exactly $2\ell(g/2)$ short chunks. This gives
a lower witness
\[
 Q_{\mathrm{compact}}=B^{(2)}+2+75g-2\ell(g/2)
 \ \ge\ V_{\mathrm{compact}}-1.
\]
Whenever $2\ell(g/2)=\ell(g)$ the exact
compact direct upper is attained in this
case too. The same witnesses certify replies.

The directions of the Walsh chunks can use
any public set $I$ of at most a fixed number
of coordinates, using its increasing order
where the layout previously used the first
$K$ coordinates. Rank selection within $I$,
pivot-zero cosets and chunk enumeration use
the same operations of Sections 34 and 37.
One can permute the coordinate indices during
those calculations, keeping the original
record addresses. Address construction costs
$O(\log_2 n)$ per chunk because $|I|$ is
bounded. For fixed code, the raw offsets and
queries stay identical.

When the compact predecessor uses the small
ordinary prefix of Section 37, and one of the
exactness conditions above holds, try
shortening its orientation support as follows.
Use $d\ge1$. For each nonzero message normal
$h$ in increasing integer encoding order, with
its first message coordinate the least significant
bit, inspect the
columns among the lowest $p-1$ coordinates
perpendicular to $h$. If there are at least
$d+4$, take their first $d+4$ indices as $I$.
These columns have rank at most $d-1$, so their
annihilator contains a five-dimensional
subspace $P$ for the same zero-set layout rule.
Store the compact format with the new layout
only if it reduces the number of orientations,
choosing least count and then least normal.
Every nonempty reply still has $g$ chunks.
The identical direct bound $V_{\mathrm{compact}}$
and fixed upload therefore preserve or improve
both worst cases against the exact predecessor.

For codes with nonzero generator columns on
$I$, $P$ contains no coordinate unit. For
fewer than five zeros, the chunk orientation
contains precisely those zero-coordinate
units, since its other independent directions
are in $P$ and vanish on the zero coordinates.
For at least five zeros it consists of the
chosen five units. Thus a plan storing the
layouts for all possible zero sets has exactly
$\sum_{j=0}^5\binom{|I|}j$ orientations.
Each zero set of size at most five is a
possible local query pattern, and each yields
a different orientation. At $n=2^{20}$ the
ordinary selected $d=5$ code has first-ten
columns $(1,2,4,8,16,31,7,11,21,25)$ and
its next nine are $(13,14,19,22,26,28,3,5,9)$
in integer bit-vector notation. The normal
$2$ gives at least nine permitted columns
from the lowest 18. The layout count falls
from $638$ to $382$. This saves $608M$
persistent Walsh bits while keeping the
same exact worst-case probe count $75734$.
The search costs a fixed polynomial in
$p$ in this option because $d\le11$ and
each orientation support uses at most 16
coordinates. Scanning raw offsets for the
exactness witness stays within the existing
online and setup bounds.

## 45. Length-24 orientation support with smaller raw moment

Also try a new fixed prefix of length 24 when
$p>24$ and $d\ge19$ in the dimension range
of Section 37. Let $W$ be the first three
coordinate directions' span in $\mathbb F_2^5$.
Index the 24 prefix positions, in increasing
order, by $a\in\mathbb F_2^5\setminus W$.
Define the five-dimensional $P$ to be the
span of the evaluations $a\mapsto v\cdot a$,
$v\in\mathbb F_2^5$. The 24 labels span
$\mathbb F_2^5$: any $w\in W$ is the sum
of two labels $a$ and $a+w$, and the labels
include the two other coordinate units.
For any nonzero $v$, the full evaluation on
$\mathbb F_2^5$ has weight 16. Deleting $W$
removes four ones unless $v\perp W$, when
it removes none. Thus the 31 nonzero words
have weights 12 (28 words) and 16 (3 words),
all even. The orthogonal complement of $P$
is a dimension-19 code. Use its canonical
basis in the first 19 message coordinates
to initialize the 24 generator columns,
as for the existing length-16 prefix.

Use the balanced positive and negative
conditional-expectation rule of Section 40
with weight $D=10^6$ on the negative volume.
The initial factor for both expectation
formulas is
\[
  \kappa_{24}=1+28\cdot3^{-12}+3\cdot3^{-16}.
\]
This follows from the character expansions
of Section 40 with normalized signed ratios
$1/3$ and $-1/3$, since all words of $P$
have even weight. The same exact weighted
Walsh column choice gives
\[
 A^-_p\le(1+10^{-6})\kappa_{24}2^d(3/2)^p,
 \qquad
 A^+_p\le(10^6+1)\kappa_{24}2^d(3/2)^p.
\]
Discard a candidate with repeated raw volume
at least $M$. Use the five-dimensional
orientation rule of Section 37 for this
$P$ and the compact format of Section 42.
Both exact selector setup and local replies
have the same respective $O(n(\log_2 n)^2)$
and $O(T(n)\log_2 n)$ bit bounds. The
orientation count is $\sum_{j=0}^5\binom{24}j$,
a fixed constant, and is charged in the exact
state $76bM/32+2M$ for the Walsh role and
$n$ bits for the raw role.

Compare against the plan after Section 44.
If that plan uses a compact format, use the
exact compact witness or $Q_{\mathrm{compact}}$
from Section 44, with the same upload. For
a compact plan already shortened by Section
44 use its direct upper minus one as the
lower witness, using the same lower-half
duplication construction: its directions
were restricted to the lowest $p-1$
coordinates and all conditions of the
lower-half witness still hold. If the old
plan uses no variable-prefix mode, use the
preceding lower witness as in Section 41.
If it uses the noncompact variable-prefix mode,
skip this trial. That exceptional case occurs
at only finitely many widths, by Section 43.

For each trial let $V=B^{(2)}+2+75g-\ell(g)$,
$Q$ be that preceding lower witness and $J$
its upload. Accept it only if $V<Q$ and
$2p+V\le Q+J$. Choose least $V$, then least
state and least dimension. This permits
the larger fixed linear state only with a
strict worst-case probe reduction and no
increase in worst-case communication.
The choice is public, and all other
privacy and correctness arguments apply
because the same punctured-flat proof and
compact decoding apply to each candidate.
The $O(n^\theta\log_2 n)$ work of generating
each public trial fits the old online envelope,
including when it is discarded.

At all sufficiently large widths let
$d_0'=\lfloor\xi p\rfloor$. With the trials at
$d_0'$ and $d_0'+1$, the convex crossing
comparison of Section 41 gives a trial of
cost at most
\[
  \sqrt{3(1+10^{-6})\kappa_{24}(93/40)}
     \,N^\theta+2 .
\]
If it fails a guard, the chosen earlier upper
is at most this plus the earlier dyadic
lower-witness gap $N^\theta/[1000(\sqrt3-1)]$
and $O(1)$, since the compact gap is at most
one and the only potentially shorter upload
differs by at most four bits. The square-root
constant is strictly below $2.6412$ by
squaring and comparing rational integers.
The earlier witness-gap coefficient is below
$0.0014$. Therefore the final worst-case
probe count is strictly below $2.643N^\theta$
for every sufficiently large $n$. The
selected large trial has $R=\Theta(n^\theta)$
and a nonempty branch, so keeps the same
exact growth indices and all six structured
bounds.
