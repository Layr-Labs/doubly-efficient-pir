# Replay commands and scope

Run the Python files below in submission. The proof establishes
the all-length guarantees. Replays test concrete layouts and
finite prices.

- replay.py checks the addressed sentinel codec, trailing bits,
  and exact whole-price sweeps including the two-word direct sum.
- compact_exact_state_replay.py, wide_exact_state_replay.py and
  all_compact_ranks_replay.py check actual compact fields,
  omissions, direct stripes, and complete T/C/R.
- compact_rank_frontier_replay.py compares the prefix minimum
  with exhaustive local combinations.
- compact_coordinate_order_replay.py checks stored fields under
  nonidentity coordinate order and guarded complete prices.
- compact_long_cubes_replay.py derives the dimension-23 and
  dimension-24 charts and compares dominance for 109835 triples.
- compact_long_ranks_replay.py, compact_joint_generator_replay.py,
  compact_deep_long_replay.py and compact_peak_bins_replay.py
  verify the larger rank, omission and reservation counts and
  physical reduced layouts. Their large comparisons price the
  real fields without allocating the complete huge database.

Compile apn_packed_replay.cpp in scratch with g++ -O3 -std=c++20.
Pass 2 3 4 5 6 7 for the exact Gold cone and packed cell
recovery, or --small 1 2 3 4 5 6 7 8 9 10 11 12 13 for
the three-bit chart. Run apn_packed_price.py for prices.

Run thin_head_replay.py for both thin cones and prices through
4095, and thin_extended_replay.py for the projected suffix and
prices through 65535. Run inverse_f64_replay.py with no argument
or --paired for the reciprocal packets or bundled radix cells.

Pass the compiled Gold executable as the second argument to
inverse_f64_replay.py after --gold for the reciprocal suffix,
--walsh-gold for direct Walsh fields, --circuit-gold for
disjoint dependency banks, --funded-circuit-gold for their
funded extensions, --width8-gold for five-limb head packets,
or --optimal-suffix-gold for joint allocation. Use --short-optimal-gold for the shorter funded window.
Use --mixed-width-gold for addressed two-width suffixes.
Use --adaptive-bank-gold for projected annihilator packets.
Use --reachable-bank-gold for affine addressed cosets.
Use --assigned-bank-gold for state-saving projected banks.
Use --multi-projection-gold for banks with different supports.
Use --regrouped-bank-gold for whole projected mask classes.
Use --split-bank-gold for multi-destination projected groups.
