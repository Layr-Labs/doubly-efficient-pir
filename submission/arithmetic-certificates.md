# Exact replay

Run from this directory with Python 3.

    python3 replay-terminal-hulls.py
    python3 replay-growing.py
    python3 verify-direct-phase.py
    python3 replay-clipped-potentials.py
    python3 replay-correlated-replies.py

The phase outputs match their literal transcripts. The
direct verifier checks 84 drops and 336 comparisons.

## Completed terminal replay

Recorded exact stdout, with compiled subspace enumeration
at ranks nine through eleven.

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
finite root atlas 38/45/227877 39/47/241207 40/47/260025 41/48/249431 42/48/249267 43/51/255515 44/50/264764 45/52/281270 46/53/299508 47/55/328074 48/55/364339 49/57/281056 50/59/295698 51/60/321798 52/60/348737 53/61/276744 54/61/286193 55/62/305553 56/63/326147 57/62/349740
refined finite coefficient 26670411411/12500000000 38 vertices (118111600602, 1269708276)
186 four-bit head allowances, 128 first-band plans and 767 growing fallbacks checked
120 canonical funded terminal lengths checked
asymmetric terminal 10 40960
asymmetric terminal 11 90112
```
