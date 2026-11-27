# Charged client decoding through the reply order

In each main palette component use the format and
positions in raw-histogram.md and raw-relation-counts.md
when the class-header distinct format passes its guard.
Otherwise use the witness order below.
Each ordinary component returns its raw witness lists in
increasing nonzero message order. The list for $v$ contains
all offsets $z$ with $z\odot c(v)=0$, in the reflected Gray
order of the zero-coordinate bits in increasing coordinate
order. The associated digit address is $x+z$. The count
is exactly $A$ records, including repeated occurrences.
Its length already fits the main plans' raw certificate
$bA$. The finite partition plans retain their distinct
sorted reply lists and their stated certificates.

## Raw server probes and occurrence order

The raw server can retain exactly one data-memory read
per distinct offset. When generating the repeated witness
list, tag each offset with its occurrence ordinal. Both
are at most $p$ bits because $A<M$. Radix-sort those
tagged offsets by offset, using the same constant number
of passes as in proof.md. Scan equal-offset groups and
read the $b$ input bits once for each group. Copy that
value to each tagged occurrence in transient memory.
Sort the value-and-ordinal tuples by ordinal, in another
constant number of radix passes, and emit the fields.
Thus the probes are still at most $b|E|$. The charged
server work is $O((A+2^{p/4})\ell)$, since the tagged
fields each have $O(\ell)$ bits and both sorts pay
their addresses, repeated transient transfers and
bucket initialization. The raw reply can repeat values
and uses the original repeated-volume upper certificate.

## Raw correction positions

For a target component, obtain the base of witness $v$
by summing its preceding public witness lengths. This
takes $2^d\operatorname{poly}(\ell)$ work for all the
witness bases together, including the codewords and
their populations. For an offset in the witness,
extract its zero-coordinate bits. Invert the standard
binary reflected Gray code on this subsequence, from
high bit to low by successive XORs. The resulting
ordinal within the witness and its base give the exact
bit position in the raw response. For rank drop use
the nonzero masked-kernel witness from elimination and
offset $y$. For full rank use offset
$y\odot(1+c(v))$ for each nonzero $v$, and subtract
the digit at its own occurrence. The protocol already
establishes that these are the desired correctors.
This planning takes $2^d\operatorname{poly}(\ell)$
work. The correction positions for full rank are already
in increasing order because they come from consecutive
witness lists. A literal or a rank-drop target requires
just one position.

## Short counters on the serial input

Use a sequential bit port for each reply. Let
$g=\lceil\log_2(2+\lceil\log_2\ell\rceil)\rceil$
and $j_*=\lceil\log_2(g+2)\rceil$.
To discard a known length $s>0$ use the binary
counter of $j=\lceil\log_2(s+1)\rceil$ bits initialized
at $2^j-s$, incrementing once per consumed bit until
overflow. Its lowest $\min(j,g)$ bits use a separate
short bank. Scan trailing ones, clearing them, then
set the first zero. The scan's controller index
and the emitted addresses have $O(j_*)$ bits.
Each visited slot costs $O(j_*)$ bit operations.

Increment the high counter only when the short bank
overflows, at most $s/2^g+1$ times if there is a high
part. Its addresses cost $O(\log\ell)$. Each ripple
scan has amortized constant slot count over consecutive
increments, plus the counter length for initialization
and ending carry. Thus the total is $O(sj_*+j\log\ell)$
per gap, paying for every consumed bit. Raw correction
positions and unused component endpoints give the same
gaps as before. Their preparation and additive charges
total $2^d\operatorname{poly}(\ell)$ per component.
Read the needed short raw fields into fixed registers,
charging every transfer.

## Batch each reflected Gray walk

Precompute the parity of every spectral basis vector
against the requested ordinal and, where needed, its
$k$-bit block projection. For each nested walk use its
fixed basis for this query. In a walk of dimension $j$,
put $u=\min(j,g)$ and separate the directory of its
first $u$ vectors into a short bank, with the usual
power-of-two padded stride for the $k+1$ data bits.
Use a distinct fixed local bank for each of the at most
three simultaneously active walk levels. The controller
selects its bank by a fixed port and emits the full
local address. Construct the directories by polynomial
work per component, charging the source-bit addresses.

Write the ordinary walk counter as $2^u v+w$.
For reflected Gray encoding $x\mapsto x\oplus(x\gg1)$,
the high word is the Gray encoding of $v$. The low
word is the Gray encoding of $w$, with its top bit
XORed with the low bit of $v$. Thus at each block start
initialize the running projection and parity from the
high Gray contribution and that possible low basis
toggle. Then advance the short Gray walk in its
ordinary order, using the first-zero index in its
$u$-bit ordinary counter. XOR the corresponding
small basis projection into the running projection.
All counter addresses cost $O(j_*)$ per visited bit.
A short directory address costs
$O(\log(u+1)+\log(k+1))=O(j_*)$. Each update reads
and XORs the $k+1$ bits, with amortized work
$O((k+1)j_*)$ per entry, including resetting the short
counter each block.

There is no high counter when $j\le g$. Otherwise
advance the high $j-g$-bit counter and its projection
only once per $2^g$ entries, using the ordinary
addressed Gray step on that part. Its first-zero scan
and high-directory lookup cost $O((k+1)\log\ell)$
amortized per block, including the transfer of its
running projection. Since $2^g\ge\log_2\ell$, this is
$O(k+1)$ per entry. A high-counter reset or ending
scan costs $O((j-g)\log\ell)$, which is $O(2^j)$
because $(j-g)/2^{j-g}\le1$. Hold the low bit of
$v$ in the controller. Copies of outer parity and projections at
inner restarts are charged. The lengths of the
nested region, chunk and inner walks sum to at most
three times the coefficient count. This process
preserves exactly the original reply order.

## Local dictionary and coefficient work

Use the same padded dictionary bank and direct bit
fields: concatenate the $H$-bit row, the $k$-bit field
and the $\lceil\log_2 b\rceil$-bit offset. Keep the row
register through the chunk. In all selected main
palettes the bank size is at most a fixed power of
$\log\log\ell$ at large lengths, by the existing
region-size bounds. Its actual local bit addresses
therefore take $O(j_*)$ operations. This also pays for
loading the bank from serial input, counting fields,
copying short registers and transferring all actual
dictionary bits. Skip unused fields or components
with the gap routine above. No uncharged materialized
reply or random access to the wire is used.

A block-label reply keeps its label through the block.
A canonical reply needs only parity. Signed addition,
deletion inversion, and all field and bit accounting
take $O((b_0+1)j_*)$ per coefficient, since $b,k=O(b_0)$.
All incoming bits and unused gaps are charged $O(Cj_*)$
plus the polynomial planning terms above. Normalize
once and return the requested bit as before.

At large lengths the total coefficient count
over all main ordinary components is
$O(\sum M^\theta)=O(n^\theta/b_0^\theta)$.
The auxiliary public choices take
$O(n^{3\xi}\operatorname{poly}(\ell))$ work.
Raw-histogram.md, budgeted-prefix.md, raw-span-classes.md and
raw-quotient-types.md and raw-relation-counts.md bound the additional raw count and position
planning by
$O(n^{25/32}\operatorname{poly}(\ell))$,
with both exponents below $\theta$. Combined with
$C=O(n^\theta b_0^\xi)$, the worst client work is
\[
                O(n^\theta b_0^\xi j_*).
\]
The finite branches preserve their earlier procedures
and are not selected at sufficiently large lengths.
