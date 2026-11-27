# Deterministic setup for the public selector

Before reading data determine partition, palette geometry, flags,
lengths, bases and integer certificates. Generate guarded codes by
conditional expectation and select by the minimum in proof.md.
Code work is $\sum 2^d\operatorname{poly}(\ell)$ and optional exact
unions cost $\sum 2^{3d}\operatorname{poly}(\ell)$ (finite-layout.md).
Here $d=\xi p+O(1)$, $p\le\ell$, $3\xi<1$, with polynomially
many trials in $\ell$. Guards, powers and directories cost
$\operatorname{poly}(\ell)$. Each party regenerates public codes
with charged work and keeps no persistent generator table.

Use the selected fixed setup, including tensor-cancellation.md
for lanes. Otherwise copy input including the raw suffix to role
zero. This suffices for raw-only. Use finite-layout.md for finite
coded setup. In the main option transform each ordinary $b$-bit
digit array over $\mathbb Z/(2^b+1)$ by unnormalized Walsh, with
total input length at most $n$. Canonical coefficients fit $b+1$
bits. Write those fields on role one for canonical components.
For palettes stream all coefficients through the selected regional
banks (spectral-palette.md, compact-chunks.md, fixed-candidate-ratio.md).
The value $2^b$ cannot be a candidate missing label. Write $b$-bit
ranks, fixed-width chunk indices and padded row-major dictionaries
to their public bases on role one. Discard temporary arrays, flags,
encounter banks and dictionaries after writing their final fields.

Grouped Walsh including fallback and all transfers (transform.md)
costs $O(n\ell/\log_2\ell)$, with lower-order palette work. Copy
$O(n/\ell+\ell)$ contiguous pages of at most $\ell$ bits at
$O(\ell)$ per page including address and payload. Temporary banks
and boundary splits cost $O(n\log\ell+\operatorname{poly}(\ell))$.
This charges both states. Finite coded setup costs $O(n\ell)$.
The main option wins eventually and gives the stated setup bound.
