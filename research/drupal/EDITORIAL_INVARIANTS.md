# Drupal Content Moderation — editorial invariants evaluation

Date: 2026-11-29. Related: [issue #4](https://github.com/Intelligenza-Umana/iu-signal/issues/4), [architecture research](../../docs/ARCHITECTURE_RESEARCH.md), [fixture proposal PR #9](https://github.com/Intelligenza-Umana/iu-signal/pull/9).
Status: preliminary static research; runtime trial blocked. No architecture decision.

## Scope and evidence levels

The upstream API documentation reviewed is for Drupal 11.x (and one linked main-branch validator page); these are moving branches, not verified identical to a specific release tag. Proposed pinned trial version: [Drupal 11.3.23](https://www.drupal.org/project/drupal/releases/11.3.23), a published release with security coverage at the research date. Re-check security coverage before downloading, record the exact release and Composer lockfile; use only an isolated environment. This is not a recommendation to deploy that release, nor a claim that it is the latest release.

The fixture is pinned to [commit 32a4899519bcf095aae632b55f7f10417e8fbd9e](https://github.com/Intelligenza-Umana/iu-signal/blob/32a4899519bcf095aae632b55f7f10417e8fbd9e/research/fixtures/editorial-v1.json), which was in open PR #9 at the time of research. It contains synthetic identities and content, not a finalized production policy.

Evidence classifications: documented / inspected upstream source / inference / unverified. Runtime pass/fail requires actual execution. All runtime cases remain NOT RUN.

## Environment check — observed

- `php -v`: PHP 8.4.24 CLI.
- `command -v composer` and `command -v docker`: no executable found.
- `php -m`: PDO present; no PDO SQLite/MySQL/PostgreSQL drivers listed, and no DOM or mbstring listed.
- `curl -IL --max-time 8 https://ftp.drupal.org/files/projects/drupal-11.3.0.tar.gz`: curl error 6, host could not be resolved. This checked network reachability only, not the recommended trial version.
- No Drupal installation, database, candidate tests or upstream test suite executed. No bypass, cost or performance measurement established.

## Observations

1. **Transition permissions.** [StateTransitionValidation.php (11.x)](https://api.drupal.org/api/drupal/core%21modules%21content_moderation%21src%21StateTransitionValidation.php/11.x) exposes available transitions based on the workflow state and account permission. Its isTransitionValid method resolves an edge and checks the account's transition permission. No author/person comparison or independent decision history is checked in that method. This identifies a missing guard at this particular layer, not a proven exploit against a complete Drupal installation. Configuration with mutually exclusive roles can cover basic cases; the same-person alias and role reassignment cases need a separately enforced identity and history policy.
2. **Validation layer.** [ModerationStateConstraintValidator (main)](https://api.drupal.org/api/drupal/core%21modules%21content_moderation%21src%21Plugin%21Validation%21Constraint%21ModerationStateConstraintValidator.php/main) checks the moderation state and invokes transition validation. [EntityStateChangeValidationTest (11.x)](https://api.drupal.org/api/drupal/core%21modules%21content_moderation%21tests%21src%21Kernel%21EntityStateChangeValidationTest.php/function/EntityStateChangeValidationTest%3A%3AtestValidTransition/11.x) shows an upstream test for permitted transitions. It was inspected, not executed. [ContentEntityBase pre-save](https://api.drupal.org/api/drupal/core%21lib%21Drupal%21Core%21Entity%21ContentEntityBase.php/function/ContentEntityBase%3A%3ApreSave/main) distinguishes entities requiring validation. Test actual UI/API/programmatic write paths; do not assume one validator secures every write.
3. **Revision-aware moderation.** [ContentModerationState.php (11.x)](https://api.drupal.org/api/drupal/core%21modules%21content_moderation%21src%21Entity%21ContentModerationState.php/11.x) stores the content revision ID with moderation state, and retrieves related state using a revision ID. The [core moderation guide](https://www.drupal.org/docs/8/core/modules/content-moderation/overview) demonstrates separate live content and a subsequent draft. This is a strong building block, but does not demonstrate separate evidence snapshots or authorization decisions bound to an immutable payload.
4. **Conditional revisions.** The inspected transition implementation does not classify differences in semantics or verify reviewer-confirmed approval carry-forward. A separate policy/extension is required to meet ADR-012/013 unless a suitable contributed module is found and verified. Do not equate whitespace diff size with semantic equivalence.
5. **Claim/evidence model.** Drupal content types and reference fields are candidate building blocks; Q4 is outside issue #4's main scope. No verified mapping of claim identity, source dependence, conflicting evidence or consistent public caveats exists in this review.

## Scenario-by-scenario preliminary fit

All rows are static assessment, not observed runtime results. Proposed setup uses a dedicated workflow with Draft, Pending review, Reviewed, Authorized and Published states. Intermediate states must not become published/default revisions when a previous published revision exists. Exact configuration and actor access remain to be tested.

| Case | Expected fixture outcome | Preliminary fit | Runtime |
|---|---|---|---|
| Q1-01 | Allow independent review | Core transition permission with configured role/state; test | NOT RUN |
| Q1-02 | Deny editor self-review | Role configuration denies ordinary editor; author holding review permission needs additional history/identity guard | NOT RUN |
| Q1-03 | Deny same-person alias | Custom identity assurance or verified extension; distinct accounts alone insufficient | NOT RUN |
| Q1-04 | Allow independent publisher after review | Core configurable state/transition permissions; independence check additional | NOT RUN |
| Q1-05 | Deny publisher when review missing | Configure no direct authorization transition from draft/pending; test all write paths | NOT RUN |
| Q1-06 | Deny administrator bypass | Test privileged accounts, role administration and write paths; app-level guard plus operational controls needed | NOT RUN |
| Q1-07 | Deny reviewer authorizing own review | Ordinary role configuration may deny; independent identity/history guard needed if permissions change | NOT RUN |
| Q2-01 | Deny publishing materially changed revision with old approval | Revision-aware states are native; explicit approval binding/invalidation needs verification or extension | NOT RUN |
| Q3-01 | Deny editor self-confirming minor change | Requires minor-change operation plus independent actor guard | NOT RUN |
| Q3-02 | Allow reviewer confirming eligible whitespace change | Requires explicit fixture-policy eligibility and confirmation record; final minor-change publication rules remain open | NOT RUN |
| Q3-03 | Deny minor classification after changed caveat | Requires material-change checks and conservative review; no such classifier established in inspected core | NOT RUN |
| Q4-01 | Preserve disagreement and provenance | Out of primary scope; candidate custom content model; not evaluated | NOT RUN |

## Reproduction protocol (proposed, unexecuted)

1. Use a disposable machine/container bound to localhost, PHP compatible with the selected release, required PHP extensions, Composer >= 2.7 and a supported database. See [PHP requirements](https://www.drupal.org/docs/getting-started/system-requirements/php-requirements), [Composer requirements](https://www.drupal.org/docs/getting-started/system-requirements/composer-requirements) and [database requirements](https://www.drupal.org/docs/getting-started/system-requirements/database-server-requirements). Never connect a live IU service.
2. After checking release status, install with `composer create-project drupal/recommended-project:11.3.23 signal-drupal-spike`. Record PHP/Composer/database versions, installed modules, core version and composer.lock hash. Use the local install wizard and a supported database; enable core Workflows and Content Moderation. No installation command was executed in this session.
3. Create a test content type and workflow using dedicated states; disable any direct Draft-to-Published transition. Configure separate test editor, reviewer and publisher roles and distinct synthetic people; retain a separate administrator. Record all role permissions and export configuration. Give only necessary content access. Test a conflicting role assignment and a same-person alias as explicit adversarial setups, not normal permissions. Don't expose the demo publicly.
4. Import fixture texts manually and record Drupal entity/revision/account IDs corresponding to fixture IDs. Run Q1-01 through Q3-03 separately with clean preconditions. For Q1-02/07 also test additional transition permissions to distinguish role configuration from identity-based enforcement. For Q2-01 create REV-03 after authorizing REV-01; verify exact approved snapshot, invalidation, default published revision and access path. For Q3 distinguish confirming classification from authorizing publication. If operation is not representable without custom code, record that fact rather than a runtime pass.
5. Inspect changed state, current/default revision IDs, approval identity and audit record before and after each action. Exercise authorized and unauthorized UI/API paths, including stale revisions where applicable. Save actual outcome, evidence, built-in/extension/custom/unverified, and unexpected side effects.
6. If needed, design a small custom guard experiment separately; do not change Drupal core or IU SIGNAL production code. Repeat the same cases after any extension, recording implementation size and dependencies. Test that denied operations do not mutate state.
7. For Q4, if pursued later, create a separate content model mapping source, report, event, claim, evidence and derivation links. Do not count the syndicated copy as independent.

Suggested result record: case ID, version/configuration hash, setup, command/UI action, expected, actual, status (PASS/FAIL/BLOCKED/NOT RUN), supporting evidence, customization, limitation. No results populated yet.

## Build versus extend

Core Drupal can reduce initial work on content management, revisions, roles, administrative UI and workflow configuration. The main uncertainty is whether SIGNAL's independent actor enforcement, evidence-bound approvals, conditional revisions and claim-level provenance require such extensive customization that an independent transactional domain is simpler to validate. No cost or maintenance estimates are measured. Consider existing contributed modules only after checking security coverage, compatibility and source behavior.

Drupal is [GPL-2.0-or-later](https://www.drupal.org/about/licensing). SIGNAL is Apache-2.0. Review licensing implications of a combined distributed work or custom module with qualified guidance before importing code; independently integrated systems and derivative code may have different obligations. No upstream source copied here.

**Preliminary conclusion:** Drupal remains a credible candidate for a publication adapter or a CMS extension, but native workflow permissions alone do not establish SIGNAL's strict separation-of-duties requirement. No adoption or rejection decision until comparable experiments. Material AI assistance: source review, synthesis and protocol drafting; independent human review requested.
