# Deterministic replay

Run replay.py for arithmetic, packed words and masks.
Use compact_span_no_stripe_replay.py on full bins and tails;
the compact_span_large_coded_replay.py dispatch lists flags.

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
Use --rank-thirteen-60-certified for the q60 lower T,C
certificate, right cap n and reduced physical fixture.


The evaluated q60 raw lower counts are ordered by ranks
d0−1 through d0+3 for each possible predecessor dimension:

    54: 902649508872 2389837302296 5601103965468 13020103264440 28211071809954
    55: 1298655887600 3475383614048 8212645976488 19253919639526 42136397598728
    56: 1874154196440 5038892356648 11972980668448 28392131731032 62770980965650
    57: 2705221406376 7331711525968 17567953839544 41792100434558 93302632085496
    58: 10601878277552 25691951021420 61329859720048 138403298925248 301068665350490

The minimum whole probe and wire floor is 15657893317450692
at q58,d12,width163. At n48422703193487573021 the candidate
T,C,R are 11586521082971541,11586521071583475,48422657013999584644.
The raw upper is 135132060968083; kept-length upper is
1152920405095219200. Right storage is below n.
Use --rank-thirteen-61-sized-structural for both sized heads.

For q61 reuse p55..58 counts; p59 raw floors in rank order:
    15310537738328 37546327312636 89876772809028 204960593327316 450133462002046
Minimum T,C floor 26761001336777564 at p59,d13,w167.
At n99151249396188839965, T,C,R are
20601683839478787,20601683827829112,99146698565585508505.
Shape(43,61,13,7252) uses raw upper197633949517923 and
kept-length upper2305737175943840239.
The sized q60 head improves T,R with equal C.
Use --rank-thirteen-62-sized-structural for the added head.
Use --rank-thirteen-63-sized-structural for the added head.
Use --rank-thirteen-64-sized-structural for the added head.
