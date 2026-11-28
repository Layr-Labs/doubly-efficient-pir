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

## Computation and exact examples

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

At $p=72,d=15,a=32$, high columns 15 units then 17 zeros give census 622591.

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

For $p=94,d=20$ the early bound at width 45 is
7183788748557447470819 below $2^{73}$, with earlier
widths failing. Put the basis then five zeros then
the basis again in high order. Let $y$ select the
last basis, the zeros and all low positions. The low columns can be full-rank with
$A<2^{94}$ by the expectation
$((5/4)^{20}-1)(3/4)^{49}$ and rank failure below
$2^{-29}$. Also $D_*\ge41491231928427567848>53\cdot2^{42}$.
Each span table after the first basis has $2^{20}$ entries. The target
uses $2^{20}-1$ high keys, all with those five zeros
selected. The trie takes at least
$5(2^{20}-1)2^{20}$ suffix visits and at most
$6\cdot2^{40}$, within its gate. Lookup uses
48234496 entries for its tables.

During the sorted distinct-offset scan keep a counter
for each unresolved representative visited, using
$O(\ell)$ work per offset and at most $2^a$ counters.
Emit these counts in class order, then the same payload.
All addresses and bits are charged. For a fixed database,
both local executions depend only on their respective
uniform masks. State and exact recovery follow the
previous raw and spectral rules.

For $p=40,d=8$ take eight high basis columns and ten
zeros, and low multiplicities $(3,3,3,3,3,3,2,2)$.
The low columns span and the hard high spans have
rank at most one, so $9\cdot2^{10}=9216$ hard bins
lead to nine classes. With $a=18,q=22,K_0=512$ the
previous header was $40+23(9216-512)=200232$ bits,
well below the duplicate lower bound. The new header
is empty. The distinct union and repeated volume are
$2^{40}-2^{10}15^6 7^2=527975627776$ and
$2^{10}17^6 9^2-2^{40}=902554895360$, respectively.

The $p=52,d=11$ generator in the inherited span replay
has 2053 hard bins, 2033 classes and $K_0=2048$,
eliminating its 202-bit header. That replay checks
both earlier examples by span recurrences.

## Strict header savings in large main components

In a large main component the selected generator has
$d=\xi p+O(1)$ and $A=O(2^{\theta p})$ uniformly. This
holds for canonical and default generators by conditional
expectation, for the alternative region generators by
regional-replies.md, and for the two compact geometries by
their raw-volume bounds. Let $k_0$ be the rank deficiency
of the low group of columns. Its annihilator has $2^{k_0}-1$
nonzero messages. For each of these messages the witness
weight lies entirely in the high group. Averaging this high
weight over those messages gives at most
$a2^{k_0-1}/(2^{k_0}-1)$, since every nonzero linear form
on the annihilator is nonzero on exactly half its words.
By convexity of $2^{-w}$, when $k_0\ge1$,
\[
 A\ \ge\ (2^{k_0}-1)
          2^{p-a2^{k_0-1}/(2^{k_0}-1)}.
\]
For $2^{k_0}\ge p$, its base-two logarithm is at least
$k_0+p-a/2-O(1)$. For smaller $k_0$ use
$k_0=O(\log p)$. Since $a=\lceil7p/16\rceil$, this gives
$k_0\le(\theta-25/32)p+O(\log p)<p/64$ at large $p$,
using $\theta<51/64$ from $3^{32}<2^{51}$.

Choose $k_0$ high columns forming a basis modulo the
span of the low columns. Such a set exists because the
whole generator is full rank. Include those columns and
choose exactly $\lfloor5p/32\rfloor$ further high
positions in any way. Each resulting bin has full span
after all low positions are included. Its high rank is
at most $k_0+\lfloor5p/32\rfloor\le11p/64$, which is
less than $d-\lfloor\sqrt p\rfloor$ eventually since
$\xi>13/64$. Thus every one is a hard, nonfull bin for
the earlier budget rule. There are at least
\[
 \binom{a-k_0}{\lfloor5p/32\rfloor}
   \ \ge\ (27/10)^{\lfloor5p/32\rfloor}
\]
such bins, using $\binom{m}{j}\ge(m/j)^j$ by its product
formula. The number exceeds $K_0\le2^{7p/32+1}$
eventually, because $(27/10)^5>2^7$.
The preceding distinct-reply guard passes at large
$p$ by the duplicate lower bound from raw-histogram.md.
The earlier format therefore sends the separate total
on each such component. The new format saves at least
$p$ actual reply bits and at least $p$ in the public
common certificate on that fixed component, regardless
of how many other class fields it saves.
