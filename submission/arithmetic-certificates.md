# Exact replay

Run from this directory with Python 3.

    python3 replay-terminal-hulls.py
    python3 replay-growing.py
    python3 verify-direct-phase.py
    python3 replay-clipped-potentials.py
    python3 replay-correlated-replies.py

The terminal replay checks 186 heads, 777 grid vertices,
4662 price comparisons, 38 refined vertices and 4722 root-atlas comparisons. The
growing, clipped and correlated outputs match their named
transcripts. The direct verifier checks 84 rational drops and
336 endpoint comparisons. See analytic-six-width.md for the transcript units.

## Completed terminal replay

Credential-free exact terminal replay stdout.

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
canonical menu gains [{16: [27287, 64738, 117309], 64: [57798, 744470, 1026932]}, {(64, 1): [7850, 2198, 36738], (64, 2): [10048, 129054, 179294], (64, 3): [10048, 249630, 319966]}, {16: [987, 1783, 2326], 64: [63009, 583462, 656887]}, {16: [138, 125, 282], 64: [2365, 1664, 2598]}]
growing root terminal 1649267442431 227 221 to 208 194
four-word prefix root 1649267442394 207 203 205 201
four-word prefix root 1649267442395 207 203 205 201
four-word prefix finite gains 9771 14079 12059
finite root atlas 38 45 227877
finite root atlas 39 47 241207
finite root atlas 40 47 260025
finite root atlas 41 48 249431
finite root atlas 42 48 249267
finite root atlas 43 51 255515
finite root atlas 44 50 264764
finite root atlas 45 52 281270
finite root atlas 46 53 299508
finite root atlas 47 55 328074
finite root atlas 48 55 364339
finite root atlas 49 57 281056
finite root atlas 50 59 295698
finite root atlas 51 60 321798
finite root atlas 52 60 348737
refined finite coefficient 26670411411/12500000000 38 vertices (118111600602, 1269708276)
186 four-bit head allowances, 128 first-band plans and 767 growing fallbacks checked
120 canonical funded terminal lengths checked
10 [112, 144, 258, 451, 513, 568, 647, 752, 864, 899] [(1, 2), (2, 3), (0, 3), (0, 1), (0, 3), (1, 2), (0, 1), (1, 3), (2, 3), (0, 2)] [119, 192, 512, 569, 640, 832, 868, 901, 907, 1011] [[2, 5, 1, 4], [3, 5, 8, 1, 9], [3, 6, 0, 7], [2, 6, 9, 0, 4]] 40960
11 [69, 216, 376, 632, 772, 880, 901, 1026, 1096, 1336, 1602] [(0, 2), (1, 3), (2, 3), (2, 3), (0, 1), (1, 3), (0, 2), (0, 2), (1, 3), (1, 2), (0, 3)] [117, 192, 256, 261, 266, 318, 768, 772, 832, 941, 1082, 1088] [[1, 6, 8, 11, 2], [0, 6, 9, 10, 3], [1, 7, 8, 11, 5], [0, 7, 9, 10, 4]] 90112
```
