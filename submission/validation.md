# Deterministic replay

Run replay.py for arithmetic, packed words and exact masks.
The named Python drivers also provide scoped replay flags.

Run compact_span_no_stripe_replay.py for full-input bins and
literal tails. Use compact_span_large_coded_replay.py for shared
masks and these scoped flags.

See the driver for inherited scoped flags.

Use --rank-twelve-q58-tight-prefix-only. Exact split raw counts
sum to 25709074687828. The literal target omits 14147985115144,
leaving 288216228166596600 fields. The terminal cap, reserve and
debit are 262131, 378215 and 10863455. Shorten by exactly eight.

Independent first-three-coordinate split counts, in mask order:

    8621558581876 3767338381424 3838889149688 1583530150808
    3816618914872 1612069619296 1601995395608 867074494256
Use --rank-thirteen-exact-raw-only for rank13 at q58 and q59.

Literal raw and omitted counts at rank thirteen, respectively:

    q58   61398867163192   33941282949614
    q59   89967499667476   49041421930550

The addressed fixtures use the two actual syndromes.
Use --rank-thirteen-tight-prefix-only for terminal savings of eight and seven.
