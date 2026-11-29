# ADR-009 — Parallel prototype development and community formation

- Status: Accepted (project initiation strategy)
- Date: 2026-11-29
- Decision owner: Founder, explicit confirmation of option C
- Related: [ADR-008](ADR-008-separation-of-duties.md), [bootstrap PR](https://github.com/Intelligenza-Umana/iu-signal/pull/1)

## Context
Strict separation of editorial duties requires distinct authorized people for real publication. The project is still in discovery; no staffing or operational readiness has been demonstrated.

## Alternatives
- A: Develop a private experimental prototype with simulated actors before seeking editorial participants.
- B: Form an editorial team before starting development.
- C: Develop and test the prototype while seeking willing collaborators for the distinct responsibilities, withholding real publication until the required conditions are met.

## Decision
The founder selected C. Technical discovery and prototype development may advance alongside voluntary community formation. Follow the agreed product requirements and review gates; this is not authorization to skip requirements or architecture review. Use synthetic fixtures and isolated non-public publication tests; simulated users may test authorization but cannot satisfy independent human approval for live content.

## Consequences
The production publication path stays closed until distinct authorized people are available, the editorial policy and role assignments are established, and the required technical, security and editorial checks have been reviewed. Do not substitute AI, multiple accounts of one person, administrator override or a reduced review standard for missing participants. Development participation does not automatically confer editorial authority. No volunteers are assumed, recruited or assigned by this decision. Recruitment channels, onboarding, competence criteria, availability expectations and exact readiness checks remain open.

## Verification and follow-up
Maintain separate milestones for a functional prototype and launch readiness. Verify missing-role behavior, independent authorization boundaries and isolation of simulated content from real publication. Agree the smallest useful vertical slice, then define the acceptance criteria. No implementation or runtime evidence exists.
