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

The same driver takes `--raw-count-only` to regenerate all 73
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
Use --rank-twelve-56-only for the bounded q56 head or
--rank56-predecessor-only for its certified exact prior bill.


### Evaluated raw-count check

An independent literal low-slab pass at q56,d12 enumerates
the high choices and unions the surviving dual zero masks
on 19 low coordinates. Order columns recursively by the
largest proper zero side, ties by selector and stable within
each piece. For subsets 0 through 7 of the first three columns,
the deficient completion counts are as follows.

    4041656705228 1785650572420 1835145087072 754226601008
    1747372237064 687049517008 745030249992 386814780752

The sum is 11982945750544. At syndrome2268 the fresh
retained lengths over the 128 height49 bins sum to
72051028109144192. The same total populates the merged bin.
The frozen predecessor interval scope is separate from
the public exact selector.
