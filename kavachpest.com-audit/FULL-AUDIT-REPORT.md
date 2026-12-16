# Kavach Pest Management: full-site SEO audit

**Website:** https://kavachpest.com/  
**Audit date:** 21 October 2026, Asia/Katmandu  
**Business:** Kathmandu Valley pest management; service-area business serving commercial kitchens, hotels, dry warehouses and homes  
**Provisional SEO health score: 88/100 on assessed categories**

The public site has a strong technical foundation. No critical crawl or indexing blocker was found in the 17 discovered canonical pages. The highest-priority opportunity is to substantiate the service promises with identifiable technical responsibility and genuine work evidence, then verify local-profile and search-performance data with the owner.

This score is an editorial audit heuristic, not a Google score, a Google indexation confirmation or a prediction of rankings. Performance's 10% weight is unscored because PSI requests returned quota errors and field data was unavailable; the other 90% is normalized to 100. The score does not establish GBP health, backlink strength, traffic, revenue or local-pack visibility.

## Scope, method and coverage

- Crawled the homepage, sitemap and internal HTML links: **17 unique canonical pages**, all HTTP 200, with no pending discovered pages or robots exclusions. Crawl cap was 500; the site did not require that many requests.
- Used verified HTTPS and a read-only audit user agent. Crawl batches were limited to five workers with one-second waits. No forms or real enquiries were submitted, and no website source files were changed.
- Saved live HTML, headers, extracted metadata, structured data, internal links, asset checks and URL/discovery probes. Local source helped interpret intent but live responses establish findings.
- Tested homepage rendering at desktop 1920x1080, laptop 1366x768, tablet 768x1024 and mobile 375x812; additionally tested mobile contact and menu operation. Screenshots and accessibility trees are saved.
- Ran three fresh-context mobile load diagnostics at configured 1.6 Mbps download, 0.75 Mbps upload, 150 ms network latency and 4x CPU slowdown. These are local synthetic diagnostics, not Lighthouse or field CWV.
- Specialist reviews covered technical SEO, sitemap, content, local SEO, schema, AI/agent readiness and search experience. No authenticated GSC, GA4, GBP, backlink database, geo-grid or CrUX dataset was accessed. Search samples were limited and can be cached.

The downloaded skill's managed Python environment was not configured. The audit continued with existing standard-library and browser tools; dependencies were not installed. The missing runtime is not a website issue.

## Scorecard

| Category | Score | Original weight | Interpretation |
|---|---:|---:|---|
| Technical SEO | 96 | 22% | Strong measured crawl/indexability signals; minor redirect and hardening opportunities |
| Content quality | 78 | 23% | Useful, honest service copy; first-hand evidence and responsibility could be stronger |
| On-page SEO | 96 | 20% | Complete distinct metadata, H1s, canonicals and useful service paths |
| Schema / structured data | 85 | 10% | All JSON-LD parses; Google LocalBusiness feature eligibility limited by absent address |
| Performance / CWV | Not scored | 10% | Local lab observations available; no field pass/fail or Lighthouse score |
| AI search readiness | 76 | 10% | Accessible descriptive content; verified identity/evidence remain opportunities; citation performance unmeasured |
| Images | 96 | 5% | Alternatives, dimensions, responsive WebP and lazy loading verified |

Calculation: `(96×22 + 78×23 + 96×20 + 85×10 + 76×10 + 96×5) / 90 = 87.96`, rounded to **88**.

Supplementary scores: sitemap 100 for measured checks; search-experience heuristic 82; local onsite readiness 73 with only 55% of its rubric observable. These are not additional weighted categories. Agentic/Lighthouse browsing was not assigned an invented score.

## Highest-priority actions

There are **no verified Critical issues**. High items below are business-trust and verification priorities, not proven ranking penalties.

| Priority | Finding / opportunity | Recommended next action |
|---|---|---|
| High | About explains processes but does not identify technical responsibility in enough verifiable detail | Publish the real responsible person/role, relevant experience and verified credentials appropriate for disclosure; identify actual guide reviewers |
| High | Pictures and the specimen record are honestly illustrative, but completed service evidence was not identified | Add one consented, dated service example with genuine photos/redacted records and clearly bounded observations |
| High, verification | An unambiguous matched GBP and review history could not be established from the public sample | Locate the actual profile in the owner's account, confirm identity/phone/coverage and link the genuine public profile; do not assume the listing is absent |
| Medium | Twelve-month restaurant terms omit some public buying details | State actual tax, billing, cancellation and rescheduling terms consistently with the contract |
| Medium, conditional | All 17 LocalBusiness entities omit Google's required address for that structured-data feature | Validate truthful eligibility; publish an address only if appropriate and accurate for the real business model |

See [the sequenced action plan](ACTION-PLAN.md) for dependencies, estimated effort, acceptance checks and leading indicators.

## Technical SEO and sitemap

All 17 canonical pages have one matching self-canonical, index/follow directives and crawlable content/navigation in raw HTML. Robots permits crawling and declares a valid sitemap containing the same 17 URLs. Observed pages are reachable within two anchor-link clicks from the homepage. English/Nepali home and contact alternate sets are reciprocal.

HTTP and www variants redirect to HTTPS apex through one-hop 301s. Three sampled path variants—`/index.html`, `/services.html` and `/services/`—use one-hop 307s. If this normalization is permanently intended, 301/308 would express that intent more clearly; current canonical tags already agree, and no resulting indexing problem was proved. [Google's redirect guidance](https://developers.google.com/search/docs/crawling-indexing/301-redirects).

A random missing path returns a real 404. `/thank-you` is noindex and excluded from the sitemap. `/404` itself serves a noindex template; the tested missing URL correctly has a 404 response. Sitemap dates are uniformly 12 October 2026, plausibly corresponding to the local release; no inaccurate-date finding was established.

HTTPS verification succeeded. Several optional security headers are absent; this is a low-priority hardening opportunity, not a diagnosed ranking penalty. Do not impose a strict CSP without compatibility testing.

Detailed evidence and check limits: [technical findings](findings/technical.md), [sitemap findings](findings/sitemap.md), [URL probes](evidence/variants.json).

## Content, on-page SEO and search intent

All 17 pages have a unique title and nonempty unique description, one H1, a canonical and language metadata. Title lengths are 36–59 characters and descriptions 130–157; these are observations, not required Google limits. The homepage and existing commercial service pages fit a service-purchase journey. Restaurant, hotel, warehouse, cockroach and bed-bug needs already have useful distinct destinations.

Live pages consistently state the NPR 4,000 restaurant starting price, 12-month commitment and 05:00–21:00 visiting window. Programme scope, quoted treatment work, follow-up boundaries and limitations are clearly distinguished. Three dated buyer guides support the service pages; short checklists should not be padded to an arbitrary word count.

The main content opportunity is verifiable responsibility and direct experience. Publish factual identities, relevant qualifications actually held, and a real, permissioned service record/case example. The audit does not imply the business lacks qualifications or customers. Google emphasizes useful original evidence and clear responsibility in [helpful-content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

The search tool returned some older About/services/pricing previews with previous rates/hours; live HTML is consistent. Treat this as a preview freshness discrepancy until GSC establishes last-crawl and selected-canonical details. It is not proof of a current onsite contradiction or Google indexing fault.

Expand pest-specific or Nepali service pages only after real scope and enquiry/query demand are established. No measured keyword volumes, ranking positions or cannibalization data was available. Detailed reviews: [content](findings/content.md), [on-page](findings/on-page.md), [search experience](findings/sxo.md).

## Local SEO and entity verification

Visible name, normalized phone `+9779818499308`, WhatsApp/tel links and coverage agree across the live pages and JSON-LD. The site explicitly says the business travels to customers and has no walk-in office. Maintain that service-area representation; a public map pin or invented storefront would misrepresent it. [Google Business Profile representation rules](https://support.google.com/business/answer/3038177).

An unambiguous Kathmandu Kavach profile, independent review history and citation set were not established in the limited public search. Similarly named Indian companies were excluded. This cannot prove those profiles or reviews do not exist. Owner verification of GBP is the next meaningful step; genuine matching profile links can then improve buyer verification. Google advises accurate details, verification, photos and review responses in its [local-ranking guidance](https://support.google.com/business/answer/7091).

Local-pack rank, proximity, rating/count, review velocity, GBP verification and backlink authority remain unmeasured. See [local findings and score coverage](findings/local.md).

## Schema and structured data

All 17 observed JSON-LD blocks parse. Business IDs are consistent; the site uses LocalBusiness throughout, breadcrumbs on 16 pages, Article on three guides, and service entities for relevant offers. Syntax validity is distinct from feature eligibility.

The business entity has no postal address, consistent with the no-walk-in presentation. Google's LocalBusiness feature documentation lists address as required; `areaServed` is not an equivalent substitute. This is a medium, conditional eligibility gap, not an indexing blocker. Do not fabricate an address or publish a private one solely for markup. Validate the intended truthful entity representation and accept limited feature eligibility when appropriate. [Google LocalBusiness requirements](https://developers.google.com/search/docs/appearance/structured-data/local-business).

Only add machine-readable operating days/hours after they are confirmed; do not infer seven-day opening from a time window. Do not invent ratings, reviews, certifications or `sameAs` profiles. See [schema findings](findings/schema.md) and [validation evidence](evidence/schema-validation.json).

## Performance and visual/mobile results

| Homepage test | LCP | CLS |
|---|---:|---:|
| Desktop, normal connection | 0.736 s | 0.0013 |
| Mobile, normal connection | 0.564 s | 0 |
| Mobile throttled, three runs | 1.600–2.196 s; median 1.620 s | 0 in all runs |

These results are encouraging local load observations. **Field LCP, INP and CLS are unverified.** PSI mobile and desktop requests returned HTTP 429. The audit obtained no Lighthouse score and performed no representative real-user interaction measurement. A field CWV pass is based on real-user p75 data, not this three-run sample. [Core Web Vitals measurement and thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds).

No horizontal document overflow was observed across four tested widths. Mobile call/WhatsApp links remain visible; menu activation updates its expanded state, and mobile contact shows a usable WhatsApp CTA. The headline and offer are readable. Adding a form-oriented quote link below the mobile intro is a low-priority conversion experiment; contact routes already exist.

Evidence: [performance findings](findings/performance.md), [visual review](findings/visual.md), [mobile screenshot](screenshots/mobile.png), [desktop screenshot](screenshots/desktop.png), [contact mobile screenshot](screenshots/contact-mobile.png).

## Images, AI search and agent readiness

Every observed image occurrence has alt text and explicit dimensions. Responsive WebP delivery, eager hero loading and lazy loading below the fold are in use. All 40 checked internal asset/font/PDF URLs returned 200. Browser-delivered responsive resources, rather than larger fallback originals, were used to assess image costs. See [image findings](findings/images.md).

Robots permits AI crawlers under its wildcard policy; raw HTML includes useful answers, semantic navigation, forms and descriptive service content. Identity, firsthand evidence and independently verifiable sources are more valuable next steps than speculative AI-specific files. No AI citation rate or bot-specific WAF behavior was measured.

`/llms.txt`, tested catalogs/discovery paths and Markdown alternatives are absent, while a Markdown Accept request returns HTML. These are informational observations, not indexing failures or grounds for an SEO penalty. No Lighthouse Agentic Browsing fraction was fabricated. Google's guidance does not require special AI files to participate in its AI search features. [Google AI features guidance](https://developers.google.com/search/docs/appearance/ai-features). Details: [GEO findings](findings/geo.md), [agent readiness](findings/agentic.md).

## Evidence package and remaining uncertainty

- [Page inventory CSV](evidence/page-inventory.csv): all 17 URLs, metadata, canonicals, headings and image attributes.
- [Structured audit JSON](audit-data.json): scores, categories, findings, action phases and limitations.
- [Live crawl JSON](evidence/crawl.json), [asset responses](evidence/assets.json), [browser diagnostics](evidence/browser.json), [specialist findings](findings/) and [screenshots](screenshots/).

This is a public-site audit. It does not establish actual Google indexation/selected canonicals, organic traffic, local rank, backlink quality, field CWV, commercial credentials or operating quality. Some search snippets were cached; the DFTQC source PDF cited by one guide could not be independently verified during the audit. No algorithm-update attribution is made because no traffic-loss window or analytics evidence was provided.

The next audit should verify that operational proof and responsible identity have been published, that the real GBP/profile is confirmed, that stale previews have been checked through GSC, and that field performance and qualified enquiries have a baseline. A professional PDF version can be generated on request.

---

Built by agricidaniel. Join the AI Marketing Hub community.  
[Free community](https://www.skool.com/ai-marketing-hub) · [Pro community](https://www.skool.com/ai-marketing-hub-pro)
