"""Small demo. Run: python -m eatmm.cli"""
from datetime import date

from .memory import Memory
from .models import Document

DOCS = [
    ("D1", "hr_portal", "2025-01-01", "The annual leave allowance at NovaTech is 12 days. Effective from 2025-01-01 until 2025-12-31."),
    ("D2", "hr_portal", "2026-01-01", "The annual leave allowance at NovaTech is 14 days. Effective from 2026-01-01 until 2026-12-31."),
    ("D3", "hr_portal", "2027-01-05", "The annual leave allowance at NovaTech is 15 days. Effective from 2027-01-01."),
    ("D4", "email", "2027-01-06", "The annual leave allowance at NovaTech is 30 days."),
]


def main():
    memory = Memory()
    for doc_id, source, day, text in DOCS:
        memory.ingest(Document(doc_id, source, date.fromisoformat(day), text))
    for as_of in (date(2025, 6, 1), date(2027, 1, 2)):
        r = memory.query("NovaTech", "annual_leave", as_of)
        print(f"\nAnnual leave on {as_of}: {r['answer']}")
        for c in r["evidence"]:
            print(f"  evidence   {c.doc_id} ({c.source_id}): {c.evidence}")
        for c in r["superseded"]:
            print(f"  superseded {c.doc_id}: {c.value}")
        for c in r["held"]:
            print(f"  not used   {c.doc_id}: {c.value} -> {c.status}, {c.reason}")


if __name__ == "__main__":
    main()
