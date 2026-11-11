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

The final protocol retains the active-price list, sixteen-record choices and
logical replies. packing.md now specifies dense3080-bit groups with raw32,
helper108 and catalog2940 bits, without group padding. Positive-level blocks
use(385/2)N bits, and level0 stores only its four raw records,8 bits.
PIRDense verifies lengths, memory ranges, the shifted-power decomposition
and analytic work. Persistent storage is smaller than the preceding padded
layout; nonaligned addresses require more computation, explicitly charged.
T and C are unchanged. All six numeric envelopes and primary index remain.
The concrete physical execution/cost link is written, not a machine certificate.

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
| PIRFormal.lean | Negative-half binomial identity, shifted convolution, power-of-four denominator, exact rational certificate, and real entropy inequality |
| PIRQuadratic.lean | Quadratic polarization, polar bilinearity, both decoder phases, F3 Fourier inversion, the parity shift L, reconstruction, and view counts |
| PIRConcrete.lean | Weight/cone compatibility, rational product values, explicit integer lift, its exact finite-sum form and F3 cone-delta values |
| PIRSupport.lean | Rational Fourier support in the two Hamming tails by an induction over product factors |
| PIRReduction.lean | Integer Fourier numerator, reduction modulo3, vanishing outside W, and reconstruction using only W |
| PIRVolume.lean | Hamming-weight shell counts and an injection of the actual offsets into a ball in one more dimension |
| PIRGrowth.lean | Weighted binomial bound, least block-count padding, logarithmic dimension and fixed-gap absorption |
| PIRResources.lean | Big-O estimates for actual query-cardinality and joint resource expressions |
| PIRStreaming.lean | Partial Walsh stage invariant, physical-order transform and flat butterfly addresses |
| PIRCounter.lean | Ripple updates, overflow, modular value, aggregate digit visits and conditional charged-run bound |
| PIRKrawtchouk.lean | Integer shell-character sums, actual decoder coefficient formula, and division-free row recurrence over F3 |
| PIRTraversal.lean | Subset-tree parent identities, binomial node count, edge/toggle bound, address insertion and cached sign updates |
| PIRBlocks.lean | Public block planner, capacity/cost/length/query bounds, descending levels and aligned bit-address prefixes |
| PIRPruned.lean | Actual normalized field coefficients by weight, zero-filtered reconstruction, exact shell counts and active-volume bounds |
| PIRPricedBlocks.lean | Generic-price planner, structural bounds, comparison between policies, raw-work bound and active-price instantiation |
| PIRPacked.lean | Exact ternary tuple-code decoding, grouped sums/cardinality, per-group probe bounds and packed-price examples |
| PIRRadix.lean | General ternary tuple encoding/decoding, exact width table, complete subset catalog and final read prices |
| PIRDense.lean | Compact block lengths, stride decomposition, group memory ranges, storage examples and dense-work surrogate |
| Audit.lean | Axiom listings for the principal closed theorems |

The rational function is

    rational_product l w = product_{j=0}^{l-1}
      (1 - (w+w%2)/(4*(j+1))).

For d=4l+2, `cone_weight_iff` identifies Q(v)=0 with weight(v) modulo4 equal to
0 or3. `rational_cone_delta` proves that the product is1 at zero and0 at every
other cone point. `integer_lift_spec` proves the exact equality

    4^l * rational_product l w = integer_lift l w

in the rationals, for every relevant integer weight. Off the cone the formal
lift is initially written as an antidiagonal binomial convolution.
`shifted_integer_eq_min_sum` proves it equals

    sum_{a=0}^{min(k,l)} (-1)^a 4^a choose(k,a) centralBinom(l-a),

with w+w%2=4k+2. This is precisely Section3's H(w). No factorial divisible by3
is inverted. `field_decoder` reduces this integer modulo3 and inverts 4^l.

`ordinary_fourier (field_decoder l)` is the complete mathematical Fourier
coefficient function c_u, including the normalization 1/2^d. It is not the
runtime algorithm for generating those coefficients. Section3's division-free
Krawtchouk row scan and Pascal computations provide the efficient algorithm;
the new module proves its coefficient formula and value recurrence.

`rational_product_supported` proves that its rational Fourier sum vanishes
unless weight(u)<=l or weight(u)>=d-l+1. Each factor is a linear combination
of a constant, the sum of coordinate characters, and the all-ones character.
The induction tracks the corresponding coordinate and complement frequency
shifts. `numerator_rat` clears the common power-of-two denominator in the
integer Fourier numerator. `coefficient_zero` then transfers exact zero to F3.
This bridge is proved over the integers; it does not assume a ring map Q->F3.

`server0` and `server1` are exactly the stored truth-table functions F_0 and
F_1 in Section4. `recover_on (offsets l)` is the displayed decoder restricted
to W. The factor2 is the inverse of2 in F3. The closed theorem
`PIRReduction.concrete_tail_protocol_correct` has the form

    forall l db r i,
      recover_on (offsets l) db
        (ordinary_fourier (field_decoder l)) r i = db i.

Here db ranges over every F3-valued database on the whole d-cube, so the
zero-padded binary databases in the challenge are included. The theorem has
no assumed support, cone-delta, interpolation or phase-cancellation premise.
It is a family indexed by every l, not an exhaustive check at finitely many
dimensions.

`PIRReduction.complete_view_independent` states equality of the cardinalities
of the preimages of any output value under view(r+i) and view(r+j), for every
deterministic function view. A uniform r has the same denominator 2^d in both
experiments, so this is equality of distributions. For a fixed database,
server-specific stored state, addresses, probed values, intermediate work and
replies are all included in such a local view function. The first server's
query is r itself; the second is a uniform shift. This supplies the exact
complete-view privacy argument in Section6 without assuming identical states.

`PIRFormal.entropy_below_rational` proves

    2 - (3/4)*(Real.log 3 / Real.log 2)
      < 81127812445913287 / 100000000000000000.

The real-log proof uses mathlib's series inequalities, with a slightly looser
upper tail that is still sufficient for this same rational. A separate theorem
checks positivity of Section7's stated finite rational certificate. The formal
proof never substitutes a rounded floating value for the exact rational.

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

## Krawtchouk formula and row generator

`PIRKrawtchouk.characterPolynomial u` is the integer polynomial
sum_v zsign(dot u v)*X^(weight v). Its factorization is checked as
(1-X)^(weight u)*(1+X)^(d-weight u), up to commuting the factors.
Taking coefficients proves `shell_sum`, which counts the signed vectors of
each weight. `kernel` is its antidiagonal binomial convolution;
`kernel_range` proves the exact range-sum K_j(t) used in Section3.
`weighted_sum` groups an arbitrary integer radial function by weight.
`concrete_coefficient_formula` applies that theorem to the explicit integer
lift and reduces it modulo3, proving formula(4) for the actual field decoder.
No Fourier-support or coefficient hypothesis is assumed for this identity.

`kernel_at_zero`, `kernel_zero` and `kernel_step` prove the initialization
and division-free recurrence(4a). `nextRow` expresses the increasing-column
scan as primitive recursion. `nextRow_integer_spec` and `nextRow_field_spec`
prove the scan gives exactly the next integer or F3 Krawtchouk row whenever
t<d. Reducing integer identities avoids division in characteristic three.

The written implementation stores the old row and accumulates the new row
in increasing j, reusing its already computed preceding entry. It then
exchanges buffers. This is essential to the quadratic operation count;
independently reevaluating the recursive mathematical function for every
cell is not the efficient implementation. The module proves the scan's
value identities, not a bit-RAM memory semantics or the two-array operation
count. Section3 counts d^2 updates plus the d+1 dot products, Pascal and
H generation, for O(d^2) field operations and a conservative O(d^4) bit bound.
The retained `work_expression_bound` controls V*d^2+d^4. Section8's finer
V*ceil(log2(d+2))^2+d^4 expression is bounded by that surrogate up to a fixed
constant, since ceil(log2(d+2))=O(d). The six declared envelopes are unchanged.

## Scope of the remaining written accounting

The project does not define a bit-RAM operational semantics. It does not
formally implement or count bit-RAM accesses for the chirped Walsh transforms,
coefficient-generator bit operations, address arithmetic, the depth-first subset stack and I/O cursors, transient
scratch allocation or input/output representation. In particular, finite sums
in the Lean definitions of the mathematical tables and Fourier coefficients
are not the claimed efficient setup or client evaluator. The explicit
algorithms and their reduction to the proved cost expressions remain the
arguments in proof.md. The upper bound on W suffices to certify the analytic
probe estimate for the mathematical protocol; it is not a certificate of a
compiled bit-RAM program.

All six original construction claims still require joint review under
pir-access-v0 and pir-joint-bounds-v0. No constant-probe result, lower primary
exponent or benchmark promotion is inferred from this companion project.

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
check sizes and prices2,15,124,1029. The final dense representation stores each27-bit helper inside its
3080-bit group and uses the same tuple values/decoding, with charged
nonaligned addresses. Level0 needs only raw records.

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

PIRDense.blockBits is8 at level0 and770*16^h otherwise. blockBits_bound and
cells_bound prove the linear-storage bound; positive_group_capacity verifies
the exact3080-bit grouping at positive levels. catalog_group_end verifies
32+108+2940=3080. stride_decomposition proves the three powers used in
nonaligned address updates, group_range bounds valid group intervals, and
blockBits_lt_previous verifies every block is smaller than its padded512N
reference. examples and dense_work_bound check the displayed constants and
v_L*d^4+d^5 asymptotic expression. These are arithmetic/value certificates,
not formal carry-loop execution or time counts. Setup uses sequential
pointers; online copies and full additions are explicitly charged.
