# Sequential setup for the exact selected partition

Compute the canonical Walsh field array for every
selected layout using the sequential butterfly stages
and charged counters in proof.md. Both signs
and the residue order are unchanged, so decoding and all
previous exact prices still apply. The per-component work
is linear in its number of field bits for each stage. The
two server states remain the same bit strings.

For the incumbent let ell be the bit length of the full
input. Its head width is at least twice ell. On the funded
head collect the missing-label flags by scanning the
original words and marking the selected indices at full
address cost. Then stream the label-mapped words modulo
the funded odd modulus. Scanning flags, mapping words,
and writing the actual state takes at most O(ell squared)
addressed work per head word, or O(n ell) overall. For an
unfunded head use the ordinary sentinel encoder bound
from proof.md after the same streamed transform.

For a nonempty suffix of r bits, the selected width is at
least twice the bit length of r. Apply the ordinary encoder
to the transformed word prefix using that component's
own address width; the fixed public start of the suffix
requires one additional full-address transfer per final
bit. The shorter right-side pair sum and singleton are
computed directly and appended. With at most O(log r)
transform stages and O(log squared r) work per temporary
sentinel key, suffix setup takes O(r log r + r ell) work.
The empty and direct cases use only their copied bits.

For an active compact layout, zero the public stripe while
reading the cube sequentially, stream the same odd-ring
Walsh transform, and build the shortened label and retained
fields field by field. The record widths, cube dimensions,
rank options and coordinate searches are uniformly bounded.
Their finite public metadata and local computations add
bounded work per active compact cube, and reading and
writing their bit arrays at full address cost takes
O(n ell) operations. The fixed finite menu and the original
uniform exact public cut and width pricing take
O(n to the power theta times a fixed power of ell) work,
which is O(n) as theta < 1. This includes generating each
charged raw union when needed.

Combining these cases proves O(n log n) deterministic
preprocessing for the very same uniform protocol and
selected parameters. No scratch tape or temporary key
array persists after setup.

The additional span-counted and fixed-generator
heads, their genuine raw tails and their optional
coded suffixes all have fixed absolute limits
on width and dimension. The same streaming array
is computed after zeroing the relevant raw stripe
on each chosen local cube. The actual retained
colex headers and payload fields follow the same
public order with the same reservation widths.
Computing their exact finite prices and formatting
their data uses bounded charged work. Each setup
scan, layout concatenation and final physical
state write is also charged at its actual address
width, within the same O(n log n) bound.
