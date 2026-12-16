# AI search readiness audit — Sayonara

**GEO readiness: 58/100.** An observable content/accessibility heuristic, not current AI visibility or a probability of citation. Date: 21 October 2026. Evidence: `../evidence/crawl.json`, robots.txt, discovery.json and schema findings.

The site is technically readable in normal raw HTML. Its main AI-search weakness is reliability: inconsistent pest identities, generic service explanations and conflicting business details make it harder for a reader or retrieval system to select a dependable answer. Correct those facts before creating new AI files or more articles.

| Dimension | Score | Evidence |
|---|---:|---|
| Citability / reliable answers | 9/25 | FAQs and definitions exist, but material pest mismatches and unsupported general risk/safety statements reduce usefulness; actual service scope is limited. |
| Structure | 13/20 | Clear pest hub, headings, lists and forms; repeated pattern has wrong headings on some pages. |
| Useful media | 10/15 | Pest images, customer-logo collection and three document gallery entries exist. Readable context/source details and original service case media would help. |
| Authority / entity evidence | 8/20 | Organization, social links, matching citations and a publisher's founder interview are present. Unverified sameAs relation and conflicting contact details weaken clarity. |
| Technical accessibility | 18/20 | Main text and JSON-LD in raw HTML; ordinary pages allowed by robots. Genuine crawler/WAF behavior, index status and owner controls unverified. |

Google says normal SEO best practices apply to AI features, with no additional special optimization requirement. Accessibility and compliance do not guarantee indexing or appearance. [Google AI-feature documentation](https://developers.google.com/search/docs/appearance/ai-features).

## Crawl permissions — main content URLs

Live robots uses a wildcard group and disallows only /wp-json/ and /?rest_route=. This does not block ordinary home, About, contact or service pages. The status below is robots permission only, not proof of access by real verified bots.

| Agent | Main-page robots status | Purpose |
|---|---|---|
| Googlebot | Allowed | Google Search crawling; AI-search inclusion still depends on indexing and applicable controls. |
| OAI-SearchBot | Allowed | ChatGPT search discovery. |
| Claude-SearchBot | Allowed | Claude search discovery/indexing. |
| PerplexityBot | Allowed | Perplexity search discovery. |
| Applebot | Allowed | Apple search discovery. |
| GPTBot | Allowed | OpenAI model-training crawl, separate from search. |
| ClaudeBot | Allowed | Anthropic training crawl, separate from search. |
| Google-Extended | No restrictive rule on main pages | Governs its Gemini/Vertex uses; not Google Search inclusion. |
| Applebot-Extended | No restrictive rule on main pages | Apple generative-model training choice, separate from search. |
| CCBot / Bytespider / cohere-ai | Allowed | Other collection/training permissions; not Google/ChatGPT search evidence. |
| ChatGPT-User / Claude-User / Perplexity-User | No main-page restriction | User-directed retrieval; actual robots handling differs by provider. |

Search and training controls must remain distinct. Provider primary references: [OpenAI crawlers](https://developers.openai.com/api/docs/bots), [Anthropic crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers).

## Discovery and entity findings

- /llms.txt returns 404. This optional file receives **no score deduction**. Google says it ignores special AI text files and requires neither chunk lengths nor AI-only rewrites. [Google generative-AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
- Homepage with Accept:text/markdown returns HTML; /index.md is 404. Alternate Markdown and AI catalogues are optional, not citation prerequisites.
- No RSL link advertised in robots; RSL endpoints were not inventoried. No citation/ranking penalty is inferred.
- Organization schema is present, but its sole sameAs points to http://shrishak.com.np/. The relationship could not be independently established; verify it with the owner and retain only genuine same-entity links. Actual Facebook/Instagram/TikTok/YouTube destinations are linked visibly onsite.
- No LocalBusiness or Service entity found. After contact identity is reconciled, descriptive business/service data could accurately connect the offer, locality and provider. There is no special AI schema requirement.
- The homepage has seven-question FAQPage markup. Preserve useful visible answers, but do not promise Google FAQ rich results or a citation uplift from FAQ markup.

## Passages to prioritize

| Page / section | Problem | Better direction |
|---|---|---|
| Clover service | Image naming suggests clover mite while body describes a lawn plant. | Confirm intended service, then give accurate identification and actual scope; align image/title/body. |
| Dry-fly service | Uses psocid/booklouse identity, fly terminology and conflicting risk claims. | Identify target first; correct risks and management with technical review and credible sources. |
| Cricket/flea first headings | Refer to different pests. | Correct headings and inspect all shared page components. |
| Homepage cost/preparation/frequency FAQs | Answers describe general industry variation. | Explain actual enquiry/assessment, quote factors, instructions and follow-up in clear conditional terms. |
| About product assurance | Blanket harmlessness is insufficiently specific. | State actual selection/precaution process and site-specific label instructions, verified by the technical lead. |

Taxonomy corrections are supported by [Penn State clover-mite guidance](https://extension.psu.edu/clover-mites) and [University of Minnesota booklouse guidance](https://extension.umn.edu/garden-and-home/home-maintenance/household-insects/booklice-barklice). The goal is factual accuracy, not forcing passages into a word-count formula.

## Brand and platform observations

There are actual social links and a Google Maps place reference, not a blank entity footprint. [Chef Nepal's public post](https://www.linkedin.com/posts/thechefnepal_professional-pest-management-is-not-an-optionit-activity-7412680306929074176-uwEH) names Suraj Shahi as founder and describes a podcast appearance. Matching public citations use the site domain/phone but disagree on locality; reconcile them rather than create artificial mentions.

Facebook's public page fetch was blocked and the linked YouTube channel fetch was throttled. This is a tool limitation, not evidence of absent accounts. Wikipedia/Reddit presence was not comprehensively measured; creating Wikipedia content or promotional forum mentions is not recommended.

| Platform | Observable readiness | Actual visibility |
|---|---|---|
| Google AI Overviews / AI Mode | Readable raw HTML and Googlebot permitted; content reliability/entity cleanup needed. | Not measured; no platform score. |
| ChatGPT Search | OAI-SearchBot permitted on content; raw text accessible to normal fetch. | Not measured; no platform score. |
| Claude search | Claude-SearchBot permitted; service pages readable. | Not measured; no platform score. |
| Perplexity | PerplexityBot permitted; service pages readable. | Not measured; no platform score. |
| Bing Copilot | Public business content exists; Bing index not inspected. | Not measured; no platform score. |

## Top actions and validation

1. **High:** Correct pest identities, wrong headings and broad safety/risk statements. Validate with a qualified technical reviewer and primary references.
2. **High:** Resolve current location/mailbox identity and audit sameAs/owned profiles. Validate owner records and visible/page/schema/profile agreement.
3. **High:** Make existing service pages explain actual work, preparation, follow-up, exclusions and quote basis. Validate real operating practices, not invented price or outcome claims.
4. **Medium:** Add readable certificate facts and actual founder/team background, preserving existing external recognition. Validate originals, current status and publication permission.
5. **Medium:** Publish one documented permissioned client example and source/attribute genuine reviews. Validate records, dates and observed outcomes; never invent client proof.

## Limits

No AI citation-tracking tool, Google/Bing owner account, genuine crawler server logs or platform visibility sample was available. No citation percentages, model preferences or guarantees are claimed. Basic crawl permission cannot establish actual bot access through a WAF. Check genuine bot logs and real buyer-query citation sources over time, then relate activity to qualified enquiries without inferring causation from a single result.
