# ADR-008 — Strict separation of duties

- Status: Accepted (functional authorization direction)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option B
- Related: [ADR-004](ADR-004-source-acquisition.md), [ADR-006](ADR-006-optional-ai-and-human-authority.md), [ADR-007](ADR-007-risk-proportionate-publication.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
Human review must be meaningful and independent. Editorial responsibilities and system administration require explicit authorization boundaries.

## Alternatives
- A: A single administrator handles all editorial operations.
- B: Strict separation: each distinct editorial responsibility requires a distinct role held by a different person.
- C: Granular, cumulative permissions with independent additional approval for high-risk content.

## Decision
The founder selected B. Editorial duties are strictly separated between different people, rather than combined in a single operator. Proposed role vocabulary: Reader, Contributor, Editor, Reviewer, Publisher and Administrator. In particular, drafting/editing, evidence review and publication authorization must not be performed by the same person in the same workflow. Administration must not grant an implicit bypass of editorial gates. Different accounts belonging to one individual do not satisfy independent human review.

Authorized source approval and content approval remain separate decisions. Exact role definitions, permission matrix, identity assurance and source approval assignments remain open. The decision does not require public readers to authenticate, nor does it yet define how every non-editorial action is assigned.

## Consequences
A single operator cannot complete a genuine production publication workflow alone. Missing required participants must leave content pending, not automatically approve it. A synthetic, non-public test environment may model separate actors to verify behavior, but simulated accounts do not constitute actual independent human approval. Before a live launch, enough distinct authorized people must be available to cover the required responsibilities. This has staffing, coordination and availability costs; no current staffing is assumed.

Risk-proportionate policies may impose stronger evidence or additional review without weakening this baseline.

## Verification and follow-up
Propose tests for permitted role actions, forbidden cross-role actions, self-review and self-publication rejection, missing participants, role assignment conflicts and administrator bypass attempts. Determine identity assurance limitations; technical account separation alone cannot prove distinct human identities. Agree exact roles, transitions, revocation and correction authority before implementation. No runtime evidence exists.
