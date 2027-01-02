# Tasks (do in order; [YOU] means the student, not the agent)

## P0 Setup
- [x] T0 Run tests, dataset, evaluation and explain the code. Check: `python -m unittest`

## P1 Research
- [ ] T1 [YOU] Read at least 15 related works, fill LITERATURE.md. Agent may help find and summarise;
  every citation must be opened and verified by you.
- [x] T2 Finalise questions and hypotheses in REQUIREMENTS.md. Get the guide's approval.

## P2 Benchmark (before changing the method)
- [ ] T3 [YOU] Collect at least 30 real public documents with old and new versions (academic rules,
  fee or attendance circulars, product warranties). Record URL, date and licence. No private data.
- [ ] T4 [YOU] Write 120 cases from them and from your own scenarios, split 40 dev / 80 test.
  Split by organisation. Decide gold answers before running any system.
- [ ] T5 [YOU + one classmate] The classmate labels 30 test cases independently. Record agreement
  and how disagreements were settled. Add loaders for `data/real_dev.jsonl`, `data/real_test.jsonl`,
  then write the SHA-256 of the test file in DECISIONS.md. Check: `python -m unittest`

## P3 Memory core (tests first)
- [ ] T6 SQLite store with an append-only event log of every decision. Check: restart keeps claims.
- [ ] T7 Explicit replacement: "This notice replaces <doc_id>", honoured only from an accepted claim
  of equal or higher authority. Include an attack test from email.
- [ ] T8 Scope (for example all, interns): different scopes never conflict or supersede each other.
- [ ] T9 Review queue: a named reviewer approves or rejects quarantined claims, with a reason and
  timestamp. Queries with an earlier known_at must not change.
  Check for T7-T9: `python -m unittest`

## P4 Language parts
- [ ] T10 LLM extractor with Ollama, strict JSON, evidence sentence, number and date normalising,
  disk cache. Measure field-level precision and recall against your labels.
- [ ] T11 Vector retrieval (all-MiniLM-L6-v2, FAISS) and baselines B1-B4 from EVALUATION.md.
- [ ] T12 Experiment runner: one command, saved config, bootstrap confidence intervals.

## P5 Demo
- [ ] T13 Streamlit: upload, ask by date, timeline of a fact, evidence, review queue.

## P6 Experiments
- [ ] T14 Tune on dev only, freeze code, commit, then run test once.
- [ ] T15 Robustness: wrong or missing source metadata and dates. Error analysis of every test failure.

## P7-P8 Finish
- [ ] T16 [YOU, agent assists] Report, slides, demo video.
- [ ] T17 Lock versions (`pip freeze > requirements-lock.txt`), fresh-clone test, audit, tag v1.0.
