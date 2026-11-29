# ADR-004 — Hybrid source acquisition and human approval

- Status: Accepted (product direction only)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-002](ADR-002-editorial-scope.md), [ADR-003](ADR-003-audience-and-reading-levels.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
SIGNAL needs a sustainable way to acquire information and expand its source catalog without treating discovered websites or their claims as trustworthy by default.

## Alternatives
- A: Acquire only from manually selected and authorized sources, with no automated discovery.
- B: Autonomous discovery and acquisition from new sources.
- C: Acquire from authorized sources and allow automated discovery to propose new sources for human approval before they enter the acquisition pipeline.

## Decision
The founder selected C. Source discovery and source authorization are separate from routine information acquisition. A newly proposed source must be approved by an authorized human operator before routine ingestion. Approval authorizes acquisition within the agreed policy; it does not certify the accuracy of the source or any individual claim. Content still requires its independent editorial review before publication.

RSS, REST APIs, permitted scraping, manual submissions and documents are candidate acquisition methods, not approved integrations. The discovery mechanism, source assessment criteria, permissions, source terms, attribution, retention, revocation and scheduling remain to be designed.

## Rationale and implications
This model can expand source coverage without allowing automated discovery to bypass human control. Discovery may inspect only permitted information needed to evaluate a candidate. Treat external content and AI output as untrusted. Do not circumvent access controls or source restrictions. Proposed safeguards for later design: record approval rationale and provenance, suspend sources when permission or reliability changes, and prevent unapproved or suspended sources from routine ingestion.

## Verification and follow-up
Future acceptance scenarios should show an approved source being acquired, a proposed or rejected source being excluded from routine ingestion, and an item from an approved source being rejected during independent editorial review. Define exact policy and negative cases before implementation. No runtime evidence exists.
