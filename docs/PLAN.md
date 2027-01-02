# Plan: one release, done properly

Assumes about 6 weeks at 2-3 hours a day. Move the dates, not the order.
There is one final release (v1.0) and no updates after it.

| Phase | Week | Work | Gate: do not continue until |
|---|---|---|---|
| P0 Setup | 1 | run starter, understand code | you can explain the write gate |
| P1 Research | 1 | read related work, fix claim and questions | guide approves the gap |
| P2 Benchmark | 2 | real documents, hand-written cases, labels | test set is frozen and hashed |
| P3 Memory core | 3 | SQLite, replacement, scope, review, audit trail | all rule tests pass |
| P4 Language parts | 4 | LLM extraction, vector retrieval, baselines | extraction accuracy is measured |
| P5 Demo | 4 | Streamlit UI | a friend can use it without help |
| P6 Experiments | 5 | tune on dev, then one test run | results frozen |
| P7 Writing | 5-6 | report, slides, demo video | every number traces to results/ |
| P8 Release | 6 | clean-clone check, audit, tag v1.0 | Definition of done is met |

## Rules for a one-time project
- Design freezes at the end of P1; scope changes after that need a line in DECISIONS.md.
- The test set freezes at the end of P2. It is run once, in P6.
- Code freezes at the start of P7. Only proven bugs are fixed, followed by a rerun that the report states.
- Last 5 days are buffer. No new features.

## If you fall behind, cut in this order
UI polish, scoped facts, review screen, second model. Never cut the benchmark, baselines or audit.

## Definition of done
- A fresh clone on your laptop runs tests, evaluation and demo by following README.
- requirements-lock.txt, model names and versions, and random seeds are recorded.
- results/ is produced by one command and matches the report.
- Limitations are written down. Demo video and a zip backup exist offline.
