# Structured data audit

Target: https://sayonarapestmanagement.com.np/. Checked: 2026-10-21 (Asia/Katmandu). Coverage: all 25 crawled HTML pages, plus five rendered homepage/contact samples.

**Schema score: 72/100, editorial audit judgment.** The Yoast graphs are syntactically sound and broadly deployed. Identity settings need review, the site name contains a repeated spelling error, and local/service entities are absent. This is not a Google score or a claim that indexing is blocked. Rubric: syntax 25/25, relevant entity coverage 15/25, identity consistency 10/25, documented feature checks 22/25.

## Detection and offline validation

| Type | Top-level occurrences | Result |
|---|---:|---|
| WebPage | 25 | Relevant canonical URLs and linked website graph |
| Organization | 25 | Same business ID, name, URL and logo; external sameAs needs verification |
| WebSite | 25 | Stable ID; name/alternateName misspell “Management” |
| BreadcrumbList | 25 | 24 interior lists meet checked minimum/properties; homepage contains only Home |
| ImageObject | 23 | JSON parses; referenced images use absolute URLs |
| ContactPage / AboutPage / ItemPage | 1 each | Additional page types in the Yoast graph |
| FAQPage | 1 | Seven homepage questions and answers; no Google FAQ rich-result benefit |
| LocalBusiness / Service | 0 / 0 | Missing opportunities, not syntax errors |

All **26 JSON-LD blocks parse**, use HTTPS Schema.org context and contain no detected invalid date syntax or relative values in the checked URL fields. No Schema.org Microdata/RDFa, ratings, Product markup or deprecated HowTo-style feature types were found. JSON-LD in all five rendered samples matches raw HTML. These checks are not a Google Rich Results Test or a complete Schema.org vocabulary validation.

## Findings and priorities

**Medium — verify the repeated external identity claim.** Every Organization graph has `sameAs: ["http://shrishak.com.np/"]`; the same URL appears as `article:publisher`. Its relationship to this pest-control business is not established by the visible contact/about content. An external HTTPS fetch failed, so the target's current identity is unverified, not definitively characterized as unrelated. Confirm that this URL unambiguously identifies the same business; otherwise remove it from identity/publisher settings and use only verified official profiles. A development or supplier credit does not by itself establish entity equivalence. [Schema.org sameAs definition](https://schema.org/sameAs)

**Medium — complete verified business and service entities after correcting contact data.** Existing Organization markup omits telephone, email and address, while no LocalBusiness or Service node describes the services. This is not a missing-required-property error: Google lists no required properties for Organization. First resolve the live header's “Gwarkhu, Lalitpur” versus contact body's “Kamal Pokhari, Kathmandu” and the `sayorana` versus `sayonara` email-domain spelling. Then reuse one stable business ID and add accurate business/service properties. Never guess an address, opening schedule, license, registration number, profile ID or rating. [Google Organization guidance](https://developers.google.com/search/docs/appearance/structured-data/organization), [Google Local Business requirements](https://developers.google.com/search/docs/appearance/structured-data/local-business)

**Low — correct WebSite name and alternateName.** All 25 graphs say “Sayonara Pest Mangement”; visible brand/title text says “Sayonara Pest Management.” Correct the site's existing Yoast settings rather than injecting a competing duplicate graph. Google uses homepage WebSite data as a site-name preference signal alongside other visible signals. [Google site-name guidance](https://developers.google.com/search/docs/appearance/site-names)

**Low — omit the unnecessary one-item homepage breadcrumb.** The homepage BreadcrumbList contains one Home ListItem. Google's breadcrumb feature requires at least two. Remove that homepage breadcrumb instead of inventing a hierarchy; retain the valid interior trails. A final breadcrumb item may omit its URL, so that omission on interior pages is not an error. [Google breadcrumb requirements](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb)

**Info — existing FAQPage does not need expansion for Google.** Its seven Q&As parse and correspond to the homepage FAQ section. Google retired the FAQ rich-result feature starting May 7, 2026. Keeping truthful FAQ markup is optional; its existence is not a critical issue and no ranking/citation benefit is claimed. [Google's retirement notice](https://developers.google.com/search/updates#may-2026)

## Reviewable correction and verification

`evidence/website-name-correction.json` gives the verified name fields to merge into the existing WebSite node. It is an editorial correction example, not a replacement for the full Yoast graph. No complete LocalBusiness code is supplied while the address/email facts conflict.

After configuration changes, reparse the live output; verify entity links, inspect home/service/contact pages in Rich Results Test, and use URL Inspection. Google does not guarantee a rich result for eligible markup. [Google structured-data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

Evidence: `evidence/crawl.json`, `evidence/schema-validation.json`, `evidence/pages/*.html` and the rendered HTML files. No site changes were made.
