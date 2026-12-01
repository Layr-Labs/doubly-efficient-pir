# Charged sequential setup

Use proof.md's sequential butterflies at actual widths: linear bit
work per stage, O(log n) stages. For input bit length ell, ordinary
heads have width >=2ell. Funded heads charge missing labels, word
mapping and writes at O(ell^2) per word, hence O(n ell). Unfunded
heads use the charged bucket or bitmap encoder. A suffix of r bits
uses ordinary widths >= twice its bit length: O(r log r) locally
and O(r ell) to append. Use proof.md's direct pairs/singletons.

Stream actual input. Stripe formats use public zeros; full formats
transform the actual cube. Pay full addresses for state bits,
fields, metadata and tails. Materialize the proved arrays.

Exact prices and raw unions cost O(n^theta poly(ell))=O(n), plus
bounded menu work. Components are disjoint. Total transform,
formatting and assembly cost O(n log n). Discard scratch.
