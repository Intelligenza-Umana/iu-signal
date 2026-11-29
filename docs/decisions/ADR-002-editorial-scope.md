# ADR-002 — Extensible editorial scope

- Status: Accepted (product direction only)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-001](ADR-001-product-identity.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
SIGNAL combines a reusable editorial platform with IU's own public portal. Editorial coverage affects source policies, classification, review capacity and domain design.

## Alternatives
- A: Limit the product permanently to science, computing and technology.
- B: Launch a general-interest portal covering all categories.
- C: Keep the platform extensible across information categories, but initially restrict IU's public portal to scientific and technological content.

## Decision
The founder selected C. Initial IU coverage is science and technology, including computing, AI and cybersecurity as candidate subcategories. The exact taxonomy, first prototype topic, audience and source policies remain open. Broader coverage is a future possibility, not a launch commitment.

## Rationale and implications
The rationale proposed in discussion is to keep initial human editorial workload manageable without binding the underlying product to one subject forever. Separate editorial scope from generic ingestion, evidence and review concepts. Do not design a universal taxonomy, plugin architecture or multi-tenant infrastructure prematurely. No automatic publication or weakening of review requirements for additional topics.

## Verification and follow-up
Agree the first audience and narrow prototype topic; document permitted sources, category boundaries and handling of out-of-scope items. Future tests should demonstrate that content outside the configured initial editorial scope cannot enter the public publication path without an authorized policy change. No runtime evidence exists.
