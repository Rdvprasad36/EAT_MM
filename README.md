# EATMM: Evidence-Aware Temporal Memory Management for Reliable LLM Agents

A memory layer that decides which claims from documents may be used, and which of them is valid on a given date.

## Run it (Windows, VS Code terminal, Python 3.10+)
```powershell
python -m unittest            # rule tests
python -m eatmm.cli           # demo
python -m eatmm.dataset       # build dev and test data
python -m eatmm.evaluate --split dev
```
The core needs no packages, GPU or internet.

## Optional extensions
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1    # if blocked: Set-ExecutionPolicy -Scope Process RemoteSigned
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements-full.txt
```
For a local LLM, install Ollama, then run `ollama pull qwen2.5:3b` (about 2 GB).

## Start here
1. `docs/PLAN.md`: phases, gates and definition of done.
2. `START_PROMPT.md`: paste into your VS Code agent.
3. `docs/AGENT_LOG.md`: what was done at each step.

## Status
Working: rule extractor, gating, temporal resolution, two baselines, four ablations, synthetic data, metrics.
Not yet built: SQLite store, replacement, scope, review, LLM extraction, vector RAG, UI, results (see `docs/TASKS.md`).
