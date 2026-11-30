# Replay

Run the Python files in submission. The proof gives all-length
bounds. The replays check finite fields, prices and addresses.

- replay.py checks sentinels, literal suffixes and whole prices.
- compact_exact_state_replay.py, wide_exact_state_replay.py and
  all_compact_ranks_replay.py check fields, stripes and T/C/R.
- compact_rank_frontier_replay.py checks exact prefix pruning.
- compact_coordinate_order_replay.py checks coordinate orders.
- compact_long_cubes_replay.py checks 109835 chart price triples.
- compact_long_ranks_replay.py, compact_joint_generator_replay.py,
  compact_deep_long_replay.py and compact_peak_bins_replay.py
  check rank counts, omissions, reservations and reduced layouts.

Build apn_packed_replay.cpp in scratch with g++ -O3 -std=c++20.
Pass 2 3 4 5 6 7 for the Gold head or
--small 1 2 3 4 5 6 7 8 9 10 11 12 13 for the three-bit head.
Run apn_packed_price.py for prices.

Use thin_head_replay.py through 4095 and thin_extended_replay.py
through 65535. Run inverse_f64_replay.py with no argument or
--paired for reciprocal single or bundled cells. For Gold pass
the compiled Gold executable following a flag below.

    --gold --walsh-gold --circuit-gold --funded-circuit-gold
    --width8-gold --optimal-suffix-gold --short-optimal-gold
    --mixed-width-gold --adaptive-bank-gold --reachable-bank-gold
    --assigned-bank-gold --multi-projection-gold --regrouped-bank-gold
    --split-bank-gold --alternate-cover-gold
