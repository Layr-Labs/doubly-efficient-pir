# Charged sequential setup

Use the sequential butterflies of proof.md at the actual widths.
Each stage transfers and transforms the whole field array with
linear bit work in its length. There are O(log n) stages.

Let ell be input bit length. Ordinary heads have width
at least 2 ell. Funded heads charge missing-label flags,
word mapping and state writes at O(ell^2) per word,
or O(n ell). Unfunded heads use the charged bucket or
bitmap encoder. For a suffix of r bits ordinary widths
are at least twice its bit length. Work is O(r log r)
locally and O(r ell) to append with full addresses.
Use direct pairs and singletons as in proof.md.

Stream actual input for each selected bounded option.
Stripe formats use their public zeros and full-input
formats transform the actual cube. Charge full addresses
for every actual state bit, field, metadata bit and suffix.
Only materialize the proved physical arrays.

Uniform exact price and raw-union work is O(n^theta
poly(ell))=O(n), plus bounded menu work. Components are
disjoint. Transform, formatting and assembly take O(n log n).
Discard all temporary arrays and counters.
