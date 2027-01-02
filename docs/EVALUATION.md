# Evaluation

## Systems (same documents, model and prompt settings)
- B1 vector RAG + LLM.
- B2 latest-document-wins.
- B3 source and date filter.
- B4 RAG + LLM that is **given** source authority and dates in the prompt.
- EATMM, and EATMM without source, temporal, conflict, evidence or replacement checks.

B3 and B4 are strong on purpose. Beating only B1 would prove little.

## Two tracks
1. **Oracle claims:** your labelled claims go in, so only the memory policy is tested.
2. **End to end:** the extractor runs, so extraction errors count too.

## Data, reported separately
Synthetic templates (sanity check only) and the real-document test set (main result).

## Metrics
accuracy, untrusted_answer, abstain_recall, false_abstain, attribution, extraction precision and
recall, ingest and query time. Give per-category tables and 95% bootstrap intervals, resampling
by organisation because cases from one organisation are related.

## Honesty
State hypotheses before the test run. Report ties and losses. No tuning after seeing test scores.
