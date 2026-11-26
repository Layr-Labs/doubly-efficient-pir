# Combined deterministic setup

Generate all sizes, the primary code parameters,
and the public storage gate before reading the input.
This needs at most polynomial work in $\ell$ for
arithmetic and radix schedules, plus at most
$\sum 2^{2d}\operatorname{poly}(\ell)$ for the public
code construction. If the gate selects an all-raw
layout, copy the database to role zero and stop.
It is permissible to delay code generation until
after the size gate. On retained layouts the geometric
code work is lower order because $2\xi<1$.

For retained primary Mersenne components, the input
palette produces the temporary consecutive recoded
ring digits and metadata indexes and row streams.
Canonical components keep the original input digits.
For the raw primary state, pack the recoded digits
using radix.md or copy the original canonical
component, and include the final raw-only suffix.
For each primary component, use the packed grouped
Walsh transform specified in auxiliary-setup.md,
with the corresponding odd modulus. That algorithm
uses only modular addition and subtraction on
canonical fields. For either modulus use $b+1$
temporary bits per coefficient, preserving a
canonical leading zero where needed. The input
copy in those instructions takes the already
recoded digits as its original $b$-bit fields.
The transform cost remains
$O(n\ell/\log\ell)$ across primary components.
The assumptions used by the packed guards hold
for all large components since $b=O(\log\ell)$.
The total below-$\sqrt n$ true length is
$O(\sqrt n)$ and its
direct arithmetic is subleading. The modulus size
and all table and transfer widths are explicit
in the auxiliary transform algorithm.

Store the canonical transform fields directly
for canonical components and pack the Mersenne
spectra using radix.md for the other components.
The primary packing, marking and streams are
charged as in radix.md and input-palette.md.
All copies are by charged global pages with
local bit indices, including keeping partial
pages and setting the final bit offsets.
Small finite layouts may use addressed
field-by-field copies and schoolbook arithmetic.

Finally run the auxiliary preprocessing on
the concatenated metadata bit stream of length
$m$. The virtual input stream is materialized
temporarily in the already charged recording
operations. When $m\le1$, use its direct setup
as in proof.md. Otherwise auxiliary.md and
auxiliary-setup.md bound the setup by
$O(m\log m/\log\log m)$ at large $m$.
There is one auxiliary state per role, shared
by all online invocations. Assign public
base offsets for each primary array and the
auxiliary state. Prefixing those bases to
auxiliary global accesses costs $O(\ell)$
per addressed page or sparse field and
preserves its charges because the auxiliary
logarithmic size is $\Theta(\ell)$ eventually.
Discard the separate metadata stream, all
canonical temporary transforms, caches, count
banks, schedules and input copies. The only
persistent bits are the explicitly planned
primary arrays and suffix, and the auxiliary
server states. Total deterministic setup is
$O(n\log n/\log\log n)$ bit operations.
