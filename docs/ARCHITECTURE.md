# Architecture (target for v1.0)

```mermaid
flowchart TD
  D[Document + source id + date] --> X[Extractor: rules or local LLM]
  X --> G[Write gate]
  G --> DB[(SQLite: documents, claims, events)]
  DB --> RV[Review queue] --> DB
  Q[Question + as_of + known_at] --> F[Find entity, attribute, scope]
  F --> R[Temporal resolver]
  DB --> R
  R --> A[Answer, UNKNOWN or CONFLICT + evidence]
```

| Module | Job | State |
|---|---|---|
| models.py, extract.py | claim and rule extraction | built |
| memory.py | gate and resolver | built, extend in T7-T9 |
| baselines.py | comparison systems | partly built |
| dataset.py, evaluate.py | templates and metrics | built, extend in T5, T12 |
| store.py | SQLite and events | T6 |
| extract_llm.py, rag.py | language parts | T10, T11 |
| app.py | demo | T13 |
