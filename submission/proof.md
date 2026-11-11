# Two specific tensor-composition rules fail

This is unscored research. It addresses the user's requested composition milestone for the finite six-to-eight eigenfunction protocol. It does not assert impossibility of every conceivable two-server protocol on the tensor code.

## The base protocol is included in full

See base_protocol.md for the encoding matrix, lines, partner permutations, decoder coefficients, and the proof of finite correctness/privacy. protocol.json contains exactly those arrays. All arithmetic here is over F3. The data space is V=F3^6, and the table contains eight linear evaluations. For a target t and random line a, the left response consists of the two rows at La and the right response of the two rows at Lpi_t(a). Let their row spaces in V* be U0 and U1.

The displayed finite matrices satisfy, for every one of the24 target/random-line choices:
- dim(U0)=dim(U1)=2 and dim(U0+U1)=4, so U0 intersect U1={0}.
- e_t belongs to U0+U1 but belongs to neither U0 nor U1.

These are small explicit matrix facts, not external hypotheses. They can be checked by row reduction on the included matrix and are verified for all24 choices by verify.py. More concretely, multiplying each four-entry decoder row in base_protocol.md by its first two encoding rows yields a nonzero u0 in U0, and by its last two rows yields a nonzero u1 in U1, with e_t=u0+u1. The dimension statement proves this decomposition unique.

## Tensor encoding and the missing mixed terms

For L blocks, the input has6^L independent F3 coordinates, encoded by M tensor ... tensor M, giving8^L table symbols. The requested coordinate functional is e_t1 tensor ... tensor e_tL. Apply a valid base query pair in each coordinate. In factor j write e_tj=u_j0+u_j1 with both terms nonzero and U_j0 intersect U_j1={0}.

The tensor product of these direct sums is itself the direct sum of2^L role spaces

    W_sigma = U_1,sigma1 tensor ... tensor U_L,sigmaL,
    sigma in {0,1}^L.

This follows by choosing a basis for each U_j0 and U_j1: their union is independent, and the products of those basis vectors form an independent tensor basis. The target functional has a nonzero component tensor_j u_j,sigmaj in EVERY W_sigma. A tensor product of nonzero vectors over a field is nonzero.

If the two servers return only the all-left and all-right product replies, their combined row span is W_00...0 + W_11...1. When L>=2, it omits at least one mixed role space in which the target component is nonzero. Hence the target is not in the measurement row span. Linear algebra then supplies an input difference in the kernel of the measured rows on which the target changes. The zero input and that input give identical replies but different desired coordinates. Thus even a nonlinear decoder cannot recover for every input.

The finite checker independently verifies this failure for all576 target/randomness combinations at L=2. The argument above proves it for every L>=2, not by extrapolation from that test.

## Sending all full role rectangles leaks a target group

The base lines partition the eight addresses:

    L0={0,2}, L1={1,3}, L2={4,6}, L3={5,7}.

Their partner indices are a XOR v_t, where v_t=1 for targets0,5; v_t=3 for1,4; and v_t=2 for2,3. In particular v_t is nonzero. The client does not disclose v_t in the base protocol.

A full role rectangle is a Cartesian product of one of these two line sets in each coordinate. Its entries are the table locations for the corresponding tensor response. Suppose all2^L full rectangles are assigned to two physical servers by a fixed assignment. Since2^L>2, one server receives two different rectangles. Those roles differ in some coordinate j. Projecting that server's union of query addresses onto coordinate j exposes BOTH disjoint lines L_aj and L_(aj XOR v_tj). The lines partition the address space, so the unordered pair of their labels is observable, and their XOR equals v_tj. This holds even if overlapping stored addresses are read only once and the server sees only their union, not separate rectangle labels.

For example, changing target coordinate j from0 to1 changes this observable from1 to3 with probability one. The server query distributions therefore differ. The assignment is fixed, so the exposing server and coordinate can be selected independently of the target. This proves a privacy failure for every fixed assignment of all full role rectangles. The finite checker verifies all16 assignments for L=2 and supplies an explicit distinguishing event.

This proof does not cover adaptive assignment rules, partial rectangles, entirely redesigned responses, different encodings, or a different private pairing mechanism. Those are genuine remaining research possibilities.

## Storage and limits

With K=6 and M=8, direct L-fold tensoring stores M^L=n^(log_K M) symbols for n=K^L independent data symbols. Since8>6, this exponent exceeds1 (approximately1.1606). Fixed two-bit representation of trits changes constants, not that exponent. This alone exceeds the challenge's quasilinear storage target. It does not prove a probe exponent because the two candidate compositions already fail correctness or privacy.

The two obstructions explain precisely why the base finite protocol is not, by itself, a scalable PIR construction. No claim of mathematical novelty or general PIR lower bound is made.

## Evidence and provenance

verify.py uses only the Python standard library, reads protocol.json, and checks the24 base row-space cases,576 two-block diagonal failures and16 rectangle assignments. The explicit proof above is the primary evidence. The configured challenge is proof-only, so the submitted experiments list is intentionally empty; local checker execution is separate from hosted mathematical review.

This artifact reuses the explicit finite protocol from submission1c80c1e9-7db7-42ff-bf80-d4a5d0402e59, copied in full so no accepted-result lookup or external theorem is required. The present claims are only the scoped composition and storage statements. The original eigenfunction publication is background provenance, not a proof that any tensor construction works.
