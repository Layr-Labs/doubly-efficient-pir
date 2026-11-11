import Lake
open Lake DSL

package pirFormalProof

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "81b8ee05f619c9b5391314751fd8fa2c9587e1a9"

@[default_target]
lean_lib PIRProof where
  roots := #[`PIRFormal, `PIRQuadratic, `PIRConcrete, `PIRSupport, `PIRReduction, `PIRGrowth, `PIRVolume, `PIRResources, `PIRStreaming, `PIRCounter, `PIRKrawtchouk, `PIRTraversal, `PIRPruned, `PIRPricedBlocks, `PIRPacked, `PIRRadix, `PIRDense, `PIRTailored, `PIRWirePlan, `PIRWide, `PIRWidePruned, `Audit]
