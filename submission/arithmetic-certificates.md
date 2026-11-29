# Exact replay

Run from this directory with Python 3.

    python3 replay-terminal-hulls.py
    python3 replay-growing.py
    python3 verify-direct-phase.py
    python3 replay-clipped-potentials.py
    python3 replay-correlated-replies.py

The terminal replay checks 186 heads, 801 grid vertices and
4806 grid comparisons, then the 37 refined vertices. The
growing, clipped and correlated outputs match their named
transcripts. The direct verifier checks 84 rational drops and
336 endpoint comparisons. Its transcript gives phase endpoints
in units \(2^{-20}\), potentials and ceilings in \(10^{-7}\),
and the exact probe/reply coefficient pairs. The proof
inequalities are in analytic-six-width.md.
