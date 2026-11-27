# Share exact raw counts across equal high-prefix spans

This is an additional main raw reply format. Use the
same public pivot order and high and low dimensions
$a+q=p$ as in prefix-rank-counts.md. A high prefix
determines the span $R$ of the selected high columns.
The entire identity of the selected high columns is
irrelevant when counting the low offsets. Membership
of a low word in the distinct raw union depends only
on whether its selected low columns, together with $R$,
span the whole message space. In particular any two
high prefixes having the same span have the same
within-bin count and the same ordered list of admissible
low ordinals.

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

All participants construct the public class table by
enumerating the same $2^a$ high prefixes, reducing each
selected-column span by elimination and interning its
canonical reduced padded basis in a binary trie.
Store its representative, multiplicity and class identifier
at charged transient addresses. Its key length and all
individual addresses are polynomially bounded in $\ell$,
as in finite-layout.md. This takes
$O(2^a\operatorname{poly}(\ell))$ work, including
computing all multiplicities and all representative flags.
Budgeted class enumeration remains within
$2^{\lfloor25p/32\rfloor}\operatorname{poly}(\ell)$.
The unchanged easy counts, unresolved upper counts,
within-bin ranks and serial data positions have the same
charges as budgeted-prefix.md.

During the existing server scan of sorted distinct
offsets, count the values in each unresolved representative
bin, inserting its count into a temporary table. There are
at most $2^a$ such counts and addresses. The server can
either use a running register for the current bin count
or accumulate until its key changes. The latter uses
$O(\ell)$ bit work per processed offset. Emit the
count table in public order, then the same distinct
payload. These steps and the client's table construction,
header consumption and sum have work below the previously
allowed orders. Every persistent probe and reply bit is
charged. Setup and the other server do not acquire a
data-dependent auxiliary state. For each fixed database the
entire new execution on either role is a deterministic
function of its received mask, which is still separately
uniform independently of the target. Recovery uses the same
raw values, the same spectral result and the same formula.

For a simple explicit full-rank generator take $p=40,d=8$.
The high group consists of the eight basis columns followed
by ten zero columns. The low group contains three copies
of each of the first six basis columns and two of each of
the last two. This is the same order produced by the pivot
rule if the original columns are listed in that order.
Here $a=18,q=22$ and $h_*=\lfloor\sqrt{40}\rfloor=6$.
The hard prefixes have high rank at most one. There are
$9\cdot2^{10}=9216$ such bins, with nine distinct spans.
The low group spans the full space, so none are full bins.
The enumeration budget covers $K_0=512$ classes. The
old format would still send $40+23(9216-512)=200232$
bits of header whenever it chose these distinct offsets.
The new format resolves all classes and sends none. The old
duplicate lower bound already exceeds its header, so the old
distinct-format guard passes for each positive digit width.
The distinct union size is exactly
$2^{40}-2^{10}15^6 7^2=527975627776$: a full selection
has at least one copy from each basis group. The repeated
volume is exactly $2^{10}17^6 9^2-2^{40}=902554895360$,
which meets the repeated code guard.

A conditional-expectation example uses $p=52,d=11$
with eight low columns restricted to the first five
message coordinates and all others unrestricted.
It has 2053 hard nonfull bins in only 2033 classes.
Here $a=23,q=29$ and $K_0=2048$, so this code also
changes from a residual 202-bit header to no header
in the public count format. The supplied raw-span-witness.py
replays the generator, exact high span distribution and
budget arithmetic without requiring enumeration of the
long low bins. These two examples certify the raw
format conditional on the stated component generators.
The public menu and full-protocol selector remain
length-only.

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
