# Compressed palette flags and a sparse missing-label array

Fix a block component from proof.md. The true width
is $b\ge r+1$, so the canonical ring includes all
$2D+1$ labels in $I=\{0,\ldots,2D\}$.
Each of the $B=M/D$ consecutive frequency blocks
contains at most $D$ distinct labels. The purpose
of the palette is to choose a missing label in $I$
for each block using geometrically sized flag levels.

## Generate the palette

Initialize all blocks as uncovered. For each of $k$
rounds choose an unused label in $I$ appearing in the
fewest uncovered blocks, breaking ties by label order.
Mark every currently uncovered block omitting that
label as covered and assign it this palette entry.
After $j$ rounds each still uncovered block contains
every previously chosen label. If it is uncovered
after $j$ rounds, it has at most $D-j$ other labels
in $I$. Thus the mean over the $2D+1-j$ unused
labels of the number of uncovered blocks containing
the label is at most
$(D-j)/(2D+1-j)$ times the number of uncovered
blocks. This fraction is less than $1/2$. If the set
is empty the rule still chooses the least unused label.
For $r\ge3$ there are enough labels because $k\le D$.
After all rounds the number of exceptions is at most
$K=\lfloor B/2^k\rfloor$.

Each exception omits some label in $\{0,\ldots,D\}$,
since its block has only $D$ coefficients. Choose
the least such one. Whether a label comes from the
palette or from this rule, deleting it leaves exactly
$2^b$ residues. The rank coding in proof.md applies.

## Fixed layout and charged label lookups

For level $j=0,\ldots,k$, let $B_j=\lfloor B/2^j\rfloor$.
At level $j<k$, order the blocks still uncovered before
round $j$ by their original block indices. Give each a
flag of one if it survives the round and zero if it uses
that round's palette label. Pad this bit array to $B_j$
flags with zeros. The padding suffices by the greedy
bound. Split the $B_j$ flag slots into groups of
$L=2^{\lfloor\log_2\ell\rfloor}$ slots, with the final
group possibly shorter. Store one $\ell$-bit prefix
count for each group, containing the number of ones
in the array preceding that group. These counts and each
level's flags have public bases and fixed strides.
Store the $k$ palette labels in $r+2$ bits each. At
level $k$ store the actual exception labels in increasing
block order, each in $r+2$ bits, and pad the array to
$B_k$ fields with zeros.

To find a label, start at the original block index in
level zero. Read the addressed flag. If it is zero,
use the current level's palette label. If it is one,
read the prefix count and load the flags before that
position within its group as one contiguous range into
a local bank. Their combined rank
is the zero-based index in the next level. This invariant
follows because precisely the actual unresolved blocks
have one flags. If the procedure reaches level $k$,
read its addressed exception label. Each visited level
uses at most $1+\ell+L\le 2\ell+1$ probes and the final
label uses exactly $r+2$. Send the label itself to the
client before the requested rank slots. The total lookup
work is $O(k\ell\log\ell)$ bit operations including all
address formation and the flag scans. For example a
ripple increment per set flag costs $O(\log\ell)$ bit
operations in a small counter. The main stride algorithm
in addresses.md applies to all metadata strides, since
each is at most $\ell$. Division by $L$ is a shift.

Level $j<k$ uses $B_j+\ell\lceil B_j/L\rceil\le
3B_j+\ell$ bits. The sum of the $B_j$ over these
levels is less than $2B$. The exception array uses
$(r+2)B_k\le B$ since $2^k\ge r^2\ge r+2$.
Hence the total metadata including the palette is
at most $7B+k(\ell+r+2)$ bits. Use the block scheme
only if this public upper is at most $bM$. The guard
passes uniformly for $p\ge\lceil\ell/2\rceil$ at large
$n$: the coefficient of $M$ in the metadata upper is
$O(1/D)$ and the remaining term is polynomial in $\ell$.
Array sizes, padding, boundaries and layout choice are
public. Only array contents depend on the database.

## Charge the preprocessing

The canonical temporary spectrum is in consecutive
$\tau=b+1$-bit fields, with $b=\Theta(\log\ell)$.
Scan it by contiguous batches of
$\max(1,\lfloor\ell/\tau\rfloor)$ fields, copying
$O(\ell)$ bits into a local bank each time. An addressed
batch transfer costs $O(\ell)$. A field in a copied
batch uses a short $O(\log\ell)$-bit local index.
Batches may start afresh at each frequency block
boundary, with partial batches charged in full. Since
a block has $D$ fields, the scan cost including
the extra $O(\ell)$ per block is $O(Mb)$ per pass
at sufficiently large $n$. All fixed batch strides
or consecutive address increments are charged.

During each greedy round clear a temporary bank
of $2D+1$ encounter flags for each uncovered block.
Scan that block and mark its labels in $I$. Scan
the local encounter flags and increment one
round tally per marked label. The per-label round
tallies have $\ell$ bits each. Both temporary banks
have total size polynomial in $\ell$, so each
indexed bit uses an $O(\log\ell)$-bit address.
Tally fields have padded power-of-two stride and
the bit offset is formed with that shift and addition.
Over a sequence of $m$ increments of a zero-initialized
binary tally, the total number of examined and
updated bits is $O(m)$: bit $j$ is touched at most
$\lfloor m/2^j\rfloor$ times. Thus addressed tally
work is $O(\log\ell)$ per increment amortized,
summed over all blocks in that round. There are
at most $D$ increments per uncovered block.
Initializing the tallies once and comparing them
at the end costs polynomial work in $\ell$ per
round. A second pass over the uncovered blocks
writes that level’s flags and prefix counts in the
current unresolved order and updates the temporary
coverage flags and chosen-label fields in original
block order. Charge $O(\ell)$ per block
for their global addressed transfers, included in
$O(Mb)$ per round. The same scans find the exception
labels among the still uncovered blocks.

Write each level’s prefix counts and padding during its
second pass, and write the exception fields in one final
block scan. Charge $O(B\ell)$ bit operations per pass
for these arrays, including zero padding where used.
With the chosen missing label for each block, write
its coded slots using the charged fixed strides.
This costs $O(M\ell)$ bit work in total.
The full metadata and materialization charge is
$O(kMb+M\ell+\operatorname{poly}(\ell))$ per component.
Since $k=O(\log r)$, $r=\Theta(\log\ell)$,
and $\sum M\le n/R$, its total is
$O(n\ell/\log\ell)$. The polynomial initialization
terms also fit because there are at most $\ell$
components. None of the tallies, scan banks or
temporary coverage arrays persists after setup.
