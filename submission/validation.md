# Deterministic replay

Use replay.py, compact_span_no_stripe_replay.py and the
flag dispatch in compact_span_large_coded_replay.py.

The q58 tight-prefix-only and rank13 exact-raw/tight
modes check literal omissions, packed fields and both
actual syndromes. The q60 guard floor is 15657893317450692.
Sized structural heads run with --rank-thirteen-Q-sized-structural,
Q=61..76; Q61 includes the q60 sized head. The direct
sums for q128/129 tail29 are specified in compact-balanced-bin.md.

Width10 packed floor/cap pairs at q27, q28, q29 and q30
are 30157931/29931950, 55851307/54736216,
96121525/92465912 and 163560475/157498656.
The q31 guards verify funded b9/10, rare colex b11..16
and conservative grouped header and state bounds.
At q32 use the width-doubled predecessor at b9..11 and
same-width colex at b12..16, then charge grouped caps.
