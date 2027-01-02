# Requirements

## Problem
Retrieval can return information that is unsupported or no longer valid.
Trusted sources can be outdated, and recent messages can be false.

## Research questions
- RQ1: Does source and evidence gating reduce unsupported claims used in answers?
- RQ2: Does temporal validation improve choice of the fact valid on a requested date?
- RQ3: Does the combination beat a plain retriever and a strong source/date filter, and on which cases?

## Functional
- Ingest documents with source id and recording date.
- Extract entity, attribute, value, validity dates and evidence sentence.
- Accept, quarantine or reject each claim. Derive superseded and conflict at query time.
- Answer for any date, optionally "as known on" another date.
- Show evidence and why other claims were not used.

## Non-functional
Runs on CPU with 16 GB RAM, reproducible with a fixed seed, no paid service.

## Out of scope
Model training, multi-agent systems, user-feedback learning, guaranteeing truth,
authenticating who really sent a document (the source id is assumed correct).
