# Structured data audit

Target: https://kavachpest.com/. Checked: 2026-10-21 (Asia/Katmandu). Coverage: all 17 crawled, indexable HTML pages.

**Assessment: 85/100, an editorial audit score rather than a Google score.** JSON-LD syntax, page coverage, entity links and checked visible facts are strong. The repeated LocalBusiness entity lacks the address required for Google's Local Business structured-data feature. This is one repeated eligibility issue, not 17 independent problems or an indexing failure.

Scoring allocates 25 points each to syntax, relevant page coverage, entity/content consistency and Google feature eligibility: 25 + 25 + 25 + 10. Google Rich Results Test and Schema.org's online validator were not executed; checks here do not establish official validator approval.

## Detection and validation

| Markup | Occurrences | Result |
|---|---:|---|
| JSON-LD script blocks | 17 | All parse; all use HTTPS Schema.org context |
| LocalBusiness | 17 | Consistent business ID, name, telephone and service areas; address absent |
| BreadcrumbList | 16 | At least two named items, sequential integer positions and absolute item URLs |
| Service | 9 top-level nodes | Six distinct service IDs; provider references use the business ID |
| Article | 3 | Headline, author, publisher, image and date fields present |
| WebSite | 1 | Publisher links to business |
| WebPage / ContactPage / CollectionPage | 11 / 2 / 1 | Relevant page-level types and absolute URLs |
| Schema.org Microdata / RDFa | 0 / 0 | Not found; no additional format needed |

Nested Offer, OfferCatalog, UnitPriceSpecification and QuantitativeValue nodes also parse. No HowTo, FAQPage, deprecated feature types, ratings or placeholder business values were detected. Checked URL fields are absolute and dates use ISO syntax. Raw and rendered JSON-LD match in all five available homepage/contact snapshots.

## Findings

**Medium — LocalBusiness lacks Google's required `address`.** All 17 occurrences omit a physical address. `areaServed` describes coverage, not the business location. `/contact` explicitly says there is no walk-in office. Add a genuine business address only if appropriate to disclose and explained on the site. If it will remain private, keep truthful service-area information and accept this structured-data feature limitation. Do not invent an office, postcode or coordinates. Google's feature requirements list `name` and `address`; valid JSON alone does not establish eligibility. [Google Local Business requirements](https://developers.google.com/search/docs/appearance/structured-data/local-business)

**Info — visit hours are prose, not structured hours.** Descriptions and footers say visits are between 5 AM and 9 PM by appointment. `openingHoursSpecification` is absent. This is optional enrichment after confirming weekdays and exceptions; do not turn visit windows into invented walk-in opening hours.

## Content consistency and next actions

- Structured telephone matches visible phone and WhatsApp destination.
- The restaurant offer's minimum NPR 4,000 monthly price and 12-month term match the visible lead and rate table.
- Each guide's `dateModified: 2026-10-12` matches its visible updated date. Historical `datePublished` accuracy cannot be established from one crawl.
- Author/publisher resolves to the business identified on the guides. No individual credentials or reviews are inferred.

Google requires truthful markup representative of visible content and does not guarantee a rich result. [Google structured-data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

Resolve address disclosure before editing LocalBusiness. No correction snippet is supplied because the missing fact is unverified. Retain the useful existing Service, Article, WebSite and BreadcrumbList graphs. Run Google's Rich Results Test on the homepage, a service and a guide, then use URL Inspection after approved changes. Do not add Product or self-serving ratings merely to pursue a search feature.

Evidence: `evidence/crawl.json`, `evidence/schema-validation.json`, `evidence/rendered-schema-check.json` and `evidence/pages/*.html`. No site files modified.

