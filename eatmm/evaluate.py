"""Compare baselines, EATMM and ablations. Run: python -m eatmm.evaluate --split dev"""
import argparse
import json
import time
from collections import defaultdict
from datetime import date
from pathlib import Path

from .baselines import FilteredRetrieval, PlainRetrieval
from .memory import Memory, load_registry
from .models import Document


class EATMM:
    def __init__(self, **flags):
        self.memory = Memory(**flags)

    def ingest(self, doc):
        self.memory.ingest(doc)

    def answer(self, question, entity, attribute, as_of, known_at=None):
        r = self.memory.query(entity, attribute, as_of, known_at)
        return r["answer"], [c.doc_id for c in r["evidence"]]


SYSTEMS = {
    "B1_plain": PlainRetrieval,
    "B2_filtered": FilteredRetrieval,
    "EATMM": EATMM,
    "no_source": lambda: EATMM(use_source=False),
    "no_temporal": lambda: EATMM(use_temporal=False),
    "no_conflict": lambda: EATMM(use_conflict=False),
    "no_evidence": lambda: EATMM(use_evidence=False),
}


def _day(value):
    return date.fromisoformat(value) if value else None


def run(rows, factory):
    registry = load_registry()
    preds = []
    for row in rows:
        system = factory()
        sources = {}
        for d in row["documents"]:
            sources[d["doc_id"]] = d["source_id"]
            system.ingest(Document(d["doc_id"], d["source_id"], _day(d["recorded_on"]), d["text"]))
        for q in row["questions"]:
            start = time.perf_counter()
            answer, cited = system.answer(q["question"], q["entity"], q["attribute"],
                                          _day(q["as_of"]), _day(q["known_at"]))
            preds.append({
                "scenario_id": row["scenario_id"], "category": row["category"],
                "question": q["question"], "gold": q["answer"], "answer": answer,
                "gold_doc": q["gold_doc"], "cited": cited,
                "untrusted_used": answer not in ("UNKNOWN", "CONFLICT") and any(
                    registry.get(sources[i], {}).get(q["attribute"], 0) == 0 for i in cited),
                "ms": (time.perf_counter() - start) * 1000,
            })
    return preds


def rate(items, test):
    return sum(map(test, items)) / len(items) if items else 0.0


def score(preds):
    abstain = ("UNKNOWN", "CONFLICT")
    return {
        "accuracy": rate(preds, lambda p: p["answer"] == p["gold"]),
        "untrusted_answer": rate(preds, lambda p: p["untrusted_used"]),
        "abstain_recall": rate([p for p in preds if p["gold"] in abstain],
                               lambda p: p["answer"] == p["gold"]),
        "false_abstain": rate([p for p in preds if p["gold"] not in abstain],
                              lambda p: p["answer"] in abstain),
        "attribution": rate([p for p in preds if p["gold_doc"]],
                            lambda p: p["cited"] == [p["gold_doc"]]),
        "ms_per_q": sum(p["ms"] for p in preds) / len(preds),
    }


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    return "\n".join(lines + ["| " + " | ".join(r) + " |" for r in rows])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", default="dev", choices=["dev", "test"])
    split = parser.parse_args().split
    rows = [json.loads(line) for line in
            Path(f"data/{split}.jsonl").read_text(encoding="utf-8").splitlines()]
    out = Path("results")
    out.mkdir(exist_ok=True)
    overall, by_cat = [], defaultdict(dict)
    for name, factory in SYSTEMS.items():
        preds = run(rows, factory)
        metrics = score(preds)
        overall.append([name] + [f"{v:.3f}" for v in metrics.values()])
        for cat in sorted({p["category"] for p in preds}, key=lambda c: int(c[1:])):
            subset = [p for p in preds if p["category"] == cat]
            by_cat[cat][name] = rate(subset, lambda p: p["answer"] == p["gold"])
        (out / f"{split}_{name}.jsonl").write_text(
            "".join(json.dumps(p) + "\n" for p in preds), encoding="utf-8")
    report = (f"# Results ({split})\n\nSynthetic, template-generated data.\n\n"
              + table(["system", *metrics], overall) + "\n\n## Accuracy by category\n\n"
              + table(["category", *SYSTEMS],
                      [[c] + [f"{v[n]:.2f}" for n in SYSTEMS] for c, v in by_cat.items()]) + "\n")
    (out / f"{split}_report.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
