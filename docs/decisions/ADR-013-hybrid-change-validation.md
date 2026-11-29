# ADR-013 — Hybrid validation of editorial changes

- Status: Accepted (functional policy direction)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-012](ADR-012-conditional-revisions.md), [ADR-006](ADR-006-optional-ai-and-human-authority.md), [ADR-008](ADR-008-separation-of-duties.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Alternatives
- A: The editor classifies their own changes.
- B: The editor proposes classification; an independent reviewer confirms it.
- C: Deterministic validation rules, optional AI assistance for semantic change detection, and mandatory independent human reviewer confirmation.

## Decision
The founder selected C. The software applies explicit rules to determine whether the minor-change path is eligible; optional AI may flag semantic changes and explain potential issues. An independent authorized reviewer must confirm classification. Neither editor self-certification nor AI output is sufficient. Preserve ADR-008 separation of duties and ADR-012 revision traceability. The manual path remains available without AI. Major changes require renewed independent review and publication authorization.

## Proposed safeguards and open questions
Use a conservative default: unclear meaning changes should enter full review. Changes in numbers, negation, evidence, uncertainty or conclusions may be semantically material even if the textual diff is small. Deterministic rules cannot establish semantic equivalence in general; an independent human assessment remains necessary. The exact minor-change allowlist, risk exceptions, decision records and whether abbreviated publication authorization is also required remain open. No algorithm, model, library or persistence scheme is selected.

## Proposed verification
Test harmless formatting, a single-word negation, changed numerical values, altered caveats, AI false negatives or unavailable AI, rejected classification, editor self-confirmation and stale concurrent revision changes. Verify that every carried-forward approval is traceable to a confirmed eligible change and that no path bypasses independent review. No runtime evidence exists.
