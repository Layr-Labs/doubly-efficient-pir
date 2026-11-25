## 13. Reading each raw offset once

The predecessor implemented in Sections 1–12 keeps
the codeword-subspace blocks as separate read lists. This
refinement generates their union in public scratch and reads
each offset once. It also considers one additional code
dimension using the comparison in Section 14. All physical
table layouts are as before for the selected dimension.

For any selected code, first enumerate the same $A$ entries
of the multiset using the Gray scans of Section 12, without
reading the raw database. Sort their $m$-bit addresses and
retain one copy of each distinct word. The resulting list is
exactly the set $E$ of Section 1, in increasing numeric
order. Server 0 scans the list and reads and returns one
bit at each translated address $r+x$. Server 1 tests
membership and performs the same original Walsh query
on the corresponding selected code, as in Sections 8–12.

The client generates the same sorted list. In the $y\in E$
case it finds $y$ by binary search and uses its bit in the
raw reply. In the other case it computes the original
$x_v=y+y\odot c(v)$ for each nonzero $v$ and looks up its
position by binary search. The $x_v$ are distinct for that
case; removing other repeated occurrences does not change
the puncture sum. The Walsh reply and the reconstruction
of its full flat sum are those of the selected dimension.
Every read address and reply remains a deterministic
function of a single role's original private query and
public inputs and fixed preprocessed data. The same
complete-view proof applies.

Here is an explicitly addressed sort with $O(A m)$ work
up to a smaller additive term. Choose a digit width
$q=\max\{1,\lfloor m/8\rfloor\}$ and store each generated
address with its separate binary digits of at most $q$
bits, low digit first. There are a uniformly bounded
number of digits. While generating a codeword's block in
Gray order, maintain these components by the same
one-coordinate toggle. Their mask and updated position
are obtained through the precomputed basis data of the
block. Initialization of all blocks takes
$O(2^d\operatorname{poly}(m))$ work, and the scan takes
$O(A m)$, counting all word-size digit and record moves.

Perform stable counting passes on these digits, from least
to most significant. For each pass zero a temporary count
array of length at most $2^q$, count entries, take its
prefix sums for destination offsets, and scatter into a
second record array, in the current list order with
incremental per-digit pointers. Addressing an entry of
either array uses additions, comparisons and constant-stride
address arithmetic on $O(m)$-bit numbers. Keep the records
at a fixed number of words, using power-of-two padding if
needed. Addressed word moves cost $O(m)$, including all
bits moved. No variable shift of a full word is required to
extract the current digit because its value is a separate
record word. Thus a pass costs $O((A+2^q)m)$ and gives the
same sorted order as binary integer comparison after the
last digit. An addressed equality scan constructs the
distinct list in $O(A m)$ bit work.

All temporary sorting scratch, including its creation,
is charged online. Binary search of the sorted output
uses $O(m)$ addressed steps on $O(m)$-bit words; for
each of at most $2^d-1$ puncture points this fits the
subleading $2^d\operatorname{poly}(m)$ work bound.
Reading and buffering the replies and the actual Walsh
and raw scans retain their original address charges.
The additional $A m$ work is within $O(T(n)m)$
for either choice of dimension in Section 14. The
sorting and raw-list scratch hold $O((A+2^q)m)$
bits, including both record arrays. Reply buffers
hold $O(T(n))$ bits, and the code, field and
per-list basis scratch are bounded by the same
overall online work bound. No record array
survives the retrieval.

## 14. Comparing two neighboring dimensions

For a given $m$, let $d_0=\lfloor\xi m\rfloor$ as in
Section 1 and $d_1=d_0+1$. Generate the public code once
for each dimension by the same conditional-expectation
rule, evaluated with the exact integer transform in
Section 12. For $j\in\{0,1\}$ write $A_j$ for the
raw multiset length of that code and $R_j=2^{m-d_j}$.
The expectation bound is valid for both dimensions.

First discard the trial dimension if $d_1>m$ or
$A_1\ge N$. When $A_1<N$, all its nonzero codewords
are nonzero, and its union is proper, since a zero
codeword contributes an entire $N$-point raw block.
Thus all earlier code and affine-flat proofs apply
to the trial dimension. If it was not discarded,
choose it exactly when
\[
             4(A_1+2R_1)\le4A_0+7R_0.
 \tag{9}
\]
Otherwise choose $d_0$. All comparisons use integers.
Prepare only the final dimension's layout and all actors
use that choice. The packed header tests and the exception
layout are applied with the selected dimension, including
their uniform fallback. For both choices that pass the
base coding test, the proof of eventual savings in the
Walsh reply applies because the header-bias condition
only changes by at most one in $d$. For each fixed
choice $A_j\le4R_j$, so packing gives an eventual
fixed-factor improvement over the unpacked version
at that same dimension.

For the repeated-raw predecessor at $d_0$, the nonempty
Walsh reply requires at least $7R_0/4$ bits. At a size
that uses the base fallback it requires $2R_0$ bits,
which is even larger. A mask with such a reply exists
for each target, since the union is proper. The
predecessor's worst probe count is therefore at least
$A_0+7R_0/4$. In the trial dimension, the new total
is at most $A_1+2R_1$, even before deduplication and
without requiring any packing success. Inequality (9)
makes the comparison safe. If the dimension does not
change, the coefficient set and role-1 charge are exactly
as before, and the raw count only decreases. At each
input size the worst-case probe count over databases,
targets and masks is at most the packed repeated-offset
$d_0$ predecessor’s worst-case probe count. For example at $n=32$, changing from $d_0=1$
to $d_1=2$ can raise the raw reads from one to eight at
target and mask zero, even as the worst-case bound
decreases. By Section 9 the refined protocol also keeps that predecessor's eventual fixed-factor
saving relative to the original unpacked $d_0$ scheme.

For an explicit uniform improvement on infinitely many
dimensions, let $f=\xi m-\lfloor\xi m\rfloor$. The expected
list bound and $R_1=R_0/2$ give
\[
 \frac{A_1+2R_1}{R_0}
 \le 1+2^{1-2f}.
\]
Whenever $f\ge9/10$, the right side is at most $8/5$,
since $2^{-4/5}<3/5$. For large $m$ with such $f$,
$A_1<N$ because $A_1\le2N^\theta=o(N)$, and (9) holds.
The new count is then at most $32/35$ times the
predecessor's worst count. There are infinitely many
such $m$. Indeed $\xi$ is irrational. For any interval
on the circle and any sufficiently small positive
$\varepsilon$, the pigeonhole principle applied to
a sufficiently long sequence of multiples of $\xi$
gives a positive step whose fractional part is within
$\varepsilon$ of either zero or one, and is not zero.
The first full traversal by that step leaves gaps no
larger than the magnitude of the step, in the forward
or backward direction as appropriate. The sequence of
multiples thus meets any interval longer than that gap, and the same argument starting at any index
shows infinitely many returns to the interior of
$[9/10,1)$. Input sizes with those dimensions
give the stated uniform ratio. Both selected dimensions eventually have at least
two nonzero-message blocks, all of which contain zero.
Deduplication saves a positive number of raw reads
even if the comparison in (9) is an equality. Hence
the improvement is strict at every sufficiently large
size, with the fixed-factor savings on the indicated
subsequence.

A direct uniform upper bound also follows. Put
$z=2^f\in[1,2)$. For sufficiently large $m$ the
trial passes the rank test. If chosen, the count is
at most $(2/z+z)N^\theta\le3N^\theta$. Otherwise
the failure of (9) implies
$A_0+2R_0<A_1+(5/4)R_0$. This is at most
$(2/z+5z/4)N^\theta\le(7/2)N^\theta$.
The two endpoint maxima follow by convexity
in $z$. This sharpens the predecessor's direct
$(9/2)N^\theta$ upper envelope from Section 5 and
the fact that packing only reduces Walsh probes.

The worst count remains $\Theta(n^\theta)$: a nonempty
reply exists and costs at least $7R_j/4$ for the
chosen $j$, and $R_j\ge N^\theta/2$ in both dimensions.
For both codes $A_j\le2N^\theta$, so even when sorting
repeated input entries the online work analyzed in
Section 13 is $O(T(n)m)$. The additional
digit initialization cost is absorbed since
$2^q\le2N^{1/8}$. Building both public codes, field
setup, solving the systems and postprocessing the
puncture positions all take $o(N^\theta)$ with their
fixed log factors, just as in Section 12.
The raw table remains $N$ bits, the Walsh layout
remains $O(N)$ bits, and the new exception regions
have no greater size than those under the old
dimension, because $R_1=R_0/2$. Other persistent
regions are as in Section 10 for the selected fallback
or packed mode. The aggregate is $3N$ in fallback
and $13N/2$ plus the actual exception region bits
in packed mode. Sorting uses no persistent
data or hints. Setup of the chosen layout and both
code choices retains $O(Nm)$ total bit operations.
Query and reply sizes, perfect one-server privacy,
and all six structured envelopes therefore hold for
the refined proof.
