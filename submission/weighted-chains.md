# Choosing shared chains by exact sparse storage

For the guarded compact trial of shared-chains.md,
also try a cost-sensitive assignment of the same
top spaces. It is a public computation and uses
the same allowable chain inclusions.
In the four-dimensional cover, for a candidate
space $W$ let $A_W$ be the currently unassigned
top spaces containing it. If $A_W$ is nonempty,
use the exact sparse rank count of the array
for $W$ with parents $A_W$. Score this integer
count divided by $|A_W|$ using integer cross
multiplication. Choose the least score, with ties
by larger $|A_W|$, then increasing encoding of
$W$. Assign all of $A_W$ to it. Build the
three-dimensional children by the earlier greedy
cover. Keep both the original and cost-sensitive
initial assignments as trials.

For each trial, improve its chain assignments
in at most 128 rounds. A move may assign one
top space to a different already selected
four-dimensional space contained in it,
or assign one selected four-dimensional space
to a different already selected three-dimensional
space contained in it. An empty array is free.
Evaluate the exact change in total sparse state
under each move, recomputing the union-of-top
constraints only for the affected arrays.
An allowed move strictly reduces total stored
bits. Use the largest reduction, with ties by
top-space moves first, then increasing encoded
source and destination subspaces. Stop if no
strict move exists. Choose the smallest exact
state among the resulting assignments and the
previous selected layout. On equality prefer the old layout,
then the trial initialized by the original cover. Every step preserves one
three-dimensional child per four-dimensional space
and all required inclusions.

The sparse rank recurrence from shared-chains.md
evaluates the counts without data, and all lists
of assignments and candidate subspaces have
fixed size for this bounded support. Each
comparison is polynomial bit work in the
address width, as is each stored record address.
No persistent fitting table or directory is
necessary. The selectors are rebuilt for the
chosen radix chain. The top orientation and
all raw views and states otherwise stay as before.
The final top packing of ten-quotient.md uses
the same exact field sizes on either assignment.
The same arbitrary coset sum witness proves
equality of worst-case probes and messages.
The state comparison is exact for each component.
All earlier bounds apply jointly to the selected
protocol.

At $n=2^{20}$ the cost-sensitive assignment followed
by 13 successful moves gives 120 used four-dimensional
and 53 used three-dimensional spaces. The exact
low coset counts are 2429335 and 2713776,
respectively, with the same 2657024 top records.
With 15-bit top storage the Walsh state is
90152512 bits, down from 91349282.
The exact 75734 probes and upload carry over.

At $n=2^{23}$ the original cover followed by
13 successful moves gives low coset counts
25252237 and 26636864, respectively. With
the same 36119776 top records and the same
selector slots this uses 1045097084 Walsh
bits instead of 1046237486. The exact
416308 probes and 44-bit upload carry over.
These cases illustrate the uniform comparisons.

## Bundled reassignments on full compact components

On a full selected two-bit component with
the shared compact chains, also refine the
two chains above after their individual
moves. Require $p<128$, $1\le d\le5$, and at
most ten designated support axes. Keep the
preceding chosen plan as a trial. No raw
layout, top orientation, code column, or
query projection is changed.

Start separately from each of the two
results of the earlier individual moves.
In the first pass retain that starting
chain's four-dimensional assignments. For each
three-dimensional space $V$ contained in
at least one selected four-dimensional
space, list the selected spaces containing
it. Try assigning to $V$ either the entire
list or any nonempty proper subset of at most
three of them. The destination can be a new
array. Remove the corresponding parent
top spaces from their old three-dimensional
arrays and add them to the new one. Use the
exact sparse counts from shared-chains.md,
including the union of all top-space
conditions for each affected array.
Prefer the largest strict reduction.
Use increasing encodings of $V$, then
the full list, then increasing subset
size and lexicographic space order
to break ties. Repeat at most 128 moves.

In a second pass, for every four-dimensional
space $W$ contained in any top space, try
assigning all top spaces containing $W$
to it. Omit this move if it changes no top
assignment, or if it moves just one top and
does not empty its old four-dimensional
array. For the new or updated array try
each of its three-dimensional children
as its unique lower child. The other
four-dimensional arrays keep their
existing children. For each candidate
recompute exactly the sparse state of
the affected three- and four-dimensional
arrays. Empty arrays use no bits.
Choose the largest strict reduction,
breaking ties by increasing encoded
four-dimensional space and then child.
Repeat at most 24 moves. Choose the
smallest exact state over the two
starting chains and the retained old
plan, preferring the old plan in a tie.

All decisions are made from the public
subspace lists and sparse rank counts.
The support, dimensions, move counts
and sizes of the public lists are
bounded on these trials. The computation
uses polynomial addressed work in the
component's address width and need not
store a persistent directory. Each
result still has one four-dimensional
child per top space, one three-dimensional
child per used four-dimensional space,
and the same quotient alphabet sizes.
The earlier rank tests and decoding
therefore apply without extra probes.

On a full component, for every fixed
nonempty Walsh mask, arbitrary annihilator
coefficient vectors are attainable by
independent mod-five sums of the real
records in its cosets. Thus at each
fixed pair of local masks the maximum
over that component's database has
the same Walsh count, as characterized
by ten-quotient.md. Its raw count and
empty branch also remain the same.
The components occupy disjoint database
bits. For a fixed common mask pair and
target their maxima over databases can
therefore be attained componentwise
at once. This preserves the global
worst-case probes and messages under
the final shared queries. The exact
persistent-state comparison uses the
same combined public plan. Uniform
asymptotic bounds are preserved.

For $n=2^{20}$ the cost-sensitive
starting chain of the earlier
example has state 90152512 bits,
including the 15-bit top records.
Two three-dimensional moves give
90145582 bits. Six four-dimensional
moves then give 89965227 bits, with
the same 75734 probes and upload.

For $n=2^{23}$ the earlier original
cover followed by its individual
moves gives 1045097084 state bits.
Ten three-dimensional moves give
1031271987 bits, and one four-dimensional
move gives 1030927460 bits. The same
416308 probes and 44 upload bits
are attained. Counts and choices
are all the stated exact comparisons.
