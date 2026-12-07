# PIR: proved private retrieval with less server work

> **Rules version:** `pir-server-work-v1`.

**Policy selection:** The scoring provisions below describe `pir-server-work-v1`.
When Yukon explicitly selects the retained `pir-access-v0` policy, its primary
score remains $k(B_T)$ from claim 0, using `verifier-access-v0.json`; this overrides
the references below to $U$ as the scored objective. Both policies require the
same six jointly proved resource bounds, accounting model, admission caps,
correctness, and privacy. A historical probe score is not a server-work score.

## Problem and goal

Let $n\ge 2$ be the number of **bits** in a static database $DB\in\{0,1\}^n$. A client holds a secret index $i\in[n]$ and wishes to recover $DB[i]$ from two non-colluding servers. A server must not learn which index was requested. The client is stateless between requests, and the scheme may preprocess the database once before receiving any client query.

The research objective is to minimize **total online server work**, summed across both servers per retrieval, while preserving perfect correctness, information-theoretic one-server privacy, and quasilinear storage. Work includes memory accesses and all other computation under the bit-operation model below. For a proved upper bound $U(n)=O(B_U(n))$, the primary numeric score is its polynomial growth index

$$
 k(B_U)=\limsup_{n\to\infty}\frac{\log_2\max\{2,B_U(n)\}}{\log_2 n}.
$$

**Lower is better.** A server-work bound of $O(n^{3/4}\log^2n)$ scores $3/4$; a bound of $O(n^{0.82})$ scores $41/50$; both $O(\log^3n)$ and $O(1)$ score $0$. **A score of zero does not establish constant total server work.** The long-term target is subpolynomial total online server work. Data-memory bit probes $T(n)$ remain a separately reported resource, and a proved $T(n)=O(1)$ remains a separate milestone. This contract retains bit-operation accounting; comparison against a physical RAM lookup needs a separately specified word-access model.

The challenge is about **new mathematical constructions and proved guarantees**, not fitted exponents from experiments. An improved implementation with the same proven asymptotic bound does not improve the primary score.

## Historical development and motivation (non-normative)

### From ordinary reads to PIR with preprocessing

An ordinary indexed read of a stored bit requires one data-cell probe in the bit-probe model, but reveals the index. In the standard PIR model without database-dependent preprocessing, information-theoretic privacy together with sublinear communication still incurs linear server work. Beimel, Ishai, and Malkin (CRYPTO 2000) introduced **PIR with preprocessing**: servers construct and store an encoding $DB'$ before queries, allowing a private query to inspect fewer locations in the encoding. The central issue becomes the **storage–probe tradeoff**: a larger encoded structure can support fewer online reads.

### Private polynomial evaluation and derivatives

One influential approach encodes database bits as evaluations of a polynomial $f_{DB}$. For the homogeneous multilinear two-server construction, a public injection $E:[n]\to\{0,1\}^m$ maps each index to a vector of Hamming weight $D$, with

$$f_{DB}(E(i))=DB[i].$$

The client samples $r\leftarrow\{0,1\}^m$ and sends $q_1=r$ and $q_2=r+E(i)$, with addition over $\mathbb F_2$. Each individual query is uniformly distributed independently of $i$. Restricting $f_{DB}$ to $h(t)=f_{DB}(r+tE(i))$ turns private retrieval into extracting $[t^D]h(t)=f_{DB}(E(i))$. Hasse derivatives and Hermite interpolation allow reconstruction from a small number of server locations, at the cost of returning many derivative values. Previous preprocessed constructions stored redundant tables of derivatives.

### Finite differences and Hamming-ball evaluation

Henzinger and Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space* (EUROCRYPT 2026; ePrint 2025/2008), showed that for multilinear $f$ the required Hasse derivatives can be reconstructed from nearby ordinary evaluations. Each server stores only the truth table $DB'[x]=f_{DB}(x)$ and returns values at offsets $e$ with Hamming weight $\|e\|_1\le\lfloor D/2\rfloor$. This removes derivative-table redundancy while maintaining sublinear server probes. The two-server construction has a quasilinear-storage regime

$$S(n)=n^{1+o(1)},\qquad T(n)=n^{H(1/4)+o(1)}\approx n^{0.811278+o(1)},$$

and a uniform explicit finite-size guarantee $S(n)\le 1.5n\sqrt{\log_2n}$ and $T(n)\le12n^{0.82}$ for $n>10^6$. The paper's information-theoretic protocol has download complexity of the same asymptotic order as its probes.

### Near-optimal storage from modular forms

Henzinger and Ragavan, *Doubly-Efficient Private Information Retrieval from Modular Forms* (arXiv:2611.11859, 2026), report a different information-theoretic family based on Fourier-sparse cone-delta functions, matching-vector ideas, and modular forms. In the two-server setting, the reported bound is $n+1$ stored bits **per server** and $O(n^{0.82})$ server probes. Notably, the server encodings can differ; the challenge must **not** require identical copies of $DB'$ at both servers. This is a published research claim, not automatically an accepted challenge submission. Its proof, privacy model, and charges must be qualified against the exact rules below before admission as a verified reference result.

These techniques are **examples, not restrictions**. Solvers may replace polynomial encodings, derivatives, Hamming balls, secret-sharing representations, or reconstruction methods entirely.

### Remaining research questions

The leading question in this track is whether **two-server, one-private PIR with quasilinear storage** admits a smaller exponent $k$ for total online server work. A long-term goal is subpolynomial total work, with constant data-memory probes tracked separately. Candidate constructions must account jointly for memory accesses, all other online computation, communication, and preprocessing. Lower bounds, impossibility arguments, and explorations of other models are valuable research but are not scored as improved constructions in this track.

## The formal protocol

A submission specifies a **uniform family** of protocols $\Pi_n=(\mathsf{Preprocess},\mathsf{Query},\mathsf{Answer}_1,\mathsf{Answer}_2,\mathsf{Reconstruct})$ for all sufficiently large $n$ (and all smaller $n$ where explicitly claimed). The algorithms may depend on $n$, but not on a hidden instance-dependent advice string.

1. **Preprocess:** On $DB\in\{0,1\}^n$, produce server-local states $(D'_1,D'_2)$, potentially distinct, using randomness independent of future query indices. If private setup randomness or persistent auxiliary state is used, specify who receives it and charge it to storage. The original database can be discarded only if the algorithm no longer reads it. All persistent database-dependent information counts.
2. **Query:** On $(n,i)$ and fresh client randomness, output client state $st$ and queries $(q_1,q_2)$. Query generation cannot depend on $DB$, a prior client-specific hint, or earlier queries. Public parameters must be uniformly computable or charged.
3. **Answer:** Server $j$ receives only $(n,D'_j,q_j)$ and its allowed local randomness, makes data-memory probes, computes $a_j$, and sends it to the client. There is **one client-to-server message and one server-to-client reply** per server, with no server-to-server communication during the online phase.
4. **Reconstruct:** On $(n,i,st,a_1,a_2)$, output a bit. No further queries or server reads are allowed.

This is a **single-round, static, stateless-client, two-server PIR-with-preprocessing** track. Servers are individually honest-but-curious and non-colluding. Do not assume trusted hardware, private client hints, an external preprocessing oracle, amortization across multiple queries, an uncharged correlated setup, or a computational assumption. Such models require separate tracks.

## Correctness and privacy

### Perfect correctness

For every sufficiently large $n$, every database $DB\in\{0,1\}^n$, and every $i\in[n]$, honest execution must output $DB[i]$ with probability **one** over all preprocessing, client, and server randomness:

$$
 \Pr[\mathsf{Reconstruct}(n,i,st,a_1,a_2)=DB[i]]=1.
$$

A small failure probability, negligible error, or correctness only for random databases is insufficient. If a construction is deterministic after setup, state this and prove the same guarantee.

### Perfect one-server privacy

Fix any $n$, $DB$, any indices $i,i'\in[n]$, and server $j\in\{1,2\}$. The **complete view** of server $j$ in an honest execution with index $i$ must have **exactly the same distribution** as its view with index $i'$:

$$\mathsf{View}_j(DB,i)\equiv\mathsf{View}_j(DB,i').$$

The view includes server-local setup state and randomness, the received query, all data-memory addresses and values accessed, intermediate online computation visible to the server, and its outgoing answer. In a fixed honest algorithm, this normally follows from query-distribution privacy together with query-independent setup; nevertheless the submission must establish the stated view-level property. It does **not** protect against two colluding servers. The scheme need not hide $DB$ from the servers or hide the returned value from the client.

## Computational model and charged resources

All quantities are worst case over $DB$ and $i$ and must hold jointly for the same protocol and the same choice of parameters. Randomized bounds need a specified maximum over execution branches or a separately declared expected-value guarantee; **the primary launch track uses worst-case bounds** so that a rare branch cannot incur unbounded work. State which guarantees are deterministic and which are probabilistic.

The primary measure $U(n)$ counts **total online server computation** using bit operations on uniform Boolean circuits/RAM algorithms. This retains the bit-operation accounting used for $U$ in `pir-access-v0`. Boolean operations on individual bits have unit cost; operations on multi-bit values must be implemented and charged at their bit cost. A RAM algorithm uses explicit binary addresses and must analyze memory indexing and address-size costs. Charge query processing, public parameter and address generation, counters, arithmetic, randomness generation, decoding, every memory read and write (including transient memory), and response construction. The total includes the operations that perform all $T(n)$ probes, not only the computation between probes. Preprocessing is charged separately to $P(n)$. No unit-cost arbitrary-precision arithmetic, unconstrained lookup oracle, external service, free advice, or free offline work is permitted.

The secondary resource $T(n)$ measures **bit probes** into all persistent, preprocessed, server-side data. A probe returns or writes one bit at an addressed location; reading a $w$-bit word costs $w$ bit probes. An algorithm cannot relabel a block as one free probe. Count repeated reads and writes each time. Registers and transient computation are not persistent database storage; they are charged in online work and memory, and cannot act as an uncounted precomputed database. Caches do not make a logical probe free. If a server reads the original $DB$ after preprocessing, those reads also count. Prove $T$ and $U$ jointly for the same execution.

Declare all of the following:

| Symbol | Resource | Accounting rule |
|---|---|---|
| $S(n)$ | Server storage | $\max_j \lvert D'_j \rvert$ bits, including persistent metadata, keys, and auxiliary state; also report $\lvert D'_1 \rvert + \lvert D'_2 \rvert$ |
| $T(n)$ | Server probes (secondary) | Total bit probes made by both servers to preprocessed and other database-dependent memory per query |
| $C(n)$ | Communication | Total bits sent in $q_1,q_2,a_1,a_2$, including headers and any setup information sent per query |
| $P(n)$ | Preprocessing | Total bit operations for both servers' setup, including generating every persistent table and parameter |
| $U(n)$ | Total online server work (**scored**) | Sum of both servers' bit operations per query, including all memory accesses, addressing, arithmetic, and response generation |
| $L(n)$ | Client computation | Client query generation, local work, and reconstruction, in bit operations; mandatory disclosure, initially unscored |

**Admission budgets:** $S(n)=O(n\log^2 n)$ per server; $C(n)=O(n^{0.9}\mathrm{polylog}n)$; $U(n)=O(n^{0.9}\mathrm{polylog}n)$; $P(n)=O(n^3\mathrm{polylog}n)$; $L(n)=O(n^{0.9}\mathrm{polylog}n)$. These fixed exponent caps are challenge requirements, **not claims from any reference paper**. Big-O factors may not be used to disguise an unbounded exponent. If they exclude promising constructions, create a separately versioned track instead of weakening the running policy silently.

These budgets concern **asymptotic guarantees**. In particular, an $O(n\log^2n)$ upper bound does not guarantee practical storage for particular $n$ or constrain hidden constants; implementations may additionally use fixed-size caps in a separate benchmark track.

## Claims, full bounds, and the numeric score

Participants edit only `submission/`. Require a `submission/submission.json` containing **six** scored-construction claims in this fixed order: $T,S,C,P,U,L$, each with a full mathematical statement, an exact rational growth index, and paths to supporting evidence. To preserve the shared llm-verifier manifest schema, machine-readable bounds live in `submission/bounds.json`, referenced as evidence by every claim alongside `proof.md`. The six bounds are ordered identically to the claims. The validity and scoring policy must bind **all six claims atomically** to the same scheme and parameters.

The primary score is derived from **claim 4 ($U$, using zero-based claim indices)** *only after* correctness, one-server privacy, resource admissibility, and every declared full bound have been accepted. Claim 0 continues to describe $T$ and its separate constant-probe milestone. The verifier must not trust a solver-provided numeric score or infer one from narrative text. A submitted expression is a claimed bound, not executable mathematics; its equivalence to the prose and proof is a review obligation.

For an eventually positive asymptotic upper envelope $B(n)$, define

$$
 k(B)=\limsup_{n\to\infty}\frac{\log_2\max\{2,B(n)\}}{\log_2 n}.
$$

Use the same index for other claims **for display and consistency checking**, but only $k(B_U)$ is the scalar scored objective. Store fractions exactly as canonical numerator/denominator strings. No finite-range regression or estimate counts as a proof of $k$.

Examples:

| Proved envelope | Growth index |
|---|---:|
| $O(1)$ | $0$ |
| $O(\log^7n)$ | $0$ |
| $O(n^{1/2}\log^3n)$ | $1/2$ |
| $O(n^{0.82})$ | $41/50$ |
| $O(n)$ | $1$ |
| $O(n^{3/2})$ | $3/2$ |
| $O(2^{\sqrt{\log n}})$ | $0$ |

**Important:** The exponent is an index of the **proved upper envelope**, not proof that the algorithm's exact complexity is $\Theta(n^k)$. Retain full expressions for ties: $O(n^{1/2})$ is a stronger claimed bound than $O(n^{1/2}\log^3 n)$ even though both score $1/2$. A score of zero can encompass $O(1)$, polylogarithmic, and even some larger subpolynomial guarantees. The separate `constant_probes_proved` milestone requires an explicit absolute constant bound on $T$, independently of the score for $U$.

The structured-bound grammar below uses the polynomial PIR growth index. DCP's double-logarithmic growth index is inappropriate here. Support exact rational powers of $n$ and $\log_2n$, products, quotients, and a deliberately specified subclass of sums. Unsupported expressions are format rejections, not opportunities to guess a nearby supported bound. For $n^{o(1)}$ or other limits not representable in the initial structured grammar, record the full theorem as research evidence and do not issue a numerical score until a rigorously equivalent supported representation/policy exists. Never force a stronger $O(n^k)$ claim merely to fit the grammar.

## Review and admission requirements

The submission must present:

1. Complete definitions of the algorithms and all input/output representations, randomness, security and setup assumptions.
2. An encoding/reconstruction correctness proof valid for **every** database and index.
3. A perfect one-server view-indistinguishability proof.
4. A single consistent parameter choice with jointly proved $T,S,C,P,U,L$ bounds under the prescribed model.
5. Justification for uniform generation of preprocessing state, queries, answer addresses, and reconstruction; no nonuniform precomputed advice.
6. An explicit statement of how its result differs from relevant published constructions and what mathematical novelty it claims. Novelty is descriptive, not a replacement for validity.

A deterministic **admission** stage checks file formats, allowed paths, proof-evidence references, exact rational syntax, structured-bound grammar, score-index consistency, and cryptographic hashes. Admission cannot certify a proof. Supported submissions proceed to **mathematical review** by the pinned LLM verifier. It must inspect the full original claim statements, consistency, security, correctness, and resource proofs **jointly**. A rejection or unresolved proof gap produces no accepted numeric score. The LLM review is a provisional mathematical judgment, not formal proof certification; frontier-changing results should receive independent review and/or machine-checkable proof before being publicly described as certified theorems.

Bind every accepted metric to the immutable submission snapshot, individual evidence files, admission record, review dossier, the verifier configuration and implementation revision, and the reviewed mathematical statement. No exporter may derive improved scores from unreviewed solver-supplied JSON. A file hash establishes provenance, **not** correctness or the identity of a reviewer. The trusted organizer controls the reviewing and export workflows, API credentials, and accepted-result publication.

Retain rejected and unscored research submissions without treating them as members of the verified scored frontier. Test fixtures, simulations, and finite-size benchmarks must never masquerade as mathematical proof.

## Leaderboard and comparison

The primary leaderboard minimizes $k(B_U)$. The Yukon objective identifier remains `probe_growth` for compatibility with the imported track; under `pir-server-work-v1`, that single objective scores total server work U. Also expose the jointly reviewed full expressions for $S,T,C,P,U,L$, exact hypotheses, selected algorithm parameters, proof artifacts, publication references, and verifier provenance. Two entries with the same $k$ are **not** mathematically equivalent. Maintain a separate multi-resource frontier where the structured comparator supports exact asymptotic comparisons under the same resource model and security definition. Do not compare results from other server counts, collusion thresholds, computational-security schemes, offline/online PIR, interactive servers, or different cell-probe conventions as if they were from this track.

A reference paper's claimed exponent is **context**, not a pre-approved baseline score. The initial submission must itself be reviewed under the same rules and must satisfy the chosen resource caps. Promotion of accepted results is manual, and changes to challenge semantics require a new policy version with preservation of historical acceptance records.

`pir-server-work-v1` replaces the `pir-access-v0` probe objective with total server work. The six resource definitions, claim order, `pir-bounds-v0` grammar, admission caps, and constant-probe milestone are retained. Historical `pir-access-v0` scores and dossiers remain attached to their original policy; they must not be relabeled as server-work scores. A score under the new policy requires review and export against the new protected contract.

## Submission interface and local validation

Repository layout:

```text
rules.md
README.md
benchmark.json
verifier.json
complexity-tab.json
complexity_bounds.py
pir_admission.py
export_metrics.py
submission/
  submission.json
  proof.md
.github/workflows/benchmark.yml
```

The public source defines the schema and exact comparison semantics; solver-controlled content lives only in `submission/`. The hosted preflight checks the dispatched immutable commit before review; llm-verifier then freezes the candidate bytes in its intake. Export rechecks admission against that same intake, not the current submission directory. The scoring/export workflow consumes only the accepted dossier and produces a Yukon-compatible score artifact; it never reads an unverified score field as authority. Reuse DCP's separation of **admission → review → authenticated export**, pinned verifier revision, immutable source snapshots, deterministic rejection receipts, and local offline fixtures.

A local format check must not invoke a paid review unexpectedly. `benchmark.json`, `verifier.json`, the grammar below, and the local validator implement this contract. The shared verifier does not orchestrate local `yukon run`; use the documented independent phases.

## Open problems and non-scored research

Under the fixed two-server, information-theoretic, noninteractive preprocessing model, important research directions include smaller total server-work exponents at near-linear storage, lower bounds ruling out particular storage–work or storage–probe regimes, near-matching communication and online work, and stronger constant-probe guarantees. The challenge explicitly permits entirely different algebraic or combinatorial data structures. A proof of impossibility should be retained as a research contribution even though it has no algorithmic $k$ to minimize.

## References

- Chor, Goldreich, Kushilevitz, and Sudan, *Private Information Retrieval*, FOCS 1995.
- Beimel, Ishai, and Malkin, *Reducing the Servers' Computation in Private Information Retrieval: PIR with Preprocessing*, CRYPTO 2000.
- Woodruff and Yekhanin, *A Geometric Approach to Information-Theoretic Private Information Retrieval*, CCC 2005.
- Ghoshal, Li, Ma, Dai, and Shi, *Scalable Multi-Server Private Information Retrieval*, TCC 2025.
- Henzinger and Ragavan, *Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*, EUROCRYPT 2026; https://eprint.iacr.org/2025/2008.
- Henzinger and Ragavan, *Doubly-Efficient Private Information Retrieval from Modular Forms*, arXiv:2611.11859 (2026); https://arxiv.org/abs/2611.11859.
- DCP challenge reference architecture: https://github.com/Layr-Labs/dcp.


## Implemented submission dialect (`pir-bounds-v0`)

This section specifies the supported grammar and submission format. Admission checks syntax and claimed envelopes, not proofs.

A scored construction has `bounds.json` with exactly `version: 1`,
`kind: "construction"`, `resources`, and `constant_probe_bound`. `resources` has
exactly six entries, each with `resource` and `bound`, in order `T,S,C,P,U,L`.
Every corresponding manifest claim has exactly `statement`, `score`, `evidence`;
its evidence includes `bounds.json` and `proof.md`. Scores are reduced rational
objects with canonical string `numerator` and positive string `denominator`.
All six claims must explicitly cover the same scheme and parameter choice,
perfect correctness, perfect privacy, and the full bounds in the evidence.

Expressions are inert JSON ASTs, never Python or evaluated strings:

- `{"op":"one"}` denotes 1.
- `{"op":"n","power":{"numerator":"3","denominator":"4"}}` denotes $n^{3/4}$.
- `{"op":"log","power":{"numerator":"2","denominator":"1"}}` denotes $(\log_2 n)^2$.
- `{"op":"product","args":[A,B,...]}` and
  `{"op":"sum","args":[A,B,...]}` allow 2–16 operands.
- `{"op":"quotient","numerator":A,"denominator":B}` denotes $A/B$.

Each atom is eventually positive. There is no subtraction or cancellation in
sums. Every expression is asymptotic, up to a positive constant, to
$n^a(\log_2 n)^b$. Products add pairs $(a,b)$, quotients subtract them, and sums
select the lexicographically greatest pair. Thus comparison is exact in this
restricted grammar. The index is $\max(0,a)$, but admission and ties compare the
**whole pair**, not just that index. Negative powers are allowed internally;
a final resource envelope must not tend to zero. Inputs are limited to depth 16,
256 nodes per expression, 64 decimal digits per rational component, and
absolute exponents at most 10,000 (including intermediate results).

Storage admission requires $(a,b)\le(1,2)$. Communication, server online work,
and client work require $a\le9/10$; preprocessing requires $a\le3$. For these
four budgets any finite rational logarithmic power is allowed, precisely
implementing the admission budgets' polynomial-logarithmic factor.
No additional probe cap is imposed: the other jointly reviewed budgets still
apply. `constant_probe_bound` is null, or a positive integer at most $2^{53}-1$ that must be proved
explicitly in claim 0 for total probes by both servers for all sufficiently
large $n$. Non-null requires a bounded envelope $(a,b)\le(0,0)$; index zero alone
is insufficient. Export marks the milestone only after atomic acceptance.

For research outside the scored grammar or budgets, use
`{"version":1,"kind":"research"}` as `bounds.json`, and **only string claims**
in the shared manifest. Explain the exact scope and limitations in `proof.md`.
Such work can be reviewed but cannot produce a numeric score or a constant-probe
milestone. The included finite-difference reference is a scored-construction candidate with
server-work index 41/50 and a self-contained proof of all six bounds. A numeric score
requires acceptance of that complete claim set by the configured verifier.

This version is proof-only: `experiments` must be empty and `checks` absent
or empty. Finite experiments never establish the universal theorem. The selected
reviewer is `gpt-6-astra` at high effort, following the local DCP configuration;
this is an organizer setting, not evidence of reviewer qualification.

Only `pir-score` from the protected export job is the leaderboard artifact.
The shared verifier's intermediate score is not the challenge's published result.
The exporter reconstructs the dossier using the pinned verifier, checks exact
protected config/rules, rejects simulations, reruns bound admission on frozen
files, and preserves the requested Yukon fields. It includes all six reviewed
bounds, their exact indices, file hashes, admission digest, and dossier digest.
The current trusted workflow and repository access controls authenticate the
artifact channel; candidate-supplied dossiers are never acceptable.

`complexity-tab.json` is local display metadata, not an assertion that Yukon
supports a custom complexity-tab import API. Multi-resource comparisons are
available through the local pair comparator; only the server-work index is a hosted
objective in this version.

This version requires self-contained submitted evidence; nonempty `prior_results` selectors are rejected. Literature citations remain permitted under the shared evidence policy.
