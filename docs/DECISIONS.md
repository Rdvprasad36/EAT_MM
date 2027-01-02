# Decisions

| # | Decision | Reason |
|---|---|---|
| 1 | Rules for gating and dates, LLM only for language | testable and reproducible |
| 2 | Supersession derived at query time | keeps history, order independent |
| 3 | Source id from ingestion channel | text cannot grant itself authority |
| 4 | Standard-library core | runs at once on a CPU laptop |
| 5 | Strong baselines | a weak baseline would prove nothing |
| 6 | SQLite with append-only events | memory persists and decisions can be audited |
| 7 | Human review of quarantine | otherwise quarantine is only rejection |
| 8 | Scope field | avoids false conflicts between groups |
| 9 | Real-document test set, frozen before method changes | templates favour the rules |
