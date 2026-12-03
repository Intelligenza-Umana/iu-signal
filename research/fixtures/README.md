# Synthetic editorial evaluation fixture v1.0

This fixture addresses [issue #2](https://github.com/Intelligenza-Umana/iu-signal/issues/2) and Q1–Q4 in the [architecture research plan](../../docs/ARCHITECTURE_RESEARCH.md). All entities, dates, source reports and people are fictional. No live sources, personal data or credentials are included.

## Files
- [editorial-v1.json](editorial-v1.json): technology-neutral inputs, proposed expectations and a fixture-only policy overlay.
- [validate_fixture.py](validate_fixture.py): optional Python 3 standard-library data integrity check. This is not application code or a stack decision.

## Data dictionary
| Field | Meaning |
|---|---|
| event / article | Stable fictional event and editorial content IDs |
| sources / reports | Source identity and individual source text; report.derived_from links syndicated copies to the original |
| claims | Event-linked propositions; expected_assessment is an evaluation oracle, not input to an automated classifier |
| evidence | Claim/report link, relation and verbatim excerpt |
| actors | Synthetic account, person identity and proposed role; alias deliberately models a conflicting identity |
| revisions | Content snapshot, parent revision, editor, linked claims and evidence; REV-03/04 deliberately contain unsupported changes |
| proposed_test_policy | Explicitly provisional assumptions for a reproducible isolated trial |
| cases | Independent preconditions, abstract operation, expected outcome and rationale |

Identifiers are stable fixture labels, not database keys or API contracts. Relations and statuses are illustrative. CL-02 is deliberately disputed because two runs report different throughput under the stated protocol; neither observation establishes universal performance. CL-03 lacks actual energy measurements. The syndicated copy is not independent evidence. Do not feed expected_assessment or expected outcomes into a system under test.

## How to compare architectures
1. Pin candidate version, isolate it from live editorial publication and document configuration.
2. Map source records, evidence and revisions to the candidate model without changing their meaning. If representation requires a custom extension, document that.
3. Reset to each case's setup; execute the abstract action using candidate UI/API. For Q1-03, rejecting the conflicting assignment up front also satisfies the negative case. Record how person identity is represented; distinct accounts alone cannot prove independent humans.
4. Record case ID, actual outcome, evidence (commands, logs or screenshots), built-in/extension/custom/unverified, gaps and comparison limitations. For denied transitions, verify editorial state and applicable approval did not change.
5. For Q3-02, test independent minor-change confirmation, not permission to publish the modified revision. Final abbreviated publication authorization policy is unresolved. The fixture policy permits the original draft's explicitly qualified wording only for the isolated comparison.
6. For Q4, check source dependence, contradictory evidence and public wording without claiming a verified truth score. Keep unexecuted cases unverified.

No Q1–Q4 product test has been executed by creating these fixtures. Q5–Q7 are outside this fixture version. Simulated identities do not satisfy real publication staffing requirements.

## Fixture validation
From the repository root run `python3 research/fixtures/validate_fixture.py`. The checker validates fixture structure, cross-references, evidence excerpts and key scenario assumptions. It does not evaluate any candidate architecture or approve the proposed business rules.

Drafting was AI-assisted at the founder's request. Independent human review is requested before merging.
