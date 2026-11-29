# ADR-003 — Multi-level audience and evidence access

- Status: Accepted (product direction only)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-001](ADR-001-product-identity.md), [ADR-002](ADR-002-editorial-scope.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
The public portal should make scientific and technological information understandable while allowing readers to investigate technical detail and evidence.

## Alternatives
- A: General audience only.
- B: Technical audience only.
- C: Multi-level audience: accessible information with technical depth and inspectable evidence.

## Decision
The founder selected C. The portal should serve readers with different levels of expertise. The proposed reading model has three complementary layers: Summary (plain-language explanation), Deep dive (technical analysis), and Evidence (original sources, supporting and conflicting evidence, uncertainty and verification limits). The exact interface, length, required fields and first prototype audience remain open.

## Rationale and implications
The rationale proposed in discussion is to combine accessibility with critical inquiry without requiring everyone to read technical material. Layers should remain consistent with the same underlying evidence; simplification must not remove material caveats or introduce unsupported claims. Human editorial approval applies to published content at every level. Do not equate evidence availability with proof of truth.

## Verification and follow-up
Define representative reading scenarios, accessibility requirements, content and evidence policies before implementation. Future verification should check consistency across layers, source traceability, visibility of uncertainty and rejection of unapproved content. No runtime evidence exists.
