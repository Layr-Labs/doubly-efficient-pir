## 54. A public coordinate order for padded record arrays

After selecting the entire Sections 1–53 plan,
consider reordering the generator columns of each
executed padded two-bit-record component with a
fixed or compact nested layout. Keep its designated
layout coordinates and their relative positions
unchanged. Permute only the other coordinates.
This changes the association between raw offsets
and the in-range padding cutoff, while preserving
the record-domain size, message dimension,
orientations and spectral list length.

Test the forward and backward cyclic shifts of
the increasing list of nondesignated coordinates,
and its reversal. Each trial is a public binary
coordinate permutation $\pi$. Its code is
$\pi(C)$ and its raw union is $\pi(E)$, by
coordinatewise multiplication. In particular both
repeated moment sums of Section 40 are unchanged.
Generate the trial union directly by the ordinary
codeword support and Gray scans of Section 13.
Each codeword's support can be permuted once before
its scan. This costs only $2^d$ times a fixed
polynomial in the address width beyond the original
$O(n^\theta\log_2 n)$ raw enumeration bound.
The number of such trials is fixed.

For $d\le5$, also start at the old order and run at
most two greedy transposition rounds. Each round
tries all two-coordinate swaps outside the layout
support, chooses the least new weighted raw count
with integer-index tie order, and stops if none
strictly reduces it. To evaluate these counts
without generating a raw list for every swap, use
the following exact subspace sum.

For a subspace $U\subseteq\mathbb F_2^d$, put
$\mu(0)=1$ and $\mu(U)=-\sum_{W\subsetneq U}\mu(W)$
for $U\ne0$. Let $F_U$ be the bitmask of generator
columns orthogonal to all of $U$. A point $x$
is raw precisely when its message kernel
\[
 K_x=\{v:x\odot c(v)=0\}
\]
is nonzero. Since
$\sum_{U\subseteq K_x}\mu(U)$ equals one for
$K_x=0$ and zero otherwise, the raw membership
indicator is $-\sum_{0\ne U\subseteq K_x}\mu(U)$.
The predicate $U\subseteq K_x$ just requires
that $x$ be supported on $F_U$. Consequently,
if $D(F,q)$ counts submasks of $F$ below integer
$q$, the exact weighted raw maximum at padded
bit length $n$ is
\[
 B^{(2)}=-\sum_{U\ne0}\mu(U)
  \left(D(F_U,\lfloor n/2\rfloor)+
        D(F_U,\lceil n/2\rceil)\right).
\]
For $D(F,q)$ scan the bits from highest to lowest,
following the prefix of $q$. At each one of $q$,
the alternative zero at this position contributes
two to the power of the number of lower free bits.
If the one is forbidden by $F$, stop after that
contribution. Return the accumulated count,
excluding the equal word. For a cutoff at or
above the whole domain, return all submasks.
This proves the count including odd values of $n$.

There are only a fixed number of subspaces and
signed coefficients when $d\le5$. The transposition
scores take a fixed polynomial in the address
width, independent of the raw list size, even
after charging every integer addition and bit
address. Once the best trial is selected, form
its exact raw list using the original scans.

For the old fixed-length mode, require a legal
target outside $E$, so its old direct upper is an
exact worst-case probe and reply count. For the
old compact mode, require one of the exact
witnesses of Section 44 as applied to its selected
layout. In either case Sections 48–49 and 52
preserve this actual lower for the selected code.
Otherwise use the original order. With such a
witness, the direct upper for a trial equals the
trial's new $B^{(2)}$ plus the same Walsh upper
as before. Use a trial only if its $B^{(2)}$ is
strictly smaller, choosing the least and resolving
ties by the stated trial order. Its unchanged
upload and strict upper comparison give a strict
worst-case probe gain within that component and
no worst-case communication increase. This is a
comparison of maxima, including all masks and
databases.

The retained selector and layout lengths of
Section 52 are invariant. The permutation fixes
the designated support. It thus preserves each
$H_j$ and its pivots, and maps its cosets
bijectively. The constrained $y$ subcubes used
for the reachability tests have free coordinates
outside that support, so $\pi$ gives a
bijection of their witnesses and preserves the
nonempty orientation tests. Also $|E|$ and
therefore the number of stored mode entries stay
the same. Format the newly selected Walsh state
by the same setup, addressing and parsing rules
on its permuted code and the original database.

All choices are public. Coordinatewise punctured
flat correctness still holds for the chosen
code, and the two marginal masks are still
uniform at the original width. The overhead of
the added public scans and small-dimension scores
is within the existing addressed online envelope.
Only chosen states are materialized, so the
$O(n\log_2 n)$ setup bound remains. In a composed
plan of Section 51, apply the reordering to each
selected part without redoing that plan choice.
The true worst-case probe and communication
comparisons compose by the additive maxima of
Section 51, and each persistent length is unchanged.
The $2.641N^\theta$ direct bound and all six
structured envelopes continue to hold.

## 55. A strict padded-size comparison

Take $n=996146$, with record width $p=19$ and
$498073$ real two-bit records. Here the ordinary
greedy wide trials at dimensions 2 through 6
give the following weighted raw counts and fixed
and rotated direct upper counts. These use the
column recurrence of Section 1 and the padded
rank count of Section 31.
\[
\begin{array}{c|r|r|r}
d&B^{(2)}&\text{fixed 32-coefficient}&
               \text{rotated 32-coefficient}\\\hline
2&508&307708&305253\\
3&4176&157776&156550\\
4&14912&91712&91100\\
5&37448&75848&75543\\
6&91260&110460&110309
\end{array}
\]
At this width the earlier binary, padded pair
and eight-coefficient families have actual lower
witness minima $93046$, $78536$ and $76452$,
respectively. The fixed option qualifies and
its dimension-five trial is the unique minimum.
The rotated trial qualifies against that exact
fixed count and also minimizes its family.
All these uploads have at least 38 bits, and
the wide trials have exactly 38. A valid high-half
record outside $E$ exists because the high-half
real part has $235929$ records and $|E|=18820$.
The high generator column is nonzero and $d=5$,
so the compact and nested layouts attain their
direct count $75542$ by the high-half witness
of Section 44. The rank-selected layout shortens
to the same nine layout positions listed in Section 53.

The full recursive split of Section 51 is
declined at this size. Its two parts would have
lengths $524288$ and $471858$. The minima below
are lower bounds over all possible earlier
families on either part:
\[
\begin{array}{l|r|r}
 &524288&471858\\\hline
\text{binary}&51588&51396\\
\text{plain odd radix}&49704&\text{ineligible}\\
\text{pairs}&45608&45480\\
\text{eight-coefficient chunks}&44584&44484\\
\text{fixed or variable 32-coefficient}&44072&43640
\end{array}
\]
The recursive tail possibilities do not lower
the $43640$ bound. The integer routine for
these tables is as follows. For a binary leaf
with width $b$, evaluate every permitted greedy
dimension $d$ and the exact in-range raw count.
All relevant widths fail the header packing
test, so add $2\cdot2^{b-d}$ when a legal
masked word outside $E$ exists. At a possible
binary split minimize also the sum for the
forced-dimension power head and the smaller
binary tail. For plain record, pair and
eight-coefficient variants apply the public
prefix and dimension intervals of Sections 27,
29 and 34, and use the exact padded raw
counts plus the fixed Walsh lengths whenever
a legal record outside $E$ exists. A point
mass attains the paired read bound. For
the 32-coefficient modes the raw count plus
$74g$ is already a simultaneous lower, since
every nonempty chunk costs at least 74 bits.
With no legal outside record take the raw
lower only. To account for full recursive
splits on a tail, also minimize against the
sum of these lower bounds for its own head
and recursively smaller tail. All counts
use the stated greedy columns and distinct
offset enumeration. This gives
$44072+43640=87712$ as a lower for the
proposed split, exceeding the earlier direct
upper $75542$.

For the selected dimension-five component,
the two exact transposition rounds swap
coordinates $(5,18)$ and then $(7,12)$, using
zero-based bit indices. They give weighted
raw counts $37328$ and $37316$, versus
$37448$ in the old order. The cyclic shifts
and reversal do no better. These exact
counts follow from the subspace sum of
Section 54, or by enumerating the distinct
offsets of the reordered columns. The
highest generator column remains nonzero,
and the real high half still has eligible
targets because the union size is unchanged.
Thus the new direct sum is also attained.
The exact worst-case probes decrease from
$75542$ to $75410$, and communication from
$75580$ to $75448$. Both persistent lengths
stay the same.
