# Verification strategy (proposal)

No application or runnable test suite exists. Use synthetic fixtures before connecting external data. For the agreed vertical slice, specify expected and actual results, commands, versions and limitations.

- Domain tests: normal, invalid, duplicate, contradictory and unknown cases as relevant.
- Integration tests: persistence, atomic transitions, retries, rollback and idempotency; authorize before reading or writing.
- AI boundary: malformed, unsupported, unavailable or adversarial input/output cannot bypass deterministic rules or human review.
- Workflow tests: unauthorized approval denied; rejected and pending items cannot be published or executed; changes to approved evidence require appropriate re-review.
- Accessibility: keyboard-only use, clear labels and focus, error messages, contrast and responsive behavior; test when UI exists.
- Security: threat model, dependency review, data minimization, secret handling and private reporting. High-risk changes need independent review before stable release.
- Performance: baseline representative data sizes and timings before targets are set.

Record actual evidence and gaps. No metrics, coverage or reliability are claimed yet.
