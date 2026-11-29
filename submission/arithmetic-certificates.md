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

Ranks 9–11 use compiled exact counts.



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
fully active six-bit head bill 33 568164428
six-bit finite root 33 53450082 580747340 536870912 39 208533
fully active six-bit head bill 34 952560112
six-bit finite root 34 76272040 977725936 1073741824 39 203946
fully active six-bit head bill 35 1648262924
six-bit finite root 35 109734530 1698594572 2147483648 41 205456
width-ten finite root 33 52090872 879521712 92274688 39 205453
width-ten finite root 35 106116620 2495618168 369098752 41 196850
width-ten finite root 36 148715068 4356054616 738197504 43 198295
width-twelve short-label finite head 32 328705568 11534336 205526
refined finite coefficient 208533/100000
atlas vertices by level from 38 45,47,47,48,48,51,50,52,53,55,55,57,59,60,60,61,61,62,63,62,64,65,64,67,68,67,70,71,71,73,73,75,78,80,79,80,83,83,85,86,86,88,91,91,91,95,95,97,100,97,101,103,103,105,107,105,107,110,108,111,112,113,115
final atlas root 100/115/375832
186 four-bit head allowances, 128 first-band plans and 767 growing fallbacks checked
120 canonical funded terminal lengths checked
asymmetric terminal 10 40960
asymmetric terminal 11 90112
```

New independent moments

```text
95 20 1048575 38702741928043689803776
96 20 1048575 54751860474450576146432
97 20 1048575 80474278685909117304832
98 20 1048575 118375749075128809422848
99 20 1048575 173270453903994703052800
```

Addressed checks

```text
rank-twenty atlas sparse mask-target checks 7424 rank deficient 928
short-label group check cases 8206
short-label root sparse mask-target checks 1024 rank deficient 144
group records 256 65 all-slot checks 41088
kernel-ordered singleton block tests 1280
six-bit root sparse mask-target checks 1536 rank deficient 192
kernel-ordered fully active low-mask trials 98
width-ten missing sentinel group tests 2050
width-ten sparse mask-target checks 1536 rank deficient 192
```
