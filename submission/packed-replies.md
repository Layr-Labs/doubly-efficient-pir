# Canonical payload packing

For an ordinary growing cube, turn all selected fields into
canonical residues before sending. Its probe accounting already
includes every field and label needed by that conversion. For a
full right rank, each coset contains \(K=2^{q-d}\) frequencies
and \(K\) is divisible by \(16384\) by the selector's checks.
Divide its public order into groups of \(g=16384\). Send each
\(a_0,\ldots,a_{g-1}\) as the fixed
\(b_w=\lceil\log_2((2^w+1)^g)\rceil\) bits of
\(\sum_i a_i(2^w+1)^i\). The client uses repeated division.
Each group integer and conversion has bounded bit width because
both \(g\) and the field widths are bounded constants.
No data-dependent persistent storage is used for the replies.
Mersenne main and auxiliary cubes send their canonical fields
at the chart's stated widths. The repaired stripe slots send
their recovered canonical values. The rank-deficient
case sends no spectral payload, with rank and lengths public
to the client.
