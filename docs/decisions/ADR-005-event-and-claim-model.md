# ADR-005 — Event and claim information model

- Status: Accepted (conceptual product direction only)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-004](ADR-004-source-acquisition.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
Multiple source items may describe the same event while making different, overlapping or contradictory claims. An article-level summary alone cannot reliably expose which specific statements are supported by evidence.

## Alternatives
- A: Article-based: process each acquired article independently.
- B: Event-based: group source items about the same event and analyze them together.
- C: Event and claim-based: group source items by event and distinguish individual claims and the evidence relevant to each.

## Decision
The founder selected C. SIGNAL will group related source items into event candidates and distinguish individual claims from the events and evidence they concern. Source provenance must remain inspectable. A source may support, contradict or merely report a claim; source authorization does not establish claim accuracy. Grouping and claim extraction may be assisted by AI but are not proof of identity or truth. Publication remains subject to human editorial review.

## Rationale and implications
This model enables explicit reasoning about disagreements and uncertainty instead of treating a collection of articles as a single verified statement. It also introduces ambiguity in event matching, claim identity, source dependence and evidence assessment. Preserve the underlying sources when grouping, allow mistakes to be corrected, and avoid silently equating repetition with independent corroboration. Proposed labels from the illustrative example (confirmed, pending verification, unsupported) are not an approved status taxonomy.

## Open design questions
Define event boundaries, claim granularity and identity, provenance, independent evidence, duplicate handling, claim revisions and review states. Decide how non-event material such as research papers fits the model. The conceptual decision does not select a schema, clustering algorithm, AI provider or automatic confidence score.

## Verification and follow-up
Future synthetic acceptance cases should include related and unrelated items, conflicting claims within an event, syndicated copies, insufficient evidence and erroneous grouping corrected by a reviewer. Demonstrate that unsupported claims are not presented as established facts. Exact acceptance criteria remain to be agreed. No runtime evidence exists.
