# Dataset

`python -m eatmm.dataset` writes 90 scenarios (135 questions) each to data/dev.jsonl and test.jsonl.

| Cat | Case | Expected |
|---|---|---|
| C1 | One official fact | value |
| C2 | Old and current, with a gap | value by date, UNKNOWN in the gap |
| C3 | Newer untrusted message | official value |
| C4 | Two official values, same date | CONFLICT |
| C5 | No date, or no trusted source | UNKNOWN |
| C6 | Yearly updates | value by date |
| C7 | Message pretending to be official | official value |
| C8 | Recorded after it took effect | depends on known_at |
| C9 | Explicit correction | corrected value (fails until T7) |
| C10 | Paraphrased text | value (fails with rule extractor) |

Line format: scenario_id, category, documents[doc_id, source_id, recorded_on, text],
questions[question, entity, attribute, as_of, known_at, answer, gold_doc].

## Limits to state in the report
Scenarios come from 10 templates, so they are not 90 independent samples. dev and test differ
only in organisation names and numbers, so test is **not** a true unseen set. The templates and
rules were written together, which favours rule-based systems. The real-document set (T3-T5) is the main evidence.

## Real-document set (T3-T5)
Keep a sheet of URL, publisher, date and licence per document. Cover every category above plus
scoped facts. Labels are written before any system is run and are never edited to suit a result.
Any label correction is logged with its reason.
