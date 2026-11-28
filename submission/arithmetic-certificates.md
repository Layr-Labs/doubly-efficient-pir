# Evaluated arithmetic certificates

Line l+1 of terminal-plans.txt lists the actual plan for
length l from 0 through 767. Components use a mode letter and
five base-62 fields as specified in terminal-codes.md. The
letters l, r, s, f, a and g denote literal, row-and-column,
six words, four chirped words, sixteen chirped words and 64
chirped words. Mode u is the asymmetric sentinel layout.
Mode t attaches the length-three even/odd suffix to a six-word
plan. Its first prefix field is the repair flag. A nonzero
height on l, r, s or f exchanges roles. Heights four through
six on g choose the label format.

The exact terminal replay derives probe, reply, mask and
separate state sizes from every plan and checks all three
storage floors. The standalone witnesses are 154 probes at
length 328 and 17 communication bits at length 19. Integer
powers give the coefficients 156221 and 164840 over 100000.

The file finite-head-bills.txt lists the six exact group
bills at each level 7 through 37. Each row of hull-points.txt
starts with the level and lists the actual upper hull vertices
as length:bill pairs. The replay derives all 102 explicit
generator counts by subspace inclusion and exclusion, rebuilds
the 186 head bills and regenerates the 31 hulls from the
listed terminal and smaller hull points. The exact directed
comparisons check each printed maximum and its predecessor
on the coefficient grid. Concavity justifies checking vertices.
The same replay checks the 185 ordinary finite first-head
storage margins, the 128 possible suffixes in the first band
with its 16 explicit overrides, and every growing fallback.
The growing arithmetic derives each phase cost and passes it
directly to the two-level replay as explained in growing-evaluation.md.

Each data row in probe-cells.txt and reply-cells.txt gives an
upward coefficient for each case in the strengthened width
proof. The group header identifies root width, remainder row,
phase start on denominator 2^20, and count. Read groups of
three base-62 digits in order 0–9, A–Z, a–z. Add 200000 to get
each coefficient numerator on denominator 100000. A padded
root has one case. Real roots first list a finite-child case,
then any small-child case, then growing children in increasing
depth, chart and floor-offset order. The exact phase and
length intersections are priced at closed endpoints. Each
file starts with each exact maximum, its encoding, case count
and maximizing case.

From the submission folder run the following with Python 3:

    python3 replay-terminal-hulls.py
    python3 replay-widths.py T 7649/2000
    python3 replay-widths.py D 37621499/10000000

The second and third outputs reproduce the probe and reply
files byte for byte. The exact offline computations use the
standard library. Declared experiments are empty as required
by the protected policy.
