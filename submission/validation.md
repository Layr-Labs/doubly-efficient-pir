# Deterministic replay

From the checkout run `python3 submission/replay.py` for arithmetic,
packed records and masks. Run the other `*_replay.py` drivers directly
for their respective layouts. In particular, `compact_span_no_stripe_replay.py`
exercises balanced bins and literal tails.

Use `python3 submission/compact_span_large_coded_replay.py FLAG` with
one of the following bounded checks:

- `--setup-only`, `--prefix-only`, `--taller-only`, `--width-gaps-only`.
- `--raw-count-only` for all 61 preceding raw counts. Optional
  dimension/rank pairs, e.g. `34 10 35 10`, select particular counts.
- `--through39-only`, `--through39-coded-only`, `--through39-dyadic-only`,
  `--through39-two-widths-only`, `--through39-two-widths-coded-only`,
  `--through39-taller-only`.
- `--through43-only`, `--through43-coded-only`, `--through43-dyadic-only`.
- `--through45-only`, `--through45-coded-only`, `--through45-dyadic-only`.
- `--through47-only`, `--through49-only`.
- `--rank-eleven-only`, `--rank-eleven-51-only`, `--rank-eleven-52-only`,
  `--rank-eleven-53-only`, `--rank-eleven-53-tall-only`.
- `--rank-twelve-53-only`, `--rank-twelve-q53-eligible-prefix-only`.

Raw counts use greedy columns and the compressed exact union recurrence.
Rank-twelve counts use bitmap slabs filtered by high columns.
