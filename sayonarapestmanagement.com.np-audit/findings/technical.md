# Technical SEO audit

Target: https://sayonarapestmanagement.com.np/ · Audit date: 2026-10-21 (Asia/Katmandu)

**Technical score: 95/100, rounded from 94.5, for measured checks.** No sitewide crawl or noindex blocker was observed. One residential-service page has no inbound link in the observed HTML inventory. This heuristic is not a Google score and does not establish actual indexation.

Scope: 25 HTML pages from the site's links and working Yoast sitemap; eight bounded normalization/error/subdomain probes. Evidence: `evidence/crawl.json`, `evidence/technical-metrics.json`, `evidence/variants.json`, saved `evidence/pages/*.html` and `evidence/variant-*.html`.

| Category | Checks and result | Score | Weight |
|---|---|---:|---:|
| Crawlability | robots HTTP 200 allows content; valid declared sitemap; all 25 content URLs HTTP 200; 24 linked pages within two clicks; one sitemap-only service page | 85 | 30% |
| Indexability signals | All 25 have one matching self-canonical and index/follow robots; none has HTML X-Robots-Tag; sampled error returns 404 | 100 | 30% |
| URL normalization | HTTPS apex and trailing-slash policy consistent; sampled alternate forms, www and mail redirect through one-hop 301 | 100 | 20% |
| Security checks | Verified HTTPS; HTTP upgrade; no HTTP raw resource tags; five optional security headers absent | 90 | 10% |
| Raw HTML content/rendering dependency | Primary text, links and metadata exist before JavaScript; largest response 174,139 bytes | 100 | 10% |
| Mobile | Viewport present on 25/25; detailed rendered layout/parity belongs to visual findings | Not scored here | Excluded |
| Core Web Vitals | Performance findings handled separately | Not scored here | Excluded |
| Structured data eligibility | JSON-LD observed; semantic and feature validation handled separately | Not scored here | Excluded |
| IndexNow | No submission logs/admin access; public HTML cannot establish integration | Not measured | Excluded |

Severity-adjusted deductions: 15 crawlability points for one orphan service page; 10 security points total for optional missing headers. Weighted total: 25.5 + 30 + 20 + 9 + 10 = 94.5, rounded to 95. Unmeasured checks are excluded.

## Prioritized findings

### ST1 — Medium: residential service page is orphaned within the observed site

`https://sayonarapestmanagement.com.np/services/pest-control-for-residental-sector/` returns HTTP 200, has a matching canonical and appears in the XML sitemap. No `<a href>` in any of the 25 crawled pages points to it, including the Services page and the residential page itself. The other 24 inventory pages can be reached from the homepage within two anchor-link clicks.

Evidence: `evidence/technical-metrics.json` → `unreached_inventory_pages`; `evidence/crawl.json` → saved anchor arrays. This concerns the raw HTML inventory; dynamic links on untested pages could exist.

Add a descriptive link from the Services page and the appropriate residential section on the homepage. Keep the current URL unless a separate URL change is justified; a wording improvement does not require a migration. Re-crawl from the homepage without seeding from the sitemap and confirm the page is discovered. Google recommends a link from at least one other site page for every page that matters. [Google: internal links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable#internal-links).

### ST2 — Low: optional security headers are absent

All 25 captured HTML responses lack `Strict-Transport-Security`, `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options` and `Referrer-Policy`. Evidence: live response headers in `evidence/crawl.json` and per-page results in `evidence/technical-metrics.json`.

Define a suitable hosting-level header policy. Stage CSP in reporting mode and verify WordPress/Elementor, analytics, fonts and form behavior before enforcing it; add HSTS after reviewing the intended hostname scope. This is security hardening, not a demonstrated ranking penalty. [MDN: HSTS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security), [MDN: CSP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy).

## Verified indexability and WordPress visibility signals

The site exposes WordPress, Elementor and Yoast markers. All 25 HTML responses contain `index, follow` and none has a response-level `X-Robots-Tag`. Every page has exactly one canonical matching its final HTTPS URL. The public responses therefore show no active sitewide noindex instruction. The WordPress admin setting itself was not inspected; plugin behavior and cached output mean it must not be inferred with certainty from source. WordPress documents that its discourage-indexing option normally emits noindex. [WordPress: Search Engine Visibility](https://wordpress.org/documentation/article/settings-reading-screen/#reading-settings).

`robots.txt` and the two sitemap XML responses do carry `X-Robots-Tag: noindex, follow`. Those headers apply to those specific resources; they do not place noindex on the 25 HTML pages or invalidate the sitemap URLs. Robots content disallows `/wp-json/` and `/?rest_route=` while permitting the public content paths. Those disallowed endpoints were not requested. [Google: resource-level indexing headers](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#xrobotstag).

No hreflang annotations were detected in the raw content-page links. No separate language variants were established, so absence alone is not scored as a defect. Metadata wording and heading-quality assessment are handled in the on-page findings, rather than counted twice here.

## Redirect, subdomain and error probes

| Requested URL/path | Response | Final destination |
|---|---:|---|
| HTTP homepage | 301 → 200 | HTTPS apex homepage |
| HTTPS www homepage | 301 → 200 | HTTPS apex homepage |
| `/index.php` | 301 → 200 | Homepage |
| `/services` | 301 → 200 | `/services/` |
| `/services/` | 200 | Same URL |
| `/about-us` | 301 → 200 | `/about-us/` |
| `/audit-missing-page-20261021` | 404 | Genuine missing-page response |
| HTTPS mail subdomain homepage | 301 → 200 | HTTPS apex homepage |

Each redirect is one hop, and TLS verification remained enabled. The observed `mail.sayonarapestmanagement.com.np` homepage currently redirects to the primary site, so a live duplicate homepage on that subdomain was not confirmed. Public search results may lag a change; the audit does not claim those results reflect current hosting or Google-selected canonicals. Google supports permanent redirects as a canonicalization signal. [Google: redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects).

## Limits

No Search Console, Google-selected canonical, actual indexation, ranking, Googlebot log, WordPress admin or server-side submission access was available. Public accessibility and index/follow are signals, not proof of inclusion in search. Confirm sitemap processing and representative service URLs in Search Console with owner access.

Raw HTML contains 199–1,672 extractable words per page including navigation/footer. The 174,139-byte maximum is well within normal fetch size; no app-shell dependency was observed. This does not prove full mobile/desktop rendered parity. Mixed-content checks cover raw image/script/link resource URLs, not every CSS/JS request. No forms were submitted and no website or global skill files were changed.
