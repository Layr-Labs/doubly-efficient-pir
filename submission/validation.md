# Deterministic replay

Run `python3 submission/replay.py` for the ordinary arithmetic, packed
records, masks and two-word setup. Run these drivers with
`python3 submission/<driver>` for the cited earlier layout checks.

- `wide_exact_state_replay.py`
- `all_compact_ranks_replay.py`
- `compact_rank_frontier_replay.py`
- `compact_coordinate_order_replay.py`
- `compact_long_cubes_replay.py`
- `compact_long_ranks_replay.py`
- `compact_joint_generator_replay.py`
- `compact_deep_long_replay.py`
- `compact_peak_bins_replay.py`
- `compact_span_counts_replay.py`
- `compact_span_raw_tails_replay.py`
- `compact_span_joint_rows_replay.py`
- `compact_span_larger_pure_replay.py`

Run `python3 submission/compact_span_no_stripe_replay.py` for actual
full-input balanced bins and large head prices with a raw tail.

Run `python3 submission/compact_span_large_coded_replay.py` for the
large-head shared mask and actual coded-suffix comparison. The same
driver accepts `--setup-only` to replay the charged sequential setup,
`--prefix-only` for physical canonical prefix bins and exact complete
quotes, and `--pooled-only` for pooled packet wire, recovery and prices.
