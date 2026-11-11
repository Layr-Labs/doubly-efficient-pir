# Companion Lean proof

The pinned project checks the algebra, finite certificates, planner and growth
facts mapped below. The complete protocol, physical layout, framing and links
from operations to resource expressions remain written proofs in proof.md,
packing.md, wide.md and wider.md. This is not complete operational bit-RAM certification.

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
| PIRPacked.lean | Reference four-record cost and its upper bound |
| PIRRadix.lean | General tuple coding and universal catalog certificate |
| PIRDense.lean | Shared analytic work surrogate |
| PIRTailored.lean | Level catalog coverage/budget and final storage bounds |
| PIRWide.lean | Sixty-four-value widths, translated masks, catalog/storage bounds and prices |
| PIRWidePruned.lean | Pruned64 fields; PIRWider namespace for final128 widths/catalogs/storage |
| Audit.lean | Principal theorem axiom listings |

The written proof is self-contained in proof.md, packing.md, wide.md and wider.md.
PIRConcrete's integer lift gives the cone delta; PIRSupport and PIRReduction
transfer zero integer Fourier numerators before closed F3 reconstruction.
No factorial divisible by3 is inverted or rational-to-F3 ring map assumed.
PIRPruned filters zero terms. The runtime coefficient algorithm is the
charged Krawtchouk recurrence, not the mathematical Fourier definition.

PIRGrowth's exact entropy gap absorbs fixed dimension polynomials;
PIRResources bounds setup for fixed positive logarithmic slack. Streaming,
ripple and traversal modules prove stage/address/value, digit-count, subset
and cache-flip invariants. PIRPricedBlocks and PIRWirePlan prove the retained
old-price public plan/guard and structural/raw/query bounds. The analytic
work surrogate is PIRDense.dense_work_bound. Algorithm-to-cost links are
written proofs, not formal machine traces or across-request amortization.

General radix inversion covers all tuples. PIRWide's finite widths through64,
XOR image/cardinality/coordinate and catalog bounds give at most8192 masks of
width102, H<=847472 and4F<=52967N. The sharper3491/187052 enumeration is
supplementary. Prices2,13,115 are kernel checked. PIRTailored certifies the
sixteen-record reference catalog; PIRWidePruned proves every needed actual
fallback code/raw field remains, child catalog inclusion, state nonincrease
and level1 rawBits=childBits=0, blockBits=832. Old unused helper-code/aggregate
and dense-reference comparison certificates were removed. Layout/order,
regrouping, complete framing, setup scheduling and operation costs remain
written arguments. A clean build is not complete operational bit-RAM certification.

PIRWider extends the fixed radix bound through128 values/203 bits. XOR-image
and catalog facts bound at most256*128 masks, code bits6651904, stride8346848
and4F<=260839N, with lower levels using the pruned64 state. Prices110/925 at
levels2/3 are kernel checked. wide.md is the local64 reference component;
wider.md gives actual128 grouping, overlap cases, full addresses, nested
framing, regrouping and all joint operation costs as written proofs.
