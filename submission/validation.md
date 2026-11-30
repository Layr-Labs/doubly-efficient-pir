# Deterministic replay

Run replay.py for arithmetic, packed words and masks.
Use compact_span_no_stripe_replay.py on full bins and tails;
the compact_span_large_coded_replay.py dispatch lists flags.

Use --rank-twelve-q58-tight-prefix-only. Exact split raw counts
sum to 25709074687828. The literal target omits 14147985115144,
leaving 288216228166596600 fields. The terminal cap, reserve and
debit are 262131, 378215 and 10863455. Shorten by exactly eight.

Use --rank-thirteen-exact-raw-only for rank13 at q58 and q59.

Literal raw and omitted counts at rank thirteen, respectively:

    q58   61398867163192   33941282949614
    q59   89967499667476   49041421930550

The addressed fixtures use the two actual syndromes.
Use --rank-thirteen-tight-prefix-only for terminal savings of eight and seven.
Use --rank-thirteen-60-certified for the q60 lower T,C
certificate, right cap n and reduced physical fixture.


The minimum whole probe and wire floor is 15657893317450692
at q58,d12,width163. At n48422703193487573021 the candidate
T,C,R are 11586521082971541,11586521071583475,48422657013999584644.
The raw upper is 135132060968083; kept-length upper is
1152920405095219200. Right storage is below n.
Use --rank-thirteen-Q-sized-structural at Q=61..76.
At Q=61 this also runs the sized head at q60.
At q128/129 tail29, the CRT raw and omission aggregates
use f(a)=(sqrt(2))^|Z_a|. The ordered raw count is the
Walsh cubic sum divided by 2^k*(sqrt(2))^p, with axes
removed. For odd pairs replace two factors by their
half difference under the syndrome shift; remove the
diagonal. Halve to count unordered pairs. The primes
2199023261441,8796093025793,35184372095233 give enough
range for the raw and odd pair caps. At q129 rank27,
the raw upper is 5132929068241631832023247093760 and
omission lower 2622696307179958472359357869727.

At n=4194304 the regenerated medium chart gives
(300534,281798,4103387) against old probe floor 314398.
At n=8388608 its cap is (520232,482520,8251253), versus
old floor 535328 and wire 519368.

At n=67108864 the q23 packed replay addresses 131072 old
fields for 2921170 probes. It recovers three new requests
using 393216 fields, with 2822246 observed probe bits.

At n=134217728, the packed replay attains old 4922062 probes.
The selected high mask 8321 reaches the new exact total 4726065.
Three grouped recoveries read 786432 fields with right reserve
133191861 bits and complete wire 4581920.

At n=134217728 both grouped plans reach their exact caps on packed
state. Predecessor M=310334,F=200060, high mask 8321, tuple
(4726065,4581920,133191861). Refined M=300195,F=142093, mask
2836, tuple (4643748,4500808,133660046). Three nonzero requests
per plan reproduce 786432 addressed fields per geometry.

At n=335544320 the new rank-six packed tape stores 333122672
bits. High mask 6 attains 9636750 probes and 9466464 wire bits.
Three nonzero requests address 1572864 fields.

At n=671088640 the common legal stripe-zero database gives
16918975 old probes with 1048576 physical fields and right
reserve 667071522 bits. The new packed tape attains 16774863
probes, 16422210 wire bits and right reserve 668912090.
Three new requests recover 3145728 addressed fields.
