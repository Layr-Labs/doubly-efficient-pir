# Sequential setup for the exact selected partition

Compute the canonical Walsh field array for every
selected layout using the sequential butterfly stages
and charged counters in proof.md. Both signs
and the residue order are unchanged, so decoding and all
the relevant layout prices still apply. The per-component work
is linear in its number of field bits for each stage.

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

For the added large span-counted full-input head, the streamed
source is the entire actual raw head with no zeroed stripe. Its
ordinary, shortened and direct balanced marker branches reproduce
the fixed physical offsets of the full-input encoder. The chosen local suffix components use their
existing zeroed stripe when their ranked format needs it, and
otherwise the direct bit copy or the unmodified transform.
All added head widths, dimensions, exact chart pricing and
bin formatting are in fixed absolute ranges. This includes the
ranking, padding and deterministic balanced-marker tests. Keep
the exact physical right allocation under the existing n-bit
guard and write each state bit at full address cost. Appending
the actual raw residual bits and assembling the selected
complete arrays use O(n log n) work with that charge.


On the canonical-prefix head option in compact-balanced-bin.md,
the sequential transform emits the same residues for the new
bin packer. Its charged prefix ranks and addressed output replace
the earlier bin records, at the same O(n log n) overall bound.
The smaller right allocation is its physical stored bit count.
