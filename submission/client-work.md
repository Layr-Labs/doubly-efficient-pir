# Charged client decoding through the reply order

Use this raw reply format in the two main palette plans.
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

## Spectral signs and local decoding

For each ordered basis vector used by the spectral reply,
precompute its parity against the desired ordinal $i$.
In a regional reply also precompute its middle $k$ bits,
which give the block position within a chunk. The
coefficient order is already the nested Gray order. The
client maintains only the running parity and the needed
middle bits, by XORing their corresponding small
projections on a step. At an inner loop restart copy
the parity and projection of its outer representative.
It need not construct each full frequency address or
compute another $p$-bit inner product.

Use binary counters to generate the Gray steps, with
the bit of the single step given by the trailing zeros
of the new count. For a loop of $2^j$ entries the total
number of tested and updated counter bits is $O(2^j)$,
by summing the geometric numbers of trailing zeros.
Allocating or resetting a counter also costs $O(j)$
bit transfers per loop, at most its entry count,
including the constant-size cases. Counter slots and
basis directories are transient arrays of size polynomial
in $\ell$. Their local bit addresses have $O(\log\ell)$
bits. They can encode a step index in $O(\log\ell)$
bits during the trailing-zero scan. This gives at most
$O((\log\ell)^2)$ work per Gray entry amortized, plus
the XOR work on the stored projections. The sum of the
three nested entry counts in a region reply is at most
three times the number of coefficient entries, since
every occupied region and chunk contains a coefficient.
The same accounting applies to the ordinary block and
canonical replies.

The decoder uses a sequential input port on each reply.
One read consumes its next bit, in the stated send order.
The decoder can buffer at most $\ell$ consecutive input
bits in a reusable local bank, writing their local
addresses as it reads. Each bank bit has an
$O(\log\ell)$-bit address. This is a serial bit interface,
with no large random read of a reply. If receipt first
places the messages in contiguous arrays, the same
sequence of pages can feed this interface with the
charged page transfers in setup.md.

To discard a known span of $g>0$ bits from either input,
initialize a binary counter of
$j=\lceil\log_2(g+1)\rceil$ bits at $2^j-g$.
Consume one bit per increment and stop at overflow.
The ripple work is $O(g+j)$ bit changes and tests,
including initialization, and the local counter
addresses have $O(\log\ell)$ bits. This follows by the
geometric carry bound over any consecutive interval of
counter values. In the raw input, alternate discard
spans with the fields at the previously computed
correction positions, or the one literal or rank-drop
position. In the spectral input, the lengths of unused
components give their discard spans. At most
$2^d\operatorname{poly}(\ell)$ extra work suffices for
the raw gap setup and $\operatorname{poly}(\ell)$ for
the component gap setup. All consumed input bits,
including the discarded spans, can therefore be charged
$O(C\log\ell)$ work plus this planning. Copies of
dictionary or index fields into working banks are also
charged for every bit and its local address.

In a block-label or canonical reply the remaining
per-coefficient arithmetic has $b+1=O(r)$ bits. In a
regional reply the dictionary is resident in a local
polynomial-size bank. The table offset uses at most
$O(H+k+\log b)$ bits, which is
$o((\log\ell)^{1/2})$ for all palette geometries by
their parameter bounds. Schoolbook multiplication
therefore uses $O(\log\ell)$ elementary bit operations.
With local address charges and the base addition this
takes $O((\log\ell)^2)$ work. The same bound covers the
projected Gray updates, label reads, deletion inverse,
signed modular sum and within-field processing, using
$b,k=O(r)=o(\log\ell)$. Regional metadata transfers
have at most one bit per coefficient in the certificate.
Normalize the final sum once and extract its selected
bit by the charged arithmetic in proof.md.

At large lengths the total coefficient count over
all main ordinary components is
$O(\sum M^\theta)=O(n^\theta/b_0^\theta)$, as before.
The auxiliary choices and raw correction work
$O(n^{3\xi}\operatorname{poly}(\ell))$ are lower order
since $3\xi<\theta$. The communication term from
serial consumption is also bounded by the resulting
envelope because $C=O(n^\theta b_0^\xi)$ and
$b_0=o(\log\ell)$. Therefore the worst client work is
\[
                O(n^\theta(\log_2\ell)^2/b_0^\theta).
\]
The finite branches preserve their earlier procedures
and are not selected at sufficiently large lengths.
