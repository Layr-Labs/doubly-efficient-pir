# Deterministic replay

Run python3 submission/replay.py for arithmetic, packed words
and exact masks. Run these scoped drivers with python3 submission/<driver>.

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

The same driver takes `--raw-count-only` to regenerate all 78
large preceding raw counts, or append a list of dimension/rank
pairs such as `34 10 35 10` to check just those counts. Each value
uses the greedy columns and the compressed exact union recurrence.
Other flags on the same driver
- --through39-coded-only (actual coded tail)
- --through39-dyadic-only (two larger dyadic pieces)
- --through39-two-widths-only (distinct widths on two heads)
- --through39-two-widths-coded-only (two heads and actual coded tail)
- --through39-taller-only (height15 fallback and full-input prices)
- --through43-only (four full heads with addressed rank9 fields)
- --through43-coded-only (actual coded tails and rank9 heads)
- --through43-dyadic-only (two larger same-width cubes)
- --through45-only (rank10 counts and heads)
- --through45-coded-only (rank10 head and smaller coded tail)
- --through45-dyadic-only (two larger cubes with shared masks)
Rank-twelve rows use bitmap slabs filtered by high columns.
Run `--through47-only` for both full heads.
Run `--through49-only` for dimensions 48 and 49.
Run `--rank-eleven-only` for the larger rank-eleven heads.
Other larger dimension flags
- --rank-eleven-51-only, --rank-eleven-52-only, --rank-eleven-53-only
  and --rank-eleven-54-only select the corresponding rank11 heads.
- --rank-eleven-53-tall-only selects q53 z779 and h48.
- --rank-twelve-53-only and --rank-twelve-54-only compare rank12.
- --rank-twelve-q54-tall-only uses q54 z3080 and h49.
- --rank-twelve-55-only uses q55 width37.
- --rank-twelve-q55-tall-only and --rank-twelve-q55-taller-only
  compare the intermediate heights.
- --rank-twelve-q55-fullheight-only and --rank-twelve-q55-syndrome-only
  compare one-bin pricing and the alternative syndrome.

Use --rank-twelve-56-only for the bounded q56 head or
--rank56-predecessor-only for its certified exact prior bill.
Use --rank-twelve-q56-fullheight-only for the one-bin comparison.
Use --rank-twelve-57-only or --rank57-predecessor-only at q57.


### Evaluated raw-count check

An independent literal low-slab pass at q57,d12 enumerates
the high choices and unions the surviving dual zero masks
on 19 low coordinates. Order columns recursively by the
largest proper zero side, ties by selector and stable within
each piece. For subsets 0 through 7 of the first three columns,
the deficient completion counts are as follows.

    5841687830424 2619423759928 2565365118756 1151724927628
    2624327009952 1125857993600 1129443218680 523274572472

The sum is 17581104431440. At syndrome3098 the fresh literal high/low span count
gives 9686522394930 omissions and 144105501553460942
actual fields in one full-height bin.
The frozen predecessor interval scope is separate from
the public exact selector.
