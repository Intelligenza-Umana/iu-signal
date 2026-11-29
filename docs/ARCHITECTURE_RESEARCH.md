# Architecture research — initial comparative survey

Status: exploratory research, not an accepted architecture decision. Reviewed 2026-11-29. Public documentation and repository descriptions only; no source-code audit, installation, benchmark, security audit or feature-parity claim.

## Existing systems

| Reference | Observed approach | Potential lesson for SIGNAL |
|---|---|---|
| [Superdesk repository](https://github.com/superdesk/superdesk), [enterprise overview](https://www.superdesk.org/index.php/products/enterprise), [3.6 engineering update](https://www.superdesk.org/news/superdesk-3-6-improving-performance-resilience-and-editorial-workflows) | API-oriented newsroom/CMS; MongoDB and Elasticsearch; asynchronous publishing work using Celery | Separate editorial and delivery interfaces; decouple slow processing; study editorial workflow. AGPL-3.0 source reuse needs separate license review. |
| [Meedan Check](https://github.com/meedan/check), [Check API](https://github.com/meedan/check-api), [web client](https://github.com/meedan/check-web) | Collaborative media annotation and fact-checking, API and web client with supporting services | Study evidence annotation, collaborative verification and separation of processing services. |
| [GDELT](https://gdeltproject.org/), [event detection research](https://blog.gdeltproject.org/revdet-robust-and-memory-efficient-event-detection-and-tracking-in-large-news-feeds/) | Global news monitoring with event data and knowledge graph; research on event detection and tracking | Separate source items from inferred events; evaluate grouping errors and preserve provenance. Do not equate event detection with verification. |
| [Media Cloud operational overview](https://vitals.mediacloud.org/) | News collection, source directory, archive/search, adaptive RSS and sitemap polling | Study ingestion scheduling, source health and deduplication. No need to replicate global-scale infrastructure. |
| [Drupal editorial workflow](https://www.drupal.org/docs/user_guide/en/planning-workflow.html), [content moderation](https://www.drupal.org/docs/8/core/modules/content-moderation/overview) | Revision tracking, workflow states and role-dependent transitions | Distinguish published version from pending revisions; inspect workflow and permission design. |
| [Knowledge-graph platform for newsrooms](https://doi.org/10.1016/j.compind.2020.103321) | Research on combining news data and processing in a flexible graph-oriented architecture, including event clustering | Explore graph-shaped evidence and event relationships; not sufficient reason to adopt a graph database. |

## Standards and patterns worth evaluating

- [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) and [PROV-O](https://www.w3.org/TR/prov-o/): entity, activity and agent provenance vocabulary. Candidate mapping to source items, evidence, editorial activities and responsible actors. No RDF implementation mandated.
- [Schema.org ClaimReview](https://schema.org/ClaimReview): candidate interoperability vocabulary for claim reviews, not the internal domain model or a truth guarantee.
- [Spring Modulith application events](https://docs.spring.io/spring-modulith/reference/events.html): candidate module boundaries and persistent publication registry if Spring is selected; evaluate in a spike.
- [Azure event-driven architecture guidance](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven): async processing can decouple work but eventual consistency and operational complexity need explicit handling.
- [AWS transactional outbox guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html): candidate reliable notification pattern when a committed state change must trigger asynchronous delivery; consumers need idempotency.

## Architecture alternatives (preliminary assessment, not measured)

| Alternative | Strengths | Costs / limitations | MVP hypothesis |
|---|---|---|---|
| Modular monolith | Single backend deployment and transaction boundary; explicit domain modules; lower operational overhead | Shared runtime; module boundaries must be enforced; scale is less granular | Leading candidate for initial manual workflow |
| Modular core with asynchronous workers | Isolates RSS/AI latency, retries and backpressure; retains transactional editorial core | Durable jobs, failure recovery, worker lifecycle and idempotency required | Evaluate when RSS/AI increments require it |
| Distributed microservices | Independent deployability and scaling by capability | Network failures, distributed consistency, observability and deployment costs | Defer unless measurable workload/team constraints justify |
| Event sourcing / CQRS | Historical reconstruction and specialized read projections | Replay, schema evolution, privacy/retention, projection consistency and operational overhead | Audit and revisions do not inherently require event sourcing; evaluate separately only if justified |
| Existing CMS extension | Reuses mature editorial/publication capabilities | Fit for claim/evidence model, strict independent roles, conditional revisions and license/integration needs unverified | Compare before committing to greenfield implementation |

Architecture styles and patterns can coexist: hexagonal boundaries, DDD, domain events and background jobs are not mutually exclusive deployment topologies.

## Candidate boundaries (proposal)

Sources and ingestion; event/claim/evidence; editorial and revisions; identity/authorization; publication; audit/provenance; optional AI adapter. The first manual slice should prove independent review and publication gates with no AI. The transactional core should own authorization and consistency; optional async jobs must not grant approvals. Candidate storage: relational database first, with search index or graph storage only if justified by actual queries and measured needs. Do not confuse news-domain events with software domain events.

## Next investigation

Compare existing solutions against the accepted ADRs using small reproducible examples; examine schemas, APIs, workflows, permission constraints, revision and evidence handling, maintenance and licensing. Define architecture quality scenarios (authorization correctness, revision integrity, source outages, retries, concurrent decisions, operational cost, accessibility), workload assumptions, and prototype acceptance criteria. Investigate whether extending existing software is preferable to a new platform. Produce a separate proposed architecture ADR with alternatives and trade-offs, seek human approval before implementation. No final stack selected.

## Follow-up — capability fit and build-versus-extend (2026-11-29)

Evidence levels: documented capability means publicly described behavior; code-level observation means a specific public implementation was identified; unknown means not demonstrated by the inspected sources, NOT unsupported. No software was installed or executed. No performance or cost measurements.

| Requirement | Closest documented reference | Remaining fit question |
|---|---|---|
| Source ingestion and authorization (ADR-004, ADR-010) | [Superdesk ingest](https://superdesk.readthedocs.io/en/latest/), [Media Cloud RSS fetcher](https://github.com/mediacloud/rss-fetcher), [Media Cloud source management](https://github.com/mediacloud/web-search) | Source authorization before routine polling, revocation during jobs, permitted data retention, retry/idempotency and provenance |
| Event/claim distinction (ADR-005) | [GDELT](https://gdeltproject.org/), [Meedan item/claim workflow](https://github.com/meedan/check/wiki/fact-checking-page) | Multiple independently assessed claims per event, contradictory evidence, syndicated-source dependence |
| Optional AI (ADR-006, ADR-013) | [Full Fact AI](https://fullfact.org/ai/), [Meedan Check services](https://github.com/meedan/check) | Complete manual path, replaceable provider, semantic-change detection as suggestion only |
| Risk-proportionate publication (ADR-007) | [Meedan item statuses](https://github.com/meedan/check/wiki/item-status) and newsroom moderation | Separate epistemic assessment, risk policy, editorial approval and public presentation; unknown whether a reference implements this combined policy |
| Strict independent roles and state transitions (ADR-008, ADR-011) | [Superdesk workflow](https://www.superdesk.org/news/how-to-superdesk-workflows), [Drupal CMS moderation](https://project.pages.drupalcode.org/drupal_cms/manage/moderation/) | Enforce different actors across each specific revision, not just possession of a permission; deny admin/AI bypass at application boundary |
| Conditional revisions (ADR-012, ADR-013) | Drupal moderation and [ModerationStateConstraintValidator implementation](https://api.drupal.org/api/drupal/core%21modules%21content_moderation%21src%21Plugin%21Validation%21Constraint%21ModerationStateConstraintValidator.php/main) | Preserve reviewed snapshots; independently confirm minor changes; material changes invalidate approval; explicit carry-forward policy |
| Provenance and audit | [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) | Map source/revision entities, acquisition/review activities, human/software agents, evidence derivation and policy versions without requiring RDF or graph storage |

### Specific observations

- [Superdesk's technical overview](https://www.superdesk.org/about) documents a Python REST backend, MongoDB, Elasticsearch, Celery and RabbitMQ; its newsroom workflow uses stages and roles. [Server repository](https://github.com/superdesk/superdesk) distinguishes server/client applications. This is a credible candidate for extension, not evidence that the strict role/claim requirements are already implemented.
- [Meedan Check's development environment](https://github.com/meedan/check) lists API, web, media extraction, similarity analysis, search and storage services in Compose. Its documented item model groups media associated with a claim and links it to a fact-check. This substantially overlaps the claim part of SIGNAL, but does not establish an event-centric editorial model or exact independent approval gates. Inspect the core [API repository](https://github.com/meedan/check-api).
- Drupal's public [transition validator code](https://api.drupal.org/api/drupal/core%21modules%21content_moderation%21src%21Plugin%21Validation%21Constraint%21ModerationStateConstraintValidator.php/main) identifies a dedicated validation component. Its role/transition support is real; cross-actor separation and minor-change semantics require verification/customization. Default editor/admin publication permissions must not be mistaken for SIGNAL's policy.
- [Media Cloud RSS fetcher](https://github.com/mediacloud/rss-fetcher) collects URLs from known feeds, produces a daily deduplicated output, and separates collection from search/indexing. Its scale is not a target for SIGNAL. The [legacy API spec](https://github.com/mediacloud/backend/blob/master/doc/api_2_0_spec/topics_api_2_0_spec.md) distinguishes source, feed and story; use as historical conceptual evidence, not proof of current schema.
- [Full Fact AI](https://fullfact.org/ai/) describes claim identification/matching to assist human fact-checkers; similar wording or embedding proximity is not proof of identical meaning or truth.

### Three implementation strategies to compare

1. **Extend existing editorial software (Drupal or Superdesk).** Reuse mature editorial UI, identity and workflow. Investigate plugin/extension points; potential deep customization for claims, separation of duties and conditional revision rules. Review exact component licenses, distribution and integration implications before importing code (SIGNAL currently Apache-2.0; Superdesk AGPL-3.0). Do not assume compatibility or incompatibility for every integration topology.
2. **Integrate an existing CMS as a publication adapter.** SIGNAL owns claims, evidence, approval state and audit. CMS receives only authorized immutable publication snapshots and must not expose or independently publish drafts. Reuses public presentation but creates delivery consistency and access-control risks. Test retries, retractions, destination permissions and stale updates.
3. **Independent modular backend and simple read-only portal.** Domain-centric relational storage, explicit module boundaries, guarded transitions in transactions, revision history and optional ingestion/AI adapters. Greater implementation responsibility, but control over domain invariants and license. Use ports/adapters selectively at external boundaries; [Spring Modulith module verification](https://docs.spring.io/spring-modulith/reference/verification.html) and [event registry](https://docs.spring.io/spring-modulith/reference/events.html) are candidates if Spring is chosen. Do not equate application event delivery with the editorial audit log.

Provisional hypothesis: option 3 fits the manual MVP if existing extensions need substantial changes to enforce the core invariant; option 2 may be useful for delivery later. This is a research hypothesis, not a founder-approved decision. Option 1 must be tested fairly. No quantified ranking until comparative trials.

### Reproducible evaluation plan (not executed)

Use the same synthetic scenario in each feasible candidate: two reports of one event, three claims (supported, disputed, insufficient evidence), one editor, a different reviewer, and a third publisher. Never use live credentials or publish real content.

| Scenario | Expected invariant / observed evidence to collect |
|---|---|
| Q1 independent review | Draft author cannot approve their own work even with additional permissions; unrelated authorized reviewer and publisher can progress; record attempts and exact permission configuration |
| Q2 revision binding | Approve revision 1, modify a numeric claim, attempt publication using old approval; reject; inspect revision IDs, logs and public read path |
| Q3 minor classification | Compare formatting-only change with negation or changed caveat; require independent confirmation for eligible carry-forward; ambiguous changes route to full review |
| Q4 contradictory evidence | Store competing sources against one claim without collapsing uncertainty; retain links and render consistent caveats |
| Q5 concurrent commands | Competing edit/approval and repeated publish; stale command fails or is retried safely, one valid outcome, no missing audit |
| Q6 dependency outage | Manual completion with AI unavailable; later RSS retries preserve provenance and avoid duplicates |
| Q7 public boundary | Pending, rejected and simulated content never accessible on real public endpoint; retraction and correction update approved presentation safely |

Record exact versions, configuration, commands, results, extensions needed, unresolved limitations, dependencies, license and operational burden. Distinguish built-in support, supported extension, custom implementation and unverified. For initial comparison prioritize Q1–Q4 with synthetic data; later evaluate Q5–Q7. Baseline workload assumptions and measurable performance targets still need agreement. Do not approve architecture or claim test results until evidence is collected.
