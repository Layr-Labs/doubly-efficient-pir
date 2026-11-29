# Evaluated arithmetic certificates

Line l+1 of terminal-plans.txt gives the plan for length l,
from 0 through 767. Terminal-codes.md specifies the mode letters,
base-62 fields, role exchange and label formats.

The exact terminal replay derives probe, reply, mask and
separate state sizes from every plan and checks all three
storage floors. The standalone witnesses are 154 probes at
length 328 and 17 communication bits at length 19. Integer
powers give the coefficients 156221 and 164840 over 100000.

The replay decodes base-62 hull vertices, rebuilds the 186
head bills and regenerates the 31 hulls. It checks 801 vertices
with 4806 price comparisons, 186 first-head margins, stripe
and slot savings, 128 first-band suffixes and growing fallback.
The literal growing replay is direct-phase-certificate.txt. Each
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
programs use exact Python integers and rationals.

Run replay-clipped-potentials.py and replay-correlated-replies.py.
Their stdout equals the corresponding clipped and correlated
certificate files. The outputs list the cuts, matched child rows or
phases, and directed endpoint tests from the direct phase operands.
