# Related work

> **Note:** This draft compiles 16 verified arXiv papers (9 core + 7 supplementary). Open and read at
> least the abstract, method, and limitations of each paper you cite, and obtain your guide's
> approval of the research gap before passing the **P1 gate**.

## 1. Related-work comparison table (9 core papers)

| Work | arXiv | Relevance to EATMM | Limitation (critical reading) |
|---|---|---|---|
| Lewis et al., RAG (2020) | [2005.11401](https://arxiv.org/abs/2005.11401) | Establishes retrieval-augmented generation using a neural retriever and external document memory. | Focuses on retrieval and generation quality. Does not define a source-authority policy, persistent-memory write approval, or explicit temporal validity resolution. |
| Thorne et al., FEVER (2018) | [1803.05355](https://arxiv.org/abs/1803.05355) | Provides evidence-based claim verification with `Supported`, `Refuted`, and `NotEnoughInfo` labels. | Uses a Wikipedia snapshot and does not address changing facts, source-authority hierarchies, or bi-temporal memory. |
| Es et al., RAGAS (2023) | [2309.15217](https://arxiv.org/abs/2309.15217) | Provides metrics for evaluating retrieval relevance, answer relevance, and faithfulness. | Primarily evaluates RAG output quality. Its LLM-based metrics are estimates and do not independently establish whether a source is authoritative or temporally valid. |
| Gutiérrez et al., HippoRAG 2 (2025) | [2502.14802](https://arxiv.org/abs/2502.14802) | Uses knowledge graphs, passage nodes, and Personalized PageRank to improve structured and associative memory retrieval. | Focuses on memory organization and retrieval rather than source authorization, evidence-based write approval, or explicit bi-temporal conflict resolution. |
| Rasmussen et al., Zep (2025) | [2501.13956](https://arxiv.org/abs/2501.13956) | **Bi-temporal agent memory already exists.** Demonstrates that bi-temporal knowledge graphs maintain facts and their historical validity. | Graph-based, LLM-driven architecture differs from EATMM's explicit deterministic policy rules and per-attribute authority registry. |
| Dash et al., Memory Poisoning (2026) | [2606.04329](https://arxiv.org/abs/2606.04329) | Studies memory write channels, structural vulnerabilities, attack categories, and MPBench. | Primarily analyzes attacks and vulnerabilities. Does not provide EATMM's specific combination of policy-source authority, evidence validation, and temporal policy resolution. |
| Pulipaka et al., Sleeper Memory Poisoning (2026) | [2605.15338](https://arxiv.org/abs/2605.15338) | Shows how poisoned memories can remain dormant and influence later agent interactions. | Concentrates on delayed attacks against persistent agent memory rather than policy-version management or a deterministic validation framework. |
| Ouyang & Hou, MemLineage (2026) | [2605.14421](https://arxiv.org/abs/2605.14421) | **Provenance-gated memory already exists.** Uses cryptographic provenance and a derivation DAG to track origins and block untrusted actions. | Focuses on cryptographic chain-of-custody and sensitive-action enforcement rather than policy validity intervals, per-attribute authority, or historical policy conflicts. |
| Chen et al., AgentPoison (2024) | [2407.12784](https://arxiv.org/abs/2407.12784) | Demonstrates how poisoned memory and knowledge bases manipulate LLM agent behavior. | Primarily proposes and evaluates an attack method rather than a general defense for validating, approving, and temporally resolving stored claims. |

## 2. Supplementary related work (7 additional verified papers)

| Work | arXiv | Area | Relevance to EATMM | Limitation (critical reading) |
|---|---|---|---|---|
| Chen et al., TimeQA (2021) | [2108.06314](https://arxiv.org/abs/2108.06314) | Temporal QA | Benchmarks time-evolving facts mined from Wikidata and linked to Wikipedia. | Static Wikipedia/Wikidata setting; no untrusted sources, authority registries, or transaction time (`known_at`). |
| Zhang & Choi, SituatedQA (2021) | [2109.06157](https://arxiv.org/abs/2109.06157) | Temporal QA | Shows answers depend on extra-linguistic context (time and location). | Open-domain QA without conflicting official documents, source trust gating, or quarantine/review. |
| Gao et al., ALCE (2023) | [2305.14627](https://arxiv.org/abs/2305.14627) | Evidence / Attribution | Benchmarks citation support and fluency in LLM outputs across ASQA, QAMPARI, and ELI5. | Evaluates post-hoc citation quality rather than write-time claim gating, authority checks, or bi-temporal validity. |
| Wu et al., LongMemEval (2024; ICLR 2025) | [2410.10813](https://arxiv.org/abs/2410.10813) | Agent memory benchmark | 500 questions testing extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention. | Personal chat history assumed authoritative; no competing/untrusted document sources or `known_at` cutoff. |
| Packer et al., MemGPT (2023) | [2310.08560](https://arxiv.org/abs/2310.08560) | Agent memory | OS-inspired memory hierarchy (working context vs archival storage) managed via tool calls. | Relies on LLM self-management without a deterministic write gate, authority registry, or bi-temporal conflict rules. |
| Xu et al., A-MEM (2025) | [2502.12110](https://arxiv.org/abs/2502.12110) | Agent memory | Zettelkasten-inspired dynamic memory network that links and retroactively evolves older memories. | Retroactive mutation of older memories can break `known_at` auditability and depends on LLM judgment. |
| Zou et al., PoisonedRAG (2024; USENIX Security 2025) | [2402.07867](https://arxiv.org/abs/2402.07867) | RAG security | Shows injecting a few crafted documents into a RAG corpus reliably forces attacker-chosen answers. | Focuses on retrieval corruption attacks rather than temporal validity or structured claim extraction. |

## 3. Detailed review of the 9 core papers

### 3.1 Retrieval-Augmented Generation (Lewis et al., 2020)
Combines a pre-trained sequence-to-sequence model (BART) with an external non-parametric dense vector index of Wikipedia retrieved via DPR (`RAG-Sequence` and `RAG-Token`).
- **Relevance:** Establishes the basic RAG architecture used as a baseline for EATMM.
- **Limitation:** Traditional RAG retrieves relevant passages without determining whether a source is authorized, whether a claim is still valid, or whether a stored claim should be approved before future use.
- **Link:** https://arxiv.org/abs/2005.11401

### 3.2 FEVER: Fact Extraction and Verification (Thorne et al., 2018)
Introduces 185,445 human-written claims classified as `Supported`, `Refuted`, or `NotEnoughInfo`, requiring retrieval of exact Wikipedia evidence sentences.
- **Relevance:** Motivates checking extracted claims against exact document evidence sentences and abstaining when unsupported.
- **Limitation:** Uses a static Wikipedia snapshot and does not address changing policy facts, source-authority levels, or historical validity.
- **Link:** https://arxiv.org/abs/1803.05355

### 3.3 RAGAS (Es et al., 2023)
Introduces an automated, reference-free evaluation framework for RAG using LLMs-as-judges to measure faithfulness, answer relevance, and context relevance/recall.
- **Relevance:** Useful background for separating retrieval quality from answer faithfulness.
- **Limitation:** Evaluates output quality via LLM estimates rather than independently verifying source authority or temporal correctness.
- **Link:** https://arxiv.org/abs/2309.15217

### 3.4 HippoRAG 2 (Gutiérrez et al., 2025)
Proposes a structured memory retrieval framework using knowledge graphs, passage nodes, online LLM triple filtering, and Personalized PageRank to improve factual, sense-making, and associative memory.
- **Relevance:** Shows how structured memory improves retrieval beyond plain vector RAG.
- **Limitation:** Focused on representation and multi-hop/associative retrieval rather than deterministic source-authority gating or bi-temporal conflict resolution.
- **Link:** https://arxiv.org/abs/2502.14802

### 3.5 Zep: A Temporal Knowledge Graph Architecture for Agent Memory (Rasmussen et al., 2025)
Uses Graphiti, a temporal knowledge graph tracking valid time and ingestion time, invalidating old facts instead of deleting them across episodic, semantic, and community subgraphs. Evaluated on DMR and LongMemEval.
- **Relevance:** Closest temporal prior work; shows bi-temporal agent memory already exists.
- **Limitation:** Graph-based, LLM-driven extraction and contradiction handling differ from EATMM's smaller, deterministic rule-based policy prototype with per-attribute authority.
- **Link:** https://arxiv.org/abs/2501.13956

### 3.6 From Untrusted Input to Trusted Memory (Dash et al., 2026)
Systematically studies memory poisoning in LLM agents, mapping four write channels, nine structural vulnerabilities, six attack classes, and the MPBench benchmark. Shows prompt-injection defenses fail to stop persistent memory poisoning.
- **Relevance:** Motivates validating claims at the memory **write gate** rather than relying only on prompt-level filters.
- **Limitation:** Primarily analyzes vulnerabilities and attacks rather than providing a deterministic write-validation and temporal-resolution system for versioned policy documents.
- **Link:** https://arxiv.org/abs/2606.04329

### 3.7 Hidden in Memory: Sleeper Memory Poisoning (Pulipaka et al., 2026)
Investigates delayed memory poisoning where malicious content embedded in external context is stored in persistent memory and remains dormant until retrieved in later sessions to steer agent actions.
- **Relevance:** Demonstrates why unverified stored information can remain dangerous even after the original input disappears.
- **Limitation:** Focuses on delayed attack mechanics rather than source-authority assessment, evidence validation, or temporal policy management.
- **Link:** https://arxiv.org/abs/2605.15338

### 3.8 MemLineage (Ouyang & Hou, 2026)
Uses Ed25519-signed memory entries in an RFC-6962-compliant Merkle log, an LLM-mediated weighted derivation DAG, max-of-strong-edges trust propagation, and a sensitive-action gate blocking tool calls grounded in untrusted ancestors.
- **Relevance:** Closest provenance prior work; shows cryptographic provenance-gated memory already exists.
- **Limitation:** Focuses on chain-of-custody and action enforcement rather than policy-level source authority per attribute, validity intervals, and historical policy conflicts.
- **Link:** https://arxiv.org/abs/2605.14421

### 3.9 AgentPoison (Chen et al., 2024)
Presents a backdoor attack against RAG-based LLM agents by injecting optimized poisoned demonstrations into long-term memory or external knowledge bases, triggering attacker-chosen actions without modifying model weights.
- **Relevance:** Shows why unverified external entries in similarity-based retrieval can hijack agent behavior.
- **Limitation:** Focuses on developing and evaluating poisoning attacks rather than building a memory-management system that validates evidence, checks authority, and preserves history.
- **Link:** https://arxiv.org/abs/2407.12784

## 4. What existing research already addresses

| Research area | Existing work | What it establishes |
|---|---|---|
| Retrieval-augmented generation | Lewis et al. (2020) | External document retrieval for LLM answers |
| Evidence verification & attribution | FEVER (2018), ALCE (2023) | Checking claims against supporting evidence sentences |
| RAG evaluation | RAGAS (2023) | Measuring retrieval and answer quality |
| Structured & agentic memory | HippoRAG 2 (2025), MemGPT (2023), A-MEM (2025) | Graph, hierarchical, and dynamic memory organization |
| Temporal QA & temporal memory | TimeQA (2021), SituatedQA (2021), LongMemEval (2024), Zep (2025) | Historical and bi-temporal knowledge management |
| Memory & RAG poisoning | AgentPoison (2024), PoisonedRAG (2024), Dash et al. (2026), Sleeper (2026) | Risks of untrusted information entering persistent memory |
| Provenance and lineage | MemLineage (2026) | Tracking information origin and derivation |

## 5. Research Gap

Existing research has made significant progress in retrieval-augmented generation, evidence-based claim verification, structured memory retrieval, temporal knowledge management, and memory-poisoning prevention.

However, these research directions address different aspects of reliable AI memory. FEVER focuses on evidence-based claim verification, while RAGAS evaluates retrieval and answer quality. HippoRAG 2 improves structured memory retrieval, and Zep demonstrates bitemporal knowledge management for LLM agents. MemLineage focuses on cryptographic provenance and lineage, while recent memory-poisoning studies demonstrate the risks of storing untrusted information.

Based on this literature, this project investigates a bounded combination of these concerns: sentence-level evidence support, per-attribute source-authority assessment, explicit replacement rules, and bitemporal validity management.

The proposed EATMM framework aims to implement these mechanisms using transparent deterministic rules and evaluate them against plain retrieval and metadata-aware baselines on versioned policy documents.

The research does not claim to introduce bitemporal memory or provenance gating. Instead, it evaluates whether this specific combination of mechanisms provides measurable benefits in a controlled policy-document setting.

## 6. What you can honestly claim
- **Not new:** bi-temporal memory (Zep), provenance gating (MemLineage).
- **Defensible:** a small, transparent prototype that combines per-attribute source authority, sentence-level evidence checks, explicit replacement, and validity time with deterministic rules, plus a controlled ablation study against fair baselines on versioned policy documents.
- Do not write "first" or "novel" without a proper review.

## 7. References
1. Lewis et al. (2020) — https://arxiv.org/abs/2005.11401
2. Thorne et al. (2018) — https://arxiv.org/abs/1803.05355
3. Es et al. (2023) — https://arxiv.org/abs/2309.15217
4. Gutiérrez et al. (2025) — https://arxiv.org/abs/2502.14802
5. Rasmussen et al. (2025) — https://arxiv.org/abs/2501.13956
6. Dash et al. (2026) — https://arxiv.org/abs/2606.04329
7. Pulipaka et al. (2026) — https://arxiv.org/abs/2605.15338
8. Ouyang & Hou (2026) — https://arxiv.org/abs/2605.14421
9. Chen et al. (2024) — https://arxiv.org/abs/2407.12784
10. Chen et al. (2021) — https://arxiv.org/abs/2108.06314
11. Zhang & Choi (2021) — https://arxiv.org/abs/2109.06157
12. Gao et al. (2023) — https://arxiv.org/abs/2305.14627
13. Wu et al. (2024; ICLR 2025) — https://arxiv.org/abs/2410.10813
14. Packer et al. (2023) — https://arxiv.org/abs/2310.08560
15. Xu et al. (2025) — https://arxiv.org/abs/2502.12110
16. Zou et al. (2024; USENIX Security 2025) — https://arxiv.org/abs/2402.07867
