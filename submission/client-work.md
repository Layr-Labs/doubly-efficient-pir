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

Use binary counters for the Gray steps. The bit
used at a step is the first zero in the previous
ordinary counter, starting from its low end. Scan
and clear its trailing ones, then set that zero.
The current scan position is a binary controller
register of $O(\log\ell)$ bits, initialized to zero
each step and incremented once per visited one.
Each increment or full emission of this short
address can use a fixed ripple circuit on the
register. Each scan bit therefore costs
$O(\log\ell)$ bit operations including addressing.
The resulting position already is the directory
index of the corresponding Gray basis vector.
The geometric sum of trailing ones makes the
total scanned slots linear in the entry count.
Counter initialization, resets, and loop-ending
overflow scans cost $O(j)$ addressed transfers for
a loop with $2^j$ entries, at most its entry count.

The parity and middle projection directory uses
a power-of-two slot stride, with slots containing
one parity and at most $k$ projection bits. Form
a local directory address by concatenating the
scan position and the within-slot bit ordinal.
Read and XOR the needed parity and projection
bits at $O((k+1)\log\ell)$ operations per step.
The same charge covers copying the outer
representative at an inner restart. The total entry
counts at all three levels are at most three times
the number of coefficients because occupied
regions and chunks each contain a coefficient.
For block-label and canonical replies retain only
the parity or the within-block projection needed
in their own ordering.

The decoder uses a sequential input port on each reply.
One read consumes its next bit, in the stated send order.
The decoder can buffer at most $\ell$ consecutive input
bits in a reusable local bank, writing their local
addresses as it reads. Each bank bit has an
$O(\log\ell)$-bit address. This is a serial bit interface,
with no large random read of a reply. If receipt first
places the two messages in contiguous arrays, copy
successive pages of at most $\ell$ bits into the local
bank using the same addressed contiguous transfer
as in setup.md. There are at most
$\lceil C/\ell\rceil+2$ pages, each costing $O(\ell)$
including its full source address and transferred bits.
This adds $O(C+\ell)$ work to the serial interface.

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

## Local dictionary addresses and total work

The received regional dictionary has $K=2^H$ rows
with $G=2^k$ fields of $b$ bits per row. Put it in
a temporary client bank with $2^u$ bit positions
per field for $u=\lceil\log_2 b\rceil$. Retain the
same row and field order, leaving padding
positions unused. The bank occupies at most
twice the dictionary size, polynomial in $\ell$
by the original public guard. A field bit address
concatenates the $H$-bit row, $k$-bit field index,
and $u$-bit bit position. The controller holds
these registers and emits their concatenation,
with the fixed bank identifier or base, in
$O(\log\ell)$ bit operations. There is no stride
multiplication per coefficient. Loading the bank
from the original unpadded serial reply uses
the same field address by counting the bits,
fields and rows in their fixed order, costing
$O(\log\ell)$ per incoming bit including the
write. Do not initialize the unused padding
positions, since they are never read.

An incoming $H$-bit chunk index is loaded into the
row register once for that chunk, and is already
charged with the incoming metadata. Keep those
bits in the controller through the whole chunk.
The running middle projection gives the field
register, and extraction of the label then uses
$b$ explicitly charged bit reads. The uniform bit controller emits every address
bit. Its fixed-position register transfers use
direct wires and charge each bit transfer.
The controller changes register dimensions only
at a public component or layout boundary, paying
at most polynomial work in $\ell$ for the public
layout and controller dimensions. It charges every
emitted address, every transferred bit and every
controller arithmetic gate. Initialization at
region and chunk starts is charged to the actual
dictionary, index, counter or representative
operations above.

In an ordinary block-label reply there is no
dictionary indirection. Retain the label once
per occupied block and use the same sequential
field input and running parity. A canonical
reply needs only the running parity. All layouts
use $O(b+1)$ elementary arithmetic bit
operations per coefficient for its deletion
inverse when present, sign, and modular sum,
and $O(k+1)$ for projections when present.
With local address charges, the total per
coefficient is $O((b_0+1)\log\ell)$: all
main coefficient widths $b$ and the needed
projection widths $k$ are $O(b_0)$. The chunk
row-index bits do not enter that per-coefficient
arithmetic length. All dictionary and index
bits and unused component data were charged
within the $O(C\log\ell)$ input term. Normalize
the final sum once and extract its selected bit
by the charged arithmetic in proof.md.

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
                O(n^\theta b_0^\xi\log_2\ell).
\]
The finite branches preserve their earlier procedures
and are not selected at sufficiently large lengths.
