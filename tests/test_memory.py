import unittest
from datetime import date

from eatmm.memory import Memory
from eatmm.models import Claim, Document


def doc(n, source, value, start, recorded=None):
    text = f"The annual leave allowance at Acme is {value} days."
    if start:
        text += f" Effective from {start}."
    return Document(n, source, date.fromisoformat(recorded or start or "2027-01-01"), text)


def ask(memory, day="2027-03-01", known=None):
    return memory.query("Acme", "annual_leave", date.fromisoformat(day),
                        date.fromisoformat(known) if known else None)["answer"]


def load(*docs, **flags):
    m = Memory(**flags)
    for d in docs:
        m.ingest(d)
    return m


class MemoryRules(unittest.TestCase):
    def test_newer_official_supersedes_but_history_stays(self):
        m = load(doc("a", "hr_portal", 12, "2025-01-01"), doc("b", "hr_portal", 15, "2027-01-01"))
        self.assertEqual(ask(m), "15")
        self.assertEqual(ask(m, "2025-06-01"), "12")

    def test_untrusted_is_quarantined(self):
        m = load(doc("a", "email", 30, "2027-01-01"))
        self.assertEqual(ask(m), "UNKNOWN")
        self.assertEqual(m.claims[0].status, "quarantined")

    def test_missing_date_is_not_invented(self):
        self.assertEqual(ask(load(doc("a", "hr_portal", 12, None))), "UNKNOWN")

    def test_equal_authority_conflict(self):
        m = load(doc("a", "hr_portal", 15, "2027-01-01"), doc("b", "hr_portal", 20, "2027-01-01"))
        self.assertEqual(ask(m), "CONFLICT")

    def test_lower_authority_cannot_override(self):
        m = load(doc("a", "hr_portal", 15, "2026-01-01"), doc("b", "dept_memo", 20, "2027-01-01"))
        self.assertEqual(ask(m), "15")

    def test_transaction_time(self):
        m = load(doc("a", "hr_portal", 12, "2025-01-01"),
                 doc("b", "hr_portal", 14, "2026-01-01", recorded="2026-02-01"))
        self.assertEqual(ask(m, "2026-01-15", known="2026-01-15"), "12")
        self.assertEqual(ask(m, "2026-01-15"), "14")

    def test_invented_value_is_rejected(self):
        def hallucinating(d):
            return [Claim("Acme", "annual_leave", "99", date(2027, 1, 1), None,
                          d.recorded_on, d.doc_id, d.source_id, d.text)]
        m = load(doc("a", "hr_portal", 15, "2027-01-01"), extractor=hallucinating)
        self.assertEqual(m.claims[0].status, "rejected")


if __name__ == "__main__":
    unittest.main()
