# Companion Lean proof and scope

Lean leanprover/lean4:v4.36.0-rc2, commit
b35cb10cf2ced51a2fd1880cfdbf75c71ab7a35a; mathlib
https://github.com/leanprover-community/mathlib4 at
81b8ee05f619c9b5391314751fd8fa2c9587e1a9.
lean-toolchain/lake-manifest.json pin compiler/dependencies. Copy formal/
OUTSIDE submission, then lake update, lake build PIRProof, lake env lean
Audit.lean. Every source theorem is checked; Audit selects principal roots.
Only standard propext/Classical.choice/Quot.sound are used, without custom
axiom/sorry/native_decide. Protected experiments/checks are empty. Compilation,
finite tests/advisory review do not replace provider acceptance/export/promotion.

Bit=ZMod2, vectors=Fin d -> Bit, addition=XOR. Recursive
Q(x::v)=x+x*parity(v)+Q(v) equals sum_(j<=k)x_j*x_k since x²=x.
Module map: PIRFormal checks dyadic/entropy facts; PIRQuadratic/Concrete/
Support/Reduction phases/inversion/cone/zero-numerator F3 recovery;
PIRVolume/Growth/Resources counts/limits/slack; PIRStreaming/Counter/
Krawtchouk/Traversal Walsh/address/ripple/row/cache identities;
PIRPruned/PricedBlocks/WirePlan coefficients/filtering/OLD16 policy;
PIRPacked/Radix/Dense costs/tuple inverse/work; PIRTailored/Wide/WidePruned
catalog/width/pruning/state facts. Appended PIRAffine handles binary leaves,
PIRMixed radix products, PIRWider/WiderPruned128 fields and PIRThousand
fixed1024 coverage/budgets/grouped prices.

Actual composition, layouts/templates/guards, bounded parser/Q scans, setup,
scratch/full addresses/I/O and operation-to-cost links remain WRITTEN proofs in
proof.md, packing.md, wide.md and wider.md, not a complete operational bit-RAM.
Final setup n*d*log²(d+2)+d^5 uses explicit positive slack. Runtime coefficients
use charged row recurrences, not free mathematical Fourier evaluation.

PIRThousandPruned proves Reach bounds and generic filtered-field/raw/width
and nested-state monotonicity; actual predicates/layout/cost links are written.

PIRAffine also proves the public zero-query value and positive-slot index
bounds; server-specific bases/read-budget composition remain written.

PIRBatch proves exact binary width shifts and the fixed batch state bound.

Final4096 Allowed/Reach filters, layout, coverage and costs are written;
generic selected-field/raw/width and nested monotonicity lemmas are reused.

PIR4096Pruned bounds generic lift2 and restricted lift3; actual fallback/
filter instantiation and physical composition remain written.

Final guarded16384 composition/guard and all new cost links are WRITTEN.
