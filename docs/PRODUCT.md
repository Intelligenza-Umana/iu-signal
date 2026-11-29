# Product brief

Status: product identity, initial editorial scope, multi-level audience, hybrid source acquisition, event/claim information model, optional AI, risk-proportionate publication, strict separation of duties, parallel prototype/community strategy, vertical MVP scope, strict editorial state machine, conditional revisions and hybrid change validation accepted; remaining detail proposed for founder and community review. This is not a complete requirements baseline.

## Product identity (accepted)
An independent, reusable editorial platform with IU's own public information portal as its first concrete implementation. See [ADR-001](decisions/ADR-001-product-identity.md).

## Editorial scope (accepted)
The platform is intended to support different information categories over time. IU's initial public portal covers scientific and technological information; computing, AI and cybersecurity are candidate subcategories. The exact taxonomy and first prototype topic remain open. See [ADR-002](decisions/ADR-002-editorial-scope.md).

## Problem
Readers and editorial teams need to assess information from multiple sources without treating automated summaries as verified facts.

## Audience (accepted)
The public portal serves readers with different levels of expertise, combining accessible explanations, technical depth and inspectable evidence. Proposed reading layers: Summary, Deep dive and Evidence. Editorial users include editors and researchers; precise personas and first prototype cohort remain open. See [ADR-003](decisions/ADR-003-audience-and-reading-levels.md).

## Source acquisition (accepted)
Routine acquisition uses human-authorized sources. Automated discovery may propose new sources, but they require independent human authorization before entering the ingestion pipeline. Source approval is not content approval. Candidate acquisition methods and detailed policies remain open. See [ADR-004](decisions/ADR-004-source-acquisition.md).

## Information model (accepted)
Group related source items by event and distinguish the individual claims and relevant evidence. Preserve provenance and disagreements; grouping and claim extraction do not constitute verification. The status vocabulary, grouping rules and evidence criteria remain open. See [ADR-005](decisions/ADR-005-event-and-claim-model.md).

## AI and human authority (accepted)
AI assistance is optional and replaceable; the core editorial workflow has a manual path without an AI provider. Deterministic software enforces rules, authorization and publication gates. AI suggestions remain untrusted until reviewed. Authorized human approval is required for publication regardless of AI use. See [ADR-006](decisions/ADR-006-optional-ai-and-human-authority.md).

## Publication and uncertainty (accepted)
Publication eligibility depends on the nature of the claim, available evidence and potential harm. Uncertainty must be disclosed where publication is permitted; disclosure alone does not justify every publication. Higher-risk claims may require stronger evidence or be withheld. Authorized human approval remains mandatory. Exact risk rules and assessment statuses are open. See [ADR-007](decisions/ADR-007-risk-proportionate-publication.md).

## Editorial authority (accepted)
Distinct editorial responsibilities are assigned to different people. Drafting/editing, evidence review and publication authorization cannot be combined in one operator. Missing required participants prevent publication; administrators and AI cannot bypass the editorial gates. Exact roles and permission rules remain open. See [ADR-008](decisions/ADR-008-separation-of-duties.md).

## Launch strategy (accepted)
Prototype development and voluntary community formation advance in parallel. Synthetic non-public testing may exercise the editorial roles, but real publication requires distinct authorized people and reviewed editorial and technical readiness. Development contributions do not automatically grant editorial roles. Exact staffing and launch criteria remain open. See [ADR-009](decisions/ADR-009-parallel-prototype-and-community.md).

## Proposed workflow
Acquire permitted source metadata → normalize and deduplicate → apply deterministic filters → group event candidates and identify claims manually or with assistance → analyze evidence manually or with AI assistance → independent human evidence review → separate human publication authorization or rejection → authorized publication → correct or retract with history.

The approved direction is deterministic software for enforceable rules, optional AI assistance where useful, and explicit human judgment before consequential editorial decisions. Human approval is not proof of truth or safety. No automatic approval if review is unavailable.

## Editorial lifecycle (accepted)
A strict state machine governs editorial transitions. Each transition requires an allowed current state, authorized actor and satisfied business conditions, with traceable decisions. Invalid transitions must not modify state. The exact states, transition graph and approval scope remain open. Configurable workflows are outside the MVP. See [ADR-011](decisions/ADR-011-editorial-state-machine.md).

## Content revisions (accepted)
Minor changes may preserve approval under an explicit editorial policy; substantial changes require a new revision and renewed independent review and publication authorization. Deterministic eligibility rules, optional AI semantic-change assistance and independent reviewer confirmation govern classification ([ADR-013](decisions/ADR-013-hybrid-change-validation.md)). Exact classification rules, publication authorization for minor changes and audit mechanism remain open. No bypass of editorial gates. See [ADR-012](decisions/ADR-012-conditional-revisions.md).

## Vertical MVP scope (accepted)
The first MVP includes a manual editorial workflow, event/claim and evidence management, separated roles, review, demonstrative publication, approved-source RSS ingestion and optional AI assistance. Deliver the manual workflow first, then add RSS and one replaceable AI integration. Automatic source discovery, externally offered public APIs and advanced analytics are deferred. Real publication remains separately gated. See [ADR-010](decisions/ADR-010-vertical-mvp.md).

## First vertical slice (proposed acceptance scenario)
A synthetic or appropriately licensed source set on one technical topic; ingest two overlapping reports, record their provenance, surface a contradiction, prepare a draft and require a distinct reviewer to review the draft and a separate authorized publisher to authorize publication or reject it. A synthetic test may exercise the roles without claiming real independent review.

## Example scenarios (proposed)
- Two feeds report the same event: preserve both source references and identify a duplicate candidate.
- Sources disagree: surface the disagreement and require review, not a fabricated consensus.
- AI is unavailable or cites an unsupported claim: hold or route to manual review; never bypass approval.
- An approved item is corrected: retain its previous revision and the reason for correction.

## Initial non-goals (proposed)
No general-purpose news coverage, autonomous publication, guaranteed truth, unauthorized scraping, or redistribution of third-party articles in the first experiment.

## Questions for the founder
- Which representative reader cohort and topic should the first prototype cover?
- Which specific sources and acquisition methods are permitted, and how should authorization, source terms, attribution and revocation be managed?
- What constitutes independent evidence, a duplicate, a contradiction or an acceptable editorial decision?
- How should the distinct roles and permissions be assigned, including source authorization, corrections, retractions and unavailable reviewers?
- Which information is public, retained, or deleted?

Validate user need and existing alternatives before expanding scope. Record answers as decisions; do not treat these examples as approved contracts.
