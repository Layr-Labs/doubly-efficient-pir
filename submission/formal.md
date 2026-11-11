# Companion Lean proof

The project checks algebra, finite certificates, planner and growth facts.
Full physical composition, framing and operation-to-cost links remain written
proofs in proof.md, packing.md, wide.md and wider.md, not a complete operational
bit-RAM formalization.

## Exact pins and reproduction

- Lean: leanprover/lean4:v4.36.0-rc2, commit b35cb10cf2ced51a2fd1880cfdbf75c71ab7a35a.
- mathlib: https://github.com/leanprover-community/mathlib4 at
  81b8ee05f619c9b5391314751fd8fa2c9587e1a9.
- lake-manifest.json pins transitive dependencies; lean-toolchain selects Lean.

Copy formal/ OUTSIDE the submission before building:

```sh
cd WORK/formal
lake update
lake build PIRProof
lake env lean Audit.lean
```

The local clean project used pinned packages/official caches, with no earlier
compiled PIR modules and model credential variables removed. All source
proofs are checked by the build. Audit queries selected principal dependency
roots, reporting only propext, Classical.choice and Quot.sound; there are no
custom axioms, sorry, admit or native_decide. Compilation is supplementary,
not a hosted experiment or complete machine certificate. Protected proof-only
experiments/checks are empty. Admission, advisory critique, provider review,
authenticated export and promotion remain distinct stages.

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
| PIRWidePruned.lean | Pruned64 fields; PIRWider/PIRWiderPruned namespaces for128 costs/reachable fields |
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

PIRWiderPruned proves reachable raw/code coverage, inclusion in the older16/64
catalogs, and raw/child/half/group/block/list storage nonincrease. Its block
bound retains4F<=260839N. The actual new offsets and all joint operation costs
are written in wider.md. The optional small state example is written arithmetic
and executable evidence, not a new closed Lean example. Audit queries selected
principal dependency roots; every source theorem remains checked by the build.
