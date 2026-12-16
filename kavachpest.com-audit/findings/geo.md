# AI search readiness audit — Kavach

**GEO readiness: 76/100.** This measures observable accessibility, useful answers and evidence, not current AI visibility or citation probability. Date: 21 October 2026. Live sources: all 17 pages in `../evidence/crawl.json`, robots.txt, and `../evidence/discovery.json`.

The site already presents its core content and JSON-LD in raw HTML, has clear question-and-answer sections and permits crawling. Its strongest next improvement is credible first-hand evidence and clearer responsible-person identity, shared with the content audit. No AI-specific text file or writing formula is needed.

| Dimension | Score | Evidence |
|---|---:|---|
| Citability | 21/25 | Direct programme scope, location, prices, contract length, reply windows and exclusions; clear answers distinguish inspection from treatment. |
| Structural readability | 18/20 | Descriptive sections, lists, pricing/comparison tables, FAQs and contextual programme/guide links. |
| Useful media | 9/15 | Relevant labelled illustrations and a blank sample PDF; no actual service documentation/photos identified as published case evidence. |
| Authority / entity evidence | 9/20 | Consistent name/phone and organization author on three dated guides; no named technical reviewer or confidently matched independent brand corroboration in this sample. |
| Technical accessibility | 19/20 | Live HTTP 200 HTML contains main content and valid JSON-LD; robots permits all agents. Real crawler server logs/WAF behavior and Google index/control status were not verified. |

Google states that ordinary SEO best practices remain relevant to AI features, with no extra optimization requirement. Eligibility and appearance are not guaranteed. [Google AI-feature guidance](https://developers.google.com/search/docs/appearance/ai-features).

## Robots permissions, separated by purpose

The live file contains `User-agent: *` and `Allow: /`, with no specific restrictive group. These are **robots permissions**, not proof a genuine bot has fetched or indexed the site. WAF/IP-based blocking remains unmeasured.

| Agent | Robots status | Capability / interpretation |
|---|---|---|
| Googlebot | Allowed by wildcard | Google Search crawling, including content considered for its AI search features; inclusion still depends on indexing and applicable controls. |
| OAI-SearchBot | Allowed by wildcard | ChatGPT search discovery. |
| Claude-SearchBot | Allowed by wildcard | Claude search indexing/discovery. |
| PerplexityBot | Allowed by wildcard | Perplexity search discovery. |
| Applebot | Allowed by wildcard | Apple search discovery. |
| GPTBot | Allowed by wildcard | OpenAI model-training crawl, separate from ChatGPT search. |
| ClaudeBot | Allowed by wildcard | Anthropic training crawl, separate from Claude search. |
| Google-Extended | No disallow | Gemini/Vertex uses governed by this token; not a Google Search inclusion control. |
| Applebot-Extended | No disallow | Apple generative-model training choice; separate from Apple search discovery. |
| CCBot / Bytespider / cohere-ai | Allowed by wildcard | Other collection/training-agent permissions; not evidence of Google/ChatGPT search visibility. |
| ChatGPT-User / Claude-User / Perplexity-User | No restrictive rule | User-triggered retrieval agents; honoring/enforcement varies by provider. |

Provider documentation distinguishes search, training and user-directed agents: [OpenAI crawlers](https://developers.openai.com/api/docs/bots), [Anthropic crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler), [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers).

## Discovery and licensing

- **/llms.txt: 404**, from discovery probe. Optional; no score deduction. Google says AI text files do not affect its search visibility and there is no ideal AI page length or requirement to chunk/rewrite content. [Google generative-AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
- **Markdown:** homepage content negotiation returns normal HTML; /index.md is 404. Optional alternate representation, no citation defect.
- **RSL:** no licensing link is advertised in the live robots file. No full licensing endpoint inventory was performed; no ranking or citation penalty inferred.
- No custom AI catalogue or agent endpoints are needed for this straightforward informational/quote site; see schema/agentic findings for probes.

## Passage-level strengths and changes

| Page / section | Already useful | Recommended next step |
|---|---|---|
| Home: price question and hero introduction | Identifies customer type, geography, NPR 4,000/month and 12-month contract; sector routes are linked. | Keep price/unit/commitment together and consistent. No rewrite needed solely for AI. |
| Restaurant: price and records sections | Separates recurring scope, extra equipment, documentation and private certificate limits. | Link a genuine dated/redacted service example when available. |
| Hotel / bed-bug treatment | Separates quarterly inspections, newly infested rooms and separately quoted treatment; rejects guaranteed prevention and universal reopening times. | Preserve those distinctions; add a real qualified technical reviewer only when verified. |
| Warehouse: exclusions and monitoring | Distinguishes dry storage, mapped stations, proofing costs and absent monthly trend reports. | Illustrate a real anonymized station-to-record example. |
| Restaurant record guide | Starts with a self-contained record definition and a five-part checklist; cites DFTQC. | Recheck source accessibility and provide source title/date/context. Web fetch returned 502, so the notice content was not independently verified. |

No 130–170-word answer-block target or extra FAQ schema is recommended. Useful clear sections are already present. Do not invent statistics for quotability.

## Brand and platform findings

Public searches by domain, exact brand, phone and platform variants did not establish an unambiguous matching Kathmandu brand profile on Wikipedia, Reddit, YouTube or LinkedIn. Similar Indian pest companies and a Nepal PPE company were excluded. This does not prove the business has no accounts, mentions or reputation. Creating Wikipedia pages or artificial forum mentions is not an appropriate priority.

| Platform | Readiness observation | Visibility / citations |
|---|---|---|
| Google AI Overviews / AI Mode | Crawlable content, useful scope and consistent entity; index status and owner controls unknown. | Not measured; no platform score. |
| ChatGPT Search | OAI-SearchBot permitted; answer-bearing HTML accessible in ordinary fetch. | Not measured; no platform score. |
| Claude search | Claude-SearchBot permitted; clear service pages. | Not measured; no platform score. |
| Perplexity | PerplexityBot permitted; clear HTML. | Not measured; no platform score. |
| Bing Copilot | Public HTML has clear local intent. Bing indexing not inspected. | Not measured; no platform score. |

## Highest-impact actions

1. **High, business-evidence dependent:** Publish factual responsible-person/technical experience details on About. Verify each claim and link reviewers from relevant content.
2. **High, business-evidence dependent:** Publish one consented actual service example with dated observations, real records/photos and the follow-up period. Do not present illustrations or blank templates as proof.
3. **Medium:** Verify the actual business profile and add only genuine owned-profile links/sameAs references. Check real identity; do not manufacture reviews or entity connections.
4. **Medium:** Check indexed/live versions of stale price/hour previews through Search Console, and verify Google/Bing indexing and relevant controls. Measure actual performance separately.
5. **Low:** Maintain accurate dated buyer guides and accessible primary sources; update dates only when content is reviewed or revised.

## Limits and measurement

No AI platform was queried through a citation-tracking tool; no visibility percentages, model preferences or citation guarantees are claimed. Search results are a small, non-geolocated, sometimes cached sample. Authentic bot access needs server logs or verified-IP testing, not a spoofed user-agent alone. Baseline a few real buyer questions by platform and date, record the sources cited and subsequent qualified enquiries, and repeat consistently. Do not infer causation from a citation appearing after a change.
