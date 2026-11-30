# Replay

The replays check exact fields, addresses and finite prices.

Build apn_packed_replay.cpp in scratch with g++ -O3 -std=c++20.
Pass 2 3 4 5 6 7 for the Gold head or
--small 1 2 3 4 5 6 7 8 9 10 11 12 13 for the three-bit head.
Run apn_packed_price.py for prices.

Use thin_head_replay.py up to 4095 and thin_extended_replay.py up to 65535. Run inverse_f64_replay.py with no argument or
--paired for reciprocal single or bundled cells. For Gold pass
the compiled Gold executable following a flag below.

    --gold --walsh-gold --circuit-gold --funded-circuit-gold
    --width8-gold --optimal-suffix-gold --short-optimal-gold
    --mixed-width-gold --adaptive-bank-gold --reachable-bank-gold
    --assigned-bank-gold --multi-projection-gold --regrouped-bank-gold
    --split-bank-gold --alternate-cover-gold
Use --narrow-suffix-gold, --bit-suffix-gold or --bit-head-gold.

Run apn_packed_price.py --cubic-graph for the new support and whole prices.
