# Evaluated arithmetic certificates

Line l+1 of terminal-plans.txt gives the plan for length l,
from 0 through 767. Terminal-codes.md specifies the mode letters,
five base-62 fields, role exchange and label formats.

The exact terminal replay derives probe, reply, mask and
separate state sizes from every plan and checks all three
storage floors. The standalone witnesses are 154 probes at
length 328 and 17 communication bits at length 19. Integer
powers give the coefficients 156221 and 164840 over 100000.

Each row of hull-points.txt
starts with the level and lists the actual upper hull vertices
as base-62 length:bill pairs. The replay derives all 90 retained explicit
generator counts by subspace inclusion and exclusion, rebuilds
the 186 head bills and regenerates the 31 hulls from the
listed terminal and smaller hull points. The exact directed
comparisons check each printed maximum and its predecessor
on the coefficient grid. Concavity justifies checking vertices.
The replay also checks the 31 fixed-list heads and their coverage.
The hull test covers 752 vertices and 4512 exact price comparisons.
The same replay checks the 185 ordinary finite first-head
storage margins, exact stripe savings, the 128 possible suffixes in the first band
with its 16 explicit overrides, and every growing fallback.
The growing replay derives the phase inputs and writes the literal
exact arithmetic transcript in direct-phase-certificate.txt. Each
line records the width, row, endpoints on denominator \(2^{20}\),
drop numerator on denominator \(10^7\), the exact rational
coefficients \(A,B,A',B'\), and the probe and reply ceiling
numerators at both endpoints on denominator \(10^7\).
The last lines give the checked state and price maxima and counts.
The exact inequalities are those in analytic-six-width.md.

From the submission directory the offline commands are

    python3 replay-terminal-hulls.py
    python3 replay-growing.py
    python3 verify-direct-phase.py

The second command's stdout equals direct-phase-certificate.txt.
The last command verifies the listed drops and 336 endpoint
comparisons directly by clearing rational denominators. The
programs use Python standard-library integer and rational arithmetic. These are proof calculations on the public construction.

Run python3 replay-clipped-potentials.py for the final growing
coefficients. Its stdout equals clipped-potentials-certificate.txt
and reports both the prefix and clipped-child endpoint bounds for
each exceptional phase. The direct transcript supplies the preliminary
head coefficients used in these comparisons.
