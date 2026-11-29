# Roadmap

No deadlines or delivery promises. Each milestone needs human review before advancement.

| Milestone | Outcome | Status |
|---|---|---|
| M0 — Bootstrap | Scope, contribution guide, security and decision records | Consolidated in PR #1 |
| M1 — Requirements | Select users and problem, compare alternatives, agree use cases and non-goals | Open |
| M2 — Domain and design | Agree invariants, workflow, threat model, architecture and test plan | Not started |
| M3a — Manual vertical slice | Demonstrate the isolated manual workflow, evidence, separated roles and publication gates | Not started |
| M3b — RSS ingestion | Add approved-source RSS, duplicate and failure handling | Not started |
| M3c — Optional AI | Add one replaceable AI integration while preserving manual completion and review gates | Not started |
| M4 — Evaluation | Reproducible checks, accessibility, security, operational limits and feedback | Not started |
| M5 — Release decision | Human approval with evidence, install instructions and supported versions | Not started |
| M6 — Live editorial launch | Distinct authorized editorial participants, agreed policy and reviewed operational readiness | Not started |

M3a–M3c define the accepted vertical MVP scope ([ADR-010](decisions/ADR-010-vertical-mvp.md)); automatic source discovery, public external API and advanced analytics are deferred. This sequencing does not authorize implementation before prerequisite requirements and design review.

## Parallel community track
Per [ADR-009](decisions/ADR-009-parallel-prototype-and-community.md), seek voluntary collaborators during discovery and prototype development. Establish onboarding and role requirements before assigning editorial authority. No participants or launch dates are confirmed. A software prototype or release is not permission to publish real editorial content.

## Open research backlog

The initial research issues are [#2 — shared synthetic fixtures](https://github.com/Intelligenza-Umana/iu-signal/issues/2), [#3 — RSS source constraints](https://github.com/Intelligenza-Umana/iu-signal/issues/3), [#4 — Drupal evaluation](https://github.com/Intelligenza-Umana/iu-signal/issues/4), [#5 — Superdesk evaluation](https://github.com/Intelligenza-Umana/iu-signal/issues/5), [#6 — Meedan Check domain research](https://github.com/Intelligenza-Umana/iu-signal/issues/6) and [#7 — modular core RFC](https://github.com/Intelligenza-Umana/iu-signal/issues/7). GitHub issues are authoritative for live status. Findings remain proposals until reviewed.

## Candidate contribution tasks (not yet filed)
- Draft review acceptance and rejection scenarios.
- Propose keyboard-accessible review queue requirements.

Coordinate scope in issues and avoid duplicate work. Do not open implementation tasks before prerequisites are understood.
