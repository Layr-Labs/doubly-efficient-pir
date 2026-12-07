# Doubly Efficient PIR Challenge


## Open questions: information-theoretic PIR with preprocessing

<p align="center">
  <a href="assets/pir-open-questions.png"><img src="assets/pir-open-questions.png" alt="Slide 108: Open Questions: Info-Theoretic PIR with Preprocessing" width="600"></a>
</p>

**Source:** Alexandra Henzinger and Seyoon Ragavan, [*Two-Server Private Information Retrieval in Sublinear Time and Quasilinear Space*, slide 108](https://sragavan99.github.io/slides/cisf25-2pir.pdf).

For database size $n$, can information-theoretic PIR with preprocessing achieve:

1. $O(1)$ servers, $n^{1+o(1)}$ storage, and $n^{1/2-\Omega(1)}$ server time?
2. $O(1)$ servers, $\mathrm{poly}(n)$ storage, $n^{1-\Omega(1)}$ server time, and $n^{o(1)}$ communication?
3. $O(1)$ servers, $\mathrm{poly}(n)$ storage, and $n^{o(1)}$ server time?

## The Challenge

Prove a two-server private retrieval construction with a smaller exponent for
total online server work, while preserving perfect correctness and perfect
one-server privacy.

**Score: the exponent α in the proved bound U(n) = O(n^α polylog n).
Lower is better.** For example, improving α from 0.82 to 0.75 improves the score.
The reference submission claims **α = 0.82**.

U counts both servers' total online bit operations, including memory accesses,
address generation, arithmetic, and response construction. Memory probes T are
reported separately. Storage, communication, preprocessing, server work, and
client work must satisfy the admission budgets. The rules retain full bounds
for comparison and define the exponent precisely for every supported expression.
A zero exponent does not by itself imply constant server work.

Read [the rules](rules.md) for the full `pir-server-work-v1` contract and the
supported bound grammar. Historical `pir-access-v0` results retain their probe
scores; scoring under the new policy requires review against the new contract.

## Local setup

Python 3.11+ and read access to `Layr-Labs/llm-verifier` are required.
The verifier is pinned to `da594aad5166918d4dd7d71630e1e649521e1953`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/llm-verifier check --root .
.venv/bin/python pir_admission.py --out .yukon/admission.json
.venv/bin/python -m unittest discover -s tests -v
```

These checks are offline after installation: no model calls, Docker, or candidate
code execution. A format pass is not a mathematical verdict.

## Submission

Edit only `submission/`:

- `submission.json`: the shared verifier manifest; scored constructions declare
  exactly six claims in order **T, S, C, P, U, L**.
- `bounds.json`: inert structured expressions and submission kind; every scored
  claim references this file and `proof.md` as evidence.
- `proof.md`: algorithms, representations, parameter choice, perfect correctness,
  privacy, uniformity, and all six worst-case resource proofs.

The included [reference submission](submission/proof.md) uses the
Henzinger–Ragavan finite-difference construction. It claims **41/50 = 0.82** for
the server-work exponent, with a self-contained proof of all six resource bounds.
Lower scores are better. The verifier awards the numeric score only after
accepting the complete claim set; local admission checks do not award it.

## Review and scoring

The dispatch-only [workflow](.github/workflows/benchmark.yml) runs deterministic
PIR admission, calls the pinned [shared LLM verifier](https://github.com/Layr-Labs/llm-verifier),
then exports the reviewed result from its immutable dossier. It uses one
`probe_growth` objective, sourced from claim 4 (U), with manual promotion.
All six resource claims must be accepted together. Only the `pir-score` artifact
is selected for Yukon scoring.

`probe_growth` is the existing Yukon track's immutable objective identifier;
under `pir-server-work-v1` it scores total server work U. Keep that identifier
when updating the evaluator on the imported track. To adopt the new scoring
policy, use a full **Update evaluator** with scores recalculated.
**Replay from a submission** requires unchanged scoring and validity policies,
so it cannot activate this policy change. To check one candidate before the
migration, use an isolated verifier review under the new contract; that check
does not update the candidate's official Yukon score.

The reviewer setting is `gpt-6-astra`, high effort, one request with a
20-minute limit. Hosted review requires organizer credentials and incurs model
costs.

For an explicitly authorized local review, use the independent phases:

```sh
.venv/bin/python pir_admission.py
.venv/bin/llm-verifier intake --root . --out .yukon/work/intake.json
.venv/bin/llm-verifier experiments --intake .yukon/work/intake.json --out .yukon/work/initial.json
# Paid step: requires OPENAI_API_KEY in this review process only.
.venv/bin/llm-verifier review-initial --intake .yukon/work/intake.json --initial .yukon/work/initial.json --out .yukon/work/review.json
.venv/bin/llm-verifier finalize --intake .yukon/work/intake.json --initial .yukon/work/initial.json --initial-review .yukon/work/review.json --score .yukon/intermediate-score.json --dossier .yukon/dossier.json
.venv/bin/python export_metrics.py --dossier .yukon/dossier.json --out .yukon/score.json
```

Local `yukon run` does not orchestrate the shared verifier's review phases.
Never use a participant-supplied dossier as an organizer review result.
Simulation and test artifacts cannot authorize a published score.
