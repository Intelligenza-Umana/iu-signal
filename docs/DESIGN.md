# Domain and architecture exploration

Status: open, no implementation contract.

Candidate domain vocabulary: SourceCandidate, SourceAuthorization, Source, SourceItem, EventCandidate, Claim, Evidence, AnalysisRun, EditorialReview, PublicationRevision. These are discussion terms, not approved entities, tables or classes.

Explore the relationships, ownership, identifiers, provenance, lifecycle transitions, authorization boundaries and business invariants before defining database tables. Separate proposed, approved and rejected states; design explicit error and correction paths. Consider a modular monolith versus alternatives; compare maintainability, operational cost, transactions and failure isolation. Candidate stack from brainstorming: Java/Spring Boot, PostgreSQL, Angular, REST/OpenAPI and Docker; none selected yet. AI integration should be replaceable if adopted.

Source discovery and routine ingestion must have separate authorization boundaries, consistent with [ADR-004](decisions/ADR-004-source-acquisition.md). Source approval must not bypass item-level editorial review. Exact state transitions and authorization models remain open.

Risks: Copyright and source terms; false claims; prompt injection in source text; personally identifiable data; reviewer bias; stale evidence; unauthorized publication. Treat external content as untrusted data and never as executable instructions.

Before implementation, document API inputs/errors, idempotency, concurrency, persistence migrations and rollback, accessibility, threat model, privacy and retention. Use [decision template](decisions/TEMPLATE.md) to record trade-offs and approval.
