# ADR-001 — Product identity: editorial platform and public portal

- Status: Accepted (product direction only)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
SIGNAL should embody deterministic software processing, AI-assisted analysis and human editorial judgment. It should be a reusable software product, not merely a news site or an AI skill.

## Alternatives
- A: Public information portal only.
- B: Editorial information-processing platform only.
- C: Both: an independent editorial platform with IU's own public portal as its first concrete implementation.

## Decision and rationale
The founder selected C. The proposed rationale is that a real public portal provides a concrete use case while the platform can eventually be reused by other editorial teams and organizations.

## Consequences
The product must distinguish editorial operations from public presentation. Only human-approved content may be published. Future reuse is a design goal, not a commitment to multi-tenancy, separate deployments, a commercial license, a specific technology or a public API in the first version. The first implementation should validate one end-to-end workflow before generalizing.

## Verification and follow-up
Define primary audience and editorial coverage, source policy, reviewer responsibilities, publication boundaries and acceptance scenarios before implementation. Demonstrate a reviewed publication and rejection path in the first agreed slice. No runtime evidence exists yet. The founder's choice is accepted; the GitHub documentation remains subject to PR review.
