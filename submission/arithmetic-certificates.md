# Exact replay

Run from this directory with Python 3.

    python3 replay-terminal-hulls.py
    python3 replay-growing.py
    python3 verify-direct-phase.py
    python3 replay-clipped-potentials.py
    python3 replay-correlated-replies.py

The terminal replay checks 186 heads, 777 grid vertices,
4662 price comparisons and 38 refined vertices. The
growing, clipped and correlated outputs match their named
transcripts. The direct verifier checks 84 rational drops and
336 endpoint comparisons. See analytic-six-width.md for the transcript units.

The final phase check compares the recomputed case records to
each complete literal transcript. It tests the final caps on
the upward-rounded integers computed from those same ratios.

## Completed exact terminal replay

```text
768 terminal construction records and both exact price bounds
listed finite witnesses 9 15 437 80
listed finite witnesses 10 42 913 117
listed finite witnesses 11 89 1889 106
30 residual groups save 10605280 probes and 44773521 state bits across the chart
67 unused widened arrays save 3730265 persistent bits
155 basis-restricted heads save 199366621 persistent bits
152 explicit syndrome pools save 610207488 persistent bits over full bases
93 exact rank generators and 31 fixed-list heads, 186 priced heads, 777 hull points, 4662 price comparisons
canonical menu gains [{16: [27287, 64738, 117309], 64: [57798, 744470, 1026932]}, {(64, 1): [7850, 2198, 36738], (64, 2): [10048, 129054, 179294], (64, 3): [10048, 249630, 319966]}, {16: [987, 1783, 2326], 64: [63009, 583462, 656887]}, {16: [138, 125, 282], 64: [2365, 1664, 2598]}]
growing root terminal 1649267442431 227 221 to 208 194
six-bit finite root 33 53450082 580747340 536870912 39 208533
six-bit finite root 34 76272040 977725936 1073741824 39 203946
six-bit finite root 35 109734530 1698594572 2147483648 41 205456
width-ten finite root 33 52090872 879521712 92274688 39 205453
width-ten finite root 35 106116620 2495618168 369098752 41 196850
width-ten finite root 36 148715068 4356054616 738197504 43 198295
width-twelve short-label finite head 32 328705568 11534336 205526
refined finite coefficient 208533/100000
186 four-bit head allowances, 128 first-band plans and 767 growing fallbacks checked
120 canonical funded terminal lengths checked
10 [112, 144, 258, 451, 513, 568, 647, 752, 864, 899] [(1, 2), (2, 3), (0, 3), (0, 1), (0, 3), (1, 2), (0, 1), (1, 3), (2, 3), (0, 2)] [119, 192, 512, 569, 640, 832, 868, 901, 907, 1011] [[2, 5, 1, 4], [3, 5, 8, 1, 9], [3, 6, 0, 7], [2, 6, 9, 0, 4]] 40960
11 [69, 216, 376, 632, 772, 880, 901, 1026, 1096, 1336, 1602] [(0, 2), (1, 3), (2, 3), (2, 3), (0, 1), (1, 3), (0, 2), (0, 2), (1, 3), (1, 2), (0, 3)] [117, 192, 256, 261, 266, 318, 768, 772, 832, 941, 1082, 1088] [[1, 6, 8, 11, 2], [0, 6, 9, 10, 3], [1, 7, 8, 11, 5], [0, 7, 9, 10, 4]] 90112
```

Addressed checks

```text
group records 256 65 all-slot checks 41088
six-bit root sparse mask-target checks 1536 rank deficient 192
width-ten missing sentinel group tests 2050
width-ten sparse mask-target checks 1536 rank deficient 192
short-label group check cases 8206
short-label root sparse mask-target checks 1024 rank deficient 144
```
