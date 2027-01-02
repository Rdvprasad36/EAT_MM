# Rules for the coding agent

You are helping a final-year student build EATMM as a one-time release (no updates later) on a CPU-only laptop
(Ryzen 5 5500U, 16 GB RAM, Windows).

## Read first
docs/REQUIREMENTS.md, docs/ARCHITECTURE.md, docs/DESIGN.md, docs/TASKS.md, docs/PLAN.md, docs/AGENT_LOG.md

## Work loop (one task at a time, in TASKS.md order)
1. Say which task you are doing, your plan (max 5 lines) and the files you will touch.
2. Make the smallest change that meets the task's acceptance check.
3. Run the check.
4. Log it: `python tools/log_step.py --task T2 --did "..." --why "..." --check "..."`
5. Commit: `git add -A` then `git commit -m "T2: ..."`
6. Tick the box in docs/TASKS.md, explain the change in simple words, and wait for "next".

## Never
- Invent results, citations, dataset sizes or features. Numbers come only from files in results/.
- Edit gold answers, delete tests or weaken a check to get a pass.
- Tune rules or prompts on data/test.jsonl or data/real_test.jsonl.
- Do a [YOU] task for the student, or write gold labels.
- Pass a phase gate in PLAN.md without the student's approval.
- Add a model call inside the gating or date logic.
- Edit docs/AGENT_LOG.md by hand. Log failures too.
- Add a framework (LangChain, LlamaIndex) or a database server (SQLite is fine).

## Code
Python 3.10+, standard library in the core, small functions, `encoding="utf-8"` on file access.
Optional packages are imported inside the function that uses them.

## When stuck
After two failed attempts, stop, log the failure and offer the simpler fallback from docs/PLAN.md.
