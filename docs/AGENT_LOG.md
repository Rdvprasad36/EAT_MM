# Agent log

Written by tools/log_step.py. The starter kit was created before this log began.

## 2027-01-02 18:44 | T0
- Did: Read AGENTS.md and all docs/, ran unittest, dataset generation, and dev evaluation; inspected core code and results/dev_report.md
- Why: Baseline setup check before making any code changes
- Check: `python -m unittest` -> **PASS** (exit 0)
```
.......
----------------------------------------------------------------------
Ran 7 tests in 0.005s

OK
```

## 2027-01-02 19:01 | T2
- Did: Finalised research gap, RQs, objectives, hypotheses H1-H3, shared authority/temporal semantics (inclusive valid_to, recorded_at vs approved_at, human-approval override), and fair baselines (B1_bm25, B1_vector, B2, B3_tiebreak, B3_abstain, B4, EATMM) in docs/REQUIREMENTS.md; ticked T2 in docs/TASKS.md
- Why: Lock defensible research design and fair baseline rules before benchmark and implementation
- Files changed:
```
M docs/REQUIREMENTS.md
 M docs/TASKS.md
```
- Check: `python -m unittest` -> **PASS** (exit 0)
```
.......
----------------------------------------------------------------------
Ran 7 tests in 0.004s

OK
```

## 2027-01-02 19:06 | T1
- Did: Populated docs/LITERATURE.md with student-provided 9-paper core review, 7 verified supplementary papers (16 total), comparison table, research gap, and clean arXiv references
- Why: Support student's T1 literature review; left T1 checkbox unticked pending student reading verification and guide P1 gate approval
- Files changed:
```
M docs/LITERATURE.md
```
- Check: `python -m unittest` -> **PASS** (exit 0)
```
.......
----------------------------------------------------------------------
Ran 7 tests in 0.005s

OK
```
