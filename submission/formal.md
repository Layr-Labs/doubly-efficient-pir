# Companion Lean proof

The formal project proves the algebraic correctness of the fixed-F3 protocol,
including restriction to the two Hamming tails, together with the finite
counting statement that gives complete-view privacy for uniform query masks.
It also proves the entropy inequality, padding, a bound on the actual offset
cardinality, the recursive streaming Walsh stage invariant and its flat-address
layout, the binary-counter value and digit-visit invariants, the Krawtchouk coefficient
formula and row recurrence, the subset-tree count and cached sign updates,
and the asymptotic estimates of the explicit resource expressions
used in proof.md. Algorithmic bit-cost semantics and the link from operations
to the cost expressions remain written arguments; no fully certified bit-RAM
implementation is asserted.

The final protocol retains the active-price list, stored state and exact probes.
Replies now encode each logical group tuple as w(k) fixed bits, not two bits
per value. Public group widths frame the bitstream without headers/padding.
PIRRadix.decode_encode and width_spec justify every decoded tuple; the written
known-length concatenation argument is in packing.md.
packing.md omits unused catalog entries at each dimension and all quartet
helper fields. Every positive-level physical group stores32 raw bits plus
its level catalog, at most2972 bits; level0 has only8 raw bits. PIRTailored
proves catalog inclusion/size, the small raw fallback, exact group examples
and storage comparison. Nonaligned addresses are fully charged as before.
T and storage are unchanged from the tailored predecessor, C is smaller, and all six numeric
envelopes/primary index remain. Physical execution/cost links are written,
not a formal machine certificate.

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
| PIRBlocks.lean | Raw-volume reference block planner |
| PIRPruned.lean | Actual active coefficients, filtering and counts |
| PIRPricedBlocks.lean | Generic prices, comparison, capacity and raw-work bounds |
| PIRPacked.lean | Reference tuple codes and abstract grouped sums |
| PIRRadix.lean | General tuple coding and universal catalog certificate |
| PIRDense.lean | Dense reference lengths and shared work surrogate |
| PIRTailored.lean | Level catalog coverage/budget and final storage bounds |
| Audit.lean | Principal theorem axiom listings |

PIRConcrete.rational_product is the Section2 product in weight, with
cone_weight_iff identifying Q=0 as weights0 or3 modulo4. rational_cone_delta
proves its exact cone-delta values. integer_lift_spec clears the4^l denominator,
and shifted_integer_eq_min_sum identifies the antidiagonal lift with Section3's
explicit central-binomial sum. No factorial divisible by3 is inverted.

PIRSupport proves rational Fourier support in the two tails. PIRReduction
clears the integer Fourier numerator before reducing modulo3; it does not
assume a ring map from Q to F3. coefficient_zero transfers actual zero.
concrete_tail_protocol_correct is a CLOSED theorem for every l, F3 database,
mask and target, with no support/cone/phase premise left assumed. Binary
zero-padded local inputs are included. The server0/server1 mathematical
functions are precisely the specified local tables. Fourier sums in these
definitions are not the efficient runtime evaluator; Section3 uses the
proved Krawtchouk row algorithm.

complete_view_independent proves equality of preimage counts under translated
uniform masks for every deterministic local-view function. For a fixed DB,
all state, addresses, values, computation and replies are such a function;
the written independent-block composition applies it to the whole flattened
physical-server bundle. entropy_below_rational proves the exact strict
2-(3/4)log(3)/log(2)<81127812445913287/100000000000000000 inequality using proved
real-log bounds. entropy_certificate_positive separately checks the finite
rational certificate. Neither theorem replaces the fraction with a float.

## Checked growth and resource expressions

PIRVolume.offsets_card_bound injects W into the radius-l Hamming ball in
4l+3 dimensions, giving |W|<=V(l)=sum_(j<=l)binom(4l+3,j). This is an upper
bound, not a formal assertion of equality. PIRGrowth.weighted_volume proves
V(l)*3^(3l+3)<=4^(4l+3) by the binomial theorem. block_count is exactly the
least l with n<=4*16^l. padding_covers/padding_upper prove coverage and
constant-factor padding; dimension_le_log proves d=O(log n) for n>=2.
volume_real_bound and base_rpow_gamma give V(l)<=(64/27)*(256/27)^l and
16^gamma=256/27, hence actual_volume_isBigO proves V(block_count n)=O(n^gamma).
The exact exponent a satisfies gamma<a by PIRFormal.entropy_below_rational.

polynomial_logs_absorbed proves V(log n)^b=O(n^a) for every fixed real b;
dimension_polynomial_absorbed proves V*d^b=O(n^a) for each fixed natural b.
pure_dimension_polynomial proves d^b=O(n^a). The final dense protocol uses
the latter two with b=4 and5 on v_L*d^4+d^5, after its written raw-work bound.
These are exact real asymptotic statements, not floating estimates.

PIRResources retains queries(n)=|W| and the unpacked base-cube expressions:
probes_bound for4|W|, communication_expression_bound for4|W|+2d,
storage_expression_bound for2N+d, and work_expression_bound for |W|d^b+d^k.
Those reference expressions do not assert the final physical counts.
streaming_setup_expression_bound proves N*d*log(d+2)=O(n log^(3/2)n).
streaming_setup_fixed_slack strengthens that expression to O(n log^(1+e)n)
for each fixed0<e<=1 using dimension_log_slack. The submitted AST fixes e=1/10.
The logarithmic constant may depend on e; no uniform limit or n log n bound
is claimed. The operation-to-expression link remains the written proof.

## Streaming stage correctness

PIRStreaming represents vectors as nested products of ZMod2 and lists their
bits with digits. stages h k f z b performs h recursive butterfly passes.
stages_invariant proves the partial Walsh formula

    sum_a sign(inner a b)*f(reverse(digits a) ++ digits z).

wordInner_reverse handles the physical reversal convention, and
final_transform_physical_order identifies all d passes with the complete
Walsh sum in physical order. This is proved from the recursion, not assumed.
The physical layout is digits z ++ reverse(digits b). flat_source_addresses
and flat_destination_addresses prove the j,j+2^(k+h) sources and2j,2j+1
destinations of the retained B[2j]=A[j]+A[j+N/2],
B[2j+1]=A[j]-A[j+N/2] stage. These statements certify values and addresses;
they do not execute memory accesses or charge pointer operations.

## Ripple counters and setup slack

PIRCounter.increment explicitly updates an LSB-first Bool list and returns
new digits, visited-digit count and carry. increment_length/value prove width
and old_value+1=new_value+carry*2^width. overflow_iff and run_value characterize
wraparound and repeated updates modulo2^width. increment_potential uses the
number of one bits; run_visits proves total visits<=2M+width and
zero_initial_visits gives2M from zero. charged_run_bound separately assumes
a local cost<=price*(visits+1), and proves cost<=price*(3M+width).
That price hypothesis is explicit. List recursion identifies digits visited;
it is not itself a random-access implementation. The written bit-RAM proof
supplies the digit-pointer representation and charges. Counter aggregation
is within one deterministic setup or retrieval, not across requests.

## Krawtchouk formula and efficient row scan

PIRKrawtchouk.characterPolynomial factors as(1-X)^wt(u)*(1+X)^(d-wt(u)).
shell_sum and kernel_range identify its coefficient with the signed shell
sum and exact binomial convolution. weighted_sum groups radial functions by
weight; concrete_coefficient_formula applies this to the integer lift and
reduces modulo3, proving the actual normalized decoder formula.

kernel_at_zero, kernel_zero and kernel_step verify initialization and the
division-free recurrence. nextRow_integer_spec/nextRow_field_spec prove its
increasing-column scan over integers/F3. The written implementation uses two
arrays, reusing each new row's preceding entry, not separately expanding a
recursive mathematical function for every cell. Section3 charges O(d^2) field
operations and conservative O(d^4) bit work per level, including Pascal/H and
all dot products. All candidate levels are regenerated in paid setup/request
scratch. These value identities are not a bit-RAM execution or cost semantics.
The final online surrogate uses v_L*d^4+d^5 as justified in packing.md.

## Scope of written accounting

No operational bit-RAM semantics is defined. Efficient transform/coefficient
implementations, stack/carry/address operations, allocation, I/O and their
cost links remain written in proof.md and packing.md. Finite Fourier sums
are mathematical definitions, not runtime evaluators. All six claims require
joint review under pir-access-v0 and pir-joint-bounds-v0; no lower primary
index, constant-probe guarantee or promotion follows from this companion alone.

## Checked online traversal components

`nodes n k` is the set of coordinate subsets of size at most k. `parent` removes
the largest element of a nonempty subset. `parent_reconstruct`, `parent_insert`
and `parent_members_lt` prove the unique increasing-insertion edge relation.
`nodes_image` identifies subset masks with the existing Hamming ball, and
`nodes_card` proves its binomial cardinality. `tree_edges_count` and
`edge_toggle_bound` give one edge per nonroot node and twice that many edge
toggles. The written Visit procedure emits every node and traverses each edge
in both directions; the module does not define a machine execution trace.

`address_insert` proves the one-bit change in the maintained address.
`quadratic_basis`, `parity_flip` and `quadratic_flip` prove the coordinate-flip
identities. `cachedStep_spec` identifies the stored parity/quadratic pair after
a flip, and `cachedStep_twice` proves its restoration after the return flip.
Apply this invariant separately to r+i+u and r+u to obtain the two signs in
(5). Stack-word indexing and the cost of these mathematical updates remain the
explicit written RAM accounting in proof.md.

## Block composition and storage companions

PIRBlocks checks the retained raw-volume planner, its capacity, cost, length,
sorted levels, query-bit and prefix-alignment invariants. PIRPricedBlocks
parameterizes that recursion by arbitrary natural prices. plan_comparison
compares its p-policy with its q-policy under price p, and plan_volume
identifies the old raw policy exactly. active_plan_le_previous instantiates
the actual normalized-F3 active counts; active_plan_root_bound bounds emitted
volume by v_L. volume_mono and raw_plan_bound give the essential factor16L+1
in R<= (16L+1)v_L. Its8449-bit example is kernel checked. These list statements
support the written original-index slicing and whole-physical-server
composition; the modules are not complete protocol machine implementations.

PIRPruned.coefficient_by_weight identifies the actual normalized coefficient;
active_card proves the active shell count. recover_filter and
concrete_pruned_correct justify deleting exactly zero weighted summands for
all local databases, targets and masks. activePrice_le_volume and the list
bounds connect filtering to analytic volume. Its level3 example checks560
active versus576 raw offsets using kernel reduction. All candidate coefficients
and prices are regenerated at setup and each online request as charged in the
written algorithms; the mathematical Fourier sum is not the efficient evaluator.

PIRPacked.code3/code4 bounds and decoding certify the four-record fallback.
readCost_le, grouped_bound/card/sum establish per-group bit savings and
regrouping for abstract finite groups. groupSize_bound and packed_examples
check sizes and prices2,15,124,1029. Those27-bit helpers belong to the preceding reference layout. The final
representation stores no helper fields; its finite pattern theorem selects
raw records or direct codes with the same probe count.

PIRRadix.encode_bound and decode_encode prove base-three tuple coding by list
induction. width_spec and encode_width certify the exact finite width table
for lengths0..16. PIRNibble.catalog is defined by enumerating all32 shell
patterns and16 query translations, retaining only beneficial tuples and
removing duplicate physical subset masks. catalog_certificate verifies203
masks and2940 total code bits; mask_certificate verifies all512 masks have
the correct size and fit16 positions. catalog_needed proves inclusion of
every required code. readCost_le compares each chosen cost with the fallback;
price_examples checks2,14,116,962 at levels0..3. All finite calculations use
decide +kernel, not native_decide or external solver certificates.

The concrete rest/local coordinate bijections, physical mask-to-field mapping,
catalog sorting/cumulative offsets, maintained absolute registers, field
permutations, cached client execution and bit-operation counts are supplied
in packing.md. They remain written proofs. The final raw group count is at
most R, not E. Dense addresses cost O(d*ceil(log2(d+2))^2) per group.
R<= (16L+1)v_L gives v_L*d^4+d^5; PIRDense.dense_work_bound uses
PIRGrowth.dimension_polynomial_absorbed4 and pure_dimension_polynomial5
to absorb it with the exact strict gap. Full public
catalog and coefficient/price generation is paid on EVERY request by every
participant and in setup, without persistent tables or free advice. All raw
records, codes, padding and both physical server states are charged; unchanged
numeric envelopes do not mean unchanged constants.

The reference PIRDense.blockBits is8 at level0 and770*16^h otherwise. blockBits_bound and
cells_bound prove the linear-storage bound; positive_group_capacity verifies
the exact3080-bit grouping at positive levels. catalog_group_end verifies
32+108+2940=3080. stride_decomposition proves the three powers used in
nonaligned address updates, group_range bounds valid group intervals, and
blockBits_lt_previous verifies every block is smaller than its padded512N
reference. examples and dense_work_bound check the displayed constants and
v_L*d^4+d^5 asymptotic expression. These are arithmetic/value certificates,
not formal carry-loop execution or time counts. Setup uses sequential
pointers; online copies and full additions are explicitly charged.

PIRTailored.activePattern_bound proves pattern<32. catalogAt enumerates all
actual rest weights and16 translations, keeps beneficial masks, and removes
duplicates. catalogAt_subset/needed prove its complete coverage within the
203-mask universal catalog; catalogBits_bound/groupBits_bounds give code
width<=2940 and total group width<=2972. fallback_small and
readCost_eq_width check all32 patterns, so no quartet-helper state is needed.
blockBits_bound/cells_bound give4*storage<=743*logicalcapacity; comparison
theorems bound final storage by the preceding dense state. Kernel examples
check group widths160,448,416 and storage8,648,425984. group_range bounds
arbitrary positive-stride intervals. The earlier PIRDense3080-bit identities
remain reference arithmetic; its dense-work asymptotic theorem is shared
by the final variable-stride implementation. All candidate catalogs are
generated in paid scratch on every request, not provided as advice.
