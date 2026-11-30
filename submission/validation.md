# Replays

Build apn_packed_replay.cpp with g++ -O3 -std=c++20.
Use 2..7 for Gold or --small 1..13 for the small head.
Run apn_packed_price.py for finite prices and --cubic-graph*
modes, or call its price functions. inverse_f64_replay.py
uses no flag or --paired for reciprocal fields; Gold
flags take the compiled executable. Its dispatch lists
--bit-head-gold and other choices.

Run thin_head_replay.py through 4095 and thin_extended_replay.py
through 65535. For independent labels use thin_joint_quote(n,True).
For actual row packets use graph_row_bundle_quote(n), or
graph_row_bundle_quote(n,True) for shared sentinel ranks.
