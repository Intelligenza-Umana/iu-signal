# Domain and architecture exploration

Status: open, no implementation contract. See [comparative architecture research and evaluation plan](ARCHITECTURE_RESEARCH.md) for existing systems, patterns and architecture candidates; no architecture selected.

Candidate domain vocabulary: SourceCandidate, SourceAuthorization, Source, SourceItem, EventCandidate, Claim, Evidence, AnalysisRun, EditorialReview, PublicationRevision. These are discussion terms, not approved entities, tables or classes.

Explore the relationships, ownership, identifiers, provenance, lifecycle transitions, authorization boundaries and business invariants before defining database tables. Separate proposed, approved and rejected states; design explicit error and correction paths. Consider a modular monolith versus alternatives; compare maintainability, operational cost, transactions and failure isolation. Candidate stack from brainstorming: Java/Spring Boot, PostgreSQL, Angular, REST/OpenAPI and Docker; none selected yet. AI integration must be optional and replaceable, with a manual editorial path, as accepted in [ADR-006](decisions/ADR-006-optional-ai-and-human-authority.md). Provider contracts and adapters remain open. Deterministic authorization and workflow gates must not depend on model output.

Source discovery and routine ingestion must have separate authorization boundaries, consistent with [ADR-004](decisions/ADR-004-source-acquisition.md). Source approval must not bypass item-level editorial review. Exact state transitions and authorization models remain open.

The event/claim distinction is an accepted conceptual requirement ([ADR-005](decisions/ADR-005-event-and-claim-model.md)); entity cardinalities, evidence links, grouping and claim identity rules remain open. Preserve provenance and support correction of mistaken grouping. Do not count syndicated copies as independent evidence.

Risk-proportionate publication is an accepted product requirement ([ADR-007](decisions/ADR-007-risk-proportionate-publication.md)). Distinguish evidence assessment, editorial workflow and publication eligibility; exact status vocabulary, risk dimensions, rules and review thresholds remain open. No arbitrary truth percentage.

Strict separation of editorial duties is an accepted requirement ([ADR-008](decisions/ADR-008-separation-of-duties.md)). Drafting, review and publication authorization must be performed by distinct people; account separation alone does not prove distinct identities. Design role assignment, workflow authorization and prevention of administrator bypass. Missing required participants block real publication. Exact permission matrix and identity assurance remain open.

A strict editorial state machine is accepted ([ADR-011](decisions/ADR-011-editorial-state-machine.md)). Enforce transition guards, permissions and separation of duties on the backend, with atomic state changes and traceable decisions. Design the precise state graph, revision/approval scope, concurrency controls and rejection/correction paths before implementation. No library or persistence design selected.

Conditional revisions are accepted ([ADR-012](decisions/ADR-012-conditional-revisions.md)). Design explicit minor/material change classification, traceable approval carry-forward, invalidation of material changes and preservation of reviewed content history. Deterministic eligibility rules, optional AI and independent reviewer confirmation are accepted ([ADR-013](decisions/ADR-013-hybrid-change-validation.md)); exact criteria, revision model, risk restrictions and abbreviated publication authorization remain open.

Risks: Copyright and source terms; false claims; prompt injection in source text; personally identifiable data; reviewer bias; stale evidence; unauthorized publication. Treat external content as untrusted data and never as executable instructions.

Before implementation, document API inputs/errors, idempotency, concurrency, persistence migrations and rollback, accessibility, threat model, privacy and retention. Use [decision template](decisions/TEMPLATE.md) to record trade-offs and approval.
