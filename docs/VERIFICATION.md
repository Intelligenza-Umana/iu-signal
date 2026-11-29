# Verification strategy (proposal)

No application or runnable test suite exists. Use synthetic fixtures before connecting external data. For the agreed vertical slice, specify expected and actual results, commands, versions and limitations.

- Domain tests: normal, invalid, duplicate, contradictory and unknown cases as relevant. For the event/claim model, propose fixtures for related and unrelated items, conflicting claims, syndicated copies, insufficient evidence and reviewer correction of erroneous grouping (ADR-005).
- Integration tests: persistence, atomic transitions, retries, rollback and idempotency; authorize before reading or writing.
- AI boundary: malformed, unsupported, unavailable or adversarial input/output cannot bypass deterministic rules or human review. Propose a manual end-to-end case without AI credentials, an assisted case, and provider timeout/failure cases with equivalent human publication gates (ADR-006).
- Workflow tests: unauthorized approval denied; rejected and pending items cannot be published or executed; changes to approved evidence require appropriate re-review. Propose strict separation-of-duties cases for cross-role actions, self-review, self-publication, missing participants, conflicting assignments and administrator bypass (ADR-008). Synthetic actors test authorization but do not prove independent real human review.
- State machine: propose transition-matrix tests covering permitted and forbidden edges, precondition and role failures, stale or concurrent decisions, retries and audit consistency. Invalid transitions must not alter editorial state (ADR-011).
- Revisions: propose tests for non-semantic corrections, material changes, ambiguous classifications, unauthorized approval carry-forward, stale approvals and concurrent edits. Verify traceability of published content to applicable authorization and reviewed evidence (ADR-012). Add independent classification confirmation, deterministic guard failures, semantic changes, AI false negatives/unavailability and editor self-confirmation cases (ADR-013).
- Editorial policy: propose cases for disclosed low-risk uncertainty, withholding high-risk unsupported claims, accurately reported disagreements and refuted claims, and changed evidence requiring reassessment. Check consistency of caveats across headlines and reading layers (ADR-007).
- Accessibility: keyboard-only use, clear labels and focus, error messages, contrast and responsive behavior; test when UI exists.
- Security: threat model, dependency review, data minimization, secret handling and private reporting. High-risk changes need independent review before stable release.
- Performance: baseline representative data sizes and timings before targets are set.

For the vertical MVP (ADR-010), first verify the manual workflow without AI credentials, then RSS duplicate handling, authorization and feed failures, and then one optional AI integration with equivalent publication gates. Exact acceptance criteria remain to be designed.

Keep isolated prototype evidence distinct from live editorial readiness (ADR-009). Test that synthetic actors and missing production roles cannot authorize real publication. Before live launch, review actual distinct role assignments, editorial policy and technical/security evidence; simulated accounts are not independent human approval.

Record actual evidence and gaps. No metrics, coverage or reliability are claimed yet.
