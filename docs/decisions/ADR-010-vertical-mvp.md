# ADR-010 — Incremental vertical MVP

- Status: Accepted (functional scope, not implementation design)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option B
- Related: [ADR-006](ADR-006-optional-ai-and-human-authority.md), [ADR-008](ADR-008-separation-of-duties.md), [ADR-009](ADR-009-parallel-prototype-and-community.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Alternatives
- A: Minimal manual workflow without external integrations.
- B: Vertical MVP covering source acquisition, evidence analysis, independent editorial review, optional AI assistance and demonstrative publication, delivered incrementally from A.
- C: Extended MVP including automatic source discovery, public API and advanced analysis.

## Decision
The founder selected B. First establish a manual, isolated end-to-end workflow: manually registered and human-authorized sources, event and claim management, evidence/provenance, separated roles, editorial review, risk-proportionate publication authorization and demonstrative publication. Then add RSS ingestion from approved feeds and one optional replaceable AI integration. Both manual and assisted paths retain the same human review gates. The prototype uses synthetic or permitted fixtures and is not authorization for real editorial publication.

Automatic source discovery, externally offered public APIs and advanced analytics are deferred beyond the MVP. The internal interface/API design remains open. This does not revoke the long-term hybrid source discovery direction of ADR-004.

## Proposed acceptance scenarios
- A permitted synthetic source and two overlapping reports produce an event candidate, traceable claims and evidence; a contradiction stays visible.
- Distinct simulated editor, reviewer and publisher identities exercise allowed and denied transitions. Missing or conflicting roles prevent publication.
- A draft can be approved or rejected under explicit uncertainty and risk policy; only an authorized revision reaches the isolated demonstration portal.
- RSS ingestion handles repeated items and source failures without losing provenance or bypassing source authorization.
- Manual completion works without AI credentials; AI suggestions can be corrected or rejected and provider failure cannot bypass review.
- Changes to material evidence trigger reassessment; correction history remains inspectable.

Exact business rules, feed selection, UI, data schema, technology stack, integration contracts, risk policy and staffing are still open. No runtime evidence exists. Real launch remains separately gated by ADR-009.
