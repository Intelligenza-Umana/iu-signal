# Handoff — 2026-11-29

## Synthetic fixture contribution (pending review)
Founder authorized issue #2. Added research/fixtures/editorial-v1.json, README and optional Python standard-library integrity validator. Verified JSON roundtrip, 40 unique identifiers, cross-references, eight source excerpts, syndicated copy, same-person alias, whitespace-only change and 12 proposed scenarios Q1–Q4 with JavaScript checks before writing; fetched JSON back and verified parsing, case count and excerpt links. Python script itself not executed; no candidate system tested. Synthetic inputs and expected outcomes are not production schema or final policy. PR review required; no architecture selected. PR #8 remains separate.

Owner requested a documentation-first bootstrap. Initial main contained README and Apache-2.0 LICENSE; no application code. This proposed bootstrap defines product intent, candidate scenarios, design questions, contribution and review process. No stack, schema, public deployment or business rule beyond the human-review principle is approved here. No runtime tests apply. Review the bootstrap PR before treating it as merged; next step is founder-led requirements discussion. Do not describe this as a released product.

## Product decision 001
Founder explicitly selected option C: independent editorial platform plus IU public portal as the first implementation. Recorded ADR-001, updated README, product brief and decision index. Audience, coverage, architecture, tenancy and commercial model remain open. Next: decide initial editorial coverage. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 002
Founder selected C: extensible platform, initial IU portal restricted to science and technology. Recorded ADR-002 and aligned README, product brief and decision index. Initial audience, taxonomy, specific prototype topic, sources and implementation remain open. Next: identify the primary editorial audience/user need. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 003
Founder selected C: multi-level audience with accessible information, technical depth and inspectable evidence. Recorded ADR-003 and aligned README, product brief and decision index. Reading-layer interface, precise personas, first prototype topic, sources and implementation remain open. Next: decide source acquisition policy. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 004
Founder selected C: hybrid source acquisition, with automated source proposals and mandatory human authorization before routine ingestion. Source authorization does not approve content. Recorded ADR-004 and aligned product brief, design questions and decision index. Specific sources, discovery mechanism, authorization and revocation rules remain open. Next: define the unit of editorial analysis and publication. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 005
Founder selected C: event-based grouping with claim-level evidence. Recorded ADR-005 and aligned product brief, design, verification and decision index. Claim statuses, evidence criteria, grouping rules, schema and implementation remain open. Next: define responsibilities of deterministic processing, AI assistance and human review. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 006
Founder selected C: optional, modular and replaceable AI, with a manual editorial path and human authority. Recorded ADR-006 and aligned product brief, design, verification and decision index. Provider interface, fallback UX, cost controls, architecture and detailed permissions remain open. Next: define publication policy for incomplete or contradictory evidence. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 007
Founder selected C: risk-proportionate publication with explicit uncertainty and mandatory human approval. Recorded ADR-007 and aligned product brief, design, verification and decision index. Claim status taxonomy, evidence criteria, risk matrix and review thresholds remain open. Next: define editorial roles and approval authority. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 008
Founder selected B: strict separation of duties, with distinct roles held by different people. Recorded ADR-008 and aligned product brief, design, verification and decision index. Real publication cannot be completed by one operator; role matrix, identity assurance and staffing remain open. Next: decide initial prototype and staffing approach without weakening production gates. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 009
Founder selected C: parallel prototype development and voluntary community formation. Recorded ADR-009 and aligned product brief, roadmap, verification and decision index. Live publication remains gated on distinct authorized people and reviewed readiness. No collaborators assigned or contacted; staffing and launch criteria remain open. Next: choose the smallest end-to-end prototype scope. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 010
Founder selected B: incremental vertical MVP, starting with the manual workflow and adding approved-source RSS and optional AI integration. Recorded ADR-010 and aligned product brief, roadmap, verification and decision index. Automatic source discovery, public external API and advanced analytics deferred. Production publication remains separately gated. Next: define the concrete editorial workflow and state transitions. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 011
Founder selected B: strict editorial state machine with guarded, authorized, auditable transitions. Recorded ADR-011 and aligned product brief, design, verification and decision index. Exact state graph, revision scope, approval invalidation, concurrency and implementation remain open. Next: define revision and approval binding. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 012
Founder selected C: conditional revisions, with minor changes potentially retaining approval and substantial changes requiring renewed review and authorization. Recorded ADR-012 and aligned product brief, design, verification and decision index. Minor-change classification rules, authority, approval carry-forward and exact revision model remain open; conservative safeguards are proposals. Next: define who may authorize the minor-change path. Documentation-only; no runtime tests apply. PR #1 remains open.

## Product decision 013 and architecture survey
Founder selected C: deterministic eligibility rules, optional AI assistance and independent reviewer confirmation of change classification. Recorded ADR-013 and aligned product brief, design, verification and decision index. Exact minor-change policy and publication authorization remain open. Added ARCHITECTURE_RESEARCH.md: initial public documentation survey of newsroom, verification and ingestion systems, standards and architecture alternatives. No code audit, installation, benchmarks or architecture approval. Next: evaluate architectural alternatives against agreed requirements and realistic MVP workload; preserve independent review gates. Documentation-only; no runtime tests apply. PR #1 remains open.

## Comparative architecture follow-up — 2026-11-29
Extended ARCHITECTURE_RESEARCH.md with requirements fit against Superdesk, Drupal, Meedan Check, Media Cloud, Full Fact and GDELT; identified Drupal's public validator implementation and documented candidate patterns. Compared extending existing CMS, integrating a publication adapter and an independent modular core. Added Q1–Q7 reproducible evaluation proposals and candidate contribution tasks. No installations, source audit, execution, benchmarks or architecture approval; unknown capabilities are not absent features. Next: review scope and run isolated comparative spikes before a technical ADR. PR #1 remains open.

## Bootstrap consolidation — 2026-11-29
The founder authorized proceeding with consolidation and community research tasks. The bootstrap PR contains documentation only; the 13 accepted product decisions do not approve an architecture or production release. Checked the PR patch (31 paths before this entry), 83 added relative Markdown link targets, unchanged Apache-2.0 license blob, and review/status metadata: no unresolved local targets, no submitted external reviews or reported commit statuses. No application or runtime suite exists. External research links were not exhaustively audited. Next: consolidate through PR #1 and publish scoped research issues; do not treat research proposals as implementation approval.

## Research backlog established — 2026-11-29
PR #1 merged via squash into main at c8a937f1d2c40be9ecd39101a6e0b2971ba7f35b. Earlier entries record historical PR status. Issues #2–#7 created after a repository-wide duplicate check; #2 and #3 have good first issue, documentation and help wanted labels; #4–#7 have help wanted. No assignments, experiments or architecture approval. Updated roadmap links; next: collect evidence for Q1–Q4, then evaluate the proposed architecture RFC and remaining quality scenarios. No runtime tests apply.
