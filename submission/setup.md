# Deterministic setup for all state arrays

Choose the exact public sizes and branch as in proof.md.
Let $A_{\rm addr}=O(\ell)$ be the full global address
width. Compute the primary shape, metadata dimensions,
public size gates and all base directories before reading
the database. These integer parameters, short-field tables
and stride directories cost $\operatorname{poly}(\ell)$
total bit operations, including all addresses. Build each
kept primary and auxiliary code by the conditional
expectation procedures of proof.md and groups.md.
Its work at dimension $p'\le\ell$ is $2^{2d}\operatorname{poly}(\ell)$ with
$d=\xi p'+O(1)$, including full-width addressed
arithmetic. This is lower order because $2\xi<1$ and
there are only $O(\ell)$ code cubes. The online roles
and client may regenerate these codes without storing
them in persistent database memory. If the gate
chooses raw-only storage, copy the full database to
role zero in addressed contiguous pages.

In a kept layout construct the primary palette and the
recoded digit stream from input-palette.md. Keep a
transient copy of the stream in logical order for the
Walsh transformation. Emit both
metadata arrays in their final true-record order.
Within a region, the local row bank supports copying
the $K$ padded entries of each position into its one
wide dictionary record. Reading and writing each
short label once more is bounded by the same regional
tally and copying charge. Each metadata raw field
goes to its predetermined role-zero base. Pack the
raw primary Mersenne arrays using the Gray order
of radix.md. In each region, buffer its quartet fields
in true-record order in a local bank. Read them
in Gray order to form the ordinary raw carrier input, with
ordinary order inside each quartet. The region has
$2^{2b}$ digits and uses $\operatorname{poly}(\ell)$
local bits. Each digit is placed and read once using
$O(\log\ell)$-bit local indices. Computing the local
ordinals costs $O(b)$ per quartet, so the permutation,
including data movement, costs
$O(n(b_{\max}+\log\ell)+\operatorname{poly}(\ell))$
with $b_{\max}=O(\log\ell)$. Global reads and writes
still occur in contiguous pages. Keep the ordinary
raw carrier in temporary memory until certifying
and writing the raw seeds and rotated fields by
raw-rotations.md. Place the raw header and seed bank
at the declared public locations. Then copy
canonical input fields and the raw suffix. Compute
the full Walsh arrays over the respective odd moduli
for both auxiliary arrays and the primary arrays.
For primary Mersenne states feed their canonical
residue streams into the ordinary spectral radix
carriers. Keep these ordinary packed fields in
temporary memory. Construct the public linear map by rotations.md.
For every spectral group select the first certified
seed and write the final rotated
fields by rotations.md. Write the component's
field-definition and map header and each packed seed at its
fixed public location. Discard the ordinary fields
and all certification counters and arrays.
Keep literal canonical residue fields in all canonical
and auxiliary spectral states. This stores exactly the
state counted by the public gate.

The grouped transform in transform.md applies to the
primary and auxiliary rings. Its total weight is the
sum of their true source lengths, at most $n+m=O(n)$.
All these lengths are known publicly. Per-array lookup
generation and the small-array direct costs obey the
sum bounds in transform.md. Local palette and carrier
schedules use charged register banks with
$O(\log\ell)$-bit indices, as detailed in
input-palette.md and radix.md. Global input and output
streams move contiguous $\ell$-bit pages, with
$O(\ell)$ charged work per address and payload.
There are $O((n+m)/\ell+\ell)$ pages per constant
number of streaming passes, including partial pages
for the $O(\ell)$ arrays, plus the local copying
costs already counted. The data-dependent palette
tables, temporary canonical residue banks and
public work schedules are discarded. This proves
$O(n\ell/\log\ell)$ work excluding both rotation
steps. Raw-rotations.md gives the complete
$O(n^{203/125}(\log_2 n)^{12})$ setup bound.
The seed banks and headers are included in the
persistent layout in proof.md.
