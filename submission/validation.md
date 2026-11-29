# Exact arithmetic and addressed evidence

The wider width applies from length 65536. The standalone
replay checks exact power and ratio inequalities for the width
comparison, with 204 representative length checks including
heights beyond the finite physical trials. The proof establishes
the width comparison for every switched length by induction
on the two parity classes of the public bit length.

The addressed protocol replay covers physical lengths on both
sides of the width switch, and verifies the actual full- and
deficient-rank decoding, including word and trailing-bit targets,
both bitmap gates, and all-sentinel and sparse bucket layouts.
It uses one common right header per query batch. The bounded
sentinel patterns and the extended boundary tests stay applicable
independently of the public word width.

Recorded output from the completed replay follows.

    directed logarithm and neighboring fractions passed
    exact wider record bound checks 204
    shared header batches and avoided repeated probes 144 80892
    funded bitmap boundary addressed checks 123090 dense or all 73977 bucket 49113
    extended addressed sentinel cases 138888
    protocol databases 42 actual sentinel branches 7 29
    addressed recovery and codec cases 68354
    addressed trailing bits 1392
