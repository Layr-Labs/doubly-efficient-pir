# Johnson-graph recovery over F7

This finite research result encodes five independent F7 symbols, not a uniform family of arbitrary binary databases. Its client uses an ideal uniform choice among three options. Exact simulation from fair bits by rejection sampling terminates almost surely but has unbounded worst-case work. Consequently the construction is not claimed to meet the challenge's worst-case client-work contract and receives no numeric score.

## Explicit stored state

For data d=(d0,d1,d2,d3,d4) over F7, each server stores the ten evaluations of the following ordered rows against d. These rows are also `rows` in protocol.json:

    0: 0 0 0 0 1
    1: 0 0 0 1 0
    2: 0 0 1 0 0
    3: 0 0 1 1 1
    4: 0 1 0 0 0
    5: 1 0 0 0 0
    6: 1 1 0 0 1
    7: 1 1 1 1 1
    8: 1 0 1 0 1
    9: 0 1 0 1 1

All arithmetic below is modulo7. The rows include all five coordinate vectors, so every d is represented injectively. Each stored field element is represented by its ordinary three-bit binary encoding from000 to110. There are30 data-dependent bits per server,60 jointly. No original database copy or other data-dependent state is retained. Preprocessing consists of the explicitly specified finite sums.

## Query and reconstruction table

For a requested target t, choose uniformly one of the three rows of the following table for that target. Send only the left two-address query to server0 and only the right query to server1. Each server reads and returns both stored symbols in the listed order. The final four numbers in each row are the client's coefficients applied to the concatenated left and right replies.

| t | left | right | four coefficients |
|---|---|---|---|
|0|0,1|3,5|0,0,0,1|
|0|0,8|4,6|6,0,6,1|
|0|7,8|5,9|0,0,1,0|
|1|0,1|5,9|6,6,0,1|
|1|0,8|4,6|0,0,1,0|
|1|7,8|3,5|1,0,6,6|
|2|0,1|3,5|6,6,1,0|
|2|0,8|4,6|0,1,1,6|
|2|7,8|5,9|1,0,6,6|
|3|0,1|5,9|0,1,0,0|
|3|0,8|3,5|0,6,1,1|
|3|7,8|4,6|1,6,6,0|
|4|0,1|4,6|1,0,0,0|
|4|0,8|3,5|1,0,0,0|
|4|7,8|5,9|6,1,0,1|

Multiplying the specified stored rows by these coefficients and adding yields e_t in every row of the table. These15 five-coordinate identities prove exact correctness for all7^5 databases. For example, the middle row for t=0 gives -row0-row4+row6=e0. The decoder coefficients remain private to the client; they are not included in either server query.

On the left, the three possible queries are {0,1},{0,8},{7,8}, each with probability1/3 for every target. On the right they are {3,5},{4,6},{5,9}, each with probability1/3 for every target, although their pairing changes. Thus the whole query, not merely each address separately, has the same distribution for every target. All server state is target-independent and every read, value, computation and response is determined by its query and fixed database. This proves complete-view one-server privacy.

## Relation to the Johnson graph

The vertices of J(6,3) are the twenty three-element subsets of {0,1,2,3,4,5}, in lexicographic order. Two vertices are adjacent when their intersection has size2. The explicit twenty-by-five matrix `encoding` in protocol.json is E. For every two-element subset S, its five-coordinate row sum over triples T containing S is zero. This is the inclusion-kernel property. Each E row is a nonzero scalar multiple of a row of the ten-row stored matrix, so the full twenty-entry codeword E d is available from those ten stored symbols by fixed known multipliers. No extra data values need to be stored.

For a fixed triple T, sum the inclusion equations for the three two-subsets of T. Its own codeword value occurs three times; each adjacent triple occurs exactly once; no other triple occurs. Thus

    sum_(U adjacent T) (E d)_U = -3 (E d)_T.

This proves that E d is an adjacency eigenfunction over the actual field F7, without importing a real-field rank theorem. E contains the five coordinate vectors at the recorded systematic vertices, so its five columns are independent. The candidate needs only this explicit five-dimensional subspace; its validity does not depend on a general rank formula for inclusion matrices. The supplementary checker verifies the inclusion equations, scalar equivalence, systematic rows and eigenfunction equations entry by entry.

## Probes, communication and sampling limitation

Every supported query reads two three-bit symbols on each server, for twelve bit probes jointly. Even when a client's decoding coefficient is zero, the server still reads and returns its complete query answer; skipping target-dependent reads could leak information. Reading one field element is charged three probes. The client can label each side's three supported queries by a two-bit code, so total query communication is four bits and total response communication is twelve bits, sixteen jointly. The unused query code is never generated. This fixed message encoding does not change privacy.

The client has no persistent hint or state between queries. The query sampler is an abstract uniform random variable on {0,1,2}. One implementation repeatedly draws two unbiased bits, accepting00,01,10 and rejecting11. This gives exactly the uniform distribution and almost-sure termination, but some branches take arbitrarily many trials. A sampler restricted to a fixed number r of unbiased bits can only produce probabilities whose denominators divide2^r, so it cannot realize1/3 exactly. We do not claim a bounded-worst-case fair-bit implementation, nor rule out a different private distribution or different construction that avoids this limitation. The preprocessing and answer operations themselves are fixed finite arithmetic; the stated sampler limitation is material and intentional.

## Evidence and provenance

verify.py loads only the included protocol.json. It checks all75 decoder coefficient identities, all inclusion and eigenfunction equations, scalar equivalence of the stored and graph rows, and exact rational whole-query marginals. It also enumerates all16,807 databases and15 target/query rows, making252,105 transcript checks. Injectivity is verified on those databases as well as by the systematic-row argument. The universal finite proof rests on the displayed linear identities; enumeration is supplemental.

This exploration was prompted by the user's suggestion to encode directly on a constant-weight space and design a smooth private decoder there. Johnson-graph reconstruction literature was motivation, not an invoked proof premise. The explicit finite-field matrix and query table here are self-contained. No mathematical novelty or asymptotic improvement is claimed. The previously submitted cube-eigenfunction protocol supplied the general strategy of coupling query sets with target-independent marginals; this Johnson encoding and its three-way sampler are different concrete data. The candidate does not invoke the validity judgment of any previous submission.

The benchmark permits narrower research statements outside scored resource caps. Accordingly bounds.json declares research, the manifest contains a string claim, experiments is empty and no numeric score is supplied. Local structural checking and supplementary computation do not substitute for the hosted mathematical review.
