# ADR-006 — Optional, replaceable AI and human editorial authority

- Status: Accepted (functional product direction)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-004](ADR-004-source-acquisition.md), [ADR-005](ADR-005-event-and-claim-model.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
SIGNAL must retain meaningful operation when an AI provider is unavailable, unaffordable or replaced. Deterministic business rules and editorial authority must not depend on generated output.

## Alternatives
- A: AI is mandatory to complete the editorial workflow.
- B: AI has a marginal role; deterministic algorithms and manual work dominate.
- C: AI is optional, modular and replaceable, with a manual path through the editorial workflow.

## Decision
The founder selected C. Deterministic software owns enforceable rules, structural validation, permissions, workflow transitions and authorized publication. AI may suggest classification, grouping, claim extraction, evidence interpretation and draft content; its outputs are untrusted proposals. Authorized humans can inspect, correct, reject or manually perform these editorial operations. Human approval is required before publication, whether or not AI assistance was used. No AI output can grant permissions, authorize sources, approve content or bypass review.

## Consequences
Core editorial work must remain possible without a model provider, including a manual path to create or associate events, claims, evidence and drafts. AI failures must be explicit and must not silently trigger publication or lose editorial work. The exact provider interface, fallback UI, role model, cost controls and implementation order remain open. Provider independence is a design goal, not a claim that all models are interchangeable without evaluation.

## Verification and follow-up
Propose an end-to-end manual scenario with no AI credentials, an AI-assisted scenario, provider timeout/unavailability, malformed or unsupported model output and an attempt to bypass authorization or human review. Verify consistent publication gates in each path. The exact acceptance criteria and implementation remain to be agreed. No runtime evidence exists.
