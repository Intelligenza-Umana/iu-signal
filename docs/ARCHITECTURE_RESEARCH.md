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
