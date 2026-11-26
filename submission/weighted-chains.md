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
