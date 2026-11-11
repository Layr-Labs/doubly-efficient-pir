# Companion Lean proof and scope

Lean leanprover/lean4:v4.36.0-rc2, commit
b35cb10cf2ced51a2fd1880cfdbf75c71ab7a35a;
mathlib https://github.com/leanprover-community/mathlib4 at
81b8ee05f619c9b5391314751fd8fa2c9587e1a9.
lean-toolchain/lake-manifest.json pin the compiler/dependencies.
Copy formal/ OUTSIDE submission, then run lake update, lake build PIRProof
and lake env lean Audit.lean. A clean build checks every source theorem;
Audit queries principal dependency roots only. Standard axioms are propext,
Classical.choice and Quot.sound, with no custom axiom/sorry/native_decide.
Compilation is supplementary, separate from provider review/export/promotion.
Protected experiments/checks are empty. The written proofs are self-contained.

Bit=ZMod2, vectors=Fin d -> Bit and addition=XOR. The recursive Q is
Q(x::v)=x+x*parity(v)+Q(v), equal to sum_(j<=k)x_j*x_k since x²=x.
PIRFormal checks dyadic identities and the exact entropy certificate.
PIRQuadratic proves phases/Fourier inversion and uniform full-view counts;
PIRConcrete proves the integer lift/cone delta; PIRSupport proves rational
Fourier tails; PIRReduction transfers zero integer numerators before closed
F3 reconstruction, without factorial division or a rational-to-F3 ring map.
Its appended PIRAffine namespace proves affine-Hadamard reconstruction for
first/other entries, state<=8 and communication<=8 for1<=k<=4.

PIRVolume proves shell/ball counts; PIRGrowth proves padding and fixed-gap
absorption; PIRResources proves reference resource/setup slack expressions.
PIRStreaming proves Walsh stages/physical address formulas. PIRCounter proves
ripple values/carry aggregate costs. PIRKrawtchouk proves signed shells,
coefficient identities and division-free row recurrence. PIRTraversal proves
subset/cached-sign restoration facts. PIRPruned proves normalized coefficients,
zero filtering and active counts. PIRPricedBlocks/PIRWirePlan prove arbitrary
price plans, the OLD16 guard, capacity/length/query/raw bounds and comparisons.
PIRPacked retains four-record reference costs; PIRRadix proves general tuple
coding/inversion; PIRDense proves the analytic work surrogate.
PIRTailored proves16 catalog coverage/budgets. PIRWide proves64 translated
mask/width/catalog/state bounds and prices2/13/115. PIRWidePruned proves64
fallback-field coverage/subsets/state reduction and level1 state832.
Its appended PIRWider proves128 widths<=203, catalog/stride bounds,
4F<=260839N and prices110/925. PIRWiderPruned proves reachable raw/16/64
coverage, catalog inclusion and child/half/group/block/list state nonincrease.
The optional h2 new-state example is written/tested, not a closed Lean example.

Full original-index composition, actual physical mapping, nested wire frames,
setup/traversal/codec implementations, full address/scratch/I/O accounting and
links from those operations to resource bounds remain written proofs in
proof.md, packing.md, wide.md and wider.md. The project is not a complete
operational bit-RAM formalization. Mathematical Fourier definitions are not
free runtime evaluators; actual coefficients use the charged row recurrence.
