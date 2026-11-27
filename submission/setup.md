# Deterministic setup for the public selector

Before reading the database compute the partition, the
public palette bank parameters, code flags, exact storage
lengths, bases and integer probe certificates for all coded
options. Generate each tried code by the conditional
expectation in proof.md and apply its minimum-certificate
rule. Discard code trials that fail their public guards.
The sum of code-generation costs over the ordinary cubes
of all options is at most
$\sum 2^d\operatorname{poly}(\ell)$, with
$d=\xi p+O(1)$ on any tried cube of dimension $p\le\ell$.
The optional exact union counts in finite-layout.md cost
$\sum 2^{3d}\operatorname{poly}(\ell)$. These sums are
lower order since $3\xi<1$ and there are
polynomially many trials in $\ell$. The two servers and the client regenerate
public codes with charged work, so no generator table is
persistent. All small setup guards, integer powers and
layout directories cost $\operatorname{poly}(\ell)$.

For a fixed-size option perform the setup in
four-record.md or sixty-four-record.md. For the other plans, copy the original
input to role zero in contiguous addressed pages, including the remaining raw suffix.
In the raw-only branch this copy completes setup.
For the finite coded option continue with its addressed
setup in finite-layout.md. For the main palette option interpret each ordinary
component's original digits as residues modulo $2^b+1$ and construct its
unnormalized Walsh spectrum with transform.md. Each
input digit is $b$ bits and every canonical temporary
coefficient fits in $b+1$ bits. The total true input
length of all transformed arrays is at most $n$.

For a canonical component write the $b+1$-bit fields
directly to the role-one state. For a palette component
stream the canonical temporary fields through the
regional banks of the public geometry selected from
spectral-palette.md, compact-chunks.md and fixed-candidate-ratio.md.
Emit the rank
of each coefficient into the $b$-bit frequency array.
Emit the fixed-width chunk indices and the padded
row-major dictionaries to their separate public bases on
role one. Process the entire component including any
canonical coefficient equal to $2^b$, which can never
be a candidate missing label. All temporary flags,
coefficient arrays, encounter banks and dictionaries
used to choose labels are discarded after their
prescribed output fields have been written.

The spectra use the grouped Walsh implementation in
transform.md, including its small-array fallback and
all addressed transfers. Its deterministic work is
$O(n\ell/\log_2\ell)$. The spectral palette work is
$o(n\ell/\log_2\ell)$. To copy the raw input, read and
write $O(n/\ell+\ell)$ contiguous pages of at most
$\ell$ bits, charging $O(\ell)$ per page for its actual
address and payload. Temporary banks and local
splits cost $O(n\log\ell+\operatorname{poly}(\ell))$
if a page crosses an array boundary. These counts
include setting up role-zero and role-one storage,
and imply the stated deterministic setup bound. The
finite option uses a direct charge of $O(n\ell)$ when
selected. Since the main option is selected at every
sufficiently large length, the joint asymptotic setup
claim is unchanged.
