"""Rule-based claim extractor (offline starter). Task T4 adds an LLM extractor."""
import re
from datetime import date

from .models import Claim, Document

ATTRIBUTES = {
    "annual_leave": "annual leave allowance",
    "min_attendance": "minimum attendance requirement",
    "warranty": "warranty period",
}


def _date(match):
    return date.fromisoformat(match.group(1)) if match else None


def extract(doc: Document) -> list:
    claims = []
    start = _date(re.search(r"Effective from (\d{4}-\d{2}-\d{2})", doc.text))
    end = _date(re.search(r"until (\d{4}-\d{2}-\d{2})", doc.text))
    for sentence in re.split(r"(?<=\.)\s+", doc.text):
        for attribute, phrase in ATTRIBUTES.items():
            m = re.search(rf"{phrase} at (\w+) is (\d+)", sentence, re.I)
            if m:
                claims.append(Claim(m.group(1), attribute, m.group(2), start, end,
                                    doc.recorded_on, doc.doc_id, doc.source_id, sentence))
    return claims
