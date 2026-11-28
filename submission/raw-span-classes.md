# Share exact raw counts across equal high-prefix spans

Use the public pivot order and $a+q=p$ from
prefix-rank-counts.md. Given the selected high span
$R$, a low offset is in the union iff its columns
fail to complete $R$ to full rank. Equal high spans
therefore give identical within-bin counts and orders.

Process easy and full bins as in budgeted-prefix.md.
Partition the remaining bins by equality of their
canonical reduced span bases. For each class its
representative is the least high-prefix ordinal in it.
Order classes by that ordinal. Let $K_0$ be
$\lfloor 2^{\lfloor25p/32\rfloor}/2^q\rfloor$. Enumerate
the low words for each of the first $K_0$ classes, or
all classes if fewer. The exact count computed for one
representative applies to every bin in its class.
Therefore this enumeration is within the old budget
and computes at least every count previously computed
by enumerating the first $K_0$ individual hard bins.
Indeed the rank of a bin's class in representative
order is at most that bin's own ordinal position in
the list of remaining bins.

## A class header without a total field

For every remaining unresolved class, the server sends
one $q+1$-bit exact count in the same class order.
Its value is the count for the representative's bin.
There is no separate $p$-bit total field. The client
regenerates the public classes and exact counts,
reads the unresolved class counts, and adds each
count once per corresponding bin to obtain the exact
total. Include the decoded class table even for an
unused component before consuming its raw fields.
The original increasing reordered-key reply order
and the original persistent state addresses still
apply. The target component uses the same exact
within-bin positioning rule. Neither the count fields
nor offsets of any data field depend on database values.

The charged header length is now $H=(q+1)U$ for
$U$ unresolved classes. For public upper counting use
the exact count for every publicly resolved bin. For
each unresolved bin use the same local upper as in
budgeted-prefix.md, which depends only on that bin's
class. Sum using class multiplicities. If unresolved
classes remain, also apply the old cap $A-D_*$.
If all classes are resolved the sum is the exact distinct
union cardinality. This gives an upper count $Z^+$ no
larger than the earlier public count. Compare
$bZ^++H$ with $bA$ using the original guard. Every
old eligible raw choice still has an option no more
expensive, because every old resolved bin is still
resolved and $H$ is at most the previous header.
If the earlier distinct reply sent any count, the new
upper bill saves at least its whole $p$-bit total field,
in addition to any reduction in the number of counts.
The established raw duplicate saving consequently
continues to hold.

## Computation

Census $D_i$ for the $i$ least significant high columns ($0\le i\le a$).
Start with zero span, count one, ordinal zero. Each step branches
on omitting/adjoining $c_i$, adding $2^{i-1}$ to the ordinal on
inclusion. Merge equal canonical spans by summed count and least
ordinal. Sort final keys by representative. Use canonical-basis
tries. Abort insertion at $\sum_i|D_i|>2^a$ and scan high ordinals.

For field positions traverse the high-key trie most significant
first, carrying prefix span $R$ and preceding mass. Each right
branch adds left mass $\sum_{Q\in D_i}m_Q c(R+Q)$ (remaining
width $i$, count $m_Q$, decoded $c$), then adjoins its column.
Add within-bin rank at leaves. Use if $\sum_i v_i|D_i|\le2^a$
for $v_i$ visited right branches, else scan. Census totals
use final multiplicities. Charge $2^d\operatorname{poly}(\ell)$
trie and gate work, plus addresses and serial input.

## Tabulate left-interval sizes

For all final census spans $R$, set $W_0(R)$ to the
decoded count of its bin. Adjoin high columns from
least significant upward:
\[
 W_{i+1}(R)=W_i(R)+W_i(R+\langle c_i\rangle).
\]
The final census spans are closed under these joins.
The two terms enumerate omission and inclusion of
$c_i$, so $W_i(R)$ counts the entire $i$-bit suffix
starting from $R$. Use $W_i(R)$ in place of a suffix
sum at every used right child. Build the addressed
tables if $(a+1)|D_a|$ fits $2^a$ and is cheaper than
the trie sum. Retain both preceding positioning
options otherwise. Entries have at most $p+1$ bits.

During the sorted distinct-offset scan keep a counter
for each unresolved representative visited, using
$O(\ell)$ work per offset and at most $2^a$ counters.
Emit these counts in class order, then the same payload.
All addresses and bits are charged. For a fixed database,
both local executions depend only on their respective
uniform masks. State and exact recovery follow the
previous raw and spectral rules.
