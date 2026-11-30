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

Run compact_span_no_stripe_replay.py for full-input bins and
literal tails. Use compact_span_large_coded_replay.py for shared
masks and these scoped flags.

- --setup-only, --prefix-only, --taller-only (setup and codecs)
- --width-gaps-only (raw widths)
- --raw-count-only (81 greedy union counts, optional q,d pairs)
- --through39-only, --through39-coded-only, --through39-dyadic-only
- --through39-two-widths-only, --through39-two-widths-coded-only
- --through39-taller-only (height15)
- --through43-only, --through43-coded-only, --through43-dyadic-only
- --through45-only, --through45-coded-only, --through45-dyadic-only
- --through47-only, --through49-only, --rank-eleven-only

Rank twelve uses high-filtered bitmap slabs.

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
Use --rank-twelve-58-only or --rank58-predecessor-only at q58.


### Evaluated raw-count check

An independent literal low-slab pass at q58,d12 enumerates
the high choices and unions the surviving dual zero masks
on 19 low coordinates. Order columns recursively by the
largest proper zero side, ties by selector and stable within
each piece. For subsets 0 through 7 of the first three columns,
the deficient completion counts are as follows.

    8621558581876 3767338381424 3838889149688 1583530150808
    3816618914872 1612069619296 1601995395608 867074494256

The sum is 25709074687828. At syndrome79 the fresh literal high/low span count
gives 14147985115144 omissions and 288216228166596600
actual fields in one full-height bin.
The frozen predecessor interval scope is separate from
the public exact selector.
