# Agent readiness audit

Target: https://kavachpest.com/. Checked: 2026-10-21 (Asia/Katmandu). Coverage: HTTP/HTML across all 17 pages; five accessibility-tree snapshots from Chrome 155.0.8059.85 covering the homepage at four widths and the mobile contact page.

**Observed foundations are sound; a formal Lighthouse result is unavailable.** Primary content is present in server HTML, controls use native elements with labels and sampled discovery files return genuine 404 responses. No P0 failure was established by available checks. Full accessibility-rule coverage and verified-agent/WAF behaviour remain untested, so this does not mean every P0 passed.

## Measurement status

- Lighthouse Agentic Browsing, mobile/desktop: **unavailable**. The managed runtime is not ready and shared PSI requests returned HTTP 429 quota errors. No Lighthouse version, fraction or denominator is inferred.
- Agent-UX heuristic: **unavailable**. Manual CDP tree review below is separate evidence, not the script's score.
- No unnamed exposed links, buttons, textboxes or comboboxes appeared in the five saved snapshots. Homepage controls expose Facility type, Area in square feet and Continue. The eight mobile contact controls have names; mobile Menu is named.
- All 17 HTML pages have one main landmark and native navigation; static checks found no duplicate IDs or unlabelled non-hidden form-control candidates. Browser testing confirmed mobile menu `aria-expanded` changes from false to true when opened.
- Shared single-run homepage lab CLS was 0.00134 at 1920 px and 0 at 375 px. These local observations are not CrUX field data or Lighthouse results.

Chrome labels Agentic Browsing experimental and reports a fraction, not a conventional 0–100 score. Names, roles and layout stability are relevant foundations. [Chrome scoring documentation](https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring)

| Lighthouse item | Actual audit status | Available evidence |
|---|---|---|
| Accessibility tree | Not measured by Lighthouse | Sampled CDP role/name review |
| CLS | Not measured by Lighthouse | Low local browser CLS in recorded runs |
| llms.txt | Not measured by Lighthouse | `/llms.txt` returns 404 |
| ARD catalog | Not measured by Lighthouse | No catalog signal; checked paths return 404 |
| WebMCP coverage / tools / schema | Not measured by Lighthouse | No static signal; runtime tools not enumerated |

Adding discovery files or WebMCP can introduce more counted audits. A larger denominator is not a goal; use a feature for a real need.

## Findings by priority

**P0 observed pass — server content and ordinary public access.** All 17 pages returned 200 with substantial text and links before JavaScript. Robots returned 200 with wildcard `Allow: /`. The ordinary audit client and browser were not challenged. This does not establish access by verified bot identities.

**P0 not tested — verified-agent WAF handling and complete accessibility rules.** No bot user agents were spoofed, WAF logs accessed or challenges bypassed. Complete keyboard/focus/overlay and post-submit testing was not performed. These remain validation tasks rather than demonstrated defects.

**Info — optional llms.txt and Markdown are absent.** `/llms.txt` and `/index.md` return 404. Homepage `Accept: text/markdown` returns 200 `text/html`; no Markdown alternate is advertised. HTML is already readable. A factual directory or alternate format is optional, not an SEO failure; no ranking/citation gain is promised. [llms.txt community proposal](https://llmstxt.org/)

**Info — optional agent/API discovery is absent.** Both ai-catalog paths, API-catalog, OAuth metadata, A2A agent-card and UCP paths return 404. No corresponding API, OAuth server, MCP resource or agentic checkout was established. Do not publish empty discovery files for services the business does not run. Correct 404s avoid misleading catch-all 200 responses.

**Info — WebMCP was not established.** Saved page HTML has no registration signal or form annotations. Runtime tools were not exhaustively enumerated, so zero tools is not asserted. The quote form explains that WhatsApp opens with details and nothing is sent until the visitor presses send there. No submission was performed. A new tool is unnecessary merely to change a score.

## Access policy

- Training: wildcard rules allow crawling; no training-specific group or Content-Signal.
- Search/AI search: the same wildcard group permits crawling and advertises the sitemap; inclusion/citation not measured.
- User-triggered agents: the same on-site rule states permission; individual agents and edge enforcement not tested.

Robots states preferences rather than protecting private data. The all-welcome comment and rules are consistent; no policy change is recommended. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)

## Standards and next actions

Checked 2026-10-21: WebMCP remains a **Draft Community Group Report**, dated 20 October 2026. ARD is a **proposal** (live spec v0.91). Web Bot Auth is an **active Internet-Draft**. Content-Signal is an optional publisher/vendor policy signal and absent here. No MCP Server Card is indicated or recommended. [WebMCP draft](https://webmachinelearning.github.io/webmcp/), [ARD proposal](https://agenticresourcediscovery.org/spec/), [Web Bot Auth draft](https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/)

Obtain a real Lighthouse/axe baseline and confirm actual agent access if the channel matters. Retain native controls and persistent WhatsApp hand-off instructions. Keep discovery files and WebMCP in the backlog unless a concrete use case warrants them; rerun HTTP/tree checks after relevant changes.

Evidence: `evidence/discovery.json`, `evidence/agent-ax-summary.json`, `evidence/*-ax.json`, `evidence/browser.json`, `evidence/schema-validation.json`, `evidence/robots.txt`, `evidence/psi-{mobile,desktop}.json`. Probes used certificate verification, public-DNS pinning, a declared audit user agent and no redirects. No site files/global skills modified or dependencies installed.
