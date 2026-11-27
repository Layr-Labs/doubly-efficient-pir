# Batched one-column refinement of finite codes

Add a refined companion to each eligible extended finite
layout of finite-layout.md. Keep its ordinary component
sizes, record widths, prefix, suffix and frequency block
widths. For every component and its fixed block width
$h$, try the same feasible dimensions $d$ and restricted
ranks $c$ as in the extended menu. Their exact stored
overhead depends only on $h$, so all those trials meet
the original storage bill if selected.

Start from the deterministic conditional-expectation
code for each trial. Require its original repeated
volume $A<M$ and a completed exact count of the raw
union under the guarded table in finite-layout.md.
A code failing either test adds no refined candidate.
Apply at most three sweeps of strict exact-union
improvement. Within one sweep find the minimum raw
union size among single allowed column replacements
that also satisfy $A<M$. Keep only a strict
improvement, breaking ties by column ordinal and
then replacement ordinal. If there is none, end
the sweeps. In a low column the permitted replacement
has its last $d-c$ bits zero. Outside the restricted
block any $d$-bit column is permitted. A canonical
trial has unrestricted columns. Thus the code keeps
the low-column rank restriction used to charge
spectral replies. The guard $A<M$ ensures full
generator row rank as before.

## Two Walsh transforms for all replacements

Fix a removed column position. With the remaining
$p-1$ columns, use the same guarded table of counts
by proper span. At each stage abandon this position
if the table would exceed $2^{3d}$ entries.
Let $K$ be the sum of the completed proper-span
counts. For a nonzero dual vector $v$, let $C_v$
be the count of subsets with span exactly the
hyperplane $v^\perp$. Obtain its unique nonzero
normal by elimination, and use count zero for an
absent hyperplane and at $v=0$.

For a proposed new column $w$, each proper-span
subset can leave the new bit zero. It can also
use the new bit one while keeping a proper span,
except when the old span is a hyperplane and
$w$ lies outside it. Previously full spans
remain full. Thus the exact raw union size is
\[
 |E_w|=2K-\sum_{v:v\cdot w=1}C_v
      =2K-\frac{\sum_v C_v-\widehat C(w)}2 .
\]
Here the Walsh transform uses unnormalized signs
in ordinary binary ordinal order. Dividing the
displayed even numerator gives an integer count.
One Walsh transform gives all replacement volumes.

For the repeated-volume guard, let $R_v$ for
$v\ne0$ be two to the number of zero codeword
bits on the remaining columns, with $R_0=0$.
Adding $w$ multiplies its cube volume by two
when $v\cdot w=0$ and by one otherwise. Consequently
\[
             A_w=\frac{3\sum_v R_v+\widehat R(w)}2.
\]
A second Walsh transform checks every replacement
against the exact repeated-volume guard. The
client and both servers regenerate the same code
by public arithmetic and tie rules. The final
repaired code is used for both the raw offsets
and the spectral subspace.

The companion also considers the two-column trials in
pair-column-repair.md.

## Selection, work and finite witness

At each component compare the original trial and
the refined trials with the same $h$ using their
joint raw and spectral bit certificates. Keep the
old component on a tie, then order alternatives
by $(d,c)$. The state bill for that component is
the original one. Add the repaired layout to the
public minimum, after the eligible layout from
which it was derived, leaving the original prefix
feedback rule in place. Raw replies have the same
distinct sorted format as the extended finite
layouts. The earlier rank-drop rule and recovery
identity apply to the newly chosen code because
they hold for any code obeying the same rank
conditions. Changing public code columns cannot
change the uniform mask marginals or the complete
view privacy argument.

The removed-column table carries $O(p)$-bit counts
and is capped at $2^{3d}$ entries. Each addressed
lookup, insertion, elimination, weight calculation
and transform entry costs polynomial work in
$\ell$ using the same trie and integer transform
accounting as in finite-layout.md and proof.md.
All Walsh entries have $O(\ell)$ bits. At most a
polynomial number of positions and trial dimensions
are used and the sweep count is fixed. The total
new planning per tested component is therefore
$2^{3d}\operatorname{poly}(\ell)$, with
$d=\xi p+O(1)$. This is lower order in the claimed
resources by $3\xi<\theta$.

At $n=10^8$ use the original eligible $B=8$ layout
at prefix 49990 and suffix 26 from finite-layout.md.
Keep the first component's $p=23,b=h=11,d=5$
and try the permitted $c=5$ code. Its unmodified
union is 81268. The first sweep changes the
unrestricted column of ordinal 16 from message
vector ordinal 3 to ordinal 18, with low bit the
first message coordinate. The exact union is
76918 and its repeated guard value is 86656.
This gives component certificate
\[
       11\cdot76918+11\cdot2^{18}
                   +12\cdot2^{12}=3778834.
\]
This is smaller than the original component
certificate 3802108 with $c=4$. The stored
overhead is still 49152 bits for this component.
Keeping every other code as it was therefore
gives the full common certificate 4360720 bits,
with the same two state lengths. The actual
selector can only improve that certificate
through the other permitted refinements.

All refined layouts retain the same leading
finite spectral lower order,
$\Omega(n^\theta\ell^\xi)$ as a public bill
at large lengths, since $d=\xi p+O(1)$ and
the record partition and widths are unchanged.
The main palette still wins eventually, so all
six established asymptotic envelopes remain valid.
