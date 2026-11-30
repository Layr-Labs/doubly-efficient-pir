# Replay

Build apn_packed_replay.cpp in scratch with g++ -O3 -std=c++20.
Pass 2 3 4 5 6 7 for Gold or --small followed by 1..13 for the
three-bit head. Run apn_packed_price.py for Gold and graph prices;
its dispatch lists all --cubic-graph* modes. Address retained packets.

Run thin_head_replay.py (up to 4095) and thin_extended_replay.py
(up to 65535). In inverse_f64_replay.py, use no argument or --paired
for reciprocal cells. Its Gold flags take the compiled executable,
including --bit-head-gold for the inherited binary head.

Call the price functions in apn_packed_price.py for padded, packet,
lane, coupled-lane, joint and direct thin offers. For optional labels
use thin_joint_quote(n,True). Shared fields use thin_shared_sentinel_quote
and graph_shared_sentinel_quote. Test actual shifts and addressed bits.
Query-level graph prices use graph_query_sentinel_quote.
Exact graph funding uses graph_exact_query_quote.
Repriced graph codes use graph_repriced_codes_quote.
Repriced bank reachability uses graph_repriced_reachable_quote.
Cubic row bundles use graph_row_bundle_quote.
