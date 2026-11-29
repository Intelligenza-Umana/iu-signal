# ADR-011 — Strict editorial state machine

- Status: Accepted (functional domain design direction)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option B
- Related: [ADR-007](ADR-007-risk-proportionate-publication.md), [ADR-008](ADR-008-separation-of-duties.md), [ADR-010](ADR-010-vertical-mvp.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Alternatives
- A: Linear editorial workflow progressing to publication or rejection.
- B: Strict state machine with explicit transitions, permissions, preconditions and decision records.
- C: Organization-configurable states and transitions.

## Decision
The founder selected B. The MVP must enforce an explicit editorial state machine in the backend. A transition is permitted only from an allowed current state, by an authorized actor, when applicable domain conditions and separation-of-duties requirements hold. Record the actor, transition, time and relevant decision rationale. AI and administrators cannot bypass these rules. Invalid or unauthorized transitions must not mutate editorial state. Configurable workflows are deferred, not approved for a later release.

## Proposed state vocabulary
The illustrative normal path is DRAFT, PENDING_REVIEW, IN_REVIEW, REVIEWED, AUTHORIZED, PUBLISHED. Alternative states discussed are CHANGES_REQUESTED, REJECTED, SUSPENDED and RETRACTED. These names and their exact transition graph remain proposals. Separate claim assessment from editorial lifecycle. The scope of state (content, revision, or separate related lifecycles), correction and retraction transitions, review assignment and approval invalidation require explicit domain design.

## Consequences
The design must address transaction atomicity, concurrent edits and decisions, stale approvals, retries and audit consistency. No client-side control may substitute for server-side enforcement. The choice does not require a state-machine library, event sourcing, database schema, specific framework or persistence mechanism. The detailed transition matrix must be reviewed before implementation.

## Proposed verification
Test valid paths, forbidden transitions, wrong-role and same-person attempts, missing review or authorization, concurrent or stale commands, retries, rejection and correction scenarios. Verify that publication cannot use an unapproved or materially changed revision and that simulated prototype publication remains isolated. Define exact invariants and acceptance criteria during domain design. No runtime evidence exists.
