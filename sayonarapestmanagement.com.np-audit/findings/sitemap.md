# Sitemap validation report

Target: https://sayonarapestmanagement.com.np/ · Audit date: 2026-10-21 (Asia/Katmandu)

**Sitemap measured-check score: 100/100.** The working index references one valid page sitemap containing 25 unique canonical HTML URLs. The residential page's lack of internal links is a separate technical finding, not a malformed sitemap.

Live discovery: `robots.txt` declares `https://sayonarapestmanagement.com.np/sitemap_index.xml`. That URL returns HTTP 200 and valid XML; its child `https://sayonarapestmanagement.com.np/page-sitemap.xml` also returns HTTP 200 and valid XML. A validated declaration was found, so common-path fallbacks are unnecessary. The shared read-only crawl supplied this evidence without installing or configuring additional runtime dependencies.

| Check | Result |
|---|---|
| Sitemap discovery | Pass — working absolute declaration in HTTP 200 robots.txt |
| XML validity and namespaces | Pass — sitemapindex and child urlset use sitemap namespace |
| Sitemap sizes | Pass — index 430 bytes; child 11,351 bytes uncompressed responses |
| URL count and duplicate entries | Pass — 25 page URLs, 25 unique; below 50,000/50 MB limits |
| URL status and redirects | Pass — all 25 entries directly return HTTP 200 |
| Canonical / indexing directive agreement | Pass — all 25 match their canonical, contain index/follow, and lack HTML X-Robots-Tag |
| HTTPS and absolute URLs | Pass — all 25 |
| Observed HTML coverage | Pass — zero missing and zero extraneous URLs relative to the 25-page crawl |
| lastmod syntax | Pass — valid W3C timestamps; 25 distinct page dates from 2023-03-26 to 2025-04-21; no future dates |
| lastmod historical accuracy | Not measured — change/deployment history unavailable |
| priority/changefreq | Pass — absent |
| Image sitemap markup | Pass — 46 image references, maximum 18 images per page; image loc tags present; no retired image tags |
| Referenced image HTTP statuses | Not measured in this sub-audit — image investigation handled separately |
| News/video subtype rules | Not applicable — neither namespace present |
| Search Console submission/processing | Not measured — owner access unavailable |

Evidence: `evidence/crawl.json`, `evidence/robots.txt`, `evidence/sitemap.xml`, `evidence/sitemap-1.xml`, `evidence/technical-metrics.json` and saved HTML responses. Only measured checks enter the score.

## Findings and maintenance

No critical, high or medium sitemap defect was observed. A sitemap replacement or additional sitemap index layer is unnecessary for this inventory. Its 25 URLs fit comfortably within documented limits. Google recommends absolute preferred URLs and uses valid sitemaps as discovery hints rather than indexing guarantees. [Google: sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

The sitemap's `lastmod` dates are not inherently wrong because the latest is in 2025. Update dates only for genuine significant changes, and confirm against the WordPress revision/publishing history when editing content. The index's latest date agrees with the newest child entry. Historical accuracy cannot be proven from a one-time public crawl. [Google: lastmod](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#additional-notes-about-xml-sitemaps).

The image extension includes 46 references and no removed caption/title/license/geolocation tags; each page stays below the 1,000-image limit. This validates observed XML structure, not image indexing or image response status. [Google: image sitemap reference](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps#image-sitemap-reference).

The noindex response header on the XML files concerns those files themselves, not the page URLs listed within them. It is not treated as sitewide noindex. Confirm the index was accepted in the Search Console Sitemaps report and inspect important service URLs before drawing conclusions about actual indexing.

No large location-page set appeared in the observed inventory, so the 30/50 location-page quality gates are not triggered. Coverage remains bounded to discovered/sitemap URLs; unlinked content outside that inventory may exist.
