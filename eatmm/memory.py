"""EATMM: write-time gating and read-time temporal resolution. No model calls here."""
import json
from datetime import date
from pathlib import Path

from .extract import extract

REGISTRY_PATH = Path(__file__).resolve().parent.parent / "config" / "sources.json"


def load_registry(path=REGISTRY_PATH):
    return json.loads(Path(path).read_text(encoding="utf-8"))


class Memory:
    def __init__(self, registry=None, use_source=True, use_temporal=True,
                 use_conflict=True, use_evidence=True, extractor=extract):
        self.registry = load_registry() if registry is None else registry
        self.use_source = use_source
        self.use_temporal = use_temporal
        self.use_conflict = use_conflict
        self.use_evidence = use_evidence
        self.extractor = extractor
        self.claims = []

    # ---------- write path ----------
    def ingest(self, doc):
        for claim in self.extractor(doc):
            claim.status, claim.reason = self._gate(claim, doc)
            self.claims.append(claim)

    def _gate(self, c, doc):
        if self.use_evidence and (c.evidence not in doc.text or c.value not in c.evidence):
            return "rejected", "evidence does not support the value"
        if c.valid_from and c.valid_to and c.valid_to < c.valid_from:
            return "rejected", "invalid date interval"
        if self.use_source:
            c.authority = self.registry.get(c.source_id, {}).get(c.attribute, 0)
            if c.authority == 0:
                return "quarantined", "source has no authority for this subject"
        else:
            c.authority = 1
        if c.valid_from is None:
            return "quarantined", "no effective date"
        return "accepted", "passed all checks"

    # ---------- read path ----------
    def query(self, entity, attribute, as_of: date, known_at: date = None):
        known_at = known_at or date.max
        seen = [c for c in self.claims
                if c.entity == entity and c.attribute == attribute and c.recorded_on <= known_at]
        pool = [c for c in seen if c.status == "accepted"]
        held = [c for c in seen if c.status != "accepted"]
        current, superseded = self._current(pool, as_of)
        result = {"answer": "UNKNOWN", "evidence": [], "superseded": superseded, "held": held}
        if not current:
            return result
        values = {c.value for c in current}
        if len(values) > 1 and self.use_conflict:
            result.update(answer="CONFLICT", evidence=current)
            return result
        best = max(current, key=lambda c: c.recorded_on)
        result.update(answer=best.value, evidence=[best])
        return result

    def _current(self, pool, as_of):
        if not self.use_temporal:
            top = max((c.authority for c in pool), default=0)
            return [c for c in pool if c.authority == top], []
        current, superseded = [], []
        for c in sorted(pool, key=lambda c: (c.valid_from, c.authority, c.recorded_on)):
            if c.valid_from > as_of:
                continue
            if not current:
                current = [c]
                continue
            head = current[0]
            expired = head.valid_to is not None and head.valid_to < c.valid_from
            same_start = c.valid_from == head.valid_from
            if same_start and c.authority == head.authority:
                current.append(c)
            elif expired or c.authority >= head.authority:
                superseded += current
                current = [c]
        live = [c for c in current if c.valid_to is None or c.valid_to >= as_of]
        return live, superseded
