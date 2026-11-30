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

apn_packed_price.py runs the graph prices. Flags are
--cubic-graph, --cubic-graph-suffix, --cubic-graph-padded,
--cubic-graph-rounded-suffix, --cubic-graph-banked-suffix,
--cubic-graph-reachable-suffix, --cubic-graph-balanced-trim and
--cubic-graph-permuted-trim. Address the actual retained packets.
Padded thin prices use padded_thin_quote and the two actual thin masks.
Use thin_packet_quote for shifted thin packets.
Four-word group prices use thin_lane_quote.
Coupled thin suffix prices use thin_coupled_lane_quote.
Joint thin prices use thin_joint_quote.
Use thin_direct_codec_quote for direct-codec offers.
Joint optional-label prices use thin_joint_quote(n,True).
Shared direct fields use thin_shared_sentinel_quote.
