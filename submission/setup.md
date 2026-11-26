# Deterministic setup of the literal states

Compute the public sizes and branch as in proof.md
before any database reads. Compute the auxiliary
shapes, exact persistent bit lengths, integer gates
and base directories in $\operatorname{poly}(\ell)$
bit operations. Generate each chosen code by the
conditional expectation in proof.md. Across all
primary and auxiliary cubes its charged work is
$\sum 2^{2d}\operatorname{poly}(\ell)$ with
$d=\xi p+O(1)$ in a cube of dimension $p\le\ell$.
It is lower order because $2\xi<1$ and there are
$O(\ell)$ cubes. The online roles and client may
regenerate these public codes and no persistent
parameter table is assumed.

If the public test selects raw-only mode, copy
the full database to role zero in addressed
contiguous pages. Otherwise apply the construction
of input-palette.md to each kept Mersenne component.
Keep a transient copy of its recoded digits in
original logical order. Emit the two metadata
arrays in their final true-record order, adding the
index and dictionary fields to the appropriate bases.
The row transposition and copying are included in
the regional palette tally. Write the recoded input
digits literally, in fixed $b$-bit fields on role zero.
Copy the canonical primary input digits, metadata
raw fields and raw suffix to their public bases.

Compute the unnormalized Walsh transforms of the
palette-recoded Mersenne primary inputs, canonical
primary inputs, and the auxiliary arrays by transform.md.
The two odd moduli are $2^b-1$ and $2^b+1$ for their
respective original digit widths, with the plus
modulus always used for auxiliary arrays. Store each
canonical Walsh value at its literal width in the
predetermined role-one location. Those widths are
$b$ for a Mersenne component and $b+1$ for a
canonical component; an auxiliary array of width $v$
uses $v+1$ bits per transformed record.

The sum of true source lengths of all transformed
arrays is at most $n+m=O(n)$ by the state test.
Grouped Walsh lookups and short-field local
arithmetic apply in both odd rings. The temporary
directory and fallback guards of transform.md
include all addressed operations. Copying literal
fields can reuse the same local page banks, with
$O(\log\ell)$-bit local strides. A global stream of
$O(n)$ bits across $O(\ell)$ arrays uses
$O(n/\ell+\ell)$ contiguous $\ell$-bit pages.
Each page costs $O(\ell)$ bit operations for the
full starting address and payload. Local copying
and splitting cost $O(n\log\ell+\operatorname{poly}(\ell))$.
The palette work is $o(n\ell/\log_2\ell)$ by
input-palette.md, and the full transform bound is
$O(n\ell/\log_2\ell)$. All temporary lookup, field
and palette banks are discarded at the end, giving
the exact public state lengths in proof.md.
