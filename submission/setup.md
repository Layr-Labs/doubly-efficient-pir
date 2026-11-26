# Deterministic setup down the metadata recursion

A local invocation on $n$ true bits chooses its exact
public sizes and branch as in proof.md. Let
$A_{\rm addr}\ge\ell$ be the ambient address width,
including the base of this invocation in the enclosing
setup state. At the outermost call it is $O(\ell)$.
The following cost accounts for one invocation's local
setup, before adding its single child preprocessing.

Compute the primary shape, metadata size, child bound
and public size gate by charged integer arithmetic.
Each candidate size, shape, short-field table, and scope
directory uses polynomially many operations in $\ell$,
with an additional $O(A_{\rm addr})$ charge for every
full addressed operation. For kept primary components,
construct the code with the conditional-expectation
algorithm of proof.md. Its total work per component is
$2^{2d}\operatorname{poly}(\ell)$, or that times
$A_{\rm addr}$ if all addressed transfers are charged
with the ambient width. This is lower order because
$2\xi<1$. If the public gate selects raw-only storage,
copy the full database to role zero in charged contiguous
pages. No child is prepared in that case.

For the kept primary branch, form the input palette and
temporary recoded digits as in input-palette.md. Pack the
raw primary role's Mersenne arrays by radix.md, copy the
canonical raw fields and retain the raw suffix. Compute
the full canonical Walsh arrays using transform.md over
the chosen odd moduli, then pack the Mersenne ones by
radix.md. On canonical components copy the resulting
uncompressed residues. The grouped transform costs
$O(n A_{\rm addr}/\log\ell)$, including initialization,
butterflies, lane lookups and all full global addresses.

The input palette's label banks and the carrier schedules
can be charged as local register banks using
$O(\log\ell)$-bit indices. Their local copy and arithmetic
costs are as in input-palette.md and radix.md. Global
parent and child input and output streams use $\ell$-bit
pages and charge $O(A_{\rm addr})$ per address and
contiguous payload. There are $O(n/\ell+\ell)$ pages
in these streamed operations, including partial pages
and the deterministic primary array bases. This is
$O(n A_{\rm addr}/\log\ell)$ work together with lower-order
local costs. All arithmetic, directories and transient
fields are charged with their actual widths.

If the metadata length $m$ is at least two, concatenate
the exact padded chunk indices and row tables once, then
preprocess that temporary input using the same procedure
recursively at size $m$. This takes exactly one child
preprocessing even when the online query will make many
requests to the child state. Place the two resulting
child states at their public bases after the respective
primary arrays. For $m\le1$ use the direct storage
convention in proof.md. The nested base pointers cost
$O(A_{\rm addr})$ bits each to form and copy, paid in
all full address charges. The raw metadata stream,
temporary canonical arrays, local schedules and
working banks are discarded. The persistent state
contains only the planned primary arrays, raw suffix,
and the one recursively prepared state on each role.
