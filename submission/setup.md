# Charged sequential setup

Sequential butterflies do linear bit work per stage at the actual
widths, for O(log n) stages. Let ell be the bit length of n. The
ordinary head width is at least 2 ell. A funded head marks missing
labels and maps actual words before transforming. Full-address flags
and writes cost O(ell^2) per word, hence O(n ell). An unfunded head
uses the charged bucket or bitmap sentinel encoder in proof.md.
An ordinary r-bit suffix has width at least twice the bit length of r.
Compute its direct pairs and singletons in O(r log r) local bit work.
Append at its public start in O(r ell) addressed bit work.

Stream each bounded compact input at its chosen width, with the
public zeros in the stripe format and all actual data in the full-input
format. Write the proved bin reserves, ordinary or balanced marker
records and canonical prefixes. Charge full addresses for every
state bit and raw residue, including the actual coded suffix.
All optional dimensions, metadata, masks and format ranges are fixed.

Uniform public pricing and raw-union work cost O(n^theta poly(ell))
= O(n). Extra menu work is bounded. Sum input, transform, format and
assembly costs over disjoint input components for O(n log n) total.
Discard temporary arrays and counters.
