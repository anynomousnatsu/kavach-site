# Kavach SEO action plan

Target: https://kavachpest.com/ · 21 October 2026 · Asia/Katmandu

No critical crawl or indexing blocker was observed in the 17 discovered pages. The highest-priority work is publishing verifiable operational evidence and establishing the missing measurement/profile baseline. This plan recommends work; it does not claim that rankings, traffic or enquiries will improve by a particular amount.

## Week 1: identity, evidence and measurement

| ID / priority | Concrete action | Owner / effort | Dependency | Acceptance check and leading indicator |
|---|---|---|---|---|
| A1 High | Add the real operator/responsible person's name and role to About; publish relevant technical experience and credentials only when verified and appropriate to disclose. Link actual guide reviewers. | Business owner + writer; half to one day after facts are supplied | Underlying facts and permission | Each claim can be substantiated. Monitor About-to-contact journeys and trust-related buyer questions; do not infer lack of credentials from unpublished information. |
| A2 High | Publish one genuine, dated, consented service example and link it from the relevant programme. Show a redacted actual record and observations, treatment scope, follow-up dates and limitations. | Operations + writer; one to two days after consent | A1; original records/photos and consent | Case example matches the original records and labels measured observations accurately. Monitor visits from programme to evidence and qualified enquiries. If it creates privacy concerns or misleading outcome claims, revise or withhold it. |
| A3 High, verification task | Locate the actual Google Business Profile in the owner's account; verify public URL, identity, category, phone and service areas. Add an onsite profile link if available. Create a profile only if no eligible existing one exists. | Owner; one to two hours plus any Google verification wait | Owner access and real-world business facts | Public profile matches +9779818499308 and Kathmandu Valley coverage. If no walk-in site exists, retain the correct service-area configuration and address visibility. Monitor GBP website/call interactions and qualified enquiries. |
| A4 Medium, measurement | Establish Search Console indexing/query and organic-enquiry baselines. Check last-crawl dates for services/About/pricing because search-tool previews showed older copy. | Owner + SEO; one to two hours with account access | Verified property and suitable measurement access | Record selected canonicals, sitemap processing and representative URL Inspection results. Recheck stale previews after recrawl; if current data is already correct, close this as a search-cache observation. Public 200 responses alone do not prove indexation. |

## Weeks 2–3: clarity and small technical improvements

| ID / priority | Concrete action | Owner / effort | Dependency | Acceptance check and leading indicator |
|---|---|---|---|---|
| A5 Medium | Clarify actual tax inclusion/exclusion, billing timing and cancellation/rescheduling terms on pricing or a linked plain-language terms page. | Owner + writer; two to four hours | Confirmed operating/contract policy | Page, written quote and contract agree. Track pricing-related clarification questions and quote abandonment; revise if wording causes confusion. |
| A6 Medium, conditional | Review address-free LocalBusiness schema against Google's feature requirements. Add a complete address only if truthful, suitable for publication and consistent with the service-area model; otherwise retain truthful entity data and document limited Google feature eligibility. Consider only verified organization/profile identifiers. | Developer + owner; one to two hours | A1/A3; public-data decision | Validate JSON-LD and eligibility separately. Do not invent a storefront/address or expose private information to improve an audit score. A valid JSON block alone does not prove rich-result eligibility; a markup change does not guarantee a feature. |
| A7 Medium, measurement | Obtain a repeatable field performance baseline through available CrUX/GSC data or suitable real-user measurement. PSI requests in this audit returned quota errors. | Developer + owner; one to two hours, then collection period | Access/API availability and sufficient traffic | Track field p75 LCP, INP and CLS. If origin/page data is unavailable, explicitly record insufficient coverage and keep labeled lab diagnostics. No field pass is assumed. |
| A8 Medium, small technical improvement | If path normalization is permanently intended, use one-hop 301/308 for /index.html, /services.html and /services/ rather than sampled 307 responses; test platform behavior before changing routing. | Developer; one to three hours if hosting supports it | Confirm canonical policy/platform capability | Each variant reaches the existing canonical 200 URL in one hop without loops or utility-page regressions. Canonicals already agree; impact may be modest. Monitor GSC duplicate/redirect observations. |

## Month 2: evidence-led expansion and optional polish

| Priority | Action | Dependency / validation |
|---|---|---|
| Medium, conditional | Link genuine review/profile evidence and reconcile the profiles actually owned across relevant platforms. | A3. Verify identity, phone, source and date. Never invent reviews, buy ratings or filter requests by satisfaction. |
| Low, experiment | Test a Request a quote link directly below the mobile homepage introduction. Existing sticky call and WhatsApp paths already work. | A4 conversion baseline. Keep only if qualified enquiry/form-start outcomes improve without reducing other useful contact routes. |
| Low, conditional | Expand termite/rodent or Nepali service coverage only where actual scope, customer questions and measured demand justify a distinct page. | A2/A4. Each page must provide a real service-specific answer and path to enquiry; avoid near-duplicate locality pages. |
| Low, optional | Profile mobile fonts on lower-end hardware and add tested security response policies. | Field evidence/trace for font work; report-only CSP and compatibility testing for header work. These are not verified ranking penalties. |

## Ongoing review

Review GSC coverage, relevant service-query impressions, GBP interactions and qualified enquiries after 4–6 weeks. Use a longer comparison if volumes are small; record seasonality and changes before attributing movement to an action. Recheck all 17 current pages after deployment. The next audit should look for published proof, confirmed profile identity, refreshed search previews and a usable field-performance baseline.

See [full audit](FULL-AUDIT-REPORT.md), [category findings](findings/) and [evidence](evidence/). A professional PDF version can be generated on request.
