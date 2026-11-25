## 15. A four-trit block with individual and batch reads

The implementation of Sections 1–14 stores a base
two-bit Walsh table as well as its two header-packed
versions. A bad header uses the base table and a good
header uses a short packed block. The submitted
representation uses a single kind of block for both
access patterns. At packed sizes it stores just the
two header layouts and the existing exception regions.

For a tuple $z=(z_0,z_1,z_2,z_3)\in\{0,1,2\}^4$,
use eight bits consisting of a four-bit word $r$ and
an activation word $a$. Set $a_j=\mathbf1[z_j\ne0]$.
If $a_j=1$ the required value of $r_j$ is $z_j-1$.
If $a_j=0$ either value of $r_j$ encodes that trit.
An individual residue is recovered by reading its
two bits and using $0$ when $a_j=0$ and $1+r_j$
otherwise. These are exactly two probes.

Use the reflected binary Gray cycle on the 16
four-bit words, given by $g(i)=i\mathbin{\mathrm{xor}}
(i\mathbin{\mathrm{\,shr\,}}1)$ for $i=0,\ldots,15$,
followed by a return to $g(0)$. Every step
changes one coordinate by the identity in Section 12,
including the return because $g(15)=8$ and $g(0)=0$.
For each word $r$ let $j(r)$ be the unique coordinate
changed by its next step on this cycle.

If $z$ has at least one nonzero entry, its allowable
$r$ form a proper nonempty face of the four-dimensional
cube, fixing exactly the coordinates where $a_j=1$.
There is an edge of the directed Gray cycle leaving
that face: otherwise the entire cycle from any of its
vertices would stay inside the face, contrary to the
cycle visiting every vertex. Choose the least binary
word $r$ in the face having an edge leaving it.
Thus $j(r)$ is a fixed coordinate of the face and
$a_{j(r)}=1$.

The batch read first reads all four bits of $r$.
It then reads the three bits of $a$ other than
$a_{j(r)}$. For the encoding of any nonzero
tuple, the omitted bit is one. The batch read
recovers the tuple from precisely seven probes.

To also encode the all-zero tuple, reserve a word
$r_*$ whose observation of $r_*$ and three zero
activation bits is unused by the encodings above.
Any nonzero tuple with three observed activation
bits zero must have its single active entry at the
omitted coordinate. There are just eight tuples
with one nonzero entry, each encoding to a single
observation. At most eight of the 16 possible
observations consisting of a word $r$ and three
zeros are therefore used. Take the least binary
word $r_*$ with an unused observation and encode
the all-zero tuple by $(r_*,0)$. In a batch read,
that reserved observation is decoded as the zero
tuple. For every other observation of a valid block
the read infers the omitted bit to be one, as above.
Individual reads continue to use their two bits.

The entire code and reserved word can be constructed
by the finite loops just specified. For preprocessing,
enumerate the 16 possibilities for each face and compute
$r_*$ by considering the eight one-active tuples.
There are no choices depending on $n$ or the database
in that public code generation. The same finite
program provides the batch and individual decoders.

## 16. Applying the block code to the two header layouts

In packed mode, the Walsh server stores the two
eight-bit block layouts and the original small-zero-set
exception regions. It uses the same header selected
from $y$, the same pair along each header value, the
same per-block coordinate order, and the same body
rank. Within a block store its four $r$ bits and then
its four $a$ bits in order of the two-coordinate
suffix. The starting bit address is eight times the
block rank plus the region base, computed by three
single-bit shifts and an addition.

For a good header its four-element blocks are all
required, as in Section 9. For each scheduled block
perform the seven charged probes of Section 15,
decode it on the server, and send the previous
seven-bit unsigned radix representation of its four
trits. The client uses the same reply decoder as before.
For a bad header the role still enumerates the
individual $u$ needed for the query. It computes the
rank of $u$'s block in the layout of the chosen header
and obtains the two stored coordinate bits for $u$'s
suffix. Read both bits and convert them to the original
canonical two-bit residue in the reply. Repeat this
for each designated individual residue, with all
probes charged. The small-zero-set exceptions use
their original seven-bit radix layout in the
prescribed Gray order. The length-zero Walsh reply
for $y\in E$ is unchanged. The base fallback uses
the original two-bit transform table.

These changes preserve the exact number of probes
and length of reply on every branch. The data-dependent
choice of coordinates when reading a good block is
part of the local trace. The block operations are
deterministic from the local state and the locally
specified address, so the trace privacy proof remains
the same. All required Walsh coefficients are returned
exactly. The same rank comparison, raw union and
field reconstruction of Sections 13–14 apply.

In packed mode each of the two layouts uses $2N$ bits,
for a role-1 total of $4N$ plus the exception regions.
The predecessor used $11N/2$ plus the same exceptions.
Thus the saving is exactly $3N/2$ bits on every packed
input size, with aggregate persistent length $5N$
plus the exception regions across the two roles.
In fallback the aggregate is $3N$ as before.
The storage envelope remains $O(n)$.

During setup compute the bit-plane Walsh table
in temporary memory as in Section 11. At each
representative, extract the four trits, compute
the two words of their block, and write its eight
bits. Each has $O(m)$ charged work, retaining the
$O(Nm)$ setup bound. The base transform is retained
only in fallback. For retrieval on a good block,
the four-bit Gray successor and the conversion to
the radix answer have bounded arithmetic work.
The seven actual addressed reads each cost $O(m)$.
For an individual read in a bad header, maintain
the needed block projection and two-coordinate
suffix along with the affine address by the same
precomputed Gray basis toggles as in Section 12.
A constant number of indexed reads, word operations
and bit accesses give the outgoing canonical
residue. Thus the arithmetic and address generation
fit the earlier $O(T(n)m)$ online bounds.
Temporary public generation, all bit buffers and
all modified memory probes are charged. The full
set of six structured envelopes remains valid.
