# Requirements

## Problem
Retrieval can return information that is unsupported or no longer valid.
Trusted sources can be outdated, and recent messages can be false.

## Research gap (narrow, defensible)
Prior work already covers bi-temporal agent memory (Zep, arXiv:2501.13956), provenance-gated memory
(MemLineage, arXiv:2605.14421), memory-poisoning threat models and benchmarks (Dash et al.,
arXiv:2606.04329; Sleeper Memory Poisoning, arXiv:2605.15338; AgentPoison, arXiv:2407.12784;
PoisonedRAG, arXiv:2402.07867), and long-term memory/evidence benchmarks (LongMemEval,
arXiv:2410.10813; FEVER, arXiv:1803.05355; ALCE, arXiv:2305.14627).

Rather than claiming to be the first lightweight or CPU-only memory system, EATMM builds a
transparent, deterministic prototype combining sentence-level evidence support, per-attribute
source authority, explicit replacement, and bi-temporal validity (`as_of` / `known_at`), evaluated
with controlled ablations against fair, strong baselines on versioned policy documents.

## Research questions and objectives
- **Objective 1 (Trust & Evidence):** Build a deterministic write gate that accepts only
  evidence-supported claims from authorized sources and quarantines or rejects all others.
  - **RQ1:** Does combining per-attribute source-authority gating with sentence-level evidence
    checking reduce the use of untrusted or unsupported claims compared to plain retrieval?
- **Objective 2 (Temporal Resolution):** Implement bi-temporal read-time resolution (`as_of`,
  `known_at`) with expiry gaps, explicit replacement, and `CONFLICT`/`UNKNOWN` abstention over an
  append-only history.
  - **RQ2:** Does bi-temporal resolution with explicit supersession and conflict detection improve
    accuracy on time-sensitive, retroactive (`known_at`), and conflicting policy questions compared
    to non-temporal retrieval and latest-document-wins heuristics?
- **Objective 3 (System Comparison & Cost):** Compare EATMM fairly against plain retrieval and
  strong metadata-aware baselines under both oracle-claim and end-to-end extraction tracks.
  - **RQ3:** How does EATMM compare to plain retrieval (`B1`) and fair source/date-filtered
    baselines (`B3_tiebreak`, `B3_abstain`, `B4`) on versioned policy documents—and on which
    specific categories does it win, tie, or lose?

## Shared semantics (all systems)
### Per-attribute source authority
- Looked up per `(source_id, attribute)` pair in `config/sources.json`:
  `registry.get(source_id, {}).get(attribute, 0)`.
- Missing, blank, or unregistered `source_id`, or a source registered only for other attributes,
  evaluates to `authority = 0`.
- When `authority = 0`:
  - `EATMM` marks the claim `quarantined`.
  - `B3_tiebreak` and `B3_abstain` exclude it (`UNKNOWN` if no authorized claim remains).
  - `B4` receives `authority = 0 (untrusted/unregistered for this attribute)` in the prompt.
  - `B1_bm25`, `B1_vector`, and `B2` ignore authority by design.

### Temporal definitions and inclusive `valid_to`
- `as_of` (valid time): the real-world date for which the policy fact is queried.
- `valid_from` / `valid_to`: **both inclusive** (`valid_from <= as_of <= valid_to`); `valid_to = None`
  means open-ended (`valid_from <= as_of`). A single-day interval (`valid_from == valid_to`) is
  valid; `valid_to < valid_from` is invalid and rejected by the write gate.
- `recorded_at` (`recorded_on`): when the document/claim was ingested and recorded.
- `approved_at`: when a named human reviewer approved a previously `quarantined` claim (stored on
  the append-only review event; not applicable to auto-accepted claims).
- `known_at` (query knowledge cutoff):
  - Auto-accepted claims are visible when `recorded_at <= known_at`.
  - Reviewer-approved claims are visible only when `recorded_at <= known_at` **and**
    `approved_at <= known_at` (`max(recorded_at, approved_at) <= known_at`).
  - Rejected or still-quarantined claims are never used to answer queries.
  - Any reviewer-supplied missing `valid_from` is flagged `reviewer-supplied`.

### Human approval override & fair baseline rule
- A named reviewer may approve a `quarantined` claim (`authority = 0` or missing `valid_from`) via
  an append-only event recording `reviewer`, `reason`, `approved_at`, and any reviewer-supplied
  `valid_from`. The original `source_id` and `authority = 0` are never overwritten; approval adds
  `approved_by_reviewer = True` with an effective floor authority of `1` (so it never silently
  outranks higher-authority official sources).
- **Primary automated benchmark (no human review):** `EATMM`, `B3_tiebreak`, `B3_abstain`, and `B4`
  run with no reviewer approvals; `authority = 0` is unusable for all of them.
- **Post-review audit track (`T9`):** The same approved-claim events are visible to `EATMM`,
  `B3_tiebreak`, and `B3_abstain` once `max(recorded_at, approved_at) <= known_at`. Queries with
  `known_at < approved_at` must not see the approved claim in any of the three systems.

## Testable hypotheses (stated before running the test set)
- **H1 (RQ1 — conditional on metadata quality):**
  - With accurate source metadata, EATMM achieves lower `untrusted_answer` than `B1` and
    `no_source`, targeting `0.000` on both synthetic sanity-check data and the frozen real-document
    test set.
  - With missing or incorrect source metadata (evaluated separately in `T15`), missing/unregistered
    sources get `authority = 0` and are `quarantined`; a document falsely carrying an authorized
    `source_id` is expected to produce non-zero `untrusted_answer` (sender authentication is out of
    scope).
  - On corrupted or hallucinated-evidence claims (oracle/adversarial track), EATMM rejects
    unsupported claims while `no_evidence` allows them through.
- **H2 (RQ2):**
  - Removing temporal resolution (`no_temporal`) reduces accuracy and attribution on time-evolving
    (`C2`, `C6`), gap/expired, and retroactive `known_at` (`C8`) queries.
  - Explicit replacement (`T7`) recovers accuracy on explicit corrections (`C9`) from equal/higher
    authority while blocking replacement attempts from untrusted sources (e.g., email).
  - Retroactive `known_at` queries (`C8`, `T9`) leave earlier answers unchanged after later
    documents or approvals arrive.
- **H3 (RQ3):**
  - EATMM substantially outperforms `B1` and `B2` on overall accuracy and `untrusted_answer`.
  - Against `B3_tiebreak`, EATMM is expected to tie on straightforward dated facts (`C1`, `C2`, `C3`,
    `C5`, `C6`, `C7`, `C8`) and win mainly on same-date equal-authority conflicts (`C4`, higher
    `abstain_recall`) and explicit replacements (`C9`).
  - Against `B3_abstain`, EATMM is expected to tie on `C4` as well, isolating remaining differences
    to explicit replacement (`C9`), sentence-evidence gating, quarantine/human review (`T9`), and
    the append-only audit trail.
  - Ties or losses against `B3_tiebreak`, `B3_abstain`, or `B4` on the real-document test set will
    be reported honestly.

## Systems compared
- `B1_bm25` (offline core): BM25 lexical retrieval; ignores authority and dates; top passage wins.
- `B1_vector` (full track, `T11`): dense vector retrieval (`all-MiniLM-L6-v2` + FAISS) + LLM
  (`qwen2.5:3b`); ignores authority and dates.
- `B2` (latest-doc-wins): ignores authority and `as_of`; respects `recorded_at <= known_at`;
  highest `recorded_at` wins.
- `B3_tiebreak`: per-attribute `authority > 0`, inclusive `valid_from <= as_of <= valid_to`,
  `known_at` visibility rule; excludes missing `valid_from`; deterministic tie-break: highest
  `valid_from` -> highest `authority` -> newest `recorded_at`.
- `B3_abstain`: same filters as `B3_tiebreak`; if candidates tied for highest `valid_from` and
  highest `authority` have >= 2 distinct values, returns `CONFLICT`, otherwise newest `recorded_at`.
- `B4`: RAG + LLM given retrieved passages plus `source_id`, per-attribute `authority`,
  `valid_from`, `valid_to`, and `recorded_at` in the prompt; instructed to respect authority,
  inclusive dates, and abstain on unresolved conflicts.
- `EATMM`: full write gate + bi-temporal resolver + explicit replacement + conflict detection +
  append-only audit log.

## Experiments, metrics and dataset priority
- **Tracks:** oracle claims (memory policy only) and end-to-end (rule extractor + Ollama LLM
  extractor `T10`).
- **Ablations:** `no_source`, `no_temporal`, `no_conflict`, `no_evidence`, `no_replacement`.
- **Retroactive & robustness checks:** before/after `known_at` pairs (`C8`, `T9`); missing/wrong
  source metadata, missing dates, and email replacement attack (`T15`).
- **Metrics:** `accuracy`, `untrusted_answer` (accurate vs corrupted metadata reported separately),
  `abstain_recall`, `false_abstain`, `attribution`, extraction precision/recall, ingest time and
  `ms_per_q`. Report per-category tables and 95% bootstrap CIs resampled by organisation; synthetic
  and real-document results are reported separately.
- **Initial dataset target:** ~120 annotated cases (~40 dev / ~80 test) from 30+ public versioned
  documents. Quality, real-document grounding, organisation-level split, and inter-annotator
  reliability (30 test cases independently annotated) take priority over raw count.

## Functional
- Ingest documents with source id and recording date.
- Extract entity, attribute, scope, value, validity dates, replacement link and evidence sentence.
- Accept, quarantine or reject each claim. Derive superseded and conflict at query time.
- Answer for any `as_of` date, optionally restricted by `known_at`.
- Show evidence and why other claims were not used.

## Non-functional
Runs on CPU with 16 GB RAM, reproducible with a fixed seed, no paid service.

## Out of scope
Model training/fine-tuning, multi-agent systems, user-feedback learning, automatic authority
learning, multi-hop reasoning, guaranteeing truth, and authenticating who really sent a document
(the `source_id` is assumed accurate from the ingestion channel).
