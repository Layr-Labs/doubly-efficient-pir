# Local palettes with geometrically shrinking flag arrays

An ordinary block component has $B=M/D$ blocks of
$D$ consecutive Fourier coefficients each. Group the
blocks in order into chunks of $G=2^k$ blocks,
without a partial chunk in the block branch. Since $b\ge r+1$,
there are at least $2D+1$ possible labels. Use
the first $2D+1$, all integers in $[0,2D]$.

## Cover each chunk

In round $j=0,\ldots,k-1$ choose the least unused
label appearing in the fewest current unresolved
blocks of that chunk. A block omitting that label
uses it and leaves the unresolved subsequence.
Each still unresolved block contains all $j$ earlier
labels and at most $D-j$ further labels in the
candidate set. Thus the mean hit count of an unused
label is at most a fraction
$(D-j)/(2D+1-j)<1/2$ of the unresolved block count.
If that count is positive, fewer than half the blocks
survive the round. If it is zero choose the least
unused label and make an empty level. The public guard
$k\le D$ ensures labels are available throughout.
The total starts at most $G$, so the count after round
$k-1$ is zero because $G=2^k$. All true blocks get
a missing label, regardless of their coefficient values.

The metadata record for one chunk has a fixed format.
At level $j$ allocate $G/2^j$ flag bits. The unresolved
blocks before round $j$ are ordered by original block
position. Write a flag of zero if the block uses the
label and one if it survives. Pad the unused flag slots
with zeros. Append the $k$ labels, each in $r+2$ bits,
after all levels. The metadata record stride is
\[
                H=2G-2+k(r+2).
\]
There is no exception array, count directory or
data-dependent length. The fixed level offsets are
public. The chunk number and its local block index
are obtained by division and remainder by $G$ using
a shift and a mask.

## Parse one complete chunk record

The server reads and sends the full $H$-bit metadata
record in one addressed contiguous transfer. The
client copies it into a local bank and reconstructs
all labels by scanning the levels in their stored
order. Start with the list of all $G$ block indices.
At each level, retain the entries with a one flag in
their old order; assign the level's palette label
to the entries with a zero flag. The padded suffix
does not enter this list. This exactly reproduces
the setup partition of the unresolved subsequence.
The total number of list entries scanned is below
$2G$, so including the $r+2$-bit label transfers
it takes $O(G(r+\log G))$ bit operations.
The temporary list and label banks have
$O(\log G)$-bit indexed addresses because
$r=O(G)$, and their fixed field offsets can
be computed incrementally with short counters. Store
these offsets in a padded local directory with shift
indexing, paid within the same $O(G(r+\log G))$ work.
The metadata and labels are transient.

For any requested coefficient the client knows its
low $t$ frequency bits from the public Gray walk.
Its block index within the chunk is obtained by
dropping its low $r$ bits. A lookup in the local
label bank and the comparison in proof.md decode
the coefficient. Each index or residue cost is
$O(r+\log G)$ bit work inside these banks.

Use this layout only if the following public inequalities
hold:
\[
 k\le D,\quad 2k(r+2)\le G,\quad
 H\le\ell,\quad GD(b+1)\le\ell^8,\quad
 G\mid B,\quad H(B/G)\le bM.
\]
Then $H\le(5/2)G$. At large $n$, $G=\Theta(r(\log r)^2)$
and $k=(1+o(1))\log_2 r$. In particular
$k(r+2)/G=O(1/\log r)$, so the second inequality
eventually holds. The first holds since $D=2^r$.
Also $D=O(\ell^6)$ and $r=O(\log\ell)$.
The metadata width is $o(\ell)$ and the canonical
chunk width is $o(\ell^8)$. In components with
$p\ge\lceil\ell/2\rceil$, $B=M/D$ eventually far
exceeds $G$. Therefore these components all pass
the final state guard uniformly. No array boundary
or layout choice depends on database contents.

## Charged streaming setup

Read canonical temporary coefficients in consecutive
$\ell$-bit pages with charged global addresses.
Allocate one reusable local bank for a full chunk,
with capacity at most $\ell^8$ bits by the guard.
A chunk may span many pages. Append each successive
part of the current global page to the bank at its
local cursor, retaining the unconsumed part of a
boundary page when switching to the next chunk.
The cursor and both local endpoints have
$O(\log\ell)$-bit addresses. Charge whole-page
transfers once to the page stream, and the copies
of the page pieces and cursor updates to at most
one piece per input page plus one per chunk.
For each round and each unresolved block in this
bank, mark its encountered candidate labels, update
one local hit count per distinct present label and
clear the marks for the next block. Compare the counts
and find the least unused minimizer. A second local
pass determines whether each block omits the selected
label, sets its current flag and assigns the label
to newly resolved blocks. For each round there are
$O(GD)$ local label, field, flag and counter visits,
including scanning all $2D+1$ candidate counts and
preparing the padded flags. The tallies count at
most $G$ and have $O(\log G)$ bits. Clear every
temporary counter and encounter flag explicitly.

The chunk bank, counters, flags and all layout
directories have size polynomial in $\ell$, so a local
field address is $O(\log\ell)$ bits. Their initial
address plans are reused across chunks of the same
component.
One can form address offsets for each fixed-stride
bank at the beginning of setup by direct integer
arithmetic on polynomially many public entries, and
use power-of-two strides for the small directories.
A field or tally transfer uses at most
$O(b+\log G+\log\ell)$ bit work including these
addresses. This covers the ripple increment or
comparison for a tally. In particular one chunk
uses $O(kGD(b+\log G+\log\ell))$ local operations.
The chosen block components consist of full chunks.

Recoding applies the chosen labels to all frequency
slots and appends the resulting $b$-bit fields to
a sequential output stream. Append the fixed
metadata record to a separate output stream.
The input and both output streams use $\ell$-bit
pages plus one possible final partial page each.
A page transfer costs $O(\ell)$ including the global
address. The stream copies use at most $O(\log\ell)$ bit work per copied bit and
$O(\log\ell)$ work per piece, and a local field
crossing an output page boundary takes at most two
pieces. The buffers and temporary
counts and directories are discarded.
The local palette scans and recoding arithmetic sum to
$O(k(n/R)(b_{\max}+\log G+\log\ell))$, where
$b_{\max}<2R$ and $R=r+1$. This is
$o(n\ell/\log\ell)$. Charged local stream copies also cost
$O(n\log\ell+\operatorname{poly}(\ell))$, subleading. The global input and output
page work is $O(n+\ell^2)$ by the state guard
and the raw length, including partial pages.
Canonical components need only an addressed
contiguous copy. This proves the stated setup
materialization bound with all metadata charged.
