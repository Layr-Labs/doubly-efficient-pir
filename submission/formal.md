# Companion Lean proof

The formal project proves the algebraic correctness of the fixed-F3 protocol,
including restriction to the two Hamming tails, together with the finite
counting statement that gives complete-view privacy for uniform query masks.
It also proves the scalar entropy inequality used in proof.md. The six bit
resource bounds remain the written arguments in proof.md; no formal bit-cost
semantics or fully certified asymptotic PIR theorem is asserted.

The numeric bounds, scheme and parameter choice are unchanged from the
preceding construction. These files strengthen the supporting evidence.
They are not required as an unfamiliar external premise: proof.md retains its
complete mathematical argument.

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
runtime algorithm for generating those coefficients. Section3's symmetric
Krawtchouk formula and Pascal computations provide the efficient algorithm.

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

## Scope of the remaining written accounting

The following are not formal execution-cost theorems: choosing and padding d
from arbitrary n, storing two bits per field record, the two chirped Walsh
transforms and their O(Nd^2) setup work, fast combination iterators, polynomial
Krawtchouk coefficient generation, transient scratch costs, the binomial-volume
bound, fixed-gap absorption of logarithmic work, and the six final Big-O bounds.
Their explicit algorithms and arguments remain in proof.md. The Lean functions
use finite sums to define the mathematical tables and coefficients; evaluating
those definitions directly is not the claimed efficient client or setup code.

The formal source supplies an additional check of the algebra, support,
integer lifting, query-view counting and scalar logarithm inequality. All six
original construction claims still require joint review under pir-access-v0
and pir-joint-bounds-v0. No constant-probe result, lower primary exponent,
benchmark promotion, or formal resource certification is inferred from this
companion project.
