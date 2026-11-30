# Replay

The replays check exact fields, addresses and finite prices.

Build apn_packed_replay.cpp in scratch with g++ -O3 -std=c++20.
Pass 2 3 4 5 6 7 for the Gold head or
--small 1 2 3 4 5 6 7 8 9 10 11 12 13 for the three-bit head.
Run apn_packed_price.py for prices.

Use thin_head_replay.py up to 4095 and thin_extended_replay.py up to 65535. Run inverse_f64_replay.py with no argument or
--paired for reciprocal single or bundled cells. For Gold pass
the compiled Gold executable following a flag below.

Use --bit-head-gold for the inherited binary head. The other Gold
modes are named in the same driver's command-line dispatch.

Run apn_packed_price.py with --cubic-graph, --cubic-graph-suffix, --cubic-graph-padded, --cubic-graph-rounded-suffix, or --cubic-graph-banked-suffix.

The reachable graph replay uses graph_reachable_quote and independently addresses the retained suffix packets.

Use apn_packed_price.py --cubic-graph-balanced-trim for padded raw touch prices.
