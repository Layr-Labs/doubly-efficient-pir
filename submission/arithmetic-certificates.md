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
as base-62 length:bill pairs. The replay derives all 94 retained explicit
generator counts by subspace inclusion and exclusion, rebuilds
the 186 head bills and regenerates the 31 hulls from the
listed terminal and smaller hull points. The exact directed
comparisons check each printed maximum and its predecessor
on the coefficient grid. Concavity justifies checking vertices.
The replay also checks the 25 fixed-list heads and their coverage.
The hull test covers 733 vertices and 4398 exact price comparisons.
The same replay checks the 185 ordinary finite first-head
storage margins, the 128 possible suffixes in the first band
with its 16 explicit overrides, and every growing fallback.
The growing arithmetic derives each phase cost and passes it
directly to the two-level replay as explained in growing-evaluation.md.
An at-sign and one base-62 digit names the zero-based position
of the full vertex in the immediately preceding level; x:y is literal.

Each record in probe-cells.txt, reply-cells.txt or
width-six-cells.txt or width-six-early-cells.txt is a certified
upper coefficient. The
group header identifies root width, remainder row, phase
start on denominator 2^20, count, maximum numerator B and
positive stride s. Read one base-62 digit per case in order
0–9, A–Z, a–z. A digit d gives (B-s*d)/100000. The replay
computes each exact outward integer numerator u, sets B to the
largest and s to max(1,ceil((B-min(u))/61)), and encodes
floor((B-u)/s). Every decoded numerator is at least u and at
most B, and the group and width maxima are exact.
The pairs header gives one punctuation symbol followed by its two
decoded digits per entry. Join wrapped lines and expand each tilde
followed by c and d into c copies of symbol d, with c in base 62.
Then expand pair symbols and check the decoded group count.
The six specially checked width-six phases use their
separate file and the same format.

A padded root has one case. Real roots first list a
finite-child case, then any small-child case, then growing
children in increasing depth, chart and floor-offset order.
Intervals are priced at closed endpoints. Each file starts
with its exact maxima, case counts and maximizing cases.

From the submission folder run the following with Python 3:

    python3 replay-terminal-hulls.py
    python3 replay-widths.py T 7649/2000
    python3 replay-widths.py D 37621499/10000000
    python3 replay-widths.py T6 7649/2000
    python3 replay-widths.py T6early 382429/100000

The last four commands reproduce the two main and two
width-six files byte for byte. The exact offline computations use the
standard library. Declared experiments are empty as required
by the protected policy.

The terminal replay also checks every database, target and right label
for both asymmetric plans.
