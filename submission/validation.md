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

Grouped probes at n4194304, n8388608 and n67108864 are
300534, 520232, 2822246, versus old floors 314398, 535328,
2921170. At n134217728 predecessor and refined grouped
probes are 4726065 and 4643748, with 786432 fields each.
At n335544320 mask6 attains (9636750,9466464,333122672)
with 1572864 addressed fields. At n671088640 old floor
16918975 becomes (16774863,16422210,668912090), with
3145728 new fields over three packed requests.

At n1342177280 the high-parity stripe-zero input gives
30157931 old probes, 2097152 fields and R1336608915. The
new tuple is (29931950,29224260,1339671708), at high mask
33288 with 6291456 fields over three nonzero requests.

At n1207959552 the funded head reads 262144 fields,
attaining
floor40073460. Mask1 reaches
(27608819,26306345,1207030239) with
6291456 fields in three requests.
