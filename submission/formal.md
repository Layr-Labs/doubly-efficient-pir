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

The final protocol retains the active-price block list and filtered logical
replies. Its final Section9 subsection implements them with redundant ternary
triple/quadruple packs. A physical group with k active values is read with
0,2,4,5,7 separate data-bit probes for k=0..4. This never increases actual
probes on the retained list, and reduces them strictly at many lengths.
Queries and communication are identical. Persistent storage grows from2N
to16N bits per local block capacity, including all unused padding, so it
retains O(n) storage with a larger constant. Setup charges all pack generation.
All six numeric envelopes and the primary index remain unchanged.
PIRPacked certifies fixed-width ternary decoding and abstract grouping/cost
identities. The concrete coordinate split, physical addresses, group execution,
complete-server privacy and bit-operation charges are written in Section9.
The retained modules certify its underlying Fourier protocol, active prices,
planner and analytic estimates. No operational bit-RAM interpreter is asserted.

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

For the actual parameter l, let V(l)=sum_{j=0}^l choose(4l+3,j).
`PIRVolume.offsets_card_bound` proves |W|<=V(l), using an injective map
that appends a zero to low-weight offsets, and appends a one to the complement
of high-weight offsets. It proves the shell/ball cardinalities used by this
map. An upper bound suffices; this theorem does not assert equality.

`PIRGrowth.weighted_volume` proves the integer inequality

    V(l) * 3^(3l+3) <= 4^(4l+3).

The full binomial theorem bounds the weighted partial sum. There are no
numerical approximations. `block_count n` is the least l with n<=4*16^l,
precisely the d=4l+2 parameter choice of proof.md. The theorems `padding_covers`
and `padding_upper` prove n<=4*16^l and 16^l<=4n for positive n.
`dimension n=4*block_count n+2` satisfies d<=(5/log 2)*log n for n>=2.
The quantity gamma is the real number 2-(3/4)*(log 3/log 2), and exponent is
the exact declared rational a. These definitions use real arithmetic, not
floating values. `volume_real_bound` proves V(l)<=(64/27)*(256/27)^l;
`base_rpow_gamma` identifies 16^gamma=256/27. Thus
`actual_volume_isBigO` proves V(block_count n)=O(n^gamma).

`polynomial_logs_absorbed` and `dimension_polynomial_absorbed` prove, for
every fixed real logarithmic power and every fixed natural dimension power,
the corresponding product with V is O(n^a). They use gamma<a and mathlib's
proved logarithmic asymptotics. The latter estimate also holds for a dimension
power alone, since V>=1.

`PIRResources.queries n` is exactly the cardinality of the offsets used in
`concrete_tail_protocol_correct`, at the least padding block count for n.
`probes_bound` proves 4*queries(n)=O(n^a); this is the unpacked base cube's
total two-bit-per-record, two-server read count. `communication_expression_bound`
proves 4*queries(n)+2*d=O(n^a). The retained formal expressions additionally satisfy these bounds (the setup
estimate is strengthened further below):

- 2*N+d=O(n), where N=4*16^l;
- N*d*log(d+2)=O(n*(log n)^(3/2));
- |W|*d^b+d^k=O(n^a) for every fixed natural b,k.

These are exactly `storage_expression_bound`, `streaming_setup_expression_bound` and
`work_expression_bound`. Multiplying expressions by any fixed constants does
not change their Big-O bounds. `streaming_setup_surrogate_bound` first bounds N*d^(3/2), and
`dimension_log_bound` proves log(d+2)<=4*d^(1/2), including d>=2.
The pointer-cost accounting that leads to this expression remains the written
argument in proof.md. The streaming stage invariant and flat-address identities
are now proved in PIRStreaming, as described below.
The general polynomial-work theorem supports
both server traversals and client coefficient generation, subject to the
written proof that those algorithms have the indicated polynomial costs.

## Streaming stage correctness

`PIRStreaming.Bits n` is a nested product of n copies of ZMod2. `digits`
lists its bits in head-first order. The module proves this representation is
injective and represents every bit list of the corresponding length.
`stages h k f z b` recursively applies h butterfly passes to f; k bits are
untransformed and h frequency bits have been processed. In the nested
representation, the newest processed frequency bit is prepended, so its
physical order is the reverse of `digits b`.

`stages_invariant` proves, for every natural h,k and every function f from
bit lists to F3, that the stage value is

    sum_a sign(inner a b) * f(reverse(digits a) ++ digits z).

The sum ranges over all h-bit assignments. Thus this is the partial-transform
invariant in Section8 with both processed assignments and processed frequencies
represented in reverse physical order. `wordInner_reverse` proves simultaneous
reversal preserves their dot product. `final_transform_physical_order` proves
that all d passes give the complete Walsh sum in physical frequency order.
This theorem is a direct finite-sum formula, not a hypothesis that the algorithm
is a Walsh transform. The list-based representation is local to this module;
the earlier Fin d -> Bit table definitions are not redefined.

The physical stage layout is `digits z ++ reverse(digits b)`. A newly consumed
input bit is at its front and a newly produced frequency bit is at its end.
`address` interprets such a list in big-endian binary. The two
`flat_source_addresses` identities give j and j+2^(k+h), while
`flat_destination_addresses` gives 2j and 2j+1, for j the address of the shared
remaining layout. Together with `butterfly_zero` and `butterfly_one`, these are
exactly the stage B[2j]=A[j]+A[j+N/2] and B[2j+1]=A[j]-A[j+N/2], with
N=2^(k+h+1). The address lemmas establish the mathematical layout; they do
not model the memory accesses or charge pointer operations.

## Ripple counters and fixed logarithmic slack

`PIRCounter.increment` is an explicit LSB-first Bool-list ripple update. It
returns the updated digits, number of visited digit cells, and overflow carry.
`increment_length` preserves width; `increment_value` proves new_value plus
carry*2^width equals old_value+1. `overflow_iff` characterizes wraparound.
`run_value` proves M updates yield (old_value+M) modulo2^width.

`increment_potential` uses the number of one bits as potential and proves
visits+new_ones<=old_ones+2. Summing this for the explicitly defined recursive
run gives `run_visits`: visits<=2M+width. `zero_initial_visits` sharpens this
to2M when the initial digits are all zero. These hold even across wraparound.
`charged_run_bound` separately accumulates any local cost function satisfying
cost(xs)<=price*(increment(xs).visits+1), and proves total cost<=price*(3M+width).
That hypothesis is explicit: the module does not prove a RAM digit access has
unit cost or derive price from a machine semantics. Section8 supplies the
written price=O(log(d+2)) digit-indexing/control bound for its maintained
register representation. The list recursion describes which digits are
visited, not a claim that list nodes themselves implement random access.

`PIRResources.dimension_log_slack` proves log(d+2)<=(2/e)*d^e for 0<e<=1.
`streaming_setup_fixed_slack` therefore proves the actual expression
N*d*log(d+2)=O(n*(log n)^(1+e)) for each such fixed e. The submitted AST fixes
e=1/10, giving P=n(log2 n)^(11/10). The retained 3/2-power theorems are weaker
consequences from the predecessor, not the new submitted P envelope. No
claim of a uniform Big-O constant over e tending to zero, or of n*log n setup,
is made. The exact polynomial growth index of P remains1.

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

## Public block planner

`PIRBlocks.plan j m` compares a parent cube with full child cubes followed by
one recursively planned remainder. `cost` sums the existing binomial volumes,
and `cells` sums capacities. `cost_bound` and `cost_recurrence` verify its
nonincrease and exact minimum choice. `cells_bounds` verifies coverage of the
original prefix and allocation no larger than the root. `levels_bound`,
`plan_length` and `queryBits_bound` give the root dimension and bundle-length
bounds used in Section9. `plan_sorted`, `capacity_dvd`, `prefix_bits_aligned`
and `bit_capacity` verify descending levels, prefix alignment and exact
power-of-two bit-table lengths. `five_bit_example` and
`sixty_five_bit_example` check the two displayed finite improvements.

The base-cube correctness theorem applies independently to each fully padded
block. For the final scheme, proof.md assigns each original index to its unique
public capacity interval, uses independent masks in every component, and
applies the generic translation count to the flattened bundle. The module
does not define the complete physical-server protocol or an operational
execution/cost semantics for the planner. Its exact finite-list statements
support the written composition and accounting; they do not replace them.

## Zero-coefficient replies

`PIRPruned.coefficientAt` is the normalized field coefficient formula already
proved in PIRKrawtchouk. `coefficient_by_weight` identifies it with the actual
ordinary Fourier coefficient at every vector. `activeOffsets` keeps just
nonzero coefficients from the two tails. `recover_filter` removes exactly
zero weighted summands for arbitrary coefficient functions, and
`concrete_pruned_correct` gives correctness on these active offsets for every
local field database, target and mask. `active_card` proves the exact finite
binomial-shell count `activePrice`. `activePrice_le_volume`,
`activeCost_le_cost` and `selected_active_bound` prove the monotonicity needed
for the complete block layout. The closed level-three and full-cube examples
check560 active versus576 raw records. They use `decide +kernel`, which checks
reduction in the Lean kernel rather than invoking native_decide or trusting a
compiler-generated Boolean result.

The full mathematical coefficient definition is not an efficient evaluator.
The runtime algorithm uses the retained row scan and Pascal arrays, once per
candidate dimension 0..L before planning, both in setup and every request. Section9 charges the conservative total O(d^5)
bit work to both online servers and the client on every request. All projected raw groups are visited; their count is bounded by R, the
selected plan's raw offset volume, rather than the emitted volume E. The retained analytic
polynomial-work bounds absorb the additional fixed logarithmic power. The
formal project proves the filtering/count algebra, not a bit-RAM execution
or its generation-cost bound.

For the final online surrogate PIRGrowth.dimension_polynomial_absorbed 3
and PIRGrowth.pure_dimension_polynomial 5 are used: the raw list volume R is at most
(16L+1) times the root binomial volume. No new analytic gap or envelope assumption is needed.

## Active-price planner

PIRPricedBlocks.plan takes an explicit natural-number price function. Its
structural lemmas are price independent. plan_volume identifies the old
raw-volume planner exactly. plan_comparison proves that a plan chosen for
price p costs no more under p than a plan chosen by this recursion for q.
active_plan_le_previous instantiates p=activePrice,q=volume;
active_plan_root_bound bounds the active reply count by the root volume.
volume_mono and raw_plan_bound prove the extra factor16L+1 needed for raw
traversal work. active_plan_example checks560 versus569 at n=8449 using
kernel reduction, without native_decide. All candidate price generation is
paid at setup and by every participant per request. The mathematical price
function is not a supplied runtime oracle. The complete online polynomial
surrogate is v_L*d^3+d^5; the existing gap theorem absorbs it.

## Redundant ternary group storage

PIRPacked.code3_bound/code3_decode and code4_bound/code4_decode prove the
five/seven-bit pack ranges and exact base-three digit recovery for every
Fin3 tuple. readCost_le compares actual individual data-bit reads with
two per field record. grouped_bound/card/sum check aggregation over arbitrary
finite groups and equality of regrouped field sums. groupSize_bound and
packed_examples check the defined active shell-group sizes and exact prices
2,15,124,1029 at levels0..3, using kernel reduction. The mathematical price
formula is not supplied as runtime advice; the retained planner still uses
activePrice, and all candidate coefficients/prices are regenerated as charged.

The final physical layout uses16N bits per server per block, with raw2N bits,
counted padding6N bits, and N/4 packed32-bit slots. Each slot contains four
five-bit triples and one seven-bit quadruple plus five counted padding bits.
A request chooses raw or packed records by the public active coefficient
pattern and its own query. The written coordinate split is a bijection from
active offsets to rest groups plus two local bits, giving the exact concrete
probe formula and showing regrouped replies recover the same field values.
These coordinate/address/cost links remain written proofs, rather than
claiming the abstract finite-set lemmas formalize an entire machine trace.
