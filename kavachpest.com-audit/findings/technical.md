# Technical SEO audit

Target: https://kavachpest.com/ · Audit date: 2026-10-21 (Asia/Katmandu)

**Technical score: 96/100 for the measured checks.** No critical or high-priority crawl/indexability blocker was observed. This is an audit heuristic, not a Google score or proof that URLs are indexed.

The live crawl collected 17 canonical HTML pages, robots.txt and the declared XML sitemap. Eight bounded follow-up probes checked redirects and error/noindex handling. Evidence: `evidence/crawl.json`, `evidence/technical-metrics.json`, `evidence/variants.json`, saved `evidence/pages/*.html` and `evidence/variant-*.html`.

| Category | Measured result | Score | Weight |
|---|---|---:|---:|
| Crawlability | robots HTTP 200 allows site; valid declared sitemap; 17/17 pages HTTP 200; all 17 reachable through raw anchor links within two clicks | 100 | 30% |
| Indexability signals | 17/17 single self-canonicals; no noindex/X-Robots-Tag conflict on content pages; English/Nepali home and contact alternates reciprocal; thank-you/error noindex intentional | 100 | 30% |
| URL structure | Short descriptive canonical paths and consistent HTTPS apex links; HTTP/www normalize in one hop; three tested path variants use temporary 307 | 85 | 20% |
| Security checks | Verified HTTPS connection; HTTP redirects to HTTPS; no HTTP resource URLs in checked raw image/script/link tags; five optional security headers absent | 90 | 10% |
| Raw HTML / rendering dependency | Primary text, navigation, title, description, canonical, robots and JSON-LD present before JavaScript; largest HTML response 36,208 bytes | 100 | 10% |
| Mobile | Viewport present on 17/17; actual mobile geometry, touch targets and rendered content parity not measured in this sub-audit | Not scored | Excluded |
| Core Web Vitals | Covered separately by audit orchestrator; no field measurements in this sub-audit | Not scored | Excluded |
| Structured data eligibility | JSON-LD observed; semantic/Google feature validation delegated to schema findings | Not scored | Excluded |
| IndexNow | Submission logs/server integration unavailable; cannot infer absence from public HTML | Not measured | Excluded |

Category scores are severity-adjusted: three temporary normalization redirects deduct 15 URL-structure points; missing optional headers deduct 10 security points in total. Weighted total: 30 + 30 + 17 + 9 + 10 = 96. Unmeasured checks are excluded.

## Prioritized findings

### T1 — Medium: permanent URL variants return temporary redirects

| Requested URL | Response | Destination | Destination response |
|---|---:|---|---:|
| `/index.html` | 307 | `/` | 200 |
| `/services.html` | 307 | `/services` | 200 |
| `/services/` | 307 | `/services` | 200 |

Evidence: `evidence/variants.json`, probes 3–5. All terminate after one hop, so users and crawlers can reach the right content. Self-canonicals and sitemap URLs are consistent. If these URL formats are permanently retired, return 301 or 308 directly to the preferred URL; then test representative English/Nepali and service paths. Google treats permanent redirects as canonicalization signals; a temporary redirect does not supply that signal. This is a consistency improvement, not evidence of duplicate indexing or lost rankings. [Google: redirects and Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects).

### T2 — Low: optional security response headers are absent

All 17 HTML responses lack `Strict-Transport-Security`, `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options` and `Referrer-Policy` in the captured headers. Evidence: `evidence/crawl.json` page headers and `evidence/technical-metrics.json`.

Add a reviewed security-header policy at the hosting layer. Start with HSTS after confirming HTTPS requirements for the chosen host scope, and test a CSP in reporting mode against existing analytics and inline markup before enforcing it. HSTS tells browsers to use HTTPS on subsequent visits; CSP constrains resource loading to reduce injection risk. This is security hardening, not a direct ranking fix. [MDN: HSTS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security), [MDN: CSP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy).

## Verified strengths

- `robots.txt` returns HTTP 200, permits crawling and declares a working sitemap. Important pages are not blocked.
- Every observed canonical content page returns HTTP 200, declares exactly one matching canonical and has an index/follow robots directive.
- English/Nepali home and enquiry page pairs each have matching reciprocal `en-NP`, `ne-NP` and `x-default` annotations with self inclusion. Other pages are not assumed to have translations.
- All 17 canonical pages are linked from the site, with maximum observed link depth two; none is orphaned within this inventory.
- HTTP homepage → HTTPS homepage and HTTPS www homepage → apex homepage are each one-hop 301 redirects.
- A random missing URL returns a genuine HTTP 404 with noindex. `/thank-you` returns 200 with noindex. `/404` itself returns 200 with noindex, while unknown paths correctly return 404; that direct utility path is not a sitewide soft-404 finding.
- Raw HTML has 292–1,141 extractable words per page including navigation/footer, plus crawlable `<a href>` navigation. Primary content does not depend on a client-side app shell. This supports crawler access but does not substitute for a rendered DOM comparison. [Google: JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics).

## Limits and follow-up validation

Search Console, Google-selected canonicals, Googlebot logs, live indexation and rankings were unavailable. Do not label publicly accessible pages as indexed. With owner access, inspect representative service and Nepali URLs and confirm the sitemap was accepted.

No rendered desktop/mobile DOM comparison or full mixed-content network scan was performed here; the resource check covers raw image, script and link URLs, not every CSS/JS-initiated request. Mobile viewport is a positive signal, not a full mobile usability pass. Google recommends equivalent mobile content and metadata. [Google: mobile-first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing).

The first Python Requests attempt failed with its default certificate bundle in this environment. All follow-up probes succeeded with Windows/Python system trust and TLS verification enabled, matching the successful main crawl. The initial local trust error is preserved in `evidence/variants-initial-local-trust-errors.json` and is not a website certificate defect.

No forms were submitted and no website files were changed.
