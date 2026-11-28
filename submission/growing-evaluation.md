# Derivation of the evaluated growing chart

The phase table and state table contain the evaluated values at all
80 selected phase rows. The accompanying arithmetic replay starts
from each row's head choices and field dimensions and independently
recomputes its potential drop, two probe endpoints, two reply
endpoints, both separate-role state rates and the joint slack.
The width-specific replay imports those recomputed bills. The
printed bill columns are compared for equality and are never used to
supply a starting cost to the width calculation.

Each replay uses Python 3.10 or newer and the standard library.
Run python3 replay-growing.py to check the growing chart. Run
python3 replay-widths.py T 3.8245 and python3 replay-widths.py D
3.7621499. These reproduce probe-cells.txt and reply-cells.txt.
The same command with T6 3.8245 reproduces width-six-cells.txt. The terminal/hull replay
checks the actual construction plans, the finite geometry and the
root storage test. These scripts reproduce the evidence offline.

The growing calculation enumerates the palette partitions with
the stated largest-remainder allocations, applies the binomial
marginal-ratio rule, takes the public odd rank modulus, and derives
the bit width as the bit length of that modulus minus one. Each
packed reply rate is the bit length of the corresponding modulus
power minus one, divided by its packet size. The arithmetic also
recomputes the stripe's occupied bound, the weighted gate moments,
the ranked dual enumerators and spectral charges. It checks the
raw injectivity guard for every one of the 323 cubes and checks
remainder and phase coverage. All comparisons used for certified
rounding are integer or rational comparisons.

For example, at width six, remainder row 1 and phase start
262144 over 1048576, the selected head has width twelve, shift
three and nine normal entries per palette. With the pooled slot
the bins have sizes 456 and eight copies of 455. Their cut sizes
are all one. For 2048 occupied values the marginal rule allocates
228 to five bins and 227 to the other four. Thus set
P = 456*455^8, H = 228^5*227^4, K = 4096 and
E = floor(K*H/P). The rank modulus is the odd ceiling of
P times the truncated binomial sum from 0 through E with term
binom(K,j)*2040^j. Here E = 7 and the resulting field is 229 bits.
The second cube's odd index modulus is 9 and its field is four
bits. Before division by the real head extent 6, each role's
excess is 4/4096 + 229/16777216. This gives rate
16613/100663296 in each role. The sum of the three raw probe
coefficients is 4521289489936/282429536481. The sum of the
three right probe coefficients is 3150053/1048576. The computed
drop numerator is 39089826 and the resulting probe endpoints
are 35846996 and 37628498, with reply endpoints 35839747
and 37621498, in the chart's units.

At width six, row 26 phase 262144, the gate reduces the occupied
bound to 8103, giving a 492-bit rank field. Row 27 at the same
starting phase has occupied bound 8129 and a 518-bit field.
The separate rates for row 27 are 262403/7432306688 and
81240963/7432306688. Its sum is 40751683/3716153344.
These comparisons charge the physical ranked field sizes and
the right stripe deletion rebate and pad overhang. The maxima
of the right and joint rates are 158563/14505984 and
79715/7252992, both at width six, row 23 and phase 393564.
The reproduced probe and reply chart maxima are 38245000 and
37621499 in units of 10^-7.

In the gated canonical shear at width six, row 21, the 15
annihilator counts give moment 1309/129140163. Its two phases
share probe ceiling 38242266 at 393216 over 1048576. The
ordinary canonical row 22 starts at 15021/16384 and has peak
38243230 in the same units.
