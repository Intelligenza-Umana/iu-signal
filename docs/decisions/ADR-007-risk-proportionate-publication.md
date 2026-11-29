# ADR-007 — Risk-proportionate publication and uncertainty

- Status: Accepted (editorial product direction)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-005](ADR-005-event-and-claim-model.md), [ADR-006](ADR-006-optional-ai-and-human-authority.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
Relevant information may contain incomplete, conflicting or evolving evidence. A binary truth label can hide uncertainty; publishing every uncertain claim can cause avoidable harm.

## Alternatives
- A: Publish only adequately confirmed information.
- B: Permit uncertain information whenever uncertainty is explicitly disclosed and explained.
- C: Apply publication conditions proportionate to the nature of the claim, available evidence and potential consequences of misinformation.

## Decision
The founder selected C. Publication policy must account for evidence quality, uncertainty and potential harm. An uncertain claim may be reported as uncertain when the applicable policy permits it and an authorized human approves the specific content; disclosure alone is not sufficient for every risk level. High-risk or materially misleading content may require stronger evidence, additional review, revision or withholding. Human approval is always required; AI cannot authorize publication. Do not present an arbitrary numerical truth score as scientific certainty.

## Proposed vocabulary (not an approved taxonomy)
Supported, Partially supported, Unverified, Disputed, Refuted and Outdated were illustrative labels. Their definitions, transitions and applicability require separate design. Evidence assessment and temporal freshness may need distinct dimensions. Claim assessment must be separate from editorial workflow and publication eligibility: for example, a refuted claim may be accurately discussed in a debunking article without asserting it as fact.

## Consequences and open questions
Define risk criteria, evidence sufficiency, independent corroboration, uncertainty disclosures, review authority, exceptional cases and correction/retraction policies. Maintain traceability to evidence and the approved publication revision. The risk matrix, thresholds, required reviewer count, status model and technical implementation are not yet approved.

## Verification and follow-up
Propose acceptance cases for adequately supported claims, low-risk uncertainty explicitly disclosed, high-risk insufficient evidence withheld, conflicting evidence presented accurately, refuted claims discussed as refuted, and new evidence requiring reassessment. Test that summaries and headlines do not conceal material caveats and that AI cannot bypass publication policy. No runtime evidence exists.
