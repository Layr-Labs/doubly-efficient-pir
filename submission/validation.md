# Exact arithmetic and serial setup evidence

The standalone replay compares the streamed Walsh array with the
direct standard butterfly transform for every tested complete block.
The serial tests cover dimensions 0 through 12, four record widths
and both pseudorandom and alternating blocks. Each claimed transfer
moves a word between streams, with its bit reads and writes charged
separately in the setup analysis. The physical PIR test uses the
streamed arrays, then compares its residues with the direct transform
before exercising addressed recovery.

The wider-width and sparse-layout checks remain active, including
physical databases on both sides of the public width switch,
full- and deficient-rank branches, 1392 directly addressed trailing
bits, 204 width arithmetic checks, and both ways the dense bitmap
gate can resolve. No setup step generates persistent public advice.

Recorded output from the completed replay follows.

    directed logarithm and neighboring fractions passed
    exact wider record bound checks 204
    stream Walsh equivalence fields, butterflies and serial word transfers 65528 360456 2162736
    shared header batches and avoided repeated probes 144 80892
    funded bitmap boundary addressed checks 123090 dense or all 73977 bucket 49113
    extended addressed sentinel cases 138888
    protocol databases 42 actual sentinel branches 7 29
    addressed recovery and codec cases 68354
    addressed trailing bits 1392
