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

The addressed fixtures use both actual syndromes.
Use --rank-thirteen-tight-prefix-only for savings 8,7 and
--rank-thirteen-60-certified for q60 floor and addressed tests.

The minimum whole probe and wire floor is 15657893317450692
at q58,d12,width163. At n48422703193487573021 the candidate
T,C,R are 11586521082971541,11586521071583475,48422657013999584644.
The raw upper is 135132060968083; kept-length upper is
1152920405095219200. Right storage is below n.
Use --rank-thirteen-Q-sized-structural at Q=61..76.
At Q=61 this also runs the sized head at q60.
At q128/129 tail29 the direct sums are specified in
compact-balanced-bin.md and implemented in the replay.
At q129 rank27 the raw upper is 5132929068241631832023247093760
and the omission lower is 2622696307179958472359357869727.

Packed probe caps at n671088640, n1342177280 and n1207959552
are 16774863, 29931950 and 27608819, versus predecessor
floors 16918975, 30157931 and 40073460. Their separately
addressed evidence uses width10, width10 and width9.
At n2684354560 the high-parity packed old floor55851307
uses 4194304 fields. The grouped cap54736216 at mask16384
addresses 12582912 fields in three nonzero requests.
At q29/30 b10 predecessor floors are 96121525/163560475.
The grouped maxima are 92465912/157498656.
