# Two-word direct sum evidence

Run replay.py for the inherited addressed codec, trailing bits,
and whole-price sweeps. Representative recorded counters are
138888 addressed sentinel cases, 53666 codec cases and 1955
strict complete prices in the two-word direct-sum sweep.


## Optional compact odd-ring physical and whole-price replay

Run compact_exact_state_replay.py for addressed compact states
and complete prices. The base replay checked 421 physical
targets and 18 strict T/C/S improvements in 54 samples.


## Additional bounded exact-state compact widths

Run `python3 submission/wide_exact_state_replay.py` from
the submission root. The replay checks actual addressed
fields, deficient masks, direct stripe targets and canonical
packets for each of the seven new widths using the same
fixed odd-ring operations. It then compares complete T, C
and physical right size to the previous selected protocol
at the stated input lengths and prints the selected width
and complete prices for deterministic observations. These
examples are separate from the guarded uniform claims.


## Additional compact ranks under the exact-state caps

Run `python3 submission/all_compact_ranks_replay.py`
from the submission root. It tests new ranks in both
the ordinary and kernel-prefixed code families, checking
addressed state, omitted fields, direct stripe and
canonical reply recovery. Its public length workload
reports the selected widths and the complete costs of
the previous and chosen plans. The printed finite strict
comparisons supplement the uniform guarded argument.


## Exact compact mode combination evidence

Run `python3 submission/compact_rank_frontier_replay.py`
from the submission root. Brute force every local-mode
combination in a separate set of small partitions and
compare with the prefix computation. The actual length
workload reports all three full prices and selected local
modes for improving cases. It uses the foregoing physical
compact modes without changing their encoded fields.


## Compact coordinate order evidence

Run `python3 submission/compact_coordinate_order_replay.py`
from the submission root. It applies nonidentity low coordinate
choices to the actual encoded layouts, checking stored fields,
stripe targets, deficient masks, and exact signed recovery.
It reports complete public comparisons under the preceding
whole caps. Finite improvements are observations distinct
from the uniform guarded claims.


## New largest compact cube dimensions

Run `python3 submission/compact_long_cubes_replay.py`
from the submission root. It verifies the exact public
generator tuples at dimensions 23 and 24, their full rank
and the raw and omitted-field counts. It checks the larger
complete combinations and records the exact previous and
selected T, C and right-size bounds. This workload prices
actual layouts rather than allocating full databases at
all tested lengths. The earlier physical compact driver
checks addressed recovery on the same algebraic routes.
The guarded proof is independent of finite success counts.

The driver also compares all retained triples from the
prefix-minimum search with direct dominance tests on
109,835 generated triples.


## Additional full-rank options on larger compact cubes

Run `python3 submission/compact_long_ranks_replay.py`.
The driver checks actual compact recovery with added rank
types and the exact full-rank dimension-23 chart with its
literal raw and omitted sets. It then prices each whole
candidate at the declared finite lengths. The larger
length calculations enumerate the actual public fields
and prices, without allocating whole arbitrary databases
at all those lengths.


## Exact dimension-23 rate and omission lists

Run `python3 submission/compact_joint_generator_replay.py`
from the submission root. It directly enumerates the exact
raw and omission subcubes from the recorded full-rank columns
and syndrome. It also builds and decodes actual small inputs
using projections of the same row, and reports the measured
public complete prices at selected lengths. The proof is
conditional on the joint guards at all input lengths.


## Ranked larger bins in higher compact dimensions

Run `python3 submission/compact_deep_long_replay.py`.
It uses actual projections from the dimension-23
generator on smaller encoded databases to check all
signed recovery and header charges. The large length
comparisons enumerate the literal public price metadata
and complete selected combinations. Neither the finite
word price nor a measured strict result replaces the
uniform guarded argument.

## Exact reservation peaks on larger compact bins

Run `python3 submission/compact_peak_bins_replay.py`.
It compares the peak formula with the literal count
loop for full bins and for actual omitted positions,
tests the physical ranked codec at three larger
heights, and compares complete length-specific prices
after replacing only guarded predecessor components.


The optional packed Gold head can be checked by running
apn_packed_price.py with Python. Compile apn_packed_replay.cpp
in scratch with g++ -O3 -std=c++20 and pass 2 3 4 5 6 7.
The native driver verifies the complete cone and actual cell
bits and recovers one target per orientation at each width.

Also pass --small 1 2 3 4 5 6 7 8 9 10 11 12 13 to check
the three-bit chart and all exact small-width layouts.

Run thin_head_replay.py to verify both cones, actual packed fields
and tail/label recovery, and complete prices for n=2..4095.

Run thin_extended_replay.py for concatenated addressed layouts
and complete quotes through 65535 bits.

Reciprocal chart in inverse-f64.md.
Run inverse_f64_replay.py for exact cone, packed states, and length guards.
Run inverse_f64_replay.py --paired for actual joint-cell addresses and whole-price sweep.

The Gold and reciprocal suffix composition is in apn-packed-head.md.
Run inverse_f64_replay.py --gold with the compiled apn_packed_replay.cpp executable.
Run inverse_f64_replay.py --walsh-gold with the same compiled Gold driver for the direct-field suffix.
Run inverse_f64_replay.py --circuit-gold with the compiled Gold driver for the addressed radix suffix.
Use --funded-circuit-gold for the wider actual radix-backed suffix.
Use --width8-gold for five-limb Gold head packets.
