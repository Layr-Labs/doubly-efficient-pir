# Deterministic setup

Compute partitions, geometries, codes, format flags and bills before input reads.
Conditional expectation and optional exact unions cost
$\sum 2^d\operatorname{poly}(\ell)$ and
$\sum 2^{3d}\operatorname{poly}(\ell)$ (finite-layout.md).
Here $d=\xi p+O(1)$, $p\le\ell$, $3\xi<1$, polynomial trial count.
Regenerate charged codes without a persistent table.

Use selected fixed/finite setup (including lanes). Otherwise copy input
to zero and compute unnormalized Walsh mod $2^b+1$. Store $b+1$-bit
canonical fields or stream to regional banks (spectral-palette.md,
compact-chunks.md, fixed-candidate-ratio.md). Exclude $2^b$ from
candidate labels. Write $b$-bit ranks, fixed indices and padded
dictionaries at public bases. Discard temporary arrays/flags.

Walsh and transfers incl. fallback (transform.md): $O(n\ell/\log_2\ell)$.
Copy $O(n/\ell+\ell)$ pages of at most $\ell$ bits at $O(\ell)$ with
addresses. Temporary banks/boundaries $O(n\log\ell+\operatorname{poly}(\ell))$.
Charge both states. Finite setup $O(n\ell)$, eventually not selected.

Fixed-width heads scan packed $\Theta(\ell)$-bit pages at
$O(\ell)$ per transfer. Temporary field addresses cost
$O(\log\ell)$. Write ranks, labels, canonical slots and
fixed-size group sums in separate sequential streams.
Keep one sum per alias class by testing the public
representative. This adds $O(n\log\ell)$ setup work.
