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

Compiled exact subspace counts supplied ranks 9–11. Direct repeated
counts bound ranks 12–15. The terminal replay checks all other arithmetic.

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
finite root atlas 38/45/227877 39/47/241207 40/47/260025 41/48/249431 42/48/249267 43/51/255515 44/50/264764 45/52/281270 46/53/299508 47/55/328074 48/55/364339 49/57/281056 50/59/295698 51/60/321798 52/60/348737 53/61/276744 54/61/286193 55/62/305553 56/63/326147 57/62/349740 58/64/288553 59/65/295977 60/64/315217 61/67/336026 62/68/360400 63/67/297495 64/70/304712 65/71/324756 66/71/346448 67/73/371693 68/73/305935 69/75/314309 70/78/335017 71/80/356879 72/79/307144 73/80/309661 74/83/323133 75/83/338338 76/85/360122 77/86/373863
refined finite coefficient 26670411411/12500000000 38 vertices (118111600602, 1269708276)
186 four-bit head allowances, 128 first-band plans and 767 growing fallbacks checked
120 canonical funded terminal lengths checked
asymmetric terminal 10 40960
asymmetric terminal 11 90112
```

## Independent repeated-count check

A Walsh transform of column multiplicities verifies each row’s q, d, term count and raw allowance.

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
76 15 32767 358613029659607040
```
