"""Baselines. All systems share one extractor so that only the memory policy differs."""
import math
import re
from collections import Counter
from datetime import date

from .extract import extract
from .memory import load_registry


def _tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def bm25(query, texts, k1=1.5, b=0.75):
    docs = [Counter(_tokens(t)) for t in texts]
    avg = sum(sum(d.values()) for d in docs) / max(len(docs), 1)
    scores = []
    for d in docs:
        score = 0.0
        for term in set(_tokens(query)):
            df = sum(term in other for other in docs)
            if term in d:
                idf = math.log(1 + (len(docs) - df + 0.5) / (df + 0.5))
                score += idf * d[term] * (k1 + 1) / (d[term] + k1 * (1 - b + b * sum(d.values()) / avg))
        scores.append(score)
    return scores


class PlainRetrieval:
    """B1: the top-ranked passage wins. Offline stand-in for RAG (see task T3)."""
    def __init__(self):
        self.docs = []

    def ingest(self, doc):
        self.docs.append(doc)

    def answer(self, question, entity, attribute, as_of, known_at=None):
        if not self.docs:
            return "UNKNOWN", []
        scores = bm25(question, [d.text for d in self.docs])
        for _, i in sorted(((s, i) for i, s in enumerate(scores)), reverse=True):
            for c in extract(self.docs[i]):
                if c.entity == entity and c.attribute == attribute:
                    return c.value, [c.doc_id]
        return "UNKNOWN", []


class FilteredRetrieval:
    """B2: trusted sources only, valid on the date, latest effective date wins."""
    def __init__(self, registry=None):
        self.registry = load_registry() if registry is None else registry
        self.claims = []

    def ingest(self, doc):
        self.claims += extract(doc)

    def answer(self, question, entity, attribute, as_of, known_at=None):
        known_at = known_at or date.max
        ok = [c for c in self.claims
              if c.entity == entity and c.attribute == attribute
              and self.registry.get(c.source_id, {}).get(attribute, 0) > 0
              and c.valid_from and c.valid_from <= as_of
              and (c.valid_to is None or c.valid_to >= as_of)
              and c.recorded_on <= known_at]
        if not ok:
            return "UNKNOWN", []
        best = max(ok, key=lambda c: (c.valid_from, c.recorded_on))
        return best.value, [best.doc_id]
