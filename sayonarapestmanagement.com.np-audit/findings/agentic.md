# Agent readiness audit

Target: https://sayonarapestmanagement.com.np/. Checked: 2026-10-21 (Asia/Katmandu). Evidence: 25 raw pages, ten bounded HTTP discovery requests and six saved accessibility-tree snapshots in Chrome 155.0.8059.85, including contact after actual wheel interaction and script initialization.

**Primary content is readable, but the contact location selector is unnamed and the mobile menu trigger lacks control semantics.** Both persist as observed agent P0 accessibility issues; SEO severity is Medium. The location selector remains unnamed after actual wheel interaction and script initialization. No Lighthouse fraction or Agent-UX heuristic score was produced.

## Measurement status

Lighthouse Agentic Browsing mobile/desktop is **unavailable**: the managed runtime remains unconfigured and shared PSI responses returned HTTP 429 quota errors. No version, pass fraction or denominator is inferred. The separate managed Agent-UX heuristic is also unavailable. Manual checks here do not substitute for either score.

| Check | Observed evidence | Limit |
|---|---|---|
| Raw content | All 25 pages return 200 with substantial text/links | Actual crawler inclusion is unmeasured |
| Accessible control names | Four homepage snapshots have no unnamed sampled interactive controls; both contact snapshots expose the same unnamed select | Partial CDP role/name review, not axe; generic clickable divs require separate review |
| Main landmark | Absent in all six AX snapshots; no main element in 25 raw pages | Other semantic structure remains present |
| Layout stability | Local homepage CLS 0.00133 desktop and 0 mobile | Single browser sessions, not field CWV/Lighthouse |
| Discovery | Optional paths return real 404s | No corresponding API/agent resources established |
| Runtime tools | No WebMCP signal in saved page HTML | Tools were not enumerated at runtime |

Chrome's category is experimental and uses a fractional result; accessible names, roles and layout stability are relevant machine-interaction foundations. [Chrome scoring documentation](https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring)

## Priority findings

**P0 agent priority / Medium SEO severity — name the location select.** Initial and post-initialization mobile contact trees expose the same empty-name combobox. The control is `select[name="ChooseLocation"]`, with no id, associated label, aria-label or aria-labelledby; “Select Location*” is an option rather than a control label. A focused browser check after actual wheel input confirms no labels and an empty name. The same template also appears in hidden quote markup. Add a persistent visible label associated with a unique select id in each form instance. Recheck name, required state and options without submitting. Other observed contact text fields obtain names from placeholders; that does not prove persistent visible labels exist.

**P0 agent priority / Medium SEO severity — expose the mobile menu trigger as a button.** Pointer-clicking `.nav-icon .elementor-icon` opens Home, About Us, Services, Contact Us and Gallery links. The clickable trigger remains a div containing `svg.e-fas-bars[aria-hidden="true"]`, without a button role, accessible name or expanded/controls state. Initial mobile AX consequently has no menu button. Use a native button with a visible or programmatic Menu name, `aria-expanded` synchronized with state, and `aria-controls` pointing to the menu. Confirm keyboard opening/closing, focus handling and exposed state. This is a semantic repair, not evidence that the pointer menu fails.

**Low / backlog observation — no main landmark.** The sampled trees lack a main role. A logical main region would help navigation through long template content; address this after the control-name issue. This is not an indexing blockage.

**Not tested — full accessibility and verified-agent WAF handling.** No complete axe run, keyboard/focus-trap check, popup-state audit, form submission or WAF-log review was performed. No bot identities were spoofed or challenges bypassed. Successful ordinary audit requests do not prove verified bots are allowed.

## Access policy and optional discovery

- Training: wildcard rules allow public content; no training-specific group or Content-Signal observed.
- Search/AI search: wildcard rules permit content crawling but disallow `/wp-json/` and `/?rest_route=`. No claim is made about indexing or citation.
- User-triggered agents: the same on-site path preferences apply as stated; actual agent behaviour and edge enforcement were not tested. A robots API disallow does not establish that browser form submissions are blocked.

Robots returned 200 and advertised the sitemap. Robots preferences are not access control. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)

**Info only:** `/llms.txt`, both ai-catalog paths, the API-catalog/OAuth/A2A/UCP discovery paths and `/index.md` return 404. Homepage `Accept: text/markdown` returns 200 HTML. No Markdown/catalog links or WebMCP registration/form annotations were found in raw page HTML. None of these absences is scored as an SEO defect or a reason to add empty files. Resolve measured accessibility and identity problems first.

## Standards and verification

Checked 2026-10-21: llms.txt remains a community proposal; WebMCP is a Draft Community Group Report; ARD is a proposal; Web Bot Auth is an active Internet-Draft. Content-Signal is an optional publisher/vendor preference policy and absent here. No ranking, traffic or citation benefit is promised. [llms.txt proposal](https://llmstxt.org/), [WebMCP draft](https://webmachinelearning.github.io/webmcp/), [ARD proposal](https://agenticresourcediscovery.org/spec/), [Web Bot Auth draft](https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/)

First fix the form control name and mobile menu semantics, then collect a real Lighthouse/axe baseline and validate actual agent access if relevant. Rerun the same saved-tree checks after template changes. Delayed animated counters and offscreen lazy carousel images are not treated as defects from initial snapshots.

Evidence: `evidence/agent-ax-summary.json`, `evidence/contact-mobile-ax.json`, `evidence/contact-interacted-ax.json`, `evidence/menu-check.json`, `evidence/schema-validation.json`, `evidence/discovery.json`, `evidence/browser.json`, `evidence/focused-browser.json`, `evidence/robots.txt`, `evidence/psi-{mobile,desktop}.json`. No forms submitted, site files modified or dependencies installed.
