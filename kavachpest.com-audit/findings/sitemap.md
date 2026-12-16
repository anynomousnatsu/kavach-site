# Sitemap validation report

Target: https://kavachpest.com/ · Audit date: 2026-10-21 (Asia/Katmandu)

**Sitemap measured-check score: 100/100.** The declared sitemap works and covers every canonical HTML page observed in the live crawl. Date accuracy beyond available release history and actual Google processing are unverified and excluded from the score.

Discovery found `Sitemap: https://kavachpest.com/sitemap.xml` in live robots.txt. The declared target was fetched and parsed successfully; fallback probing is unnecessary because the declaration is valid. This was reproduced through the existing read-only crawl instead of configuring or installing the bundled runtime.

| Check | Result |
|---|---|
| robots.txt availability and sitemap declaration | Pass — HTTP 200; declared URL matches working sitemap |
| Sitemap HTTP status / type | Pass — HTTP 200, `application/xml` |
| XML root and namespace | Pass — `urlset`, `http://www.sitemaps.org/schemas/sitemap/0.9` |
| Size | Pass — 1,660 response bytes, far below 50 MB uncompressed |
| URL limit and duplicates | Pass — 17 entries, 17 unique; far below 50,000 |
| Absolute HTTPS canonical URLs | Pass — 17/17 |
| URL response status | Pass — 17/17 directly return HTTP 200; no redirects or broken URLs |
| Indexability directives | Pass — no included HTML page has noindex; no conflicting X-Robots-Tag observed |
| Canonical agreement | Pass — each entry matches that page's single canonical |
| Observed HTML coverage | Pass — 17/17; zero missing and zero extraneous HTML pages |
| `lastmod` syntax / chronology | Pass — all 17 use valid `2026-10-12`, preceding the audit date |
| `priority` / `changefreq` | Pass — absent |
| Sitemap index / extension limits | Not applicable — small plain page sitemap; no news/video/image extension |
| Actual significant-change provenance | Not fully measured — shared date is plausible but production publication history is unavailable |
| Google submission, access and processing | Not measured — requires owner Search Console access |

Evidence: `evidence/crawl.json`, `evidence/sitemap.xml`, `evidence/robots.txt`, `evidence/technical-metrics.json` and saved HTML responses.

## Findings and recommendations

No critical, high or medium sitemap defect was observed. No replacement sitemap is needed for the current 17-page inventory.

**Low-priority maintenance observation:** Every entry has `lastmod=2026-10-12`. Local Git history shows a content/SEO release that day, so identical dates alone do not prove inaccuracy. Continue updating the date only when a page's main content, links or structured data changes; do not stamp all dates on every build. Confirm production publication history before treating any date as wrong. Google uses lastmod when consistently verifiable and ignores priority/changefreq. [Google: sitemap build guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

The linked sample PDF at `/assets/docs/kavach-sample-service-record.pdf` is outside this HTML inventory. Its omission is not automatically a defect: inclusion depends on whether the business wants that sample to appear independently in search. The intentionally noindexed `/thank-you` and `/404` utility pages are correctly excluded.

Use the Search Console Sitemaps report to verify acceptance and processing after deployment. A valid sitemap is a discovery hint; it does not guarantee crawling or indexing. [Google: sitemap submission](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#addsitemap).

No large location-page set was found in this crawl, so the skill's 30/50 location-page quality gates are not triggered. Coverage is limited to URLs discovered from this site and the sitemap; unlinked URLs outside that inventory may exist.
