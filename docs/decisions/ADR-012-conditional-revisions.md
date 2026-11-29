# ADR-012 — Conditional revisions and approval validity

- Status: Accepted (functional policy direction)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-007](ADR-007-risk-proportionate-publication.md), [ADR-008](ADR-008-separation-of-duties.md), [ADR-011](ADR-011-editorial-state-machine.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Alternatives
- A: Mutable content with modification history.
- B: Immutable revisions, with every modification requiring a new full approval cycle.
- C: Conditional revisions: minor changes may preserve approval; substantial changes require a new revision and approval process.

## Decision
The founder selected C. Minor changes may retain existing approval when permitted by the editorial policy. Substantial changes must create a new revision and undergo renewed independent review and publication authorization. The distinction must be enforceable and auditable, not an unrestricted editor choice. This decision does not authorize bypassing separation of duties, risk policy or the state machine.

## Proposed safeguards (details subject to review)
Preserve the exact reviewed and published content and its evidence references in revision history, even when approval is carried forward. Record the change, original approval, policy basis and actor. Restrict minor changes to demonstrably non-semantic corrections; changed claims, material figures, evidence, uncertainty disclosures or conclusions should require renewed review. Ambiguous changes should default to full review. Decide who may classify and confirm minor changes and whether an independent abbreviated review or explicit publication authorization is required before making them public. AI must not decide approval validity. Never silently modify the record of what was actually reviewed.

## Open design questions
Define the minor/material change policy, revision identity and lifecycle, approval carry-forward and invalidation, authorized actors, risk restrictions, concurrent modifications and publication atomicity. No database or implementation mechanism selected. The proposed examples and safeguards are not a finalized permission matrix.

## Proposed verification
Test harmless formatting corrections, changes that alter meaning (including a changed number or negation), evidence changes, ambiguous classification, unauthorized carry-forward and concurrent edits. Verify traceability from each published version to its applicable authorization and reviewed evidence, and that material changes cannot retain stale approval. No runtime evidence exists.
