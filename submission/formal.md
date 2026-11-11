# Companion Lean proof

The pinned project checks the algebra, finite certificates, planner and growth
facts mapped below. The complete protocol, physical layout, framing and links
from operations to resource expressions remain written proofs in proof.md,
packing.md and wide.md. This is not complete operational bit-RAM certification.

## Exact pins and reproduction

- Lean toolchain: leanprover/lean4:v4.36.0-rc2.
- Lean source commit: b35cb10cf2ced51a2fd1880cfdbf75c71ab7a35a.
- mathlib source: https://github.com/leanprover-community/mathlib4 at
  81b8ee05f619c9b5391314751fd8fa2c9587e1a9.
- The enclosed lake-manifest.json pins the transitive Lake dependencies.

Copy formal/ to a scratch working directory before building, so generated
artifacts and downloaded libraries stay outside the submitted source:

```sh
cd WORK/formal
lake update
lake build PIRProof
lake env lean Audit.lean
```

The toolchain is selected by lean-toolchain. Lake can use mathlib's official
compiled cache or build the pinned sources. The local check used a new project
checkout and the official cache, then built every project module with model
credential variables removed. No local compiled PIR module was imported from
the earlier scratch development. `lake build PIRProof` completed successfully.
The build log's dependency-job count is not a count of PIR experiments.

Audit.lean prints the axioms of the main theorems. The reported dependencies
are only propext, Classical.choice and Quot.sound. There are no custom axioms,
`sorry`, `admit`, `native_decide`, external solver certificates, or trust in a
model verdict. Arithmetic tactics produce Lean proof terms. This is the usual
Lean/mathlib proof environment, not an independent proof of the proof system.

The challenge's protected configuration requires experiments=[] and checks=[].
No Lean execution is declared as a hosted verifier experiment. Local compilation
is supplementary evidence and is reported separately. Structural admission,
empty-plan execution, independent critique, configured-provider review and
manual promotion remain distinct stages.

## Mapping to the written protocol

`Bit` is ZMod2. A vector is a function Fin d -> Bit; addition is coordinatewise
XOR. The recursive quadratic function processes a head bit x and a tail v as

    Q(x::v) = x + x*parity(v) + Q(v).

Since x^2=x in F2, this is exactly the diagonal-plus-pair sum Q in Section1.
`dot` and `parity` are the corresponding coordinate sum functions.

The modules establish the following chain:

| Module | Main content |
| --- | --- |
| PIRFormal.lean | Dyadic binomial identities and exact entropy certificate |
| PIRQuadratic.lean | Quadratic phases, Fourier inversion and uniform view counts |
| PIRConcrete.lean | Integer lift and concrete cone-delta values |
| PIRSupport.lean | Rational Fourier support in the two tails |
| PIRReduction.lean | Reduction modulo3 and closed tail reconstruction |
| PIRVolume.lean | Weight-shell counts and Hamming-ball injection |
| PIRGrowth.lean | Padding, volume growth and fixed-gap absorption |
| PIRResources.lean | Reference resource expressions and setup slack |
| PIRStreaming.lean | Walsh stage invariants and physical addresses |
| PIRCounter.lean | Ripple values, carries and aggregate digit visits |
| PIRKrawtchouk.lean | Signed shells, coefficient formula and row scan |
| PIRTraversal.lean | Subset parents, edge counts and cached signs |
| PIRPruned.lean | Actual active coefficients, filtering and counts |
| PIRWirePlan.lean | Guarded packed-read-price policy and exact T/C comparison |
| PIRPricedBlocks.lean | Generic prices, comparison, capacity and raw-work bounds |
| PIRPacked.lean | Reference tuple codes and abstract grouped sums |
| PIRRadix.lean | General tuple coding and universal catalog certificate |
| PIRDense.lean | Dense reference lengths and shared work surrogate |
| PIRTailored.lean | Level catalog coverage/budget and final storage bounds |
| PIRWide.lean | Sixty-four-value widths, translated masks, catalog/storage bounds and prices |
| Audit.lean | Principal theorem axiom listings |

The written proof is self-contained in proof.md, packing.md and wide.md.
PIRConcrete's integer lift evaluates the required quadratic cone delta;
PIRSupport proves rational support and PIRReduction transfers actual zero
integer Fourier numerators modulo3 before proving closed reconstruction.
No factorial divisible by3 is inverted, and no rational-to-F3 ring map is
assumed. PIRPruned deletes exactly zero summands and counts actual active
shells. The efficient generator is the charged Krawtchouk row recurrence,
not evaluation of the mathematical Fourier definition at runtime.

PIRGrowth proves the exact strict entropy inequality with rational/logarithmic
certificates and absorbs every fixed dimension polynomial. PIRResources
bounds streaming setup for every fixed positive logarithmic slack. The
streaming and ripple modules prove stage/address/value and aggregate digit
invariants; their links to Boolean work and the within-setup pointer schedule
are written arguments. Online traversal proves subset parents, cardinality,
edge counts and cached quadratic/parity flip/restoration; it does not define
a machine trace. PIRDense.dense_work_bound supplies the shared asymptotic
surrogate v_L*d^4+d^5. No across-request amortization is used.

PIRPricedBlocks proves the arbitrary-price recursion, pairwise price comparison,
capacity, length, levels, sorted order and raw/query bounds. PIRWirePlan proves
the retained exact communication guard and strict8333 comparison. These facts
still select the same list in the wider scheme; its actual probes are compared
to the sixteen-record reference prices, not used to change that list.

PIRPacked's reference codes/counts, PIRRadix's general list decoder and finite
sixteen-value pattern/cost certificates, and PIRTailored's actual-dimension
catalog coverage/width bounds justify the local fallback. Its old physical
lengths are reference lengths; four complete local states are now stored in
each wider group. PIRWide uses Finset masks translated by XOR, with proven
injectivity, cardinality and coordinate bounds. Its universal catalog has
at most128*64 masks and each width at most102, giving code bits at most835584,
H<=847472 and4F<=52967N. This is a generic safe bound, not a formal assertion
of the sharper independently enumerated3491-mask/187052-bit count. General
radix inversion works for any list; width_spec adds the sixty-four-digit
binary bound. The level prices2,13,115 are kernel checked. Physical mask
ordering, shifted binomial regrouping, complete reply parsing, setup scheduling,
full algorithm composition and operation-to-cost estimates remain the explicit
written proof. A clean build does not certify a complete operational bit-RAM.
