# Deterministic replay

Run `python3 submission/replay.py` for ordinary arithmetic, packed
records and exact masks. Each older scoped driver is invoked as
`python3 submission/<driver>`.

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

Run `python3 submission/compact_span_no_stripe_replay.py` for full-input
balanced bins and large heads with genuine raw tails. Run
`python3 submission/compact_span_large_coded_replay.py` for shared-mask
coded-suffix recovery and complete quotes. Its flags `--setup-only`,
`--prefix-only` and `--taller-only` replay the charged transform,
canonical prefix code and larger exact bin height options respectively.

The `--width-gaps-only` flag exercises the new raw widths and whole caps.
Run `--through39-only` on the same driver for the extended pure dimensions.

The same driver takes `--raw-count-only` to regenerate all 71
large preceding raw counts, or append a list of dimension/rank
pairs such as `34 10 35 10` to check just those counts. Each value
uses the greedy columns and the compressed exact union recurrence.
Run `--through39-coded-only` to exercise the larger actual coded remainder.
Run `--through39-dyadic-only` for two large actual cube pieces.
Run `--through39-two-widths-only` for distinct widths on both large cubes.
Run `--through39-two-widths-coded-only` for two heads and a true coded remainder.
Run `--through39-taller-only` for height-15 fallback and full-input prices.
Run `--through43-only` for four full heads and addressed rank-nine fields.
Run `--through43-coded-only` for actual smaller coded remainders and full rank-nine heads.
Run `--through43-dyadic-only` for two actual larger same-width cubes.
Run `--through45-only` for rank-ten syndrome counts and complete heads.
Run `--through45-coded-only` for the real rank-ten head and smaller coded suffix.
Run `--through45-dyadic-only` for the two larger actual cubes under one mask pair.
Rank-twelve rows use bitmap slabs filtered by high columns.
Run `--through47-only` for both full heads.
Run `--through49-only` for dimensions 48 and 49.
Run `--rank-eleven-only` for the larger rank-eleven heads.
Run `--rank-eleven-51-only` for q51.
Run `--rank-eleven-52-only` for q52.
Run `--rank-eleven-53-only` for q53.
Run `--rank-eleven-53-tall-only` for q53 at syndrome779 and h48.
Run `--rank-twelve-53-only` for the alternate q53 rank.
Run `--rank-eleven-54-only` for q54.
Run `--rank-twelve-54-only` for the alternate q54 rank.
Run `--rank-twelve-q54-tall-only` for q54 z3080 and h49.
Run `--rank-twelve-55-only` for q55 at width37.
Use `--rank-twelve-q55-tall-only` for the alternate height.
Use `--rank-twelve-q55-taller-only` for height52.
Use `--rank-twelve-q55-fullheight-only` for the one-bin comparison.
Use `--rank-twelve-q55-syndrome-only` for the alternate full-height syndrome.
Use --rank-twelve-q55-widths-only for the four alternate widths.

### Evaluated raw-count check

The independent literal 19-bit slab pass on the q55 rank12
greedy chart used an ordering that recursively takes the
largest proper zero side, ties by selector, retaining order.
For the first three ordered columns, masks 0 through 7
give deficient completion counts in this order.

    2721095458588 1190823286136 1266633028112 501057732648
    1205077805820 525449610784 527190441232 282956955248

Their sum and the unpartitioned pass both give 8220284318568.
The direct selector recurrence at q36,d9 gave 427223054.
For q55,z596, fresh 32 retained-bin counts sum to
36024196754593839 and merge into the true height55 bin.
