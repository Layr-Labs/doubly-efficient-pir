# Reusable summaries: a finite binary improvement with different encodings

The user suggested storing the exact reusable combinations needed for recovery, before adding commitments. For the SIX-BINARY-BIT restriction of the published eigenfunction example, changing the summaries and using different server encodings gives a simple four-bit-read protocol, versus eight reads for that example. This is an elementary parity-sum construction, not a novelty claim or an improved asymptotic exponent. It does not preserve the larger six-ternary-coordinate input domain of the published theorem.

## Explicit construction

Group the six bits as two-bit words W1=(d0,d5), W2=(d2,d3), W3=(d1,d4). All additions in this note are bitwise XOR. Let Delta=W1+W2+W3 and define

| query label a | server0 answer F0(a) | server1 answer F1(a) |
|---|---|---|
| 0 | 00, public constant | Delta |
| 1 | W2+W3 | W1 |
| 2 | W1+W3 | W2 |
| 3 | W1+W2 | W3 |

Server0 stores only the three nonconstant two-bit words: six bits. Server1 stores four words: eight bits. Every entry is computed once during preprocessing and reused. There is no commitment, proof object, hidden advice, or retained original database beyond these explicitly counted states.

Identify the four query labels with F2^2. F0 is linear in this label: F0(1)+F0(2)=F0(3). Also F1(a)=F0(a)+Delta. For any requested word label v in {1,2,3}, choose a uniformly using two unbiased random bits, send a to server0 and a+v to server1, and XOR the replies:

    F0(a)+F1(a+v)=F0(v)+Delta=Wv.

The client privately selects the requested component of Wv. The requested component is NOT sent to either server. The word-label map for targets0..5 is [1,3,2,2,3,1], exactly the query permutations of the earlier eigenfunction example.

## Privacy, correctness and accounting

Each server receives a uniform two-bit label for every target, including targets within the same word. Setup is independent of the target. Its reads and response are deterministic functions of its label and local state, proving perfect full-view one-server privacy. Correctness follows from the displayed identity for every database and randomness branch. Queries and responses are one round; the client is stateless.

Both replies have two bits, but server0 label0 needs no database read. Worst-case total probes are four; the other branch uses two. Communication is four query bits plus four response bits, eight total. Preprocessing and address generation are fixed finite XOR/lookup circuits with bounded work. No unbounded rejection sampler is used.

The independent data-basis identity checks total144. Full verification covers64 databases, six targets and four random choices:1,536 cases. Full views, including labels, addresses and returned values, have exactly matching distributions over all targets at both servers. Storage is exactly6 and8 bits; worst probes4; communication8. These facts are reproduced by the included verify.py checker.

## Scaling limitation

With three words of w bits each, this construction stores3w and4w bits and reads at most2w, for n=3w input bits. This has linear probe growth, not a lower exponent. More generally, storing all even-subset sums at one server and odd-subset sums at the other supports the parity-query idea for g words, but costs about2^(g-1)w stored bits/server. Setting g large enough to lower reads substantially causes exponential storage in g; quasilinear storage forces g=O(log n), leaving reads Omega(n/log n) in this direct family. No private two-server tensor or recursive composition is inferred.

This positive finite result supports searching different global summary dictionaries. It does not yet support a scored challenge submission or a SOTA claim.
