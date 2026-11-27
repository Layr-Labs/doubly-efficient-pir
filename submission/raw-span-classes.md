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

At every split, optionally build span tables for the $i$ least
significant high columns, for $0\le i\le a$. Intern canonical
reduced bases in a trie. The initial table has the empty span,
multiplicity one and ordinal zero. From each entry either omit
column $c_i$, or adjoin it and add $2^{i-1}$ to its minimum
ordinal. For a common resulting span add multiplicities and
retain the least ordinal. Induction yields the same class
multiplicities and representatives as literal enumeration.
Sort the last table by representative. These tables replace
only the high-bin census and position summation.

Use this census if $(1+2^d)\sum_{i=0}^a |D_i|\le 2^a$,
where $D_i$ is the table at stage $i$. This gate depends only on
public geometry. Abort the attempted census
when its running size exceeds the gate, and then enumerate
all high ordinals as before. Check the gate during fresh insertions
so even abandoned work lies within the old $2^a\operatorname{poly}(\ell)$
charge. Canonical bases, ordinal fields and charged transient
addresses have polynomial length in $\ell$. On a previously unseen high key in the sorted server scan,
reduce its span and look up its minimum once. Retain the
representative flag until the next key. The at most $2^a$
lookups have the old planning charge.

After decoding the class counts, sum them with the last table's
multiplicities for the component total. For a requested high key,
split the preceding ordinals by the first differing bit, from most
to least significant. At each one in the key, force that bit to
zero and keep the more significant bits, whose chosen span is $R$.
For each entry $Q$ of the table of less significant bits, multiply
its multiplicity by the decoded bin count for $R+Q$. Sum over
these disjoint ranges and add the usual within-bin ordinal. At
most $2^d$ target offsets need this calculation, so the gate
pays for all address and span operations within the old scan
envelope. The sorted positions and serial receipt are unchanged.

For $d$ basis columns and high zeros every stage has
at most $2^d$ entries. At balanced $d$, the gate holds
at every allowed width for sufficiently large $p$, since
$2\xi<7/16$. The census costs $2^d\operatorname{poly}(\ell)$
and positioning before within-bin work costs
$2^{2d}\operatorname{poly}(\ell)$. At a given width fill
the low columns independently and uniformly. The basis
contributes the factor $(3/2)^d-1$ to the expected
$A/2^p=((3/2)^d-1)(3/4)^q=o(1)$, since
$(21/64)\log_2(4/3)>\xi\log_2(3/2)$.
Such components can pass the raw volume guard.
The rank duplicate bound guarantees the strict first gate.

At $p=94,d=20$, the early universal test first passes
at width 45, with 7183788748557447470819 units below
$2^{73}$. Put the basis first and append 25 high zeros.
The total of 28311551 table entries costs 29686841212927
units in the census gate, below $2^{45}$. The expected raw
volume fraction is less than one. These savings are
for the fixed component, independent of the outer choice.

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

The conditional generator at $p=52,d=11$ in
raw-span-witness.py has 2053 hard bins and 2033 hard
classes, with $a=23,q=29,K_0=2048$. All 23 high columns
are distinct and no high column is a pair XOR. The
pair-XOR collisions give five zero-sum four-sets
and each reduces the number of classes by four.
The low columns have full rank. This eliminates
the residual 202-bit header on that component.
The replay checks both examples by independent
rank-subset recurrences.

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
