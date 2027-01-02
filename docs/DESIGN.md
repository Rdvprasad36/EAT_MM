# Design (target for v1.0)

## Claim
entity, attribute, scope, value, valid_from, valid_to, recorded_on, doc_id, source_id,
evidence, replaces, authority, status, reason.

## Write gate, in order
1. Evidence sentence not in the document, or does not support the value: **rejected**.
2. Invalid date interval: **rejected**.
3. Source has no authority for the attribute: **quarantined**.
4. No effective date: **quarantined**.
5. Otherwise **accepted**.

## Read-time resolution (same entity, attribute and scope)
- Use claims accepted as of known_at and started on or before as_of.
- Explicit replacement by equal or higher authority removes the replaced claim.
- A later claim supersedes if authority is equal or higher, or the earlier one had expired.
- Same start and authority, different values: **CONFLICT**. Expired: **UNKNOWN**.

## Storage
SQLite tables: documents, claims, events. Events are append-only: gate decisions and reviews.
Supersession and conflict are computed at query time, never written over claims.

## Human review
Quarantined claims can be approved or rejected by a named reviewer. Approval is an event with its
own timestamp, so "what did we believe then" stays correct. It cannot invent a missing date silently:
the reviewer enters it and it is marked reviewer-supplied.

## Language model boundary
The model extracts claims and may word the final answer. It never decides status, dates or conflicts.

## Not included
Authenticating senders, learning authority automatically, multi-value or multi-hop facts.
A false statement from an authorised source is still accepted.
