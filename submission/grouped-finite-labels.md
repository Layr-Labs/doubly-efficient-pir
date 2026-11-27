# Grouped missing labels for finite block layouts

For a block-layout component with $p$ frequency bits, coefficient
width $b$, and block width $h\ge1$, consider grouping consecutive
labels in packets of $g=2^k$. Try every integer $k\ge1$ with
$g\le\ell$, $g\le2^{h-1}$, and $h+k\le p$.
Write $D=2^h$. Treat the group's $g$ labels as base-$(D+1)$
digits, with the lowest block ordinal least significant. Each label is
still the least member of $[0,D]$ missing among its own $D$
coefficients. The group is a fixed-width $gh+1$-bit field, since
\[
 (D+1)^g/D^g=(1+1/D)^g\le\exp(g/D)\le\exp(1/2)<2.
\]
Store its unsigned ordinal in a zero-padded field. The coefficient
fields and deletion coding are exactly those of the original block
trial. Order group fields by increasing group ordinal, following
the coefficient array.

Calculate $r_j$ as the actual generator rank of the lowest $j$
columns for every eligible $j=h+k$. In a full-rank query the
intersection of the selected frequency subspace with the lowest
$j$-bit coordinate subspace has dimension at least $j-r_j$.
Using a deterministic ordered basis of this intersection and its
extension to the selected frequency subspace, enumerate one
representative per occupied group, then the frequencies within it,
in the same nested Gray order as in regional-replies.md. For each
group read and return its one packed field and the selected
coefficient fields in that order. The client unpacks the packet
using repeated division by $D+1$ and inverts deletion coding
using each selected frequency's low block ordinal within that group.

For the all-ones mask the full generator still has rank $d$, so
$j-r_j\le p-d$ and the label exponent below is nonnegative. The spectral charge,
separately for probes and reply bits, is bounded by
\[
 b2^{p-d}+(gh+1)2^{p-d-j+r_j}.
\]
The exact second-server overhead for this component is
$J=(gh+1)2^{p-h-k}$, versus $(h+1)2^{p-h}$ previously.
The raw charge, rank-drop branches and mask marginals are as in
the starting layout. The entire server view is a deterministic function of the
uniform local mask and the fixed state.

Only group fields for the requested group are decoded. They have
$O(\ell^2)$ bits and use polynomial-in-$\ell$ schoolbook
arithmetic and padded temporary addresses. Only finite block
trials may use these fields. The same role-one storage check applies
after the new overhead is calculated. Include the previous menu in
full, apply any new option only where eligible, and leave the
eventual asymptotic layout comparison unchanged: the uniform lower
bound from the spectral coefficient fields still holds for every
finite layout. The packed lengths do not depend on the data.

For each recorded eligible finite block layout, retain its
raw prefix, suffix, component partition, digit widths and block
widths. Canonical components keep their original rule. In each
block component, try every eligible packet width for the original
code and for each guarded exact or repaired trial code at that
block width, including codes that lose on the ungrouped bill.
Also try the new packet-restricted codes and permutations defined
below. Choose the least tuple (joint component certificate,
exact overhead, group size), breaking any remaining ties by the
existing deterministic order of codes and increasing order of
packet rank restriction and span bases. The original component
is the first trial and has group size one. Every group option has
overhead at most that of the original block component because
$gh+1\le g(h+1)$. Keep the original layout in the global menu,
placing its grouped extension after it on a tie. The extension
uses the same query words.

The setup may buffer one group of labels while writing each
coefficient at its own bit address, then write one complete
packet at the group's addressed position. All local packet
operations, loops, temporary arrays and their addresses use
at most polynomially many bits and bit operations in $\ell$
per scheduled group. The total finite layout setup is still
$O(n\operatorname{poly}(\ell))$; the new per-query operations
are bounded by the ungrouped coefficient count times a
polynomial in $\ell$, in addition to the raw work. Grouped
fields read by the server are persistent and charged in
full. All stores and temporary work by the client are
charged, including every access to the packet buffer.

At $n=10^8$, keep the exact layout and pair change in
pair-column-repair.md. In its $p=19,h=14,d=c=5$ and
$p=15,h=10,d=c=4$ components, try $g=16$. The exact
ranks of the lowest $h+4$ columns in these generators
are 5 and 4, respectively. Each component has two occupied
groups and packet sizes of 225 and 161 bits, respectively. The
label charges and overheads change from 480 to 450 and
from 352 to 322. The common certificate is at most 4336084
bits. The packed layout stores 100000000 bits on role zero
and 99999924 bits on role one. This explicit trial leaves
the lead $p=23$ component unchanged.

## A restriction through the packet boundary

The menu also allows a generator chosen with the first $h+k$
columns restricted to the first $c'$ message coordinates.
Use the same conditional-expectation rule with width $h+k$,
all other columns unrestricted, and the existing admissible
dimension interval for $d$. Check $1\le c'\le\min(d,h+k)$,
$p-d\ge h+k-c'$, and the original repeated guard $A<2^p$.
Evaluate the distinct raw union by the guarded proper-span
table of finite-layout.md, skipping this extra trial if its
cap is exceeded. The representation still uses block width
$h$ and the grouped label field. This prefix restriction
is public and $r_{h+k}\le c'$. Use the exact rank in the bill.
Test these additional trials after the original and
fixed-generator packet trials.

For $n=10^8$, this restriction improves the lead $p=23$
component further. Use $b=h=11$, $d=5$, $k=1$ and
$c'=4$. Conditional expectation gives the generator
columns, in order,
\[
(1,2,4,8,15,3,5,9,14,6,10,13,
16,23,27,28,17,22,26,29,18,21,25).
\]
Their exact raw union size is 76918 and repeated volume
is 86656. The packed reply has at most $2^{10}$ packets
of 23 bits, for a whole joint component bill of
$11(76918+2^{18})+23\cdot2^{10}=3753234$.
The exact overhead is $23\cdot2^{11}=47104$. Combining
this with the other two grouped components above gives
a common bound of 4335060 bits, with exactly 100000000
bits of role-zero state and 99997876 on role one.
The additional public trials add at most
$2^{3d}\operatorname{poly}(\ell)$ work per component.

## Reorder a generator without changing the raw bill

A third option starts with any admissible guarded exact or repaired
generator at the same block width. Its proper-span counting
table contains the span of every subset whose span is proper.
If the table cap is exceeded, skip this option.
For each span in the terminal table count how many original
columns lie in it, including repeated columns and zero columns.
For a packet with $j=h+k$, consider every span containing
at least $j$ original column positions. Place its least $j$
column positions first, in increasing order, followed by the
other positions in increasing order. Also include the original
order. Evaluate the exact low rank of each such permutation
and choose by the public bills; ties use the same increasing
pivot order on bases used by the span table. The resulting
low rank may be smaller than the rank of the chosen span.
This requires at most a polynomial factor per table entry
and group width.

Permuting columns permutes the raw offset indices and preserves
the repeated volume and exact distinct union cardinality. The
coordinate permutation is part of the public generator, and
both servers and the client use that generator in their original
raw and spectral operations. The underlying coefficient
coordinates do not need to be permuted in the setup. The new
packed spectral count uses its exact low rank; there is no
need for the permuted code to pass the old individual-block
rank cutoff, since its new packet bound follows directly from
rank and the full-rank condition. The distinct raw offset
enumeration and correction set both use the permuted code.

At $n=10^9$, use the extended probe-first search at trial
width 8 and seed $j=0$. Here $\ell=30$, $B_0=7$ and the
prefix cap is 16201108. The exact feedback calculation
below records the visited prefixes, residual suffixes, and
sums of component overheads.

| Prefix $a$ | Suffix $s_f$ | $\sum J$ | Next prefix |
|---:|---:|---:|---:|
| 0 | 0 | 74998 | 74998 |
| 74998 | 10 | 75190 | 75180 |
| 75180 | 84 | 75190 | 75106 |

Each row uses the least $(V,J,h,c,d)$ separately in its
components over the full extended menu. The third row is
evaluated within the six-evaluation limit and recorded
because $75190\le75180+84$. For exact reproduction,
grouped-witness.py implements the bounded feedback rule,
component search, conditional-expectation columns and
proper-span counts using just integers. The component
parameters before grouping are as follows. $E$ denotes
the distinct union cardinality and $V$ the joint component
bill.

| $p$ | $b$ | $h$ | (c) | $d$ | $E$ | $J$ | $V$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 26 | 14 | 14 | 6 | 6 | 624262 | 61440 | 23481172 |
| 22 | 14 | 12 | 4 | 5 | 55782 | 13312 | 2622612 |
| 17 | 12 | 12 | 4 | 4 | 3504 | 416 | 140768 |
| 13 | 13 | 13 | 3 | 3 | 308 | 14 | 17330 |
| 7 | 8 | 7 | 2 | 2 | 14 | 8 | 376 |

For its lead $p=26,c=d=6$ component the initial columns,
in order, are
\[
\begin{split}
 &(1,2,4,8,16,32,63,7,25,42,52,13,22,\\
 &\qquad 35,26,44,49,11,14,50,55,19,28,56,37,41).
\end{split}
\]
These have repeated volume 715778. Remove position 6.
The proper-span recurrence returns 2003 terminal spaces,
with total count $K=422251$. The 62 hyperplanes have
aggregate count 393730 and Walsh coefficient $-108404$
at replacement 21. The exact raw count is therefore
$2\cdot422251-(393730+108404)/2=593435$.
The repeated-volume table on the removed columns has sum
494593 and Walsh coefficient $-123905$ at 21, giving
$(3\cdot494593-123905)/2=679937<2^{26}$.
The replay checks every allowed pair of position and new
column. It obtains the least guarded first-sweep tuple
$(|E|,i,w)=(593435,6,21)$ and the next minimum union
593435, so the prescribed strict rule stops at that final
generator. Thus this is among the admissible repaired trial
codes considered by the grouped extension, whether or not
it is chosen by the ungrouped comparison. The direct
proper-span replay of the reordered generator separately
confirms the same counts.
The hyperplane with normal 2 contains these 15 positions
of the resulting generator:
\[
 0,2,3,4,5,6,8,10,11,15,16,22,23,24,25.
\]
Their rank is 5. Move them first and use $g=2$.
The 29-bit packet yields spectral charge $29\cdot2^{10}=29696$
for its labels and exact overhead $29\cdot2^{11}=59392$.
Keep the other codes above and group the $p=17,h=12$
component with $g=16$, saving 30 bits in label traffic
and overhead. Including the 52 upload bits, the exhibited
common certificate is 25874222 bits, with exactly
1000000000 bits on role zero and 999997848 on role one.

The coefficient at frequency $s$ and group field at ordinal $u$
are at bit addresses
\[
 B_{\mathrm{array}}+bs,\qquad
 B_{\mathrm{array}}+b2^p+(gh+1)u.
\]
Compute these public-base, constant-width products by the
addressed arithmetic of addresses.md, charging every bit
access; ordinary schoolbook multiplication also suffices
within the finite branch's polynomial factor in $\ell$.
Every participant can recompute the plan from $n$ before
the query is issued. The client reads the replies by the
same charged serial interface, regenerating the group and
frequency orders and unpacking only fields it uses for
recovery. All other received bits still count in the
communication and are scanned through that interface.


## Reproduce the finite membership and arithmetic

Run the supplied grouped-witness.py under Python 3.
Its two traces use the zero seed of the extended probe-first
search and certify the actual visited layouts, followed by the
component bills and exact role-one state. The replay first
reconstructs each necessary finite component by its prescribed
selection order. A proper span is encoded as the bitset of its
members; adjoining a column unions that bitset with its XOR
translate. Equal columns can be handled as a group: all
nonempty selections of their copies have the same span and
contribute the count multiplier $2^{\text{copies}}-1$.
At every stage previously realized spans are retained by
omitting the incoming columns. Thus counting grouped equal
columns checks the same proper-span cap as the one-at-a-time
algorithm. For the sweep replay, the unchanged proper subsets
and the hyperplanes containing the replacement determine its
exact union directly, without the optional Walsh batch. The
program is an exact certificate replay for the two fixed
lengths. The uniform protocol still uses the charged general
algorithms above.
