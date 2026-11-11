# Companion Lean proof and scope

Lean leanprover/lean4:v4.36.0-rc2, commit
b35cb10cf2ced51a2fd1880cfdbf75c71ab7a35a; mathlib
https://github.com/leanprover-community/mathlib4 at
81b8ee05f619c9b5391314751fd8fa2c9587e1a9.
lean-toolchain/lake-manifest.json pin compiler/dependencies. Copy formal/
OUTSIDE submission, then lake update, lake build PIRProof, lake env lean
Audit.lean. Every source theorem is checked; Audit queries principal roots.
Only standard propext/Classical.choice/Quot.sound are used, with no custom
axiom/sorry/native_decide. Compilation/finite tests/advisory review do not
replace configured-provider acceptance, authenticated export or promotion.
Protected experiments/checks are empty. The written proof is self-contained.

Bit=ZMod2, vectors=Fin d -> Bit, addition=XOR. Recursive
Q(x::v)=x+x*parity(v)+Q(v) equals sum_(j<=k)x_j*x_k since x²=x.
The module chain is:

- PIRFormal: dyadic identities/exact entropy certificate.
- PIRQuadratic: phases/Fourier inversion/uniform complete-view counts.
- PIRConcrete/PIRSupport/PIRReduction: integer lift/cone delta, rational tails,
  zero-numerator transfer and closed F3 recovery, with no factorial division
  or rational-to-F3 ring map. Appended PIRAffine proves binary leaf recovery
  and small state/communication inequalities.
- PIRVolume/PIRGrowth/PIRResources: counts, padding, fixed-gap absorption and
  reference analytic resource/setup slack expressions.
- PIRStreaming/PIRCounter/PIRKrawtchouk/PIRTraversal: Walsh/address invariants,
  ripple aggregate carries, division-free coefficient rows and subset/cache facts.
- PIRPruned/PIRPricedBlocks/PIRWirePlan: actual coefficients/filtering/counts,
  OLD16 plans/guard, capacity/length/query/raw-work bounds and comparisons.
- PIRPacked/PIRRadix/PIRDense: reference costs, tuple inverse, analytic work.
  PIRMixed proves2/3-radix inversion/product/binary-width/subadditivity facts.
- PIRTailored/PIRWide/PIRWidePruned:16/64 catalog coverage, width/state bounds,
  pruning and prices. Appended PIRWider proves128 widths/catalog/storage and
  prices110/925; PIRWiderPruned proves all reachable fields remain and state
  subset/nonincrease. 

Original-index composition, exact physical layout, nested templates/chunk
cuts, public descriptor streaming, direct Q scans, setup, scratch/I/O/full
addresses and operation-to-cost links remain written proofs in proof.md,
packing.md, wide.md and wider.md. The final setup expression is
n*d*(log(d+2))²+d^5, with its fixed-slack argument written explicitly. This
is not a complete operational bit-RAM formalization. Runtime coefficients
use charged row recurrences, not free mathematical Fourier definitions.

PIRThousand in PIRWidePruned proves fixed1024 widths/catalog coverage/budgets,
inner fallback presence, stride/block bounds and grouped min-price comparison.
The final public BIG/SMALL wire guard/composition/cost links are written.
