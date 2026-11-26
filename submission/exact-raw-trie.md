# Exact maximum across translated logical raw offsets

Apply this trial after the compact address trial and
before changing Walsh orientations. Use the same
bounded-width, nonzero highest-column and occupancy
conditions as compact-order.md. Keep the preceding
selected logical order as a trial. Also try the 32
triangular seeds there with row rotations of
$j\Delta$ positions, for $\Delta=1,3,5,7$.
Every map is an invertible linear address order,
and its highest row still includes the highest
physical coordinate. Choose the least exact raw
maximum, breaking ties among new orders by increasing
stride and then seed index. Apply the winner only if
its maximum is strictly below the preceding order.

## Exact trie recurrence

Let $A=J(E)$ be the distinct logical offset set for
one order. Since $J(r)$ ranges over all physical
addresses, the needed maximum is over all binary
translations $x$ of $A$. Write $q=\lfloor s/b\rfloor$
and $\tau=s\bmod b$. A translated address strictly
less than $q$ contributes $b$ raw bits, equality
contributes $\tau$, and a greater address contributes
zero. If $q=M$ use $b|A|$ directly.

Use the binary trie of $A$ compressed by removing
unary chains. A recursive value is conditioned on
the translated prefix matching the cutoff so far.
At a skipped chain of uniform address bits, if any
cutoff bit there is one, choose the translation to
match the earlier bits and give a zero at that bit.
Then the whole subtree contributes $b$ times its
size, the largest possible value. If all skipped
cutoff bits are zero, match them. Any earlier first
difference would put the whole subtree above the
cutoff and cannot improve the result.

At a true split bit $j$, let $n_0,n_1$ be its child
sizes and $F_0,F_1$ the recursively optimal suffix
values. If $q_j=0$, either child can be chosen as
the equality child and the other is entirely above.
The value is $\max(F_0,F_1)$. If $q_j=1$, the
non-equality child is fully below the cutoff and
the value is
\[
              \max(bn_0+F_1,\;bn_1+F_0).
\]
At an equality leaf the value is $\tau$, after
accounting for any remaining skipped bits.
The empty set has value zero. In every case
only one equality branch continues. Thus its
suffix shift decisions do not constrain any
other recursive branch of the chosen optimum.
This proves exact attainment and the upper
for all translated masks. It handles a partially
occupied last raw record and a partial bucket.

## Uniform cost and guarded replacement

Generate the transformed public offset words and
sort them by the charged radix passes in proof.md.
Adjacent distinct sorted keys give the index of
their highest differing bit. For each branching
interval, its maximum adjacent index occurs once
between the two actual children. This determines
the compressed trie as the maximum Cartesian tree
of those indices, which is built by the usual
monotone stack: pop smaller indices on inserting
a new index, link the popped subtree as its left
child, and attach the new subtree on the remaining
top's right. A deterministic tie order gives the
same actual interval splits. There are linearly
many nodes, insertions and pops. Each address,
count and skipped-bit check has cost at most a
constant times the full address width. This gives
$O(|E|\log_2 n+\operatorname{poly}(p))$ bit work for
all trials with their fixed number of maps. The
vectors and trie only exist in the temporary
public plan computation.

The size guard ensures that at an arbitrary
raw maximizing mask there is a legal translated
target outside $E$ whose $L_y$ toggles the highest
logical bit. For the standard and every triangular
order, the highest logical row has a one at the
highest physical coordinate. Its code column is
nonzero, so the set of $y$ where the toggle is
absent is a proper subspace of size at most $M/2$.
There are more than $M/2+|E|$ legal target records.
Every coset then reaches at least two real records
in the complete lower logical half. This proves
simultaneous attainment of the same compact Walsh
maximum and the raw maximum, by compact-order.md,
even if the final bucket is partial.
The replacement decreases actual worst-case
probes and total message bits whenever applied.
Other plans, persistent length, upload and all
asymptotic envelopes carry over. Exact state
selection in independent-orientations.md applies
afterwards with the same proof.

For example, at $s=987612$ the standard preselection
uses the adaptive compact width-19 dimension-five
code from rates.md. Its ordinary raw count is
37416. The earlier bucket trial chooses seed
945 at rotation stride one with rounded raw
upper 35596 and actual raw maximum 35562.
The revised exact trie chooses seed 971 at
stride three and raw maximum 35534, attained with
the same compact Walsh maximum 38094.
The worst probe count therefore decreases
from 73656 to 73628 with identical state length
and 38-bit upload. This sample is illustrative.
