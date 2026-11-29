# Exact replay

Run from this directory with Python 3.

    python3 replay-terminal-hulls.py
    python3 replay-growing.py
    python3 verify-direct-phase.py
    python3 replay-clipped-potentials.py
    python3 replay-correlated-replies.py

The phase outputs match the literal transcripts after expanding
the clipped and correlated files’ first-line token dictionaries. The
direct verifier checks 84 drops and 336 comparisons.


The final phase check compares the recomputed case records to
each complete literal transcript. It tests the final caps on
the upward-rounded integers computed from those same ratios.

## Completed terminal replay

Compiled exact subspace counts cover ranks 9–11.
Repeated counts bound ranks 12–17.

```text
768 terminal construction records and both exact price bounds
listed finite witnesses 9 15 437 80
listed finite witnesses 10 42 913 117
listed finite witnesses 11 89 1889 106
28 residual groups save 10605280 probes and 43462801 state bits across the chart
65 unused widened arrays save 3726897 persistent bits
155 basis-restricted heads save 193594490 persistent bits
152 explicit syndrome pools save 618566337 persistent bits over full bases
90 exact rank generators and 31 fixed-list heads, 186 priced heads, 777 hull points, 4662 price comparisons
canonical menu gains [(85085, 809208, 1144241), (27946, 380882, 535998), (63996, 585245, 659213), (2503, 1789, 2880)]
growing root terminal 1649267442431 227 221 to 208 194
four-word prefix root 1649267442394 207 203 205 201
four-word prefix root 1649267442395 207 203 205 201
four-word prefix finite gains 9771 14079 12059
six-bit finite root 33 53450082 580747340 536870912 39 208533
six-bit finite root 34 76272040 977725936 1073741824 39 203946
six-bit finite root 35 109734530 1698594572 2147483648 41 205456
refined finite coefficient 208533/100000
atlas vertices by level from 38 45,47,47,48,48,51,50,52,53,55,55,57,59,60,60,61,61,62,63,62,64,65,64,67,68,67,70,71,71,73,73,75,78,80,79,80,83,83,85,86,86,88,91,91,91,95,95,97,100
final atlas root 86/100/374289
186 four-bit head allowances, 128 first-band plans and 767 growing fallbacks checked
120 canonical funded terminal lengths checked
asymmetric terminal 10 40960
asymmetric terminal 11 90112
```

## Independent repeated-count check

```text
57 12 4095 20142644690944
58 12 4095 27540255309824
59 12 4095 39705025478656
60 12 4095 57142326394880
61 12 4095 82262447226880
62 13 8191 326127975858176
63 13 8191 445091952001024
64 13 8191 645604187635712
65 13 8191 937954731163648
66 13 8191 1365960196947968
67 14 16383 5222501617500160
68 14 16383 7211413635989504
69 14 16383 10493138414338048
70 14 16383 15271464796553216
71 15 32767 57278278727237632
72 15 32767 79532090117586944
73 15 32767 115633817806962688
74 15 32767 168201679510962176
75 15 32767 246095307536859136
76 16 65535 898856581898436608
77 16 65535 1257469611558043648
78 16 65535 1838162884019093504
79 16 65535 2685597107685425152
80 16 65535 3932813944764760064
81 17 131071 14181920068579360768
82 17 131071 19896126075957149696
83 17 131071 29141124635092320256
84 17 131071 42663214132760674304
85 17 131071 62459862364683501568
```

Addressed six-bit checks

```text
group records 256 65 all-slot checks 41088
six-bit root sparse mask-target checks 1536 rank deficient 192
```
