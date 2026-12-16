# Sayonara Pest Management: full-site SEO audit

**Website:** https://sayonarapestmanagement.com.np/  
**Audit date:** 21 October 2026, Asia/Katmandu  
**Business:** residential and commercial pest management; website describes Kathmandu Valley coverage  
**Provisional SEO health score: 71/100 on assessed categories**

The site has a sound crawl/indexability foundation, but its public information needs correction. The highest-priority findings are conflicting contact details, service pages that mix up pests, generic treatment explanations, and inconsistent structured business identity. These matter more than expanding the page count.

No critical crawl or indexing blocker was found in the 25 discovered canonical pages. This does not confirm actual Google indexation or exclude problems outside the observed inventory. No penalty, traffic loss or ranking position was established.

## Scope and score limits

The audit followed the sitemap index, its page sitemap and internal HTML links, respecting robots.txt. All 25 discovered pages returned HTTP 200. Requests were limited to five crawl workers with one-second waits; no pending discovered HTML URLs remained. Additional checks covered redirects, a real missing-page response, metadata, structured data, 157 referenced internal assets, screenshots and accessibility trees.

Homepage layouts were inspected at 1920×1080, 1366×768, 768×1024 and 375×812; contact and cockroach-service pages were also checked on mobile. Real pointer/wheel interaction was used to initialize deferred scripts. No enquiry/newsletter was submitted, no account was accessed and no website files were edited.

The score is an editorial audit heuristic, not a Google score or ranking prediction. Performance's 10% weight is unscored because PageSpeed API requests returned HTTP 429 and field data was unavailable; the other 90% is normalized. GSC, GA4, GBP account data, CrUX, geo-grid positions and comprehensive backlink/review data were not available. The skill's managed runtime was unconfigured; existing local tools were used without dependency installation.

## Scorecard

| Category | Score | Original weight | Interpretation |
|---|---:|---:|---|
| Technical SEO | 95 | 22% | Crawlable canonical pages and working sitemap; one internally orphaned service page |
| Content quality | 50 | 23% | Factual pest errors, contact conflicts and insufficient explanation of actual service |
| On-page SEO | 72 | 20% | Unique titles/canonicals; 21 missing descriptions and some heading/navigation issues |
| Schema / structured data | 72 | 10% | JSON parses, but identity references and coverage need review |
| Performance / CWV | Not scored | 10% | Local load diagnostics only; no field pass or Lighthouse score |
| AI search readiness | 58 | 10% | Accessible text, but accuracy and consistent entity information need work |
| Images | 86 | 5% | Modern formats and named images; carousel dimensions and context can improve |

Calculation: `(95×22 + 50×23 + 72×20 + 72×10 + 58×10 + 86×5) / 90 = 71.22`, rounded to **71**.

Supplementary assessments: measured sitemap checks 100; search experience 55; observable E-E-A-T 45; local onsite readiness 49 with only 55% of its full rubric assessable. GBP and review performance were excluded rather than scored zero. These supplementary scores are not added to the overall weighting. No Lighthouse Agentic Browsing score/fraction was invented.

## Highest-priority findings

There are **no verified Critical issues**. High priorities below are accuracy, trust and service-usefulness findings, not claims of confirmed ranking damage.

| Priority | Evidence | Recommended action |
|---|---|---|
| High | Header location is Gwarkhu, Lalitpur; contact body says Kamal Pokhari, Kathmandu. Header and contact email links use differently spelled domains. | Confirm the current location/business model and working mailbox; update shared text, hrefs and genuine profiles together |
| High | Clover page mixes a clover-mite image with clover-plant/herbicide copy; dry-fly page mixes psocids/booklice with flies and inconsistent harms | Have a qualified reviewer identify each intended pest/service and correct the explanation and image |
| High | Cricket page has a spider heading; flea page has an ant heading; pest pages largely explain infestation harms instead of the purchased service | Review the shared page pattern and add real inspection, treatment scope, preparation, follow-up and quote factors |
| High | About makes a categorical harmless-products assurance | Use verified, product/method-specific precautions and accurate service explanations; avoid unsupported universal assurances |
| Medium | Organization `sameAs`/publisher references point to `http://shrishak.com.np/`; the relationship was not established | Review the shared identity settings, retain only appropriate verified identifiers and correct the WebSite spelling |

The [action plan](ACTION-PLAN.md) gives dependencies, effort estimates, acceptance checks and monitoring indicators.

## Technical SEO and sitemap

All 25 observed pages have matching self-canonicals and index/follow directives. No HTML response had an X-Robots-Tag exclusion. Robots and XML responses carry noindex headers, which apply to those resources; they are **not evidence of a sitewide HTML noindex**. Robots permits ordinary public-page crawling while excluding WordPress REST paths.

The sitemap index and its child sitemap return 200 and valid XML. Their 25 canonical HTTPS page entries match the inventory. Public dates have valid syntax, but historical publication/change accuracy and Google's processing were not verified.

Twenty-four pages are reachable within two raw-anchor clicks from the homepage. The residential-sector page, `/services/pest-control-for-residental-sector/`, is in the sitemap but has no inbound anchor in the observed 25-page inventory. Link it from Services and the homepage residential section; this is an internal-discovery gap, not proof the page is unindexed. [Google's internal-link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable#internal-links).

HTTP, www, index.php and sampled no-slash variants normalize through one-hop 301s. A random nonexistent path returns a real 404. The mail subdomain homepage currently redirects to the main homepage, so no live duplicate homepage was confirmed. Several optional security headers are absent; treat them as a low-priority, tested hardening project rather than a ranking penalty.

Details: [technical findings](findings/technical.md), [sitemap findings](findings/sitemap.md), [redirect/error probes](evidence/variants.json).

## Content accuracy, service usefulness and proof

The site has an 18-pest catalogue plus a residential-sector page. The problem is not an arbitrary content-length threshold. Several pages confuse the subject, while much of the remaining text lists infestation effects without explaining how Sayonara assesses and treats that situation.

Priority technical review should resolve:

- **Clover:** determine whether the service is clover mites or lawn-weed management, then align the image, identification and methods. [Penn State Extension's clover-mite reference](https://extension.psu.edu/clover-mites).
- **Dry fly:** the page calls its target psocids/booklice but also describes flies and inconsistent risks. Confirm the intended target before rewriting; technical sources distinguish these organisms and their management. [University of Minnesota Extension on booklice](https://extension.umn.edu/garden-and-home/home-maintenance/household-insects/booklice-barklice).
- **Cricket/flea:** correct the spider/ant headings and inspect other shared blocks for copied mismatches.
- **Safety wording:** revise the blanket harmless-product statement using the actual products, methods, label precautions and site instructions. This audit does not prescribe treatment or make a Nepal regulatory determination.

For priority services, explain the real inspection, included work, preparation, follow-up, exclusions, guarantee boundaries and pricing factors. Owner/technical confirmation comes before new copy or metadata. Google encourages original useful information and reliable expertise; adding generic paragraphs or pages will not repair factual errors. [Google helpful-content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

There is existing proof to preserve: client logos, testimonials, a three-item certificate/training document gallery, social links, a Maps place reference and publicly corroborated founder exposure. The gallery uses background/thumbnail elements, so an img-only crawl would miss it. Certificates were detected, not authenticated; clients/testimonials were not proved false. Add readable document holder/issuer/scope/date information, permissioned review attribution and actual service examples where appropriate. See [content findings](findings/content.md) and [search-experience findings](findings/sxo.md).

The terms page contains an unexplained Netherlands jurisdiction reference. Have the owner and appropriate adviser review template material against actual operations. This is a content/trust finding, not a legal conclusion.

## On-page SEO and navigation

All 25 titles are unique, and all pages have canonicals and language/viewport metadata. Twenty-four pages have one H1; privacy has two. Its duplicate H1 is a low-priority cleanup, not a diagnosed indexing issue.

**21 of 25 pages lack meta descriptions**, including all 19 service-detail pages. Prioritize accurate descriptions for those service pages after factual corrections; policy-page descriptions are lower priority. A missing description does not prevent indexing, and Google may select page text for a snippet even when one is supplied. [Google snippet guidance](https://developers.google.com/search/docs/appearance/snippet).

The hero/title uses a national service claim while other copy describes Kathmandu Valley coverage. Clarify actual coverage rather than adding place names mechanically. Gallery menu anchors are `href="#"` with no distinct discovered gallery destination; implement the intended destination/action or remove the placeholder. The existing About document gallery should remain accessible.

Details and inventory: [on-page findings](findings/on-page.md), [CSV](evidence/page-inventory.csv).

## Local SEO and business identity

The primary phone, `+9779810303010`, is consistent across key public sources. A secondary phone is not inherently an error. The confirmed issues are the two onsite location descriptions and the actual `mailto:` links:

| Location in site | Published information |
|---|---|
| Shared header | Gwarkhu, Lalitpur, Nepal; `info@sayoranapestmanagement.com.np` |
| Contact-page body | Kamal Pokhari, Kathmandu, Nepal; `Info@sayonarapestmanagement.com.np` |

The email difference is the domain spelling, not capitalization. Neither mailbox was tested; do not assume the correct replacement. Confirm one authoritative business record first.

A Google Maps place link exists. Matching public citations also show differing Kathmandu addresses; they may be historical, stale or refer to different premises. Verify the current operating model and owned accounts, then reconcile the real records. Do not invent branches or create a duplicate GBP. A public post mentioning `spmss.com` is a migration/ownership question, not evidence that a domain move should be performed. [Google business representation rules](https://support.google.com/business/answer/3038177).

GBP ownership, categories, rating/count, review history, local-pack positions and geo-grid results remain unverified. The public site's social/Maps links are credited rather than treated as missing. Detailed evidence: [local findings](findings/local.md).

## Structured data and agent readiness

All 26 observed JSON-LD blocks across 25 pages parse. Yoast provides Organization/WebSite and page/breadcrumb information. Parsing alone does not establish official validator approval, correct identity or feature eligibility.

Review the repeated `shrishak.com.np` sameAs/publisher references; the audit could not establish the identity relationship. Correct the misspelled WebSite name. The homepage's one-item breadcrumb is unnecessary and fails Google's minimum two-item breadcrumb feature requirement; omitting it is reasonable. FAQ markup is informational here and is not credited as a current rich-result opportunity.

No LocalBusiness/Service entity was identified. Adding accurate local/service information is a medium opportunity **after** the location/email conflict is resolved. Existing Organization schema does not have a required-address error; do not copy a LocalBusiness requirement onto it or invent business facts. [Google Organization guidance](https://developers.google.com/search/docs/appearance/structured-data/organization), [LocalBusiness guidance](https://developers.google.com/search/docs/appearance/structured-data/local-business).

Two interaction/accessibility issues were confirmed after real user input:

- The mobile hamburger opens by pointer click, but its div/SVG trigger lacks native button semantics, an accessible name and state. Replace it with a named keyboard-operable button and test focus/expanded behavior.
- The contact form's `ChooseLocation` select still has no programmatic label and an empty accessible name. Add a proper label/id association across shared form instances.

Pages also lack a main landmark in inspected HTML/snapshots. These are scoped usability/agent-access findings, not claims that all navigation or forms fail. Details: [schema](findings/schema.md), [agentic review](findings/agentic.md), [post-interaction evidence](evidence/menu-check.json).

## Performance, images and visual rendering

| Homepage diagnostic | LCP | CLS |
|---|---:|---:|
| Desktop, normal network | 0.836 s | 0.0013 |
| Mobile, normal network | 2.144 s | 0 |
| Three throttled mobile runs | 1.108–2.140 s; median 1.324 s | About 0.0019 |

These are local Chrome 155 load observations, not Lighthouse or field CWV. The throttled runs used 1.6 Mbps download, 0.75 Mbps upload, 150 ms configured latency and 4× CPU slowdown. Variation includes server/network effects; lower throttled results do not establish a faster mobile population. **Field LCP, INP and CLS are unverified.** A real-user p75 baseline is required for a field pass. [Core Web Vitals thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds).

LiteSpeed delays widgets until interaction. Raw zeros become 100+, 100%, 7 Days and 1,000+ after actual input, and visible client-logo slides load. No broken-counter or blanket broken-logo finding is made. Those totals remain site claims, not independently verified business metrics. Initial-load results do not capture all first-interaction script cost; profile that interaction before changing optimization settings.

There was no horizontal document overflow at tested widths. Mobile and desktop headline/CTAs are visible, and pointer menu operation works. All 129 observed image occurrences have nonempty alt attributes; 34 client-logo occurrences lack explicit dimensions, an improvement to validate against their CSS slots. All 157 checked internal asset URLs returned 200. Modern responsive WebP delivery is in place; use delivered browser bytes rather than uncompressed bundle/original sizes when prioritizing performance work.

Evidence: [performance findings](findings/performance.md), [images](findings/images.md), [visual review](findings/visual.md), [mobile screenshot](screenshots/mobile.png), [menu](screenshots/mobile-menu.png), [contact](screenshots/contact-direct-mobile.png).

## AI search, next steps and uncertainty

The public text and ordinary HTML navigation are available to crawlers. AI readiness is limited mainly by factual accuracy and inconsistent business identity, not missing speculative protocols. `/llms.txt`, Markdown alternatives and tested agent/catalog discovery endpoints are absent; these are informational, with no score deduction. No AI citation rate, bot-specific WAF behavior or official agentic score was measured. [Google AI features guidance](https://developers.google.com/search/docs/appearance/ai-features). See [GEO review](findings/geo.md).

Start with A1–A4 in the [action plan](ACTION-PLAN.md): authoritative contact facts, accurate pest/service explanations, qualified precautions and verified schema identity. Then improve priority service pages, descriptions, internal paths and accessible controls. Owner data is needed to establish actual indexation, enquiries, GBP performance and field metrics.

Artifacts: [structured audit JSON](audit-data.json), [25-page inventory](evidence/page-inventory.csv), [crawl](evidence/crawl.json), [asset checks](evidence/assets.json), [category findings](findings/) and [screenshots](screenshots/). This report does not authenticate credentials, clients, review claims or operating quality. It attributes no change to a Google update because no traffic-loss window or analytics evidence was supplied.

The next audit should confirm corrected contact/pest facts, verified identity links, internally discoverable residential content, accurate service descriptions, accessible controls and usable search/local/field-performance baselines. PDF available on request.

---

Built by agricidaniel. Join the AI Marketing Hub community.  
[Free community](https://www.skool.com/ai-marketing-hub) · [Pro community](https://www.skool.com/ai-marketing-hub-pro)
