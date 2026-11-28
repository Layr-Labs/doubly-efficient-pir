# Evaluated finite arithmetic certificates

These files contain the evaluated arithmetic for the strengthened
bounds in the manifest. They are part of the immutable proof
snapshot. Each calculation below has a finite exact domain and
uses integer or rational arithmetic. The universal correctness,
privacy and resource reductions are proved in the other files.
No empirical assumption or trial on a random database is used.

## Terminal table and finite hulls

For each length 0 through 767, line l+1 of terminal-plans.txt
lists the actual plan in order from its root to its bounded suffix.
A period separates components. Each component starts with one letter
followed by five compact base-62 fields specified in terminal-codes.md
for digit width, suffix length, height or reflection flag,
and the two prefix literal counts. The letters l, r, s, f, a
and g mean literal, binary row-and-column, six words,
four chirped words, sixteen chirped words and sixty-four
chirped words, respectively. The letter u is the asymmetric sentinel layout. The letter t is the three-bit
even/odd attachment to a six-word node, and its first
prefix parameter is the parity repair flag from terminal-codes.md.
A nonzero height on a shallow l, r, s or f means exchange its
roles. Heights four, five and six on g select the three label
formats. The table can be used directly as a fixed public
part of the program. Scanning the whole list has an absolute
bound. Setting up the selected data state charges every
record and its addressed work.

The plan formulas derive length, probes, replies, mask width and
both state sizes from each plan. The replay verifies both role floors and the
terminal aggregate floor, and both normalized powers. The
terminal probe test uses \(154\) at length \(328\), and the
standalone test uses \(17\) at length \(19\). The comparisons
are against the declared coefficients 156221 and 164840 on
denominator \(10^5\). This establishes a concrete admissible
plan for every length.

The file finite-head-bills.txt gives the six integer head bills
in order at every finite level from seven through 37.
The file hull-points.txt gives every evaluated upper hull, with
level followed by increasing child length and bill pairs separated
by a colon. There are 752 actual vertices over the 31 hulls.
The replay rebuilds the 186 group bills from the head, dual check
and fixed generator tables. In particular it checks the 102 fixed
generator raw counts by binary subspace inclusion and exclusion.
It constructs each hull from actual terminal and translated child
hulls and checks equality to its listed list. Concavity proves
that checking vertices suffices. The replay tests all 4512
integer power comparisons for the printed 186 finite ceilings,
including their previous-grid comparisons.

The replay also tests the finite first-head budget slack at
each of the 185 ordinary bands that always fund the listed
terminal plan. At level seven and width six it accounts for
each of the 128 possible suffixes and the 16 actual overrides
listed in terminal-first-band-overrides.txt. It checks the
three root state budgets, the separate finite price envelope
for those overrides, and the growing fallback's worst bound
for every terminal length.

## Evaluated two-level cells

The files probe-cells.txt and reply-cells.txt contain one
upward-rounded coefficient for each case used to prove the
stated strengthened width coefficients. They cover leading
widths seven through eleven for probes and eight through ten
for replies. Each group gives the root width, root remainder
row, start of the root phase on denominator \(2^{20}\), and
number of cases. Each data line is read from left to right
in fixed three-character base-62 integers using digits 0–9,
then A–Z, then a–z. Add 200000 to each decoded integer.
The result is a numerator on denominator \(10^5\).
The cases follow replay-widths.py in order. Padded roots
have one case. Real roots first include the finite-child
case, then an eligible small-child case, then growing-child
cases in increasing depth and printed chart order and
increasing floor offset. Positive length and phase
intersections are kept, with both closed endpoints priced.
The fixed-width representation is compact and its lexical
maximum is the numeric maximum. Each file starts with
the exact per-width maxima, their three-character encodings,
the counts and the maximizing case.

The replay derives the case list from the phase table.
It applies the exact chord and normalized derivative formulas
in analytic-six-width.md. The power ceiling is checked by
integer multiplication. All acceptance comparisons use exact
integers. The published maximum over each complete list is
the matching width numerator in the manifest.

An offline standard-library reproduction rooted in the
submission folder is

    python3 replay-terminal-hulls.py
    python3 replay-widths.py T 7649/2000
    python3 replay-widths.py D 37621499/10000000

The second and third outputs reproduce probe-cells.txt and
reply-cells.txt, respectively. The first reproduces the semantic
checks of the terminal catalogue and the listed hulls. These
are replayable proof certificates. There are no declared
experiments, in accordance with the protected proof-only policy.
