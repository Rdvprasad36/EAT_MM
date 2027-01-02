"""Data model shared by all systems."""
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass(frozen=True)
class Document:
    doc_id: str
    source_id: str     # set by the ingestion channel, never read from the text
    recorded_on: date  # transaction time
    text: str


@dataclass
class Claim:
    entity: str
    attribute: str
    value: str
    valid_from: Optional[date]  # valid time
    valid_to: Optional[date]
    recorded_on: date
    doc_id: str
    source_id: str
    evidence: str               # sentence copied from the document
    authority: int = 0
    status: str = "new"         # accepted | quarantined | rejected
    reason: str = ""
