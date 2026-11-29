# Candidate RSS sources for the initial technology and science prototype

- Status: exploratory comparison; no source is approved for ingestion.
- Reviewed: 2026-11-29.
- Scope: two public candidate feeds named in issue #3. This note records source evidence and open checks; it does not approve routine acquisition or article republication.

## Method and evidence limits

Reviewed the publishers’ RSS documentation, the two feed URLs, the related source-use guidance, and feed previews exposed by a web extraction service on 2026-11-29. The returned NASA preview was acquired on 2026-11-15 and the arXiv preview on 2026-11-28. These are snapshots, not a continuous poll or an archived raw HTTP response. The extraction service did not expose response headers, raw XML, item counts, or a reproducible parser result. Accordingly, an exact NASA item date, XML version, identifier field, and update interval remain unverified.

## Candidate comparison

| Candidate | Publisher and feed | Observed content and format | Identifiers, repeats and updates | Terms and attribution |
|---|---|---|---|---|
| NASA Technology | NASA; [Technology RSS feed](https://www.nasa.gov/technology/feed/). NASA’s [RSS directory](https://www.nasa.gov/rss-feeds/) describes feeds as headlines, summaries and links, and lists Technology as recent technology content published across the site. | The directory labels this an RSS feed. The fetched preview showed a NASA technology news release and linked NASA content. Exact XML version and response headers were not exposed. | The preview did not expose a stable GUID or enough raw fields to verify the ID strategy. NASA’s update cadence and retained item window are undocumented in the material reviewed. Repeated items across polls or overlapping topical feeds are plausible; compare canonical link first, then preserve title and publication date as supporting evidence. | No feed-specific terms were found. NASA’s [media guidelines](https://www.nasa.gov/multimedia/guidelines/index.html) cover media such as images and video, not a blanket license for article text. Retain attribution and canonical links; do not copy summaries or article text until text reuse terms are clarified. NASA also warns that third-party material on its site may have separate rights. |
| arXiv cs.AI | arXiv; [cs.AI RSS feed](https://rss.arxiv.org/rss/cs.AI). | Official [RSS documentation](https://info.arxiv.org/help/rss.html) states that RSS 2.0 and Atom feeds are available for active subject areas. It describes category feeds and says feeds update daily at midnight Eastern time. The fetched preview on 2026-11-28 contained paper titles, authors, abstract excerpts, links, and announcement types such as new, cross and replace. | The preview links to canonical arXiv abstract identifiers and shows versioned IDs such as arXiv:2611.33791v1. Treat identifier plus version as an item revision; cross-list announcements and later replacement versions can repeat a paper across feeds or fetches. Multi-category feeds are capped at 2,000 results. | arXiv asks API users to review its [API Terms of Use](https://info.arxiv.org/help/api/tou.html) and acknowledge arXiv data use with its suggested statement. Its [API guidance](https://info.arxiv.org/help/api) flags additional review for commercial projects. Terms and attribution obligations should be checked for the actual use and distribution model before approval. |

## Candidate handling observations

- Do not treat a feed entry, abstract, or NASA release as independently verified evidence. Source authorization and editorial review remain separate under [ADR-004](../decisions/ADR-004-source-acquisition.md) and [ADR-010](../decisions/ADR-010-vertical-mvp.md).
- Prefer stable publisher item identifiers and canonical links. If an entry has no stable identifier, keep it out of routine acquisition until an approved identity and duplicate policy exists; a title match alone is not reliable.
- Keep source item metadata, fetch time, source URL and canonical item link for provenance. Do not store full article text or paper PDFs as part of this candidate evaluation.
- Polling frequency, retention, retry limits, source revocation behavior, permitted metadata fields and source-specific attribution rules remain undecided.

## Proposed synthetic cases

These are evaluation inputs, not approved product rules:

1. The same item appears on two consecutive polls with an unchanged canonical URL and identifier: detect a repeated candidate without creating a second source item.
2. An item appears in two overlapping category feeds with a different feed URL but the same canonical article or arXiv ID: preserve both feed observations and link them to one duplicate candidate.
3. An item is missing its identifier or canonical link, or has an invalid publication timestamp: quarantine it for review rather than inventing a value.
4. A feed times out, returns an HTTP error, returns malformed XML, or exceeds the configured size limit: record the failure and retain previously acquired provenance; do not convert an outage into an empty successful poll.
5. An arXiv paper is cross-listed and later replaced by a newer version: preserve the announcement type and version history instead of silently overwriting the earlier observation.
6. A NASA-linked item contains third-party media or material with an explicit copyright notice: keep the metadata and source link only until rights are assessed.

## Assessment and next checks

Both feeds are plausible candidates for a narrowly scoped, human-authorized prototype: NASA Technology for institutional technology reporting, and arXiv cs.AI for research-paper metadata. arXiv publishes research preprints and category announcements; this is not evidence that a paper’s claims have been peer reviewed. NASA’s technology feed may include varied site content, and the extracted snapshot did not establish its precise scope or cadence.

Before any source is approved, capture dated raw RSS responses and headers from a permitted environment; verify item fields, stable IDs, redirects, cadence and duplicate behavior over repeated polls; review current source-specific terms and attribution; then record an authorized human decision. No crawler, source registration, article copying or runtime integration was performed for this issue.

## Sources

- [NASA RSS directory](https://www.nasa.gov/rss-feeds/) and [NASA Technology feed](https://www.nasa.gov/technology/feed/).
- [NASA media usage guidelines](https://www.nasa.gov/multimedia/guidelines/index.html). These are not a determination of article-text rights.
- [arXiv RSS documentation](https://info.arxiv.org/help/rss.html), [cs.AI RSS feed](https://rss.arxiv.org/rss/cs.AI), [API access guidance](https://info.arxiv.org/help/api), and [API Terms of Use](https://info.arxiv.org/help/api/tou.html).
- Source previews were retrieved through web extraction on 2026-11-29; the tool reported preview acquisition dates of 2026-11-15 for NASA and 2026-11-28 for arXiv. Raw feed bodies and headers were not retained.
